#!/usr/bin/env python3
"""
Empire Sales Ledger v1.0 — Real Digital Product Sales & P&L Tracker
Adapted from grok-wealth-protocol wealth_ledger.py REAL MODE for the Digital Product Empire.

Tracks: Gumroad / crypto / other "Digital Product" income, platform fees, marketing expenses, net.
Use for perpetual tracking of the 42 products empire. Export for Notion or personal records.

All user self-execution. Full disclaimers embedded. No guarantees.

Key commands (run from digital-product-empire/analytics/ or copy script):
  python empire_sales_ledger.py add --type income --category "Digital Product" --amount 29 --notes "RECORD: Real sale of Content Calendar + Repurposing OS via Gumroad. User executed listing + marketing themselves. Gumroad order #ABC123"
  python empire_sales_ledger.py add --type expense --category "Platform Fees" --amount 3.2 --notes "Gumroad 10% + Stripe fees on $29 sale"
  python empire_sales_ledger.py summary
  python empire_sales_ledger.py export-notion
  python empire_sales_ledger.py import-gumroad --file gumroad_export.csv (stub - map columns manually or extend)

Categories tuned for empire: Digital Product, Gumroad Sale, Crypto Sale, Platform Fees (Gumroad/Stripe), Ads/Marketing, Tools/Software, Other Expense, Refund, Personal Deposit.

Data stored in ~/.empire_sales_ledger.json (or local empire_sales_ledger.json)
Real sales logged by YOU after every Gumroad/crypto payout. Tie every future product sale here.

Repo: https://github.com/omgawdmadeit1/digital-product-empire
Legal: Educational / personal finance logging template only. Consult tax professional. Full disclaimers in file and products.
"""

import argparse
import json
import os
import csv
import datetime
import sys
from typing import List, Dict, Any
from collections import defaultdict

# ==================== CONFIG ====================
VERSION = "1.0.0"
REPO = "https://github.com/omgawdmadeit1/digital-product-empire"
LEDGER_FILE = os.path.expanduser("~/.empire_sales_ledger.json")  # portable: change to "empire_sales_ledger.json"
CATEGORIES = [
    "Digital Product", "Gumroad Sale", "Crypto Sale", "Platform Fees",
    "Ads/Marketing", "Tools/Software", "Refund", "Other Expense",
    "Personal Deposit", "Other Income"
]
# "Digital Product" primary for all product sales revenue. Then log "Personal Deposit" after you move money to your bank/crypto wallet yourself.

# ==================== DATA LAYER (identical robust pattern from wealth ledger) ====================
def load_ledger() -> List[Dict[str, Any]]:
    if not os.path.exists(LEDGER_FILE):
        return []
    try:
        with open(LEDGER_FILE, "r") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except Exception:
        return []

def save_ledger(entries: List[Dict[str, Any]]) -> None:
    with open(LEDGER_FILE, "w") as f:
        json.dump(entries, f, indent=2)

def add_transaction(tx_type: str, category: str, amount: float, notes: str = "", date: str = None) -> Dict:
    if date is None:
        date = datetime.date.today().isoformat()
    entry = {
        "id": int(datetime.datetime.now().timestamp() * 1000),
        "date": date,
        "type": tx_type.lower(),  # income / expense
        "category": category,
        "amount": float(amount),
        "notes": notes.strip(),
        "source": "manual"
    }
    ledger = load_ledger()
    ledger.append(entry)
    ledger.sort(key=lambda x: x["date"], reverse=True)
    save_ledger(ledger)
    return entry

def get_summary(ledger: List[Dict]) -> Dict[str, Any]:
    if not ledger:
        return {"total_net": 0, "income": 0, "expense": 0, "count": 0, "by_category": {}, "by_month": {}, "product_sales": 0}

    income = sum(e["amount"] for e in ledger if e["type"] == "income")
    expense = sum(e["amount"] for e in ledger if e["type"] == "expense")
    net = income - expense

    by_cat = defaultdict(float)
    by_month = defaultdict(float)
    product_sales = 0.0

    for e in ledger:
        val = e["amount"] if e["type"] == "income" else -e["amount"]
        by_cat[e["category"]] += val
        month = e["date"][:7]
        by_month[month] += val
        if e["category"] in ("Digital Product", "Gumroad Sale", "Crypto Sale") and e["type"] == "income":
            product_sales += e["amount"]

    return {
        "total_net": round(net, 2),
        "income": round(income, 2),
        "expense": round(expense, 2),
        "count": len(ledger),
        "by_category": {k: round(v, 2) for k, v in sorted(by_cat.items(), key=lambda x: -x[1])},
        "by_month": {k: round(v, 2) for k, v in sorted(by_month.items())},
        "product_sales": round(product_sales, 2),
        "latest": ledger[0] if ledger else None
    }

# ==================== GUMROAD CSV IMPORT STUB (real user maps columns) ====================
def import_gumroad_stub(csv_path: str) -> int:
    """Stub: User exports from Gumroad (Sales > Export). Map 'Sale Price', 'Fees', 'Product', 'Date', 'Order ID' yourself.
    This adds approximate 'income' for net or gross - customize script for your export format.
    Example columns often: Date, Email, Product, Price, Fees, Net, Order Number, etc.
    Returns count of imported rows. Run, review, then add exact with `add` for audit trail.
    """
    if not os.path.exists(csv_path):
        print(f"CSV not found: {csv_path}")
        return 0
    imported = 0
    ledger = load_ledger()
    with open(csv_path, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Example mapping - adjust keys to YOUR Gumroad export headers!
            try:
                date = row.get('Date') or row.get('date') or datetime.date.today().isoformat()
                product = row.get('Product') or row.get('product') or 'Digital Product'
                # Gross or net? Example uses 'Price' as gross income, then separate expense for fees.
                gross = float(row.get('Price') or row.get('Sale Price') or row.get('amount') or 0)
                fees = float(row.get('Fees') or row.get('Fee') or 0)
                order = row.get('Order Number') or row.get('Order ID') or 'Gumroad'
                if gross > 0:
                    entry = {
                        "id": int(datetime.datetime.now().timestamp() * 1000) + imported,
                        "date": date[:10] if len(date) > 10 else date,
                        "type": "income",
                        "category": "Gumroad Sale",
                        "amount": gross,
                        "notes": f"RECORD: Gumroad sale {product} order {order}. User executed. Gross logged; fees separate.",
                        "source": "gumroad-import-stub"
                    }
                    ledger.append(entry)
                    imported += 1
                    if fees > 0:
                        fee_entry = {
                            "id": int(datetime.datetime.now().timestamp() * 1000) + imported,
                            "date": date[:10] if len(date) > 10 else date,
                            "type": "expense",
                            "category": "Platform Fees",
                            "amount": fees,
                            "notes": f"Gumroad + processor fees for order {order}",
                            "source": "gumroad-import-stub"
                        }
                        ledger.append(fee_entry)
                        imported += 1
            except (ValueError, TypeError):
                continue
    ledger.sort(key=lambda x: x["date"], reverse=True)
    save_ledger(ledger)
    print(f"Imported ~{imported} rows (gross + fees). Review ~/.empire_sales_ledger.json and use `add` for corrections. Net will be accurate after fees.")
    return imported

# ==================== NOTION EXPORT (tailored for empire) ====================
def export_to_notion(ledger: List[Dict]) -> str:
    if not ledger:
        return "No transactions. Add real sales first."

    output_lines = ["date,type,category,amount,notes,source"]
    for e in ledger:
        safe_notes = e["notes"].replace(",", " -").replace("\n", " ")[:200]
        output_lines.append(f"{e['date']},{e['type']},{e['category']},{e['amount']},\"{safe_notes}\",{e.get('source','manual')}")

    csv_content = "\n".join(output_lines)

    instructions = f"""
=== EMPIRE SALES LEDGER — NOTION EXPORT READY (for your personal records) ===
1. In Notion: Create Database "Empire Sales Ledger"
2. Recommended columns (exact):
   - Date (date)
   - Type (select: income / expense)
   - Category (select) — suggestions: {', '.join(CATEGORIES)}
   - Amount (number, currency)
   - Notes (text) — include "RECORD: Real sale..." + Gumroad order / crypto tx ref + "Executed by me"
   - Source (text: manual / gumroad-import-stub)

3. Paste CSV below into Notion page → "Turn into database" or use CSV merge.

CSV (copy all below line):
{'-' * 50}
{csv_content}
{'-' * 50}

Run: python empire_sales_ledger.py export-notion --file empire_sales_export.csv
Then import the .csv directly into Notion / Google Sheets / Excel.

Track every real sale. After you receive payout, log "Personal Deposit" category for money moved to your controlled accounts/wallets. This is YOUR private tracker.
"""

    return instructions

def export_csv_file(ledger: List[Dict], filename: str = "empire_sales_ledger_export.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "type", "category", "amount", "notes", "source"])
        writer.writeheader()
        for e in ledger:
            writer.writerow({
                "date": e["date"],
                "type": e["type"],
                "category": e["category"],
                "amount": e["amount"],
                "notes": e["notes"],
                "source": e.get("source", "manual")
            })
    print(f"✅ CSV exported to {filename}")

# ==================== DISPLAY & SUMMARY ====================
def print_ledger(ledger: List[Dict], limit: int = 20):
    print("\nRECENT EMPIRE TRANSACTIONS")
    print("-" * 95)
    print(f"{'DATE':<12} {'TYPE':<8} {'CATEGORY':<18} {'AMOUNT':>10}  NOTES")
    print("-" * 95)
    for e in ledger[:limit]:
        sign = "+" if e["type"] == "income" else "-"
        amt = f"{sign}${abs(e['amount']):,.2f}"
        notes_short = (e["notes"][:50] + "...") if len(e["notes"]) > 53 else e["notes"]
        print(f"{e['date']:<12} {e['type']:<8} {e['category']:<18} {amt:>10}  {notes_short}")
    print("-" * 95)

def print_summary(ledger: List[Dict]):
    s = get_summary(ledger)
    print("\n" + "=" * 58)
    print("     EMPIRE SALES LEDGER — REAL DIGITAL PRODUCT P&L")
    print("=" * 58)
    print(f"  TOTAL NET (tracked)       : ${s['total_net']:,.2f}")
    print(f"  TOTAL INCOME              : ${s['income']:,.2f}")
    print(f"  TOTAL EXPENSES            : ${s['expense']:,.2f}")
    print(f"  GROSS DIGITAL PRODUCT SALES : ${s['product_sales']:,.2f}")
    print(f"  TRANSACTIONS              : {s['count']}")
    print()
    print("  BY CATEGORY (Net):")
    for cat, val in list(s["by_category"].items())[:8]:
        sign = "+" if val >= 0 else ""
        print(f"    {cat:<20} {sign}${val:,.2f}")
    print()
    print("  MONTHLY (last 6):")
    for month, val in list(s["by_month"].items())[-6:]:
        print(f"    {month}   ${val:,.2f}")
    print("=" * 58)
    print(f"Data: {LEDGER_FILE}")
    print(f"Empire repo: {REPO}")
    print("Log every real Gumroad/crypto sale + fees yourself. All sales final digital. Consult CPA.")
    print()

# ==================== CLI ====================
def main():
    parser = argparse.ArgumentParser(description="Empire Sales Ledger — Real Digital Product Sales Tracker (Digital Product Empire)")
    subparsers = parser.add_subparsers(dest="command")

    add_p = subparsers.add_parser("add", help="Add transaction (use after every real sale/payout)")
    add_p.add_argument("--type", choices=["income", "expense"], required=True)
    add_p.add_argument("--category", required=True, help=f"One of: {', '.join(CATEGORIES)}")
    add_p.add_argument("--amount", type=float, required=True)
    add_p.add_argument("--notes", default="")
    add_p.add_argument("--date", default=None)

    subparsers.add_parser("list", help="Recent transactions")
    subparsers.add_parser("summary", help="Full P&L + top line product sales")

    imp_p = subparsers.add_parser("import-gumroad", help="Import stub from Gumroad CSV export (map columns; review after)")
    imp_p.add_argument("--file", required=True, help="Path to your Gumroad sales CSV export")

    exp_p = subparsers.add_parser("export-notion", help="Export CSV + full Notion paste instructions")
    exp_p.add_argument("--file", default=None)

    subparsers.add_parser("reset", help="Wipe ledger (local only)")

    args = parser.parse_args()
    ledger = load_ledger()

    if args.command == "add":
        entry = add_transaction(args.type, args.category, args.amount, args.notes, args.date)
        print(f"✅ Logged: {entry['date']} | {entry['type'].upper()} ${entry['amount']} — {entry['category']}")
        print(f"   Notes: {entry['notes'] or '(none)'}")
        print("   (Real: You executed the sale/listing/marketing/payout transfer yourself.)")

    elif args.command == "list":
        print_ledger(ledger)

    elif args.command == "summary":
        print_summary(ledger)
        print_ledger(ledger, limit=10)

    elif args.command == "import-gumroad":
        count = import_gumroad_stub(args.file)
        print(f"Processed {count} rows. Use `summary` to see net. Add manual corrections with `add` as needed for accuracy.")

    elif args.command == "export-notion":
        print(export_to_notion(ledger))
        if args.file:
            export_csv_file(ledger, args.file)
        else:
            export_csv_file(ledger, "empire_sales_ledger_notion_import.csv")

    elif args.command == "reset":
        if input("Type 'WIPE' to delete all empire ledger data: ").strip().upper() == "WIPE":
            if os.path.exists(LEDGER_FILE):
                os.remove(LEDGER_FILE)
            print("Ledger wiped. Fresh real tracking starts now.")
        else:
            print("Cancelled.")

    else:
        print(__doc__)
        if ledger:
            print_summary(ledger)
            print("Quick real examples (after your actual Gumroad sales):")
            print('  python empire_sales_ledger.py add --type income --category "Digital Product" --amount 29 --notes "RECORD: Real sale of Freelancer Profit OS. Gumroad. Executed by me."')
            print('  python empire_sales_ledger.py add --type expense --category "Platform Fees" --amount 2.90 --notes "Gumroad fee on $29 sale"')
            print('  python empire_sales_ledger.py add --type income --category "Personal Deposit" --amount 26 --notes "Real: Net proceeds transferred to my bank account [DATE]. I executed."')
            print("  python empire_sales_ledger.py import-gumroad --file ~/Downloads/gumroad_sales.csv")
            print("  python empire_sales_ledger.py export-notion")
        else:
            print("Empty. Start logging your REAL empire sales NOW (post-Gumroad delivery):")
            print('  python empire_sales_ledger.py add --type income --category "Digital Product" --amount 29 --notes "RECORD: Real sale of Content Calendar + Repurposing OS via Gumroad. I created the listing, delivered zip, received payment. Order #12345"')
            print("After you move the money: add Personal Deposit entry.")
            print("Full instructions + disclaimers above. This is a personal template only.")

if __name__ == "__main__":
    main()
