const state = {
  pin: "",
  user: null,
  shift: null,
  settings: { auto_print: true, cr_number: "255458", tax_card: "5009339524", city: "Doha, Qatar" },
  menu: [],
  categories: ["ALL", "MATCHDAY", "Burgers", "Dipping Meals", "Buckets", "Sides & Drinks"],
  activeCategory: "ALL",
  channel: "in_store",
  discountType: "none",
  customDiscountPct: 0,
  managerPinForDiscount: null,
  cart: [],
  heldOrderId: null,
  lastOrder: null,
  modTarget: null,
  selectedMods: new Set(),
};

const $ = (id) => document.getElementById(id);
const isDeliveryChannel = () => ["talabat", "snoonu", "keeta"].includes(state.channel);
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

async function api(url, opts = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...opts,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || "Request failed");
  return data;
}

// --- 80mm Customer Receipt + Kitchen Order Ticket Printer ---
function printOrderSlips(order) {
  const s = state.settings || {};
  const chan = order.channel.toUpperCase();
  const linesHtml = order.items.map((it) => {
    const mods = (it.modifiers || []).map((m) =>
      `<div class="slip-line"><span>  + ${esc(m.name)}</span><span>${m.price ? (m.price > 0 ? "+" : "") + m.price.toFixed(2) : ""}</span></div>`
    ).join("");
    return `<div class="slip-line slip-bold"><span>${it.qty}x ${esc(it.name_en)}</span><span>${it.line_total.toFixed(2)}</span></div>${mods}`;
  }).join("");

  const byStation = {};
  order.items.forEach((it) => {
    const st = (it.station || "Grill").toUpperCase();
    byStation[st] = byStation[st] || [];
    byStation[st].push(it);
  });
  const kotStationsHtml = Object.entries(byStation).map(([st, items]) => {
    const rows = items.map((it) => {
      const mods = (it.modifiers || []).map((m) => `<div style="padding-left:10px;font-weight:700;">*** ${esc(m.name.toUpperCase())} ***</div>`).join("");
      return `<div class="slip-bold" style="font-size:14px;">${it.qty}x ${esc(it.name_en)}</div>${mods}`;
    }).join("");
    return `<div style="margin:6px 0;"><div class="slip-bold">[${esc(st)}]</div>${rows}</div>`;
  }).join("");

  $("printArea").innerHTML = `
    <div class="slip-center slip-big">${esc(s.store_name_en || "SMASH BROS RESTAURANT")}</div>
    <div class="slip-center">${esc(s.city || "Doha, Qatar")} | CR: ${esc(s.cr_number || "255458")}</div>
    <div class="slip-center">Tax Card: ${esc(s.tax_card || "5009339524")}</div>
    <div class="slip-hr"></div>
    <div class="slip-line slip-bold"><span>Order #${String(order.order_number).padStart(3, "0")}</span><span>${esc(chan)}</span></div>
    <div class="slip-line"><span>${esc(order.receipt_no)}</span><span>${esc(order.created_at.replace("T", " ").slice(0, 16))}</span></div>
    <div class="slip-line"><span>Cashier: ${esc(order.cashier_name)}</span><span>Pay: ${esc(order.payment_method.toUpperCase())}</span></div>
    <div class="slip-hr"></div>
    ${linesHtml}
    <div class="slip-hr"></div>
    <div class="slip-line"><span>Subtotal</span><span>QAR ${order.subtotal.toFixed(2)}</span></div>
    ${order.discount_amount > 0 ? `<div class="slip-line"><span>Discount (${esc(order.discount_label)})</span><span>-${order.discount_amount.toFixed(2)}</span></div>` : ""}
    <div class="slip-line"><span>VAT (${(Number(order.tax_rate || 0) * 100).toFixed(0)}%)</span><span>QAR ${order.tax_amount.toFixed(2)}</span></div>
    <div class="slip-line slip-big"><span>TOTAL</span><span>QAR ${order.total.toFixed(2)}</span></div>
    ${order.payment_method === "cash" ? `<div class="slip-line"><span>Cash Received</span><span>QAR ${order.cash_received.toFixed(2)}</span></div><div class="slip-line slip-bold"><span>Change Due</span><span>QAR ${order.change_due.toFixed(2)}</span></div>` : ""}
    ${order.customer_note ? `<div class="slip-hr"></div><div>Note: ${esc(order.customer_note)}</div>` : ""}
    <div class="slip-hr"></div>
    <div class="slip-center">Thank you for smashing with us!</div>

    <div class="kot-break">
      <div class="slip-center slip-big">KITCHEN #${String(order.order_number).padStart(3, "0")} [${esc(chan)}]</div>
      <div class="slip-center">${esc(order.receipt_no)} • ${esc(order.created_at.slice(11, 16))}</div>
      <div class="slip-hr"></div>
      ${kotStationsHtml}
      ${order.customer_note ? `<div class="slip-hr"></div><div class="slip-bold">NOTE: ${esc(order.customer_note.toUpperCase())}</div>` : ""}
    </div>
  `;

  window.print();
}

// --- PIN Pad ---
function renderPinPad() {
  const keys = ["1","2","3","4","5","6","7","8","9","CLR","0","OK"];
  $("pinPad").innerHTML = "";
  keys.forEach((k) => {
    const b = document.createElement("button");
    b.className = "pin-key" + (k === "OK" ? " btn-ok" : k === "CLR" ? " btn-danger" : "");
    b.textContent = k;
    b.onclick = () => handlePinKey(k);
    $("pinPad").appendChild(b);
  });
}

let pinBuffer = "";
let pinSubmitting = false;
async function handlePinKey(k) {
  if (pinSubmitting) return;
  if (k === "CLR") {
    pinBuffer = "";
  } else if (k === "BACK") {
    pinBuffer = pinBuffer.slice(0, -1);
  } else if (k === "OK") {
    if (pinBuffer.length < 4) return;
    const enteredPin = pinBuffer;
    pinSubmitting = true;
    $("pinDisplay").textContent = "Checking...";
    try {
      const res = await api("/api/auth/login", { method: "POST", body: JSON.stringify({ pin: enteredPin }) });
      state.pin = enteredPin;
      state.user = res.user;
      state.settings = res.settings || state.settings;
      pinBuffer = "";
      $("pinModal").classList.remove("show");
      await bootSession();
    } catch (e) {
      alert(e.message);
      pinBuffer = "";
    } finally {
      pinSubmitting = false;
    }
  } else if (pinBuffer.length < 8) {
    pinBuffer += k;
  }
  $("pinDisplay").textContent = pinBuffer ? "*".repeat(pinBuffer.length) : "____";
}

async function bootSession() {
  const [menuRes, shiftRes, heldRes] = await Promise.all([
    api("/api/menu"),
    api("/api/shifts/current"),
    api("/api/orders/held"),
  ]);
  state.menu = menuRes.items;
  state.shift = shiftRes.shift;
  $("heldCount").textContent = heldRes.orders.length;

  renderCategories();
  renderMenu();
  updateStatusBar();

  if (!state.shift) {
    $("shiftModal").classList.add("show");
  }
}

function updateStatusBar() {
  if (!state.user) {
    $("statusBar").textContent = "Locked";
    return;
  }
  const shiftTxt = state.shift ? `Shift #${state.shift.id} Open` : "No Open Shift";
  $("statusBar").textContent = `${state.user.name} (${state.user.role.toUpperCase()}) • ${shiftTxt} • CR 255458`;
}

// --- Categories & Menu ---
function renderCategories() {
  const bar = $("catBar");
  bar.innerHTML = "";
  state.categories.forEach((c) => {
    const b = document.createElement("button");
    b.className = "cat-btn" + (c === "MATCHDAY" ? " matchday" : "") + (state.activeCategory === c ? " active" : "");
    b.textContent = c === "MATCHDAY" ? "MATCHDAY EXPRESS" : c;
    b.onclick = () => {
      state.activeCategory = c;
      renderCategories();
      renderMenu();
    };
    bar.appendChild(b);
  });
}

function renderMenu() {
  const grid = $("menuGrid");
  grid.innerHTML = "";
  const delivery = isDeliveryChannel();

  const items = state.menu.filter((it) => {
    if (state.activeCategory === "ALL") return true;
    if (state.activeCategory === "MATCHDAY") return it.is_matchday_hero === 1;
    return it.category === state.activeCategory;
  });

  items.forEach((it) => {
    const price = delivery ? it.price_delivery : it.price_instore;
    const card = document.createElement("button");
    card.className = "item-card" + (it.is_matchday_hero ? " hero" : "");
    card.innerHTML = `
      <div>
        <div class="item-title">${esc(it.name_en)}</div>
        <div class="item-ar">${esc(it.name_ar)}</div>
      </div>
      <div class="item-foot">
        <span class="item-sku">${esc(it.sku)}</span>
        <span class="item-price">QAR ${price.toFixed(0)}</span>
      </div>`;
    card.onclick = () => onMenuTap(it);
    grid.appendChild(card);
  });
}

function onMenuTap(item) {
  if (!item.modifiers || item.modifiers.length === 0) {
    addToCart(item, []);
    return;
  }
  state.modTarget = item;
  state.selectedMods = new Set();
  if (item.category === "Dipping Meals") state.selectedMods.add("shake_choc");
  if (item.sku === "SB-DRK-C") state.selectedMods.add("can_pepsi");
  openModifiersModal();
}

function openModifiersModal() {
  const item = state.modTarget;
  const delivery = isDeliveryChannel();
  $("modItemTitle").textContent = item.name_en;
  const box = $("modGroups");
  box.innerHTML = "";

  const groups = {};
  item.modifiers.forEach((m) => {
    groups[m.group] = groups[m.group] || [];
    groups[m.group].push(m);
  });

  const groupLabels = {
    meal_drink: "1. Meal Drink (Shake Included or Swap to Can)",
    can_flavor: "Can Flavor (if swapping or soft drink)",
    addons: "2. Add-Ons & Triple Upgrade",
    notes: "3. Kitchen Notes",
  };

  Object.entries(groups).forEach(([grp, mods]) => {
    const title = document.createElement("div");
    title.style.cssText = "font-size:12px;font-weight:800;color:#9aa3b2;margin-top:8px;text-transform:uppercase;";
    title.textContent = groupLabels[grp] || grp;
    box.appendChild(title);

    const grid = document.createElement("div");
    grid.className = "mod-grid";
    mods.forEach((m) => {
      const p = delivery ? m.price_delivery : m.price_instore;
      const chip = document.createElement("button");
      chip.className = "mod-chip" + (state.selectedMods.has(m.id) ? " selected" : "");
      const priceTag = p === 0 ? "Included" : `${p > 0 ? "+" : ""}${p.toFixed(0)} QAR`;
      chip.innerHTML = `<div>${esc(m.name)}</div><div style="font-size:11px;color:#fb923c">${priceTag}</div>`;
      chip.onclick = () => {
        if (grp === "meal_drink" || grp === "can_flavor") {
          mods.forEach((x) => state.selectedMods.delete(x.id));
          state.selectedMods.add(m.id);
        } else {
          if (state.selectedMods.has(m.id)) state.selectedMods.delete(m.id);
          else state.selectedMods.add(m.id);
        }
        openModifiersModal();
      };
      grid.appendChild(chip);
    });
    box.appendChild(grid);
  });

  $("modModal").classList.add("show");
}

function addToCart(item, modIds) {
  const chosenMods = item.modifiers.filter((m) => modIds.includes(m.id));
  const key = `${item.sku}|${modIds.slice().sort().join(",")}`;
  const existing = state.cart.find((c) => c.key === key);
  if (existing) existing.qty += 1;
  else state.cart.push({ key, item, qty: 1, modIds: modIds.slice(), chosenMods });
  renderTicket();
}

// --- Ticket Rendering & Math ---
function computeTotals() {
  const delivery = isDeliveryChannel();
  let subtotal = 0;
  state.cart.forEach((line) => {
    let unit = delivery ? line.item.price_delivery : line.item.price_instore;
    line.chosenMods.forEach((m) => {
      unit += delivery ? m.price_delivery : m.price_instore;
    });
    unit = Math.max(0, unit);
    line.unitPrice = unit;
    line.lineTotal = unit * line.qty;
    subtotal += line.lineTotal;
  });

  let discount = 0;
  if (state.discountType === "qsc_15") discount = subtotal * 0.15;
  else if (state.discountType === "bounce_50") discount = subtotal * 0.50;
  else if (state.discountType === "custom_pct") discount = subtotal * (state.customDiscountPct / 100);

  const total = Math.max(0, subtotal - discount);
  return { subtotal, discount, total };
}

function renderTicket() {
  const list = $("ticketList");
  if (state.cart.length === 0) {
    list.innerHTML = `<div class="ticket-empty">Tap items on the left to start an order</div>`;
    $("lblSubtotal").textContent = "QAR 0.00";
    $("lblDiscount").textContent = "QAR 0.00";
    $("lblTotal").textContent = "QAR 0.00";
    return;
  }

  list.innerHTML = "";
  const { subtotal, discount, total } = computeTotals();
  state.cart.forEach((line, idx) => {
    const row = document.createElement("div");
    row.className = "t-row";
    const modNames = line.chosenMods.map((m) => m.name).join(", ");
    row.innerHTML = `
      <div class="t-row-top">
        <div class="t-name">${esc(line.item.name_en)}</div>
        <div class="t-name" style="color:#fb923c">QAR ${line.lineTotal.toFixed(2)}</div>
      </div>
      ${modNames ? `<div class="t-mods">${esc(modNames)}</div>` : ""}
      <div class="t-controls">
        <button class="qty-btn" data-act="dec">-</button>
        <span style="font-weight:900;min-width:24px;text-align:center;">${line.qty}</span>
        <button class="qty-btn" data-act="inc">+</button>
        <button class="btn btn-danger" style="margin-left:auto;min-height:34px;padding:4px 10px;font-size:12px;" data-act="rm">Remove</button>
      </div>`;
    row.querySelector('[data-act="dec"]').onclick = () => {
      if (line.qty > 1) line.qty -= 1; else state.cart.splice(idx, 1);
      renderTicket();
    };
    row.querySelector('[data-act="inc"]').onclick = () => { line.qty += 1; renderTicket(); };
    row.querySelector('[data-act="rm"]').onclick = () => { state.cart.splice(idx, 1); renderTicket(); };
    list.appendChild(row);
  });
  $("lblSubtotal").textContent = `QAR ${subtotal.toFixed(2)}`;
  $("lblDiscount").textContent = `-QAR ${discount.toFixed(2)}`;
  $("lblTotal").textContent = `QAR ${total.toFixed(2)}`;
}

// --- Checkout ---
async function submitOrder(paymentMethod, cashReceived = 0, hold = false) {
  if (state.cart.length === 0) return alert("Ticket is empty");
  try {
    const payload = {
      pin: state.pin,
      channel: state.channel,
      payment_method: isDeliveryChannel() && !hold ? "delivery_app" : paymentMethod,
      items: state.cart.map((c) => ({ sku: c.item.sku, qty: c.qty, modifier_ids: c.modIds })),
      discount_type: state.discountType,
      custom_discount_pct: state.customDiscountPct,
      manager_pin: state.managerPinForDiscount,
      cash_received: cashReceived,
      customer_note: $("orderNote").value.trim(),
      hold,
      held_order_id: state.heldOrderId,
    };
    const res = await api("/api/orders", { method: "POST", body: JSON.stringify(payload) });
    if (!hold) state.lastOrder = res.order;
    state.cart = [];
    state.heldOrderId = null;
    state.discountType = "none";
    state.customDiscountPct = 0;
    state.managerPinForDiscount = null;
    $("orderNote").value = "";
    document.querySelectorAll(".disc-btn").forEach((b) => b.classList.toggle("active", b.dataset.disc === "none"));
    renderTicket();

    const heldRes = await api("/api/orders/held");
    $("heldCount").textContent = heldRes.orders.length;

    if (hold) {
      alert(`Order held (${res.order.receipt_no})`);
    } else {
      if (state.settings.auto_print !== false) {
        printOrderSlips(res.order);
      }
      if (res.order.change_due > 0) {
        alert(`Order #${res.order.order_number} Paid!\nChange Due: QAR ${res.order.change_due.toFixed(2)}`);
      }
    }
  } catch (e) {
    alert(e.message);
  }
}

function bindEvents() {
  renderPinPad();

  document.addEventListener("keydown", (e) => {
    if (!$("pinModal").classList.contains("show")) return;
    if (/^[0-9]$/.test(e.key)) handlePinKey(e.key);
    else if (e.key === "Backspace") handlePinKey("BACK");
    else if (e.key === "Escape") handlePinKey("CLR");
    else if (e.key === "Enter") { e.preventDefault(); handlePinKey("OK"); }
  });

  document.querySelectorAll(".chan-btn").forEach((btn) => {
    btn.onclick = () => {
      state.channel = btn.dataset.channel;
      document.querySelectorAll(".chan-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      $("btnPayCash").textContent = isDeliveryChannel() ? "LOG DELIVERY" : "CASH";
      $("btnPayCard").style.display = isDeliveryChannel() ? "none" : "inline-flex";
      renderMenu();
      renderTicket();
    };
  });

  document.querySelectorAll(".disc-btn").forEach((btn) => {
    btn.onclick = () => {
      const d = btn.dataset.disc;
      if (d === "custom_pct") {
        const pct = parseFloat(prompt("Enter custom discount % (e.g. 20):", "10"));
        if (isNaN(pct) || pct <= 0 || pct > 100) return;
        const mpin = prompt("Enter Manager PIN to authorize custom discount:");
        if (!mpin) return;
        state.customDiscountPct = pct;
        state.managerPinForDiscount = mpin;
      }
      state.discountType = d;
      document.querySelectorAll(".disc-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      renderTicket();
    };
  });

  $("btnConfirmOpenShift").onclick = async () => {
    const btn = $("btnConfirmOpenShift");
    if (btn.disabled) return;
    btn.disabled = true;
    btn.textContent = "Opening...";
    try {
      const opening = parseFloat($("openingCashInput").value || "0");
      const res = await api("/api/shifts/open", {
        method: "POST",
        body: JSON.stringify({ pin: state.pin, opening_cash: opening }),
      });
      state.shift = res.shift;
      $("shiftModal").classList.remove("show");
      updateStatusBar();
    } catch (e) {
      alert(e.message);
    } finally {
      btn.disabled = false;
      btn.textContent = "Open Shift";
    }
  };

  $("btnModCancel").onclick = () => $("modModal").classList.remove("show");
  $("btnModConfirm").onclick = () => {
    addToCart(state.modTarget, Array.from(state.selectedMods));
    $("modModal").classList.remove("show");
  };

  $("btnHoldOrder").onclick = () => submitOrder("pending", 0, true);
  $("btnPayCard").onclick = () => submitOrder("card", 0, false);

  $("btnPayCash").onclick = () => {
    if (state.cart.length === 0) return alert("Ticket is empty");
    if (isDeliveryChannel()) return submitOrder("delivery_app", 0, false);
    const { total } = computeTotals();
    $("cashTotalDue").textContent = `Total: QAR ${total.toFixed(2)}`;
    $("cashReceivedInput").value = total.toFixed(2);
    $("cashChangeLbl").textContent = "Change: QAR 0.00";
    $("cashModal").classList.add("show");
  };

  document.querySelectorAll(".quick-cash").forEach((b) => {
    b.onclick = () => {
      const { total } = computeTotals();
      const val = b.dataset.bill === "exact" ? total : parseFloat(b.dataset.bill);
      $("cashReceivedInput").value = val.toFixed(2);
      $("cashChangeLbl").textContent = `Change: QAR ${Math.max(0, val - total).toFixed(2)}`;
    };
  });

  $("cashReceivedInput").oninput = () => {
    const { total } = computeTotals();
    const rec = parseFloat($("cashReceivedInput").value || "0");
    $("cashChangeLbl").textContent = `Change: QAR ${Math.max(0, rec - total).toFixed(2)}`;
  };

  $("btnCashCancel").onclick = () => $("cashModal").classList.remove("show");
  $("btnCashConfirm").onclick = async () => {
    const rec = parseFloat($("cashReceivedInput").value || "0");
    $("cashModal").classList.remove("show");
    await submitOrder("cash", rec, false);
  };

  $("btnReprint").onclick = () => {
    if (!state.lastOrder) return alert("No recent order in this session yet.");
    printOrderSlips(state.lastOrder);
  };

  $("btnDrawer").onclick = async () => {
    const mpin = prompt("Enter Manager PIN to log manual drawer open:");
    if (!mpin) return;
    try {
      const res = await api("/api/drawer/open", {
        method: "POST",
        body: JSON.stringify({ manager_pin: mpin, reason: "Manual Cashier Drawer Open" }),
      });
      alert(res.message);
    } catch (e) { alert(e.message); }
  };

  $("btnHeld").onclick = async () => {
    const res = await api("/api/orders/held");
    $("listModalTitle").textContent = "Held Orders";
    const body = $("listModalBody");
    body.innerHTML = res.orders.length === 0
      ? "<p style='color:var(--muted)'>No held orders.</p>"
      : res.orders.map((o) => `
          <div class="t-row" style="display:flex;justify-content:space-between;align-items:center;">
            <div><b>${esc(o.receipt_no)}</b> (${esc(o.channel)}) — QAR ${o.total.toFixed(2)}</div>
            <button class="btn btn-ok" onclick="recallHeld(${o.id})">Recall</button>
          </div>`).join("");
    $("listModal").classList.add("show");
  };

  $("btnRecent").onclick = async () => {
    const res = await api("/api/orders/recent?limit=15");
    window._recentOrders = res.orders;
    $("listModalTitle").textContent = "Recent Orders (Reprint / Void)";
    const body = $("listModalBody");
    body.innerHTML = `<table><thead><tr><th>Receipt</th><th>Channel</th><th>Total</th><th>Status</th><th>Actions</th></tr></thead><tbody>` +
      res.orders.map((o) => `
        <tr>
          <td><b>${esc(o.receipt_no)}</b><br><small style="color:var(--muted)">#${o.order_number}</small></td>
          <td>${esc(o.channel)}</td>
          <td>QAR ${o.total.toFixed(2)}</td>
          <td><span class="badge ${o.status === 'paid' ? 'badge-ok' : 'badge-danger'}">${esc(o.status.toUpperCase())}</span></td>
          <td style="display:flex;gap:6px;">
            <button class="btn" onclick="reprintById(${o.id})">Print</button>
            <button class="btn btn-danger" onclick="voidById(${o.id})">Void</button>
          </td>
        </tr>`).join("") + `</tbody></table>`;
    $("listModal").classList.add("show");
  };

  $("btnListClose").onclick = () => $("listModal").classList.remove("show");

  $("btnLock").onclick = () => {
    state.pin = "";
    state.user = null;
    pinBuffer = "";
    $("pinDisplay").textContent = "____";
    $("pinModal").classList.add("show");
    updateStatusBar();
  };
}

window.recallHeld = async (id) => {
  const res = await api("/api/orders/held");
  const ord = res.orders.find((o) => o.id === id);
  if (!ord) return;
  state.heldOrderId = ord.id;
  state.channel = ord.channel;
  state.cart = ord.items.map((it) => {
    const mItem = state.menu.find((m) => m.sku === it.sku);
    const modIds = it.modifiers.map((m) => m.id);
    return {
      key: `${it.sku}|${modIds.slice().sort().join(",")}`,
      item: mItem,
      qty: it.qty,
      modIds,
      chosenMods: mItem.modifiers.filter((m) => modIds.includes(m.id)),
    };
  });
  $("listModal").classList.remove("show");
  renderMenu();
  renderTicket();
};

window.reprintById = (id) => {
  const ord = (window._recentOrders || []).find((o) => o.id === id);
  if (ord) printOrderSlips(ord);
};

window.voidById = async (id) => {
  const mpin = prompt("Enter Manager PIN to VOID order:");
  if (!mpin) return;
  const reason = prompt("Void reason:", "Customer cancelled") || "Cancelled";
  try {
    await api(`/api/orders/${id}/void`, {
      method: "POST",
      body: JSON.stringify({ manager_pin: mpin, reason }),
    });
    $("listModal").classList.remove("show");
    alert("Order voided and logged.");
  } catch (e) { alert(e.message); }
};

bindEvents();
