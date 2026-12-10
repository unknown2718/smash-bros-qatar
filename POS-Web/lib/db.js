import crypto from "node:crypto";
import { neon } from "@neondatabase/serverless";
import { MENU_ITEMS_SEED, modifiersForItem } from "./menu.js";

const PIN_SALT = "smashbros-qatar-255458";

let _sql = null;
let _schemaReady = false;

export function getSql() {
  if (!_sql) {
    const url = process.env.DATABASE_URL;
    if (!url) {
      throw new Error("DATABASE_URL is not configured. Provision Neon Postgres via Vercel Marketplace.");
    }
    _sql = neon(url);
  }
  return _sql;
}

export function hashPin(pin) {
  return crypto.createHash("sha256").update(`${PIN_SALT}:${String(pin).trim()}`).digest("hex");
}

export function qatarNowIso() {
  // Returns ISO timestamp shifted to Asia/Qatar (UTC+3)
  const d = new Date(Date.now() + 3 * 3600 * 1000);
  return d.toISOString().slice(0, 19);
}

export async function ensureSchema(sql) {
  if (_schemaReady) return;

  await sql`
    CREATE TABLE IF NOT EXISTS menu_items (
      sku TEXT PRIMARY KEY,
      category TEXT NOT NULL,
      name_en TEXT NOT NULL,
      name_ar TEXT NOT NULL,
      price_instore DOUBLE PRECISION NOT NULL,
      price_delivery DOUBLE PRECISION NOT NULL,
      cogs DOUBLE PRECISION NOT NULL DEFAULT 0,
      station TEXT NOT NULL DEFAULT 'Grill',
      description TEXT NOT NULL DEFAULT '',
      modifiers_json JSONB NOT NULL DEFAULT '[]'::jsonb,
      is_matchday_hero INTEGER NOT NULL DEFAULT 0,
      sort_order INTEGER NOT NULL DEFAULT 100,
      active INTEGER NOT NULL DEFAULT 1
    )
  `;

  await sql`
    CREATE TABLE IF NOT EXISTS users (
      id SERIAL PRIMARY KEY,
      name TEXT NOT NULL,
      role TEXT NOT NULL CHECK (role IN ('cashier', 'manager')),
      pin_hash TEXT NOT NULL,
      active INTEGER NOT NULL DEFAULT 1,
      created_at TEXT NOT NULL
    )
  `;

  await sql`
    CREATE TABLE IF NOT EXISTS shifts (
      id SERIAL PRIMARY KEY,
      opened_at TEXT NOT NULL,
      closed_at TEXT,
      opened_by TEXT NOT NULL,
      closed_by TEXT,
      opening_cash DOUBLE PRECISION NOT NULL DEFAULT 0,
      expected_cash DOUBLE PRECISION NOT NULL DEFAULT 0,
      counted_cash DOUBLE PRECISION,
      cash_variance DOUBLE PRECISION,
      total_sales DOUBLE PRECISION NOT NULL DEFAULT 0,
      cash_sales DOUBLE PRECISION NOT NULL DEFAULT 0,
      card_sales DOUBLE PRECISION NOT NULL DEFAULT 0,
      delivery_sales DOUBLE PRECISION NOT NULL DEFAULT 0,
      total_discounts DOUBLE PRECISION NOT NULL DEFAULT 0,
      total_refunds DOUBLE PRECISION NOT NULL DEFAULT 0,
      order_count INTEGER NOT NULL DEFAULT 0,
      status TEXT NOT NULL CHECK (status IN ('open', 'closed')) DEFAULT 'open'
    )
  `;

  await sql`
    CREATE TABLE IF NOT EXISTS orders (
      id SERIAL PRIMARY KEY,
      order_number INTEGER NOT NULL,
      receipt_no TEXT NOT NULL UNIQUE,
      shift_id INTEGER REFERENCES shifts(id),
      cashier_name TEXT NOT NULL,
      channel TEXT NOT NULL CHECK (channel IN ('in_store', 'curbside', 'talabat', 'snoonu', 'keeta')),
      payment_method TEXT NOT NULL CHECK (payment_method IN ('cash', 'card', 'delivery_app', 'pending')),
      subtotal DOUBLE PRECISION NOT NULL,
      discount_label TEXT NOT NULL DEFAULT '',
      discount_amount DOUBLE PRECISION NOT NULL DEFAULT 0,
      tax_rate DOUBLE PRECISION NOT NULL DEFAULT 0,
      tax_amount DOUBLE PRECISION NOT NULL DEFAULT 0,
      total DOUBLE PRECISION NOT NULL,
      total_cogs DOUBLE PRECISION NOT NULL DEFAULT 0,
      cash_received DOUBLE PRECISION NOT NULL DEFAULT 0,
      change_due DOUBLE PRECISION NOT NULL DEFAULT 0,
      customer_note TEXT NOT NULL DEFAULT '',
      status TEXT NOT NULL CHECK (status IN ('paid', 'held', 'voided', 'refunded')) DEFAULT 'paid',
      kds_status TEXT NOT NULL CHECK (kds_status IN ('new', 'prepping', 'ready', 'bumped')) DEFAULT 'new',
      created_at TEXT NOT NULL,
      updated_at TEXT NOT NULL
    )
  `;

  await sql`
    CREATE TABLE IF NOT EXISTS order_items (
      id SERIAL PRIMARY KEY,
      order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
      sku TEXT NOT NULL,
      name_en TEXT NOT NULL,
      name_ar TEXT NOT NULL DEFAULT '',
      qty INTEGER NOT NULL,
      unit_price DOUBLE PRECISION NOT NULL,
      unit_cogs DOUBLE PRECISION NOT NULL DEFAULT 0,
      modifiers_json JSONB NOT NULL DEFAULT '[]'::jsonb,
      station TEXT NOT NULL DEFAULT 'Grill',
      line_total DOUBLE PRECISION NOT NULL
    )
  `;

  await sql`
    CREATE TABLE IF NOT EXISTS audit_log (
      id SERIAL PRIMARY KEY,
      event_type TEXT NOT NULL,
      actor_name TEXT NOT NULL,
      details TEXT NOT NULL,
      amount_qar DOUBLE PRECISION NOT NULL DEFAULT 0,
      created_at TEXT NOT NULL
    )
  `;

  await sql`
    CREATE TABLE IF NOT EXISTS settings (
      key TEXT PRIMARY KEY,
      value JSONB NOT NULL
    )
  `;

  for (const item of MENU_ITEMS_SEED) {
    const mods = JSON.stringify(modifiersForItem(item.category, item.sku));
    await sql`
      INSERT INTO menu_items (sku, category, name_en, name_ar, price_instore, price_delivery, cogs, station, description, modifiers_json, is_matchday_hero, sort_order, active)
      VALUES (${item.sku}, ${item.category}, ${item.name_en}, ${item.name_ar}, ${item.price_instore}, ${item.price_delivery}, ${item.cogs}, ${item.station}, ${item.description}, ${mods}::jsonb, ${item.is_matchday_hero}, ${item.sort_order}, 1)
      ON CONFLICT (sku) DO UPDATE SET
        cogs = EXCLUDED.cogs,
        modifiers_json = EXCLUDED.modifiers_json
    `;
  }

  const userCount = await sql`SELECT COUNT(*)::int AS cnt FROM users`;
  if (userCount[0].cnt === 0) {
    const now = qatarNowIso();
    await sql`INSERT INTO users (name, role, pin_hash, active, created_at) VALUES ('Cashier', 'cashier', ${hashPin("1111")}, 1, ${now})`;
    await sql`INSERT INTO users (name, role, pin_hash, active, created_at) VALUES ('Manager', 'manager', ${hashPin("9999")}, 1, ${now})`;
  }

  const defaults = {
    store_name_en: "SMASH BROS RESTAURANT",
    store_name_ar: "مطعم سماش بروز",
    city: "Doha, Qatar",
    cr_number: "255458",
    tax_card: "5009339524",
    currency: "QAR",
    tax_rate: 0.0,
    delivery_commission_rate: 0.22,
    dhareeba_tax_rate: 0.10,
    auto_print: true
  };

  for (const [k, v] of Object.entries(defaults)) {
    await sql`
      INSERT INTO settings (key, value)
      VALUES (${k}, ${JSON.stringify(v)}::jsonb)
      ON CONFLICT (key) DO NOTHING
    `;
  }

  _schemaReady = true;
}

export async function getSettings(sql) {
  const rows = await sql`SELECT key, value FROM settings`;
  const out = {};
  for (const r of rows) {
    out[r.key] = r.value;
  }
  return out;
}

export async function verifyPin(sql, pin, requireManager = false) {
  if (!pin) return null;
  const rows = await sql`
    SELECT id, name, role FROM users
    WHERE pin_hash = ${hashPin(pin)} AND active = 1
    LIMIT 1
  `;
  if (!rows.length) return null;
  if (requireManager && rows[0].role !== "manager") return null;
  return rows[0];
}

export async function logAudit(sql, eventType, actorName, details, amountQar = 0) {
  const now = qatarNowIso();
  await sql`
    INSERT INTO audit_log (event_type, actor_name, details, amount_qar, created_at)
    VALUES (${eventType}, ${actorName}, ${details}, ${Math.round(Number(amountQar) * 100) / 100}, ${now})
  `;
}
