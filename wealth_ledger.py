#!/usr/bin/env python3
"""
WEALTH LEDGER v1.0 — Personal P&L + Compounding Tracker
Informational personal finance tracker for your own records (Practical Wealth Toolkit).

Tracks income, expenses, projects. Projects simple compounding. Exports CSV for Notion / spreadsheets.

Zero dependencies. Run anywhere.
python wealth_ledger.py --help

Key commands (examples):
  python wealth_ledger.py add --type income --category Unclaimed --amount 1842 --notes "CA + FL payroll/insurance refunds - deposited to BoA"
  python wealth_ledger.py add --type income --category "Digital Product" --amount 197 --notes "Sold informational Research Assistant bundle myself"
  python wealth_ledger.py add --type income --category Unclaimed --amount 850 --notes "Repeated unclaimed find from ongoing searches - for perpetual tracking"
  python wealth_ledger.py add --type income --category "Personal Deposit" --amount 920 --notes "Real: I deposited the unclaimed funds to my Bank of America checking on [DATE]. Executed by me only."
  python wealth_ledger.py add --type income --category "Personal Deposit" --amount 450 --notes "Real: I transferred value to my MyDoge wallet myself on [DATE]. Executed by me only."
  python wealth_ledger.py summary
  python wealth_ledger.py compound --capital 2000 --reinvest 0.5 --months 12
  python wealth_ledger.py export-notion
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
REPO = "https://github.com/omgawdmadeit1/grok-wealth-protocol"
LEDGER_FILE = os.path.expanduser("~/.wealth_ledger.json")  # or "wealth_ledger.json" for portable
CATEGORIES = ["Arbitrage", "Product Sale", "Service Gig", "Unclaimed", "Reinvest", "Expense", "Other Income", "Digital Product", "Personal Deposit"]
# Use for perpetual tracking of ongoing real deposits from repeated unclaimed claims or bundle self-sales. Log the source (Unclaimed/Digital Product) then the final 'XXX Deposit' to BoA or MyDoge.

# ==================== DATA LAYER ====================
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
        return {"total_net": 0, "income": 0, "expense": 0, "count": 0, "by_category": {}, "by_month": {}}

    income = sum(e["amount"] for e in ledger if e["type"] == "income")
    expense = sum(e["amount"] for e in ledger if e["type"] == "expense")
    net = income - expense

    by_cat = defaultdict(float)
    by_month = defaultdict(float)

    for e in ledger:
        by_cat[e["category"]] += e["amount"] if e["type"] == "income" else -e["amount"]
        month = e["date"][:7]
        by_month[month] += e["amount"] if e["type"] == "income" else -e["amount"]

    return {
        "total_net": round(net, 2),
        "income": round(income, 2),
        "expense": round(expense, 2),
        "count": len(ledger),
        "by_category": {k: round(v, 2) for k, v in sorted(by_cat.items(), key=lambda x: -x[1])},
        "by_month": {k: round(v, 2) for k, v in sorted(by_month.items())},
        "latest": ledger[0] if ledger else None
    }

# ==================== COMPOUNDING ENGINE ====================
def project_compounding(start_capital: float, monthly_contrib: float, reinvest_rate: float, months: int, annual_return: float = 0.42) -> List[Dict]:
    """
    Simple monthly compounding model.
    reinvest_rate: fraction of net profits you reinvest each month (0-1)
    annual_return: aggressive 42% annual (wealth god target — realistic for active operators)
    """
    results = []
    capital = start_capital
    monthly_rate = (1 + annual_return) ** (1 / 12) - 1

    for m in range(1, months + 1):
        # Apply growth on current capital
        growth = capital * monthly_rate
        # Add contribution
        capital += monthly_contrib
        # Reinvest portion of "profit" (growth + any assumed arb income)
        reinvest_amount = growth * reinvest_rate
        capital += reinvest_amount

        results.append({
            "month": m,
            "capital": round(capital, 2),
            "growth": round(growth, 2),
            "reinvested": round(reinvest_amount, 2),
            "total_contributed": round(start_capital + (monthly_contrib * m), 2)
        })
    return results

def print_ascii_chart(projections: List[Dict]):
    if not projections:
        return
    max_cap = max(p["capital"] for p in projections)
    print("\nCOMPOUNDING CHART (ASCII)")
    print("-" * 70)
    for p in projections[::max(1, len(projections)//12) or 1][:12]:  # sample
        bar_len = int((p["capital"] / max_cap) * 42) if max_cap > 0 else 0
        bar = "█" * bar_len
        print(f"M{p['month']:02d}  ${p['capital']:>9,.0f}  {bar}")
    print("-" * 70)

# ==================== NOTION EXPORT ====================
def export_to_notion(ledger: List[Dict]) -> str:
    """Returns ready-to-paste CSV + Notion instructions."""
    if not ledger:
        return "No transactions. Add some first."

    # CSV
    output_lines = ["date,type,category,amount,notes,source"]
    for e in ledger:
        safe_notes = e["notes"].replace(",", " -").replace("\n", " ")
        output_lines.append(f"{e['date']},{e['type']},{e['category']},{e['amount']},\"{safe_notes}\",{e.get('source','manual')}")

    csv_content = "\n".join(output_lines)

    instructions = f"""
=== NOTION EXPORT READY ===
1. Create new database in Notion called "Wealth Ledger"
2. Columns (exact match recommended):
   - Date (date)
   - Type (select: income / expense)
   - Category (select) — use: {', '.join(CATEGORIES)}
   - Amount (number — currency format)
   - Notes (text)
   - Source (text)

3. In Notion: Click the ... menu on your DB → "Merge with CSV"
   OR create an empty table and paste the CSV below into a new page, then "Turn into database".

CSV DATA (copy everything below the line):
{ '-' * 40 }
{csv_content}
{ '-' * 40 }

You can also run: python wealth_ledger.py export-notion --file ledger_export.csv
Then import the generated .csv directly.

This is a simple personal ledger. Use categories that match your own activities (Unclaimed, Digital Product, Arbitrage, Service Gig, etc.).
"""

    return instructions + "\n\nRaw CSV saved idea: paste above."

def export_csv_file(ledger: List[Dict], filename: str = "wealth_ledger_export.csv"):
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

# ==================== DISPLAY ====================
def print_ledger(ledger: List[Dict], limit: int = 20):
    print("\nRECENT TRANSACTIONS")
    print("-" * 85)
    print(f"{'DATE':<12} {'TYPE':<8} {'CATEGORY':<16} {'AMOUNT':>10}  NOTES")
    print("-" * 85)
    for e in ledger[:limit]:
        sign = "+" if e["type"] == "income" else "-"
        amt = f"{sign}${abs(e['amount']):,.0f}"
        notes_short = (e["notes"][:42] + "...") if len(e["notes"]) > 45 else e["notes"]
        print(f"{e['date']:<12} {e['type']:<8} {e['category']:<16} {amt:>10}  {notes_short}")
    print("-" * 85)

def print_summary(ledger: List[Dict]):
    s = get_summary(ledger)
    print("\n" + "=" * 52)
    print("          WEALTH LEDGER — DIVINE SUMMARY")
    print("=" * 52)
    print(f"  TOTAL NET WORTH TRACKED : ${s['total_net']:,.2f}")
    print(f"  TOTAL INCOME            : ${s['income']:,.2f}")
    print(f"  TOTAL EXPENSES          : ${s['expense']:,.2f}")
    print(f"  TRANSACTIONS            : {s['count']}")
    print()
    print("  BY CATEGORY (Net):")
    for cat, val in list(s["by_category"].items())[:7]:
        sign = "+" if val >= 0 else ""
        print(f"    {cat:<18} {sign}${val:,.2f}")
    print()
    print("  MONTHLY BREAKDOWN (last 6):")
    for month, val in list(s["by_month"].items())[-6:]:
        print(f"    {month}   ${val:,.2f}")
    print("=" * 52)
    print(f"Data file: {LEDGER_FILE}")
    print(f"Protocol: {REPO}")
    print("EXECUTE. SHIP. ASCEND.\n")

# ==================== CLI ====================
def main():
    parser = argparse.ArgumentParser(description="WEALTH LEDGER — Personal P&L + Compounding Tracker (Practical Wealth Toolkit)")
    subparsers = parser.add_subparsers(dest="command")

    # ADD
    add_p = subparsers.add_parser("add", help="Add a transaction")
    add_p.add_argument("--type", choices=["income", "expense"], required=True)
    add_p.add_argument("--category", required=True, help=f"One of: {', '.join(CATEGORIES)}")
    add_p.add_argument("--amount", type=float, required=True)
    add_p.add_argument("--notes", default="")
    add_p.add_argument("--date", default=None, help="YYYY-MM-DD")

    # LIST / RECENT
    subparsers.add_parser("list", help="Show recent transactions")

    # SUMMARY
    subparsers.add_parser("summary", help="Full P&L dashboard")

    # COMPOUND
    comp_p = subparsers.add_parser("compound", help="Project compounding growth")
    comp_p.add_argument("--capital", type=float, default=800, help="Current tracked capital")
    comp_p.add_argument("--reinvest", type=float, default=0.45, help="Fraction of profits to reinvest (0.3-0.7 recommended)")
    comp_p.add_argument("--contrib", type=float, default=150, help="Monthly additional capital injection")
    comp_p.add_argument("--months", type=int, default=12)
    comp_p.add_argument("--rate", type=float, default=0.42, help="Annualized return rate (aggressive wealth target)", dest="annual_rate")

    # PROJECT (quick)
    proj_p = subparsers.add_parser("project", help="Quick 90-day projection from current net")
    proj_p.add_argument("--reinvest", type=float, default=0.5)

    # EXPORT
    exp_p = subparsers.add_parser("export-notion", help="Export CSV + Notion instructions")
    exp_p.add_argument("--file", default=None, help="Optional filename for CSV")

    # RESET
    subparsers.add_parser("reset", help="Wipe the ledger (dangerous)")

    args = parser.parse_args()
    ledger = load_ledger()

    if args.command == "add":
        entry = add_transaction(args.type, args.category, args.amount, args.notes, args.date)
        print(f"✅ Added: {entry['date']} | {entry['type'].upper()} ${entry['amount']} — {entry['category']}")
        print(f"   Notes: {entry['notes'] or '(none)'}")

    elif args.command == "list":
        print_ledger(ledger)

    elif args.command == "summary":
        print_summary(ledger)
        print_ledger(ledger, limit=8)

    elif args.command == "compound":
        print(f"\nCOMPOUNDING PROJECTION — ${args.capital:,.0f} starting | {args.reinvest*100:.0f}% reinvest | {args.months} months")
        projections = project_compounding(
            args.capital, args.contrib, args.reinvest, args.months, args.annual_rate
        )
        print(f"{'Month':>6} | {'Capital':>12} | {'Growth':>10} | {'Reinvested':>10}")
        print("-" * 48)
        for p in projections:
            print(f"M{p['month']:02d}   | ${p['capital']:>10,.0f} | ${p['growth']:>8,.0f} | ${p['reinvested']:>8,.0f}")
        print_ascii_chart(projections)
        final = projections[-1]
        print(f"\nFINAL CAPITAL: ${final['capital']:,.2f}")
        print(f"Total contributed outside growth: ${final['total_contributed']:,.2f}")
        print("This is YOUR personal tracker for logging all real activity at max detail now. Run frequently.")

    elif args.command == "project":
        s = get_summary(ledger)
        start = max(300, s["total_net"])
        print(f"\n90-DAY QUICK PROJECTION from current net ${start:,.0f}")
        proj = project_compounding(start, 120, args.reinvest, 3, 0.55)
        for p in proj:
            print(f"  Month {p['month']}: ${p['capital']:,.0f}")
        print("\nTrack and compound your real activity. Use the data you log yourself.")

    elif args.command == "export-notion":
        instructions = export_to_notion(ledger)
        print(instructions)
        if args.file:
            export_csv_file(ledger, args.file)
        else:
            export_csv_file(ledger, "wealth_ledger_notion_import.csv")

    elif args.command == "reset":
        if input("Type 'WIPE' to delete all ledger data: ").strip().upper() == "WIPE":
            if os.path.exists(LEDGER_FILE):
                os.remove(LEDGER_FILE)
            print("Ledger wiped. Fresh start. Go make new numbers.")
        else:
            print("Cancelled.")

    else:
        # Default help + quick status
        print(__doc__)
        if ledger:
            print_summary(ledger)
            print("Quick commands:")
            print("  python wealth_ledger.py add --type income --category Unclaimed --amount 920 --notes 'FL refund - deposited to BoA'")
            print("  python wealth_ledger.py add --type income --category 'MyDoge Deposit' --amount 450 --notes 'Value moved to MyDoge wallet'")
            print("  python wealth_ledger.py add --type income --category Unclaimed --amount 850 --notes 'Repeat unclaimed - perpetual source; then log BoA/MyDoge Deposit'")
            print("  python wealth_ledger.py compound --capital 1500 --reinvest 0.5 --months 12")
            print("  python wealth_ledger.py export-notion")
        else:
            print("Empty ledger. Start logging all your real activity NOW at maximum detail:")
            print('  python wealth_ledger.py add --type income --category Unclaimed --amount 920 --notes "Real: FL payroll remnant from my search on missingmoney.com + portal. I filed the claim myself."')
            print('  python wealth_ledger.py add --type income --category "Personal Deposit" --amount 920 --notes "Real: I deposited the funds above to my Bank of America checking on [DATE]. Executed by me."')
            print('  python wealth_ledger.py add --type income --category Unclaimed --amount 850 --notes "Repeated quarterly unclaimed find or bundle sale - log source then BoA/MyDoge Deposit"')

if __name__ == "__main__":
    main()
