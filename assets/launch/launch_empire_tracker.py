#!/usr/bin/env python3
"""
LAUNCH EMPIRE TRACKER v1.0 — Sub-God #41 Launch Empire Architect
THE GOD PROTOCOL • Integrates directly with wealth_ledger.py + Launch God OS HTML

Track 10 parallel launches. Batch log campaign results. Projections. Notion/CSV exports.
Zero extra deps. Companion to the full Launch God OS (launch_god_os.html) and 90-day calendar.

Usage:
  python launch_empire_tracker.py --help
  python launch_empire_tracker.py add-launch --name "L03 Codex" --product "60-Min Wealth Codex" --target 12500
  python launch_empire_tracker.py log --launch-id 3 --sales 8 --revenue 1580 --replies 47 --reach 12400 --notes "A/B winner hook drove 2.1x"
  python launch_empire_tracker.py empire-summary
  python launch_empire_tracker.py export-ledger-commands
  python launch_empire_tracker.py project --reinvest 0.4
  python launch_empire_tracker.py export-notion --file empire_for_notion.csv
"""

import argparse
import json
import os
import csv
import datetime
import sys
from collections import defaultdict

# ==================== CONFIG ====================
VERSION = "1.0.0-SubGod41"
REPO = "https://github.com/omgawdmadeit1/grok-wealth-protocol"
EMPIRE_FILE = os.path.expanduser("~/.launch_empire.json")
LEDGER_INTEGRATION_NOTE = "Auto-generated from Launch God OS / launch_empire_tracker.py. Feed into wealth_ledger.py"

# 7 Moves reference
SACRED_MOVES = [
    "Asset Liquidation God", "Unclaimed Property Ritual", "Same-Day Arbitrage",
    "Digital Product Forge", "Micro-Skill Sniper", "Authority Ascension", "Compounding Machine"
]

# Default 10-launch skeleton (matches the HTML seed)
DEFAULT_EMPIRE = [
    {"id": 1, "name": "L01 Unclaimed Velocity", "product": "Unclaimed Property Claim Kit ($27)", "start": "2026-06-16", "target": 4200, "status": "active", "focus_move": "Unclaimed Property Ritual"},
    {"id": 2, "name": "L02 Arbitrage Flips", "product": "Same-Day Arbitrage Playbook ($47)", "start": "2026-06-18", "target": 3800, "status": "active", "focus_move": "Same-Day Arbitrage"},
    {"id": 3, "name": "L03 Codex Prime", "product": "60-Min Wealth Codex Creator ($97)", "start": "2026-06-16", "target": 12500, "status": "active", "focus_move": "Digital Product Forge"},
    {"id": 4, "name": "L04 Offer Forge Empire", "product": "High-Ticket Offer Forge ($67)", "start": "2026-06-20", "target": 6100, "status": "active", "focus_move": "Digital Product Forge"},
    {"id": 5, "name": "L05 Authority Ascension", "product": "Authority Launch Kit + Content Forge ($37+$77)", "start": "2026-06-17", "target": 4900, "status": "active", "focus_move": "Authority Ascension"},
    {"id": 6, "name": "L06 Notion OS Ladder", "product": "7 Sacred Moves Notion OS ($97)", "start": "2026-06-22", "target": 8700, "status": "paused", "focus_move": "Compounding Machine"},
    {"id": 7, "name": "L07 God-Tier Bundle", "product": "God-Tier Full Bundle ($197)", "start": "2026-06-16", "target": 9800, "status": "active", "focus_move": "Authority Ascension"},
    {"id": 8, "name": "L08 Content Forge", "product": "Protocol Authority Content Forge ($77)", "start": "2026-06-25", "target": 3400, "status": "active", "focus_move": "Authority Ascension"},
    {"id": 9, "name": "L09 Niche Fork #1", "product": "Niche Fork / Custom Launch (Summoned)", "start": "2026-06-19", "target": 5500, "status": "active", "focus_move": "Micro-Skill Sniper"},
    {"id": 10, "name": "L10 Evergreen Compound", "product": "Velocity Starter Bundle ($67)", "start": "2026-06-23", "target": 7200, "status": "paused", "focus_move": "Compounding Machine"},
]

def load_empire():
    if not os.path.exists(EMPIRE_FILE):
        return list(DEFAULT_EMPIRE), {}
    try:
        with open(EMPIRE_FILE, "r") as f:
            data = json.load(f)
            empire = data.get("empire", list(DEFAULT_EMPIRE))
            metrics = data.get("metrics", {})
            return empire, metrics
    except Exception:
        return list(DEFAULT_EMPIRE), {}

def save_empire(empire, metrics):
    with open(EMPIRE_FILE, "w") as f:
        json.dump({"empire": empire, "metrics": metrics, "version": VERSION, "updated": datetime.datetime.now().isoformat()}, f, indent=2)

def add_or_update_launch(empire, name, product, target=5000, start=None, status="active", focus_move=None):
    if start is None:
        start = datetime.date.today().isoformat()
    if focus_move is None:
        focus_move = SACRED_MOVES[3]
    new_id = max([l["id"] for l in empire] or [0]) + 1
    launch = {
        "id": new_id,
        "name": name,
        "product": product,
        "start": start,
        "target": int(target),
        "status": status,
        "focus_move": focus_move
    }
    empire.append(launch)
    return launch

def log_metrics(empire, metrics, launch_id, sales=0, revenue=0, replies=0, reach=0, notes=""):
    if launch_id not in metrics:
        metrics[launch_id] = {"sales": 0, "revenue": 0, "replies": 0, "reach": 0, "history": []}
    m = metrics[launch_id]
    m["sales"] += int(sales)
    m["revenue"] += float(revenue)
    m["replies"] += int(replies)
    m["reach"] += int(reach)
    m["history"].append({
        "date": datetime.date.today().isoformat(),
        "sales": int(sales),
        "revenue": float(revenue),
        "replies": int(replies),
        "reach": int(reach),
        "notes": notes.strip()
    })
    # Keep last 30
    m["history"] = m["history"][-30:]
    return m

def get_empire_summary(empire, metrics):
    total_rev = 0
    total_sales = 0
    active = 0
    by_launch = {}
    for l in empire:
        m = metrics.get(l["id"], {"sales":0, "revenue":0, "replies":0, "reach":0})
        total_rev += m["revenue"]
        total_sales += m["sales"]
        if l["status"] == "active":
            active += 1
        by_launch[l["id"]] = {
            "name": l["name"],
            "product": l["product"],
            "revenue": m["revenue"],
            "sales": m["sales"],
            "replies": m["replies"],
            "status": l["status"]
        }
    return {
        "total_revenue": round(total_rev, 2),
        "total_sales": total_sales,
        "active_launches": active,
        "total_launches": len(empire),
        "by_launch": by_launch
    }

def export_ledger_commands(empire, metrics, date=None):
    if date is None:
        date = datetime.date.today().isoformat()
    lines = [
        "# === WEALTH LEDGER BATCH COMMANDS (from Launch Empire Tracker / Launch God OS) ===",
        "# Run each line. Then: python wealth_ledger.py summary && python wealth_ledger.py compound --capital XXX --reinvest 0.42",
        ""
    ]
    grand_total = 0
    for l in empire:
        m = metrics.get(l["id"], {"revenue": 0})
        if m["revenue"] > 0:
            note = f"{l['name']} | {l['product']} | Launch God OS tracked | focus {l.get('focus_move','')}"
            cmd = f'python ../wealth_ledger.py add --type income --category "Product Sale" --amount {m["revenue"]:.0f} --notes "{note}" --date {date}'
            lines.append(cmd)
            grand_total += m["revenue"]
    lines.append("")
    lines.append(f"# GRAND TOTAL LOGGED FROM EMPIRE: ${grand_total:,.0f}")
    lines.append("# Recommended next: python ../wealth_ledger.py project --reinvest 0.45")
    return "\n".join(lines)

def project_empire(empire, metrics, reinvest_rate=0.42, months=6):
    s = get_empire_summary(empire, metrics)
    base = max(800, s["total_revenue"])
    monthly_rate = (1 + 0.48) ** (1/12) - 1   # ~48% aggressive empire return
    results = []
    cap = base
    for mo in range(1, months+1):
        growth = cap * monthly_rate
        reinv = growth * reinvest_rate
        cap = cap + reinv
        results.append({"month": mo, "capital": round(cap, 2), "growth": round(growth, 2), "reinvested": round(reinv, 2)})
    return results, s

def export_notion_csv(empire, metrics, filename="launch_empire_notion_import.csv"):
    with open(filename, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "launch_id", "launch_name", "product", "focus_move", "revenue", "sales", "replies", "reach", "notes", "source"])
        today = datetime.date.today().isoformat()
        for l in empire:
            m = metrics.get(l["id"], {"revenue":0,"sales":0,"replies":0,"reach":0})
            notes = f"Tracked via Launch God OS v1 (Sub-God #41). Phase actions from 90_day_launch_calendar.md"
            w.writerow([today, l["id"], l["name"], l["product"], l.get("focus_move",""), m["revenue"], m["sales"], m["replies"], m["reach"], notes, "launch_empire_tracker"])
    print(f"✅ Exported Notion-ready CSV to {filename}")

def print_empire_summary(empire, metrics):
    s = get_empire_summary(empire, metrics)
    print("\n" + "="*58)
    print("  LAUNCH GOD OS EMPIRE — DIVINE SUMMARY (Sub-God #41)")
    print("="*58)
    print(f"  ACTIVE LAUNCHES : {s['active_launches']} / {s['total_launches']}")
    print(f"  TOTAL REVENUE   : ${s['total_revenue']:,.2f}")
    print(f"  TOTAL SALES     : {s['total_sales']}")
    print()
    print("  BY LAUNCH:")
    for lid, info in s["by_launch"].items():
        print(f"    {info['name']:<28} {info['status']:>7}  ${info['revenue']:>8,.0f}  ({info['sales']} sales, {info['replies']} replies)")
    print("="*58)
    print(f"Data: {EMPIRE_FILE}")
    print(f"Protocol: {REPO}")
    print("EXECUTE. SHIP. ASCEND.\n")

def main():
    parser = argparse.ArgumentParser(description="LAUNCH EMPIRE TRACKER — 10x Parallel Launch OS (Sub-God #41)")
    sub = parser.add_subparsers(dest="command")

    # Add / update launch
    addp = sub.add_parser("add-launch", help="Add a new parallel launch instance")
    addp.add_argument("--name", required=True)
    addp.add_argument("--product", required=True)
    addp.add_argument("--target", type=int, default=5000)
    addp.add_argument("--start", default=None)
    addp.add_argument("--focus-move", default=None)

    # Log metrics for a launch (from OS or manual)
    logp = sub.add_parser("log", help="Log campaign / daily results for a launch")
    logp.add_argument("--launch-id", type=int, required=True)
    logp.add_argument("--sales", type=int, default=0)
    logp.add_argument("--revenue", type=float, default=0)
    logp.add_argument("--replies", type=int, default=0)
    logp.add_argument("--reach", type=int, default=0)
    logp.add_argument("--notes", default="")

    # Summaries
    sub.add_parser("empire-summary", help="Full empire dashboard + numbers")
    sub.add_parser("list", help="List all launches")

    # Ledger integration
    sub.add_parser("export-ledger-commands", help="Print ready-to-paste wealth_ledger.py commands")

    # Projections
    projp = sub.add_parser("project", help="Empire compounding projection")
    projp.add_argument("--reinvest", type=float, default=0.42)
    projp.add_argument("--months", type=int, default=6)

    # Exports
    expp = sub.add_parser("export-notion", help="Export full empire CSV for Notion import")
    expp.add_argument("--file", default="launch_empire_notion_import.csv")

    # Reset
    sub.add_parser("reset", help="Wipe empire tracker (dangerous)")

    args = parser.parse_args()
    empire, metrics = load_empire()

    if args.command == "add-launch":
        l = add_or_update_launch(empire, args.name, args.product, args.target, args.start, "active", args.focus_move)
        save_empire(empire, metrics)
        print(f"✅ ADDED LAUNCH #{l['id']}: {l['name']}")
        print(f"   Product: {l['product']}")
        print(f"   Target: ${l['target']:,} | Start: {l['start']}")

    elif args.command == "log":
        m = log_metrics(empire, metrics, args.launch_id, args.sales, args.revenue, args.replies, args.reach, args.notes)
        save_empire(empire, metrics)
        print(f"✅ LOGGED to Launch #{args.launch_id}")
        print(f"   Cumulative: {m['sales']} sales | ${m['revenue']:,.0f} revenue | {m['replies']} replies")

    elif args.command == "empire-summary":
        print_empire_summary(empire, metrics)

    elif args.command == "list":
        for l in empire:
            m = metrics.get(l["id"], {})
            print(f"#{l['id']:02d} {l['name']:<26} {l['status']:>8} | {l['product'][:40]} | Rev ${m.get('revenue',0):,.0f}")

    elif args.command == "export-ledger-commands":
        cmds = export_ledger_commands(empire, metrics)
        print(cmds)

    elif args.command == "project":
        projs, summary = project_empire(empire, metrics, args.reinvest, args.months)
        print(f"\nEMPIRE COMPOUNDING PROJECTION — Base ${summary['total_revenue']:,.0f} | {args.reinvest*100:.0f}% reinvest | {args.months}mo")
        print(f"{'Mo':>4} | {'Projected Capital':>18} | Growth")
        print("-" * 48)
        for p in projs:
            print(f"M{p['month']:02d} | ${p['capital']:>15,.0f} | ${p['growth']:>8,.0f}")
        print("\nThis is Move 7 (Compounding Machine) in action across 10 launches.")
        print("Combine with python ../wealth_ledger.py compound for personal capital.")

    elif args.command == "export-notion":
        export_notion_csv(empire, metrics, args.file)

    elif args.command == "reset":
        if input("Type WIPE to reset empire tracker: ").strip().upper() == "WIPE":
            if os.path.exists(EMPIRE_FILE):
                os.remove(EMPIRE_FILE)
            print("Empire tracker wiped.")
        else:
            print("Cancelled.")

    else:
        # Default: show summary + quick help
        print(__doc__)
        if empire:
            print_empire_summary(empire, metrics)
        print("\nQuick start examples:")
        print("  python launch_empire_tracker.py empire-summary")
        print("  python launch_empire_tracker.py log --launch-id 3 --revenue 1970 --sales 9 --replies 62")
        print("  python launch_empire_tracker.py export-ledger-commands")
        print("  python launch_empire_tracker.py project --reinvest 0.45 --months 9")

if __name__ == "__main__":
    main()
