import { ensureSchema, getSettings, getSql, hashPin, logAudit, qatarNowIso, verifyPin } from "../lib/db.js";

function sendJson(res, status, data) {
  res.statusCode = status;
  res.setHeader("Content-Type", "application/json; charset=utf-8");
  res.end(JSON.stringify(data));
}

function sendCsv(res, filename, csvText) {
  res.statusCode = 200;
  res.setHeader("Content-Type", "text/csv; charset=utf-8");
  res.setHeader("Content-Disposition", `attachment; filename="${filename}"`);
  res.end(csvText);
}

function csvCell(val) {
  const s = String(val ?? "");
  return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}

async function readBody(req) {
  if (typeof req.body === "string") {
    try {
      return req.body ? JSON.parse(req.body) : {};
    } catch {
      return {};
    }
  }
  if (req.body && typeof req.body === "object") return req.body;
  return new Promise((resolve) => {
    let raw = "";
    req.on("data", (chunk) => { raw += chunk; });
    req.on("end", () => {
      try {
        resolve(raw ? JSON.parse(raw) : {});
      } catch {
        resolve({});
      }
    });
  });
}

async function fetchOrderFull(sql, orderId) {
  const orders = await sql`SELECT * FROM orders WHERE id = ${orderId} LIMIT 1`;
  if (!orders.length) return null;
  const order = orders[0];
  const items = await sql`SELECT * FROM order_items WHERE order_id = ${orderId} ORDER BY id ASC`;
  order.items = items.map((it) => ({
    ...it,
    modifiers: Array.isArray(it.modifiers_json) ? it.modifiers_json : [],
  }));
  return order;
}

export default async function handler(req, res) {
  try {
    const urlObj = new URL(req.url, `http://${req.headers.host || "localhost"}`);
    const path = urlObj.pathname.replace(/\/+$/, "") || "/api";
    const method = req.method || "GET";

    if (path === "/api/health" && method === "GET") {
      return sendJson(res, 200, { ok: true, hasDatabase: Boolean(process.env.DATABASE_URL) });
    }

    const sql = getSql();
    await ensureSchema(sql);

    // --- Auth ---
    if (path === "/api/auth/login" && method === "POST") {
      const body = await readBody(req);
      const user = await verifyPin(sql, body.pin);
      if (!user) return sendJson(res, 401, { detail: "Invalid PIN" });
      const settings = await getSettings(sql);
      return sendJson(res, 200, { user, settings });
    }

    if (path === "/api/users/pin" && method === "POST") {
      const body = await readBody(req);
      const mgr = await verifyPin(sql, body.manager_pin, true);
      if (!mgr) return sendJson(res, 403, { detail: "Manager PIN required" });
      if (!["cashier", "manager"].includes(body.target_role) || !body.new_pin || String(body.new_pin).length < 4) {
        return sendJson(res, 400, { detail: "Valid target_role and 4+ digit new_pin required" });
      }
      await sql`UPDATE users SET pin_hash = ${hashPin(body.new_pin)} WHERE role = ${body.target_role}`;
      await logAudit(sql, "pin_change", mgr.name, `Updated ${body.target_role} PIN`);
      return sendJson(res, 200, { ok: true, message: `${body.target_role} PIN updated` });
    }

    // --- Settings ---
    if (path === "/api/settings" && method === "GET") {
      return sendJson(res, 200, await getSettings(sql));
    }

    if (path === "/api/settings" && method === "PATCH") {
      const body = await readBody(req);
      const mgr = await verifyPin(sql, body.manager_pin, true);
      if (!mgr) return sendJson(res, 403, { detail: "Manager PIN required" });
      const updates = body.updates || {};
      for (const [k, v] of Object.entries(updates)) {
        await sql`
          INSERT INTO settings (key, value)
          VALUES (${k}, ${JSON.stringify(v)}::jsonb)
          ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value
        `;
      }
      await logAudit(sql, "settings_update", mgr.name, `Updated settings: ${Object.keys(updates).join(", ")}`);
      return sendJson(res, 200, await getSettings(sql));
    }

    // --- Menu ---
    if (path === "/api/menu" && method === "GET") {
      const includeInactive = urlObj.searchParams.get("include_inactive") === "true";
      const rows = includeInactive
        ? await sql`SELECT * FROM menu_items ORDER BY sort_order ASC`
        : await sql`SELECT * FROM menu_items WHERE active = 1 ORDER BY sort_order ASC`;
      const items = rows.map((r) => ({
        ...r,
        modifiers: Array.isArray(r.modifiers_json) ? r.modifiers_json : [],
      }));
      return sendJson(res, 200, { items });
    }

    const menuPatchMatch = path.match(/^\/api\/menu\/([^/]+)$/);
    if (menuPatchMatch && method === "PATCH") {
      const sku = decodeURIComponent(menuPatchMatch[1]);
      const body = await readBody(req);
      const mgr = await verifyPin(sql, body.manager_pin, true);
      if (!mgr) return sendJson(res, 403, { detail: "Manager PIN required" });
      const found = await sql`SELECT * FROM menu_items WHERE sku = ${sku} LIMIT 1`;
      if (!found.length) return sendJson(res, 404, { detail: "SKU not found" });
      const cur = found[0];
      const pIn = body.price_instore ?? cur.price_instore;
      const pDel = body.price_delivery ?? cur.price_delivery;
      const act = body.active ?? cur.active;
      await sql`
        UPDATE menu_items SET price_instore = ${Number(pIn)}, price_delivery = ${Number(pDel)}, active = ${Number(act)}
        WHERE sku = ${sku}
      `;
      await logAudit(sql, "menu_edit", mgr.name, `Updated ${sku}: in=${pIn}, del=${pDel}, active=${act}`);
      return sendJson(res, 200, { ok: true });
    }

    // --- Shifts ---
    if (path === "/api/shifts/current" && method === "GET") {
      const rows = await sql`SELECT * FROM shifts WHERE status = 'open' ORDER BY id DESC LIMIT 1`;
      return sendJson(res, 200, { shift: rows[0] || null });
    }

    if (path === "/api/shifts/open" && method === "POST") {
      const body = await readBody(req);
      const user = await verifyPin(sql, body.pin);
      if (!user) return sendJson(res, 401, { detail: "Invalid PIN" });
      const existing = await sql`SELECT * FROM shifts WHERE status = 'open' ORDER BY id DESC LIMIT 1`;
      if (existing.length) return sendJson(res, 200, { shift: existing[0], already_open: true });
      const opening = Math.round(Number(body.opening_cash || 0) * 100) / 100;
      const now = qatarNowIso();
      const inserted = await sql`
        INSERT INTO shifts (opened_at, opened_by, opening_cash, expected_cash, status)
        VALUES (${now}, ${user.name}, ${opening}, ${opening}, 'open')
        RETURNING *
      `;
      await logAudit(sql, "shift_open", user.name, `Opened shift with QAR ${opening.toFixed(2)}`, opening);
      return sendJson(res, 200, { shift: inserted[0], already_open: false });
    }

    if (path === "/api/shifts/close" && method === "POST") {
      const body = await readBody(req);
      const mgr = await verifyPin(sql, body.manager_pin, true);
      if (!mgr) return sendJson(res, 403, { detail: "Manager PIN required to close shift" });
      const openRows = await sql`SELECT * FROM shifts WHERE status = 'open' ORDER BY id DESC LIMIT 1`;
      if (!openRows.length) return sendJson(res, 400, { detail: "No open shift found" });
      const shift = openRows[0];

      const agg = await sql`
        SELECT
          COUNT(*)::int AS order_count,
          COALESCE(SUM(total), 0)::double precision AS total_sales,
          COALESCE(SUM(CASE WHEN payment_method = 'cash' THEN total ELSE 0 END), 0)::double precision AS cash_sales,
          COALESCE(SUM(CASE WHEN payment_method = 'card' THEN total ELSE 0 END), 0)::double precision AS card_sales,
          COALESCE(SUM(CASE WHEN channel IN ('talabat', 'snoonu', 'keeta') THEN total ELSE 0 END), 0)::double precision AS delivery_sales,
          COALESCE(SUM(discount_amount), 0)::double precision AS total_discounts
        FROM orders
        WHERE shift_id = ${shift.id} AND status = 'paid'
      `;
      const refAgg = await sql`
        SELECT COALESCE(SUM(total), 0)::double precision AS total_refunds
        FROM orders WHERE shift_id = ${shift.id} AND status = 'refunded'
      `;

      const a = agg[0];
      const expectedCash = Math.round((Number(shift.opening_cash) + Number(a.cash_sales)) * 100) / 100;
      const countedCash = Math.round(Number(body.counted_cash || 0) * 100) / 100;
      const variance = Math.round((countedCash - expectedCash) * 100) / 100;
      const closedAt = qatarNowIso();

      const closed = await sql`
        UPDATE shifts SET
          closed_at = ${closedAt},
          closed_by = ${mgr.name},
          expected_cash = ${expectedCash},
          counted_cash = ${countedCash},
          cash_variance = ${variance},
          total_sales = ${Math.round(Number(a.total_sales) * 100) / 100},
          cash_sales = ${Math.round(Number(a.cash_sales) * 100) / 100},
          card_sales = ${Math.round(Number(a.card_sales) * 100) / 100},
          delivery_sales = ${Math.round(Number(a.delivery_sales) * 100) / 100},
          total_discounts = ${Math.round(Number(a.total_discounts) * 100) / 100},
          total_refunds = ${Math.round(Number(refAgg[0].total_refunds) * 100) / 100},
          order_count = ${a.order_count},
          status = 'closed'
        WHERE id = ${shift.id}
        RETURNING *
      `;
      await logAudit(sql, "shift_close", mgr.name, `Closed shift #${shift.id} | Variance QAR ${variance.toFixed(2)}`, variance);
      return sendJson(res, 200, { shift: closed[0] });
    }

    // --- Orders ---
    if (path === "/api/orders" && method === "POST") {
      const body = await readBody(req);
      const user = await verifyPin(sql, body.pin);
      if (!user) return sendJson(res, 401, { detail: "Invalid PIN" });
      if (!Array.isArray(body.items) || body.items.length === 0) {
        return sendJson(res, 400, { detail: "Order must contain at least one item" });
      }
      const openRows = await sql`SELECT * FROM shifts WHERE status = 'open' ORDER BY id DESC LIMIT 1`;
      if (!openRows.length) return sendJson(res, 400, { detail: "Open a shift before placing orders" });
      const shift = openRows[0];

      const channel = body.channel || "in_store";
      const isDelivery = ["talabat", "snoonu", "keeta"].includes(channel);
      const settings = await getSettings(sql);
      const taxRate = Number(settings.tax_rate || 0);

      if (body.held_order_id) {
        await sql`DELETE FROM orders WHERE id = ${Number(body.held_order_id)} AND status = 'held'`;
      }

      const menuRows = await sql`SELECT * FROM menu_items`;
      const menuMap = new Map(menuRows.map((m) => [m.sku, m]));

      const computedItems = [];
      let subtotal = 0;
      let totalCogs = 0;

      for (const itemIn of body.items) {
        const mRow = menuMap.get(itemIn.sku);
        if (!mRow) return sendJson(res, 404, { detail: `Unknown SKU: ${itemIn.sku}` });
        const availMods = new Map((mRow.modifiers_json || []).map((m) => [m.id, m]));
        let unitPrice = Number(isDelivery ? mRow.price_delivery : mRow.price_instore);
        let unitCogs = Number(mRow.cogs);
        const chosenMods = [];

        for (const mid of itemIn.modifier_ids || []) {
          const mod = availMods.get(mid);
          if (!mod) return sendJson(res, 400, { detail: `Invalid modifier '${mid}' for ${itemIn.sku}` });
          const mPrice = Number(isDelivery ? mod.price_delivery : mod.price_instore);
          unitPrice += mPrice;
          unitCogs += Number(mod.cogs || 0);
          chosenMods.push({ id: mod.id, name: mod.name, price: mPrice });
        }

        const qty = Math.max(1, Number(itemIn.qty || 1));
        unitPrice = Math.max(0, Math.round(unitPrice * 100) / 100);
        const lineTotal = Math.round(unitPrice * qty * 100) / 100;
        subtotal += lineTotal;
        totalCogs += Math.max(0, unitCogs) * qty;

        computedItems.push({
          sku: mRow.sku,
          name_en: mRow.name_en,
          name_ar: mRow.name_ar,
          qty,
          unit_price: unitPrice,
          unit_cogs: Math.round(Math.max(0, unitCogs) * 1000) / 1000,
          modifiers: chosenMods,
          station: mRow.station,
          line_total: lineTotal,
        });
      }

      subtotal = Math.round(subtotal * 100) / 100;
      let discountAmount = 0;
      let discountLabel = "";
      const discType = body.discount_type || "none";
      if (discType === "qsc_15") {
        discountAmount = Math.round(subtotal * 0.15 * 100) / 100;
        discountLabel = "QSC Gym 15%";
      } else if (discType === "bounce_50") {
        discountAmount = Math.round(subtotal * 0.50 * 100) / 100;
        discountLabel = "Bounce-Back 50%";
      } else if (discType === "custom_pct") {
        const mgr = await verifyPin(sql, body.manager_pin, true);
        if (!mgr) return sendJson(res, 403, { detail: "Manager PIN required for custom discount" });
        const pct = Math.max(0, Math.min(100, Number(body.custom_discount_pct || 0)));
        discountAmount = Math.round(subtotal * (pct / 100) * 100) / 100;
        discountLabel = `Custom ${pct.toFixed(0)}%`;
      }

      const netAfter = Math.max(0, Math.round((subtotal - discountAmount) * 100) / 100);
      const taxAmount = Math.round(netAfter * taxRate * 100) / 100;
      const total = Math.round((netAfter + taxAmount) * 100) / 100;

      const hold = Boolean(body.hold);
      const paymentMethod = hold ? "pending" : (isDelivery ? "delivery_app" : (body.payment_method || "cash"));
      let cashReceived = 0;
      let changeDue = 0;
      if (!hold && paymentMethod === "cash") {
        cashReceived = Math.round((Number(body.cash_received) > 0 ? Number(body.cash_received) : total) * 100) / 100;
        if (cashReceived < total) {
          return sendJson(res, 400, { detail: `Cash received (${cashReceived.toFixed(2)}) is less than total (${total.toFixed(2)})` });
        }
        changeDue = Math.round((cashReceived - total) * 100) / 100;
      }

      const now = qatarNowIso();
      const year = now.slice(0, 4);
      const nextOrd = await sql`SELECT COALESCE(MAX(order_number), 0)::int + 1 AS ord FROM orders WHERE shift_id = ${shift.id}`;
      const orderNumber = nextOrd[0].ord;
      const maxId = await sql`SELECT COALESCE(MAX(id), 0)::int + 1 AS nxt FROM orders`;
      const receiptNo = `SB-${year}-${String(maxId[0].nxt).padStart(5, "0")}`;
      const status = hold ? "held" : "paid";

      const ins = await sql`
        INSERT INTO orders (
          order_number, receipt_no, shift_id, cashier_name, channel, payment_method,
          subtotal, discount_label, discount_amount, tax_rate, tax_amount, total,
          total_cogs, cash_received, change_due, customer_note, status, kds_status,
          created_at, updated_at
        ) VALUES (
          ${orderNumber}, ${receiptNo}, ${shift.id}, ${user.name}, ${channel}, ${paymentMethod},
          ${subtotal}, ${discountLabel}, ${discountAmount}, ${taxRate}, ${taxAmount}, ${total},
          ${Math.round(totalCogs * 100) / 100}, ${cashReceived}, ${changeDue}, ${String(body.customer_note || "")},
          ${status}, 'new', ${now}, ${now}
        ) RETURNING id
      `;
      const orderId = ins[0].id;

      for (const ci of computedItems) {
        await sql`
          INSERT INTO order_items (order_id, sku, name_en, name_ar, qty, unit_price, unit_cogs, modifiers_json, station, line_total)
          VALUES (${orderId}, ${ci.sku}, ${ci.name_en}, ${ci.name_ar}, ${ci.qty}, ${ci.unit_price}, ${ci.unit_cogs}, ${JSON.stringify(ci.modifiers)}::jsonb, ${ci.station}, ${ci.line_total})
        `;
      }

      if (discountAmount > 0 && !hold) {
        await logAudit(sql, "discount", user.name, `${receiptNo}: ${discountLabel} (-QAR ${discountAmount.toFixed(2)})`, discountAmount);
      }

      const fullOrder = await fetchOrderFull(sql, orderId);
      return sendJson(res, 200, { order: fullOrder });
    }

    if (path === "/api/orders/held" && method === "GET") {
      const rows = await sql`SELECT id FROM orders WHERE status = 'held' ORDER BY id DESC`;
      const orders = await Promise.all(rows.map((r) => fetchOrderFull(sql, r.id)));
      return sendJson(res, 200, { orders });
    }

    if (path === "/api/orders/recent" && method === "GET") {
      const limit = Math.min(50, Math.max(1, Number(urlObj.searchParams.get("limit") || 20)));
      const rows = await sql`SELECT id FROM orders WHERE status != 'held' ORDER BY id DESC LIMIT ${limit}`;
      const orders = await Promise.all(rows.map((r) => fetchOrderFull(sql, r.id)));
      return sendJson(res, 200, { orders });
    }

    const voidMatch = path.match(/^\/api\/orders\/(\d+)\/void$/);
    if (voidMatch && method === "POST") {
      const oid = Number(voidMatch[1]);
      const body = await readBody(req);
      const mgr = await verifyPin(sql, body.manager_pin, true);
      if (!mgr) return sendJson(res, 403, { detail: "Manager PIN required to void order" });
      const ord = await fetchOrderFull(sql, oid);
      if (!ord) return sendJson(res, 404, { detail: "Order not found" });
      if (ord.status === "voided") return sendJson(res, 400, { detail: "Order already voided" });
      const now = qatarNowIso();
      await sql`UPDATE orders SET status = 'voided', kds_status = 'bumped', updated_at = ${now} WHERE id = ${oid}`;
      await logAudit(sql, "void", mgr.name, `Voided ${ord.receipt_no} (${body.reason || "No reason"})`, ord.total);
      return sendJson(res, 200, { ok: true, order: await fetchOrderFull(sql, oid) });
    }

    const refundMatch = path.match(/^\/api\/orders\/(\d+)\/refund$/);
    if (refundMatch && method === "POST") {
      const oid = Number(refundMatch[1]);
      const body = await readBody(req);
      const mgr = await verifyPin(sql, body.manager_pin, true);
      if (!mgr) return sendJson(res, 403, { detail: "Manager PIN required to refund order" });
      const ord = await fetchOrderFull(sql, oid);
      if (!ord) return sendJson(res, 404, { detail: "Order not found" });
      if (ord.status !== "paid") return sendJson(res, 400, { detail: "Only paid orders can be refunded" });
      const now = qatarNowIso();
      await sql`UPDATE orders SET status = 'refunded', updated_at = ${now} WHERE id = ${oid}`;
      await logAudit(sql, "refund", mgr.name, `Refunded ${ord.receipt_no} (${body.reason || "No reason"})`, ord.total);
      return sendJson(res, 200, { ok: true, order: await fetchOrderFull(sql, oid) });
    }

    if (path === "/api/drawer/open" && method === "POST") {
      const body = await readBody(req);
      const mgr = await verifyPin(sql, body.manager_pin, true);
      if (!mgr) return sendJson(res, 403, { detail: "Manager PIN required to log drawer open" });
      await logAudit(sql, "manual_drawer_open", mgr.name, body.reason || "Manual cash drawer open");
      return sendJson(res, 200, { ok: true, message: "Manual cash drawer open logged." });
    }

    // --- KDS ---
    if (path === "/api/kds/orders" && method === "GET") {
      const rows = await sql`SELECT id FROM orders WHERE status = 'paid' AND kds_status != 'bumped' ORDER BY id ASC`;
      const orders = await Promise.all(rows.map((r) => fetchOrderFull(sql, r.id)));
      return sendJson(res, 200, { orders });
    }

    const kdsMatch = path.match(/^\/api\/kds\/orders\/(\d+)\/status$/);
    if (kdsMatch && method === "POST") {
      const oid = Number(kdsMatch[1]);
      const body = await readBody(req);
      if (!["new", "prepping", "ready", "bumped"].includes(body.kds_status)) {
        return sendJson(res, 400, { detail: "Invalid kds_status" });
      }
      await sql`UPDATE orders SET kds_status = ${body.kds_status}, updated_at = ${qatarNowIso()} WHERE id = ${oid}`;
      return sendJson(res, 200, { ok: true, order: await fetchOrderFull(sql, oid) });
    }

    // --- Owner Mobile Monitor ---
    if (path === "/api/owner/summary" && method === "GET") {
      const pin = urlObj.searchParams.get("pin");
      const mgr = await verifyPin(sql, pin, true);
      if (!mgr) return sendJson(res, 403, { detail: "Manager PIN required" });

      const today = qatarNowIso().slice(0, 10);
      const totalsRows = await sql`
        SELECT
          COUNT(*)::int AS order_count,
          COALESCE(SUM(total), 0)::double precision AS total_sales,
          COALESCE(SUM(CASE WHEN payment_method = 'cash' THEN total ELSE 0 END), 0)::double precision AS cash_sales,
          COALESCE(SUM(CASE WHEN payment_method = 'card' THEN total ELSE 0 END), 0)::double precision AS card_sales,
          COALESCE(SUM(CASE WHEN channel IN ('talabat', 'snoonu', 'keeta') THEN total ELSE 0 END), 0)::double precision AS delivery_sales,
          COALESCE(SUM(total_cogs), 0)::double precision AS total_cogs,
          COALESCE(SUM(discount_amount), 0)::double precision AS total_discounts
        FROM orders
        WHERE status = 'paid' AND substr(created_at, 1, 10) = ${today}
      `;
      const topItems = await sql`
        SELECT oi.sku, oi.name_en, SUM(oi.qty)::int AS qty, ROUND(SUM(oi.line_total)::numeric, 2)::double precision AS revenue
        FROM order_items oi
        JOIN orders o ON o.id = oi.order_id
        WHERE o.status = 'paid' AND substr(o.created_at, 1, 10) = ${today}
        GROUP BY oi.sku, oi.name_en
        ORDER BY qty DESC
        LIMIT 8
      `;
      const alerts = await sql`
        SELECT event_type, actor_name, details, amount_qar, created_at
        FROM audit_log
        WHERE event_type IN ('void', 'refund', 'discount', 'manual_drawer_open')
        ORDER BY id DESC LIMIT 20
      `;
      const recent = await sql`
        SELECT id, order_number, receipt_no, channel, payment_method, total, status, created_at
        FROM orders WHERE status != 'held' ORDER BY id DESC LIMIT 12
      `;
      const shiftRows = await sql`SELECT * FROM shifts WHERE status = 'open' ORDER BY id DESC LIMIT 1`;

      return sendJson(res, 200, {
        date: today,
        shift: shiftRows[0] || null,
        totals: totalsRows[0],
        top_items: topItems,
        alerts,
        recent_orders: recent,
      });
    }

    // --- Reports: Daily CSV & Dhareeba Tax Ledger ---
    if (path === "/api/reports/daily-csv" && method === "GET") {
      const targetDate = urlObj.searchParams.get("date") || qatarNowIso().slice(0, 10);
      const rows = await sql`
        SELECT
          m.sku,
          m.name_en,
          COALESCE(SUM(CASE WHEN o.channel IN ('in_store', 'curbside') THEN oi.qty ELSE 0 END), 0)::int AS instore_qty,
          COALESCE(SUM(CASE WHEN o.channel IN ('talabat', 'snoonu', 'keeta') THEN oi.qty ELSE 0 END), 0)::int AS delivery_qty
        FROM menu_items m
        LEFT JOIN order_items oi ON oi.sku = m.sku
        LEFT JOIN orders o ON o.id = oi.order_id AND o.status = 'paid' AND substr(o.created_at, 1, 10) = ${targetDate}
        GROUP BY m.sku, m.name_en, m.sort_order
        ORDER BY m.sort_order ASC
      `;
      const lines = ["SKU,Item Name,InStore_Qty,Delivery_Qty"];
      for (const r of rows) {
        lines.push([csvCell(r.sku), csvCell(r.name_en), r.instore_qty, r.delivery_qty].join(","));
      }
      return sendCsv(res, `daily_pos_sales_${targetDate}.csv`, lines.join("\n"));
    }

    if (path === "/api/reports/tax-ledger" && method === "GET") {
      const pin = urlObj.searchParams.get("pin");
      const mgr = await verifyPin(sql, pin, true);
      if (!mgr) return sendJson(res, 403, { detail: "Manager PIN required" });
      const ym = urlObj.searchParams.get("month") || qatarNowIso().slice(0, 7);
      const fmt = urlObj.searchParams.get("format") || "json";
      const settings = await getSettings(sql);
      const delivRate = Number(settings.delivery_commission_rate || 0.22);

      const paid = await sql`
        SELECT
          COUNT(*)::int AS paid_orders,
          COALESCE(SUM(CASE WHEN payment_method = 'cash' THEN total ELSE 0 END), 0)::double precision AS instore_cash,
          COALESCE(SUM(CASE WHEN payment_method = 'card' THEN total ELSE 0 END), 0)::double precision AS instore_card,
          COALESCE(SUM(CASE WHEN channel IN ('talabat', 'snoonu', 'keeta') THEN total ELSE 0 END), 0)::double precision AS delivery_gross,
          COALESCE(SUM(discount_amount), 0)::double precision AS total_discounts,
          COALESCE(SUM(total), 0)::double precision AS net_sales,
          COALESCE(SUM(total_cogs), 0)::double precision AS est_cogs
        FROM orders
        WHERE status = 'paid' AND substr(created_at, 1, 7) = ${ym}
      `;
      const refunds = await sql`
        SELECT COALESCE(SUM(total), 0)::double precision AS total_refunds, COUNT(*)::int AS refund_count
        FROM orders WHERE status = 'refunded' AND substr(created_at, 1, 7) = ${ym}
      `;

      const p = paid[0];
      const instoreCash = Math.round(p.instore_cash * 100) / 100;
      const instoreCard = Math.round(p.instore_card * 100) / 100;
      const deliveryGross = Math.round(p.delivery_gross * 100) / 100;
      const discounts = Math.round(p.total_discounts * 100) / 100;
      const totalRefunds = Math.round(refunds[0].total_refunds * 100) / 100;
      const netRev = Math.round(p.net_sales * 100) / 100;
      const delivFees = Math.round(deliveryGross * delivRate * 100) / 100;
      const estCogs = Math.round(p.est_cogs * 100) / 100;
      const gp = Math.round((netRev - delivFees - estCogs) * 100) / 100;

      const summary = {
        year_month: ym,
        cr_number: settings.cr_number || "255458",
        tax_card: settings.tax_card || "5009339524",
        receipt_vat_rate: Number(settings.tax_rate || 0),
        dhareeba_corporate_tax_rate: Number(settings.dhareeba_tax_rate || 0.10),
        paid_orders: p.paid_orders,
        refund_count: refunds[0].refund_count,
        instore_cash_qar: instoreCash,
        instore_card_qar: instoreCard,
        delivery_gross_qar: deliveryGross,
        discounts_qar: discounts,
        refunds_qar: totalRefunds,
        net_revenue_qar: netRev,
        delivery_commission_22pct_qar: delivFees,
        estimated_cogs_qar: estCogs,
        gross_profit_before_opex_qar: gp,
      };

      if (fmt === "csv") {
        const header = "Month,CR Number,Tax Card,Paid Orders,In-Store Cash (QAR),In-Store Card (QAR),Delivery Gross (QAR),Discounts (QAR),Refunds (QAR),Net Revenue (QAR),Delivery Fees 22% (QAR),Estimated COGS (QAR),Gross Profit Before OpEx (QAR)";
        const row = [
          summary.year_month, summary.cr_number, summary.tax_card, summary.paid_orders,
          instoreCash, instoreCard, deliveryGross, discounts, totalRefunds,
          netRev, delivFees, estCogs, gp,
        ].join(",");
        return sendCsv(res, `Dhareeba_Tax_Ledger_${ym}.csv`, `${header}\n${row}`);
      }

      return sendJson(res, 200, summary);
    }

    return sendJson(res, 404, { detail: `Route not found: ${method} ${path}` });
  } catch (err) {
    return sendJson(res, 500, { detail: err?.message || "Internal server error" });
  }
}
