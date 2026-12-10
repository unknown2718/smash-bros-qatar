"""
Daily POS Sales CSV Export (compatible with Automation/daily_sales_and_variance_reporter.py)
and Monthly Qatar Dhareeba Corporate Tax & Accounting Ledger Exporter.
"""

import csv
import sqlite3
from datetime import datetime
from pathlib import Path


def export_daily_pos_sales_csv(conn: sqlite3.Connection, target_date: str, out_dir: Path) -> dict:
    """
    Export paid orders for target_date (YYYY-MM-DD) into:
    SKU,Item Name,InStore_Qty,Delivery_Qty
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = conn.execute(
        """
        SELECT
            m.sku,
            m.name_en,
            COALESCE(SUM(CASE WHEN o.channel IN ('in_store', 'curbside') THEN oi.qty ELSE 0 END), 0) AS instore_qty,
            COALESCE(SUM(CASE WHEN o.channel IN ('talabat', 'snoonu', 'keeta') THEN oi.qty ELSE 0 END), 0) AS delivery_qty
        FROM menu_items m
        LEFT JOIN order_items oi ON oi.sku = m.sku
        LEFT JOIN orders o ON o.id = oi.order_id
            AND o.status = 'paid'
            AND substr(o.created_at, 1, 10) = ?
        GROUP BY m.sku, m.name_en
        ORDER BY m.sort_order ASC
        """,
        (target_date,),
    ).fetchall()

    out_file = out_dir / f"daily_pos_sales_{target_date}.csv"
    with open(out_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["SKU", "Item Name", "InStore_Qty", "Delivery_Qty"])
        for r in rows:
            writer.writerow([r["sku"], r["name_en"], int(r["instore_qty"]), int(r["delivery_qty"])])

    return {
        "date": target_date,
        "csv_path": str(out_file),
        "total_instore_units": sum(int(r["instore_qty"]) for r in rows),
        "total_delivery_units": sum(int(r["delivery_qty"]) for r in rows),
    }


def build_tax_dhareeba_ledger(
    conn: sqlite3.Connection,
    year_month: str,
    settings: dict,
    out_dir: Path | None = None,
) -> dict:
    """
    Build monthly Qatar Dhareeba Tax & Accounting summary for year_month (YYYY-MM).
    Customer Receipt VAT = 0%; Dhareeba Corporate Tax Provision = 10% on Annual Net Profit.
    """
    delivery_rate = float(settings.get("delivery_commission_rate", 0.22))
    dhareeba_rate = float(settings.get("dhareeba_tax_rate", 0.10))

    paid_rows = conn.execute(
        """
        SELECT
            COALESCE(SUM(CASE WHEN payment_method = 'cash' THEN total ELSE 0 END), 0) AS instore_cash,
            COALESCE(SUM(CASE WHEN payment_method = 'card' THEN total ELSE 0 END), 0) AS instore_card,
            COALESCE(SUM(CASE WHEN channel IN ('talabat', 'snoonu', 'keeta') THEN total ELSE 0 END), 0) AS delivery_gross,
            COALESCE(SUM(discount_amount), 0) AS total_discounts,
            COALESCE(SUM(total), 0) AS net_sales,
            COALESCE(SUM(total_cogs), 0) AS est_cogs,
            COUNT(*) AS paid_orders
        FROM orders
        WHERE status = 'paid' AND substr(created_at, 1, 7) = ?
        """,
        (year_month,),
    ).fetchone()

    refund_row = conn.execute(
        """
        SELECT COALESCE(SUM(total), 0) AS total_refunds, COUNT(*) AS refund_count
        FROM orders
        WHERE status = 'refunded' AND substr(created_at, 1, 7) = ?
        """,
        (year_month,),
    ).fetchone()

    void_row = conn.execute(
        """
        SELECT COUNT(*) AS void_count
        FROM orders
        WHERE status = 'voided' AND substr(created_at, 1, 7) = ?
        """,
        (year_month,),
    ).fetchone()

    instore_cash = round(float(paid_rows["instore_cash"]), 2)
    instore_card = round(float(paid_rows["instore_card"]), 2)
    delivery_gross = round(float(paid_rows["delivery_gross"]), 2)
    total_discounts = round(float(paid_rows["total_discounts"]), 2)
    total_refunds = round(float(refund_row["total_refunds"]), 2)
    gross_before_discounts = round(instore_cash + instore_card + delivery_gross + total_discounts, 2)
    net_revenue = round(float(paid_rows["net_sales"]), 2)
    delivery_fees = round(delivery_gross * delivery_rate, 2)
    est_cogs = round(float(paid_rows["est_cogs"]), 2)
    gross_profit_after_fees = round(net_revenue - delivery_fees - est_cogs, 2)

    summary = {
        "year_month": year_month,
        "cr_number": settings.get("cr_number", "255458"),
        "tax_card": settings.get("tax_card", "5009339524"),
        "receipt_vat_rate": float(settings.get("tax_rate", 0.0)),
        "dhareeba_corporate_tax_rate": dhareeba_rate,
        "paid_orders": int(paid_rows["paid_orders"]),
        "void_count": int(void_row["void_count"]),
        "refund_count": int(refund_row["refund_count"]),
        "instore_cash_qar": instore_cash,
        "instore_card_qar": instore_card,
        "delivery_gross_qar": delivery_gross,
        "gross_sales_before_discounts_qar": gross_before_discounts,
        "discounts_qar": total_discounts,
        "refunds_qar": total_refunds,
        "net_revenue_qar": net_revenue,
        "delivery_commission_22pct_qar": delivery_fees,
        "estimated_cogs_qar": est_cogs,
        "gross_profit_before_opex_qar": gross_profit_after_fees,
        "generated_at": datetime.now().isoformat(timespec="seconds"),
    }

    if out_dir is not None:
        out_dir.mkdir(parents=True, exist_ok=True)
        csv_path = out_dir / f"Dhareeba_Tax_Ledger_{year_month}.csv"
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "Month",
                "CR Number",
                "Tax Card",
                "Paid Orders",
                "In-Store Cash (QAR)",
                "In-Store Card (QAR)",
                "Delivery Gross (QAR)",
                "Discounts (QAR)",
                "Refunds (QAR)",
                "Net Revenue (QAR)",
                "Delivery Fees 22% (QAR)",
                "Estimated COGS (QAR)",
                "Gross Profit Before OpEx (QAR)",
            ])
            writer.writerow([
                year_month,
                summary["cr_number"],
                summary["tax_card"],
                summary["paid_orders"],
                instore_cash,
                instore_card,
                delivery_gross,
                total_discounts,
                total_refunds,
                net_revenue,
                delivery_fees,
                est_cogs,
                gross_profit_after_fees,
            ])
        summary["csv_path"] = str(csv_path)

    return summary
