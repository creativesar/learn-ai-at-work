"""Build Copperleaf's month-end receivables report from ledger, payments, and confirmed corrections."""

import csv
from datetime import datetime
from pathlib import Path

RUN_DATE = datetime(2026, 11, 2)
ROOT = Path(__file__).resolve().parents[3]


def main() -> None:
    """Read inputs, apply exact matches and confirmed corrections, and write october-report.md."""
    with (ROOT / "copperleaf/customers.csv").open(newline="", encoding="utf-8") as f:
        customers = {r["customer_id"]: r for r in csv.DictReader(f)}

    with (ROOT / "copperleaf/invoices.csv").open(newline="", encoding="utf-8") as f:
        invoices = list(csv.DictReader(f))

    with (ROOT / "copperleaf/payments-week-44.csv").open(newline="", encoding="utf-8") as f:
        payments = list(csv.DictReader(f))

    # Load human-confirmed corrections so manual fixes persist across runs.
    corrections = {}
    corr_path = Path(__file__).parent / "corrections.csv"
    with corr_path.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r.get("payment_id"):
                corrections[r["payment_id"]] = r["invoice_no"]

    inv_by_no = {r["invoice_no"]: r for r in invoices}
    applied = {}
    unallocated = []
    seen_inv = set()

    for p in payments:
        pid = p["payment_id"]
        amt = float(p["amount"])
        ref = corrections.get(pid, p["reference"].strip())
        inv = inv_by_no.get(ref)
        if not inv or inv["status"].strip() != "Open":
            unallocated.append((pid, p["payer_name"], amt, ref))
            continue
        cust_name = customers.get(inv["customer_id"], {}).get("name", "")
        open_amt = round(float(inv["amount"]) - float(inv["amount_paid"]), 2)
        if pid not in corrections and (
            p["payer_name"].strip().lower() != cust_name.lower() or abs(amt - open_amt) > 0.005
        ):
            unallocated.append((pid, p["payer_name"], amt, ref))
            continue
        if ref in seen_inv:
            unallocated.append((pid, p["payer_name"], amt, ref))
            continue
        seen_inv.add(ref)
        applied[ref] = amt

    bands = {"not yet due": 0.0, "1-30": 0.0, "31-60": 0.0, "61-90": 0.0, "over 90": 0.0, "Disputed": 0.0}
    total_open = 0.0
    for inv in invoices:
        still_open = round(float(inv["amount"]) - float(inv["amount_paid"]) - applied.get(inv["invoice_no"], 0.0), 2)
        if still_open <= 0.005 or inv["status"].strip() == "Paid":
            continue
        total_open += still_open
        if inv["status"].strip() == "Disputed":
            bands["Disputed"] += still_open
            continue
        days = (RUN_DATE - datetime.strptime(inv["due_date"].strip(), "%Y-%m-%d")).days
        if days <= 0:
            bands["not yet due"] += still_open
        elif days <= 30:
            bands["1-30"] += still_open
        elif days <= 60:
            bands["31-60"] += still_open
        elif days <= 90:
            bands["61-90"] += still_open
        else:
            bands["over 90"] += still_open

    out = Path(__file__).parent / "october-report.md"
    out.write_text(
        f"# October Month-End Receivables Report\n\n"
        f"**Run Date:** 2026-11-02\n"
        f"**Total Open (incl. Disputed):** £{total_open:,.2f}\n"
        f"**Unallocated Payments:** {len(unallocated)} (£{sum(x[2] for x in unallocated):,.2f})\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
