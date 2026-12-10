"""
SQLite database layer (WAL mode) for Smash Bros POS.
Handles schema creation, menu seeding, PIN auth, shifts, sequential receipts, and audit logging.
"""

import hashlib
import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Optional

from .menu_seed import MENU_ITEMS_SEED, modifiers_for_item

PIN_SALT = "smashbros-qatar-255458"


def hash_pin(pin: str) -> str:
    return hashlib.sha256(f"{PIN_SALT}:{pin.strip()}".encode("utf-8")).hexdigest()


def get_connection(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA foreign_keys=ON;")
    return conn


def init_db(db_path: Path, config: dict) -> sqlite3.Connection:
    conn = get_connection(db_path)
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS menu_items (
            sku TEXT PRIMARY KEY,
            category TEXT NOT NULL,
            name_en TEXT NOT NULL,
            name_ar TEXT NOT NULL,
            price_instore REAL NOT NULL,
            price_delivery REAL NOT NULL,
            cogs REAL NOT NULL DEFAULT 0.0,
            station TEXT NOT NULL DEFAULT 'Grill',
            description TEXT NOT NULL DEFAULT '',
            modifiers_json TEXT NOT NULL DEFAULT '[]',
            is_matchday_hero INTEGER NOT NULL DEFAULT 0,
            sort_order INTEGER NOT NULL DEFAULT 100,
            active INTEGER NOT NULL DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('cashier', 'manager')),
            pin_hash TEXT NOT NULL,
            active INTEGER NOT NULL DEFAULT 1,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS shifts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            opened_at TEXT NOT NULL,
            closed_at TEXT,
            opened_by TEXT NOT NULL,
            closed_by TEXT,
            opening_cash REAL NOT NULL DEFAULT 0.0,
            expected_cash REAL NOT NULL DEFAULT 0.0,
            counted_cash REAL,
            cash_variance REAL,
            total_sales REAL NOT NULL DEFAULT 0.0,
            cash_sales REAL NOT NULL DEFAULT 0.0,
            card_sales REAL NOT NULL DEFAULT 0.0,
            delivery_sales REAL NOT NULL DEFAULT 0.0,
            total_discounts REAL NOT NULL DEFAULT 0.0,
            total_refunds REAL NOT NULL DEFAULT 0.0,
            order_count INTEGER NOT NULL DEFAULT 0,
            status TEXT NOT NULL CHECK(status IN ('open', 'closed')) DEFAULT 'open'
        );

        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_number INTEGER NOT NULL,
            receipt_no TEXT NOT NULL UNIQUE,
            shift_id INTEGER REFERENCES shifts(id),
            cashier_name TEXT NOT NULL,
            channel TEXT NOT NULL CHECK(channel IN ('in_store', 'curbside', 'talabat', 'snoonu', 'keeta')),
            payment_method TEXT NOT NULL CHECK(payment_method IN ('cash', 'card', 'delivery_app', 'pending')),
            subtotal REAL NOT NULL,
            discount_label TEXT NOT NULL DEFAULT '',
            discount_amount REAL NOT NULL DEFAULT 0.0,
            tax_rate REAL NOT NULL DEFAULT 0.0,
            tax_amount REAL NOT NULL DEFAULT 0.0,
            total REAL NOT NULL,
            total_cogs REAL NOT NULL DEFAULT 0.0,
            cash_received REAL NOT NULL DEFAULT 0.0,
            change_due REAL NOT NULL DEFAULT 0.0,
            customer_note TEXT NOT NULL DEFAULT '',
            status TEXT NOT NULL CHECK(status IN ('paid', 'held', 'voided', 'refunded')) DEFAULT 'paid',
            kds_status TEXT NOT NULL CHECK(kds_status IN ('new', 'prepping', 'ready', 'bumped')) DEFAULT 'new',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
            sku TEXT NOT NULL,
            name_en TEXT NOT NULL,
            name_ar TEXT NOT NULL DEFAULT '',
            qty INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            unit_cogs REAL NOT NULL DEFAULT 0.0,
            modifiers_json TEXT NOT NULL DEFAULT '[]',
            station TEXT NOT NULL DEFAULT 'Grill',
            line_total REAL NOT NULL
        );

        CREATE TABLE IF NOT EXISTS audit_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_type TEXT NOT NULL,
            actor_name TEXT NOT NULL,
            details TEXT NOT NULL,
            amount_qar REAL NOT NULL DEFAULT 0.0,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );
        """
    )

    # Seed menu if empty
    count_menu = cur.execute("SELECT COUNT(*) FROM menu_items").fetchone()[0]
    if count_menu == 0:
        seed_menu(conn)

    # Seed default users if empty (Cashier: 1111, Manager: 9999)
    count_users = cur.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    if count_users == 0:
        now = datetime.now().isoformat(timespec="seconds")
        cur.execute(
            "INSERT INTO users (name, role, pin_hash, active, created_at) VALUES (?, ?, ?, 1, ?)",
            ("Cashier", "cashier", hash_pin("1111"), now),
        )
        cur.execute(
            "INSERT INTO users (name, role, pin_hash, active, created_at) VALUES (?, ?, ?, 1, ?)",
            ("Manager", "manager", hash_pin("9999"), now),
        )

    # Seed settings from config if not present
    for k, v in config.items():
        cur.execute(
            "INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)",
            (k, json.dumps(v)),
        )

    conn.commit()
    return conn


def seed_menu(conn: sqlite3.Connection, reset: bool = False) -> int:
    cur = conn.cursor()
    if reset:
        cur.execute("DELETE FROM menu_items")
    for item in MENU_ITEMS_SEED:
        mods = modifiers_for_item(item["category"], item["sku"])
        cur.execute(
            """
            INSERT OR REPLACE INTO menu_items
            (sku, category, name_en, name_ar, price_instore, price_delivery, cogs, station, description, modifiers_json, is_matchday_hero, sort_order, active)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
            """,
            (
                item["sku"],
                item["category"],
                item["name_en"],
                item["name_ar"],
                item["price_instore"],
                item["price_delivery"],
                item["cogs"],
                item["station"],
                item["description"],
                json.dumps(mods),
                item["is_matchday_hero"],
                item["sort_order"],
            ),
        )
    conn.commit()
    return len(MENU_ITEMS_SEED)


def get_settings(conn: sqlite3.Connection) -> dict:
    rows = conn.execute("SELECT key, value FROM settings").fetchall()
    out = {}
    for r in rows:
        try:
            out[r["key"]] = json.loads(r["value"])
        except Exception:
            out[r["key"]] = r["value"]
    return out


def update_settings(conn: sqlite3.Connection, updates: dict) -> dict:
    for k, v in updates.items():
        conn.execute(
            "INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)",
            (k, json.dumps(v)),
        )
    conn.commit()
    return get_settings(conn)


def verify_pin(conn: sqlite3.Connection, pin: str, require_manager: bool = False) -> Optional[dict]:
    ph = hash_pin(pin)
    row = conn.execute(
        "SELECT id, name, role FROM users WHERE pin_hash = ? AND active = 1",
        (ph,),
    ).fetchone()
    if not row:
        return None
    if require_manager and row["role"] != "manager":
        return None
    return {"id": row["id"], "name": row["name"], "role": row["role"]}


def log_audit(conn: sqlite3.Connection, event_type: str, actor_name: str, details: str, amount_qar: float = 0.0):
    now = datetime.now().isoformat(timespec="seconds")
    conn.execute(
        "INSERT INTO audit_log (event_type, actor_name, details, amount_qar, created_at) VALUES (?, ?, ?, ?, ?)",
        (event_type, actor_name, details, round(float(amount_qar), 2), now),
    )
    conn.commit()
