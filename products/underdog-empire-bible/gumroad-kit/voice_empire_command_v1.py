#!/usr/bin/env python3
"""
Grok Voice Empire Command v1 (base for Full Build)

Simulated voice / natural language command interface for the Digital Product Empire.
Full build integrates with v2 neuralink full product for advanced cmds (full build, continuous demo, story brand, week auto, master synth).

Usage:
  python3 tools/voice_empire_command_v1.py
  Then type commands like:
    "show empire status"
    "run marketer for bundle"
    "add ledger entry 50 for solar"
    "continuous daily max"
    "commit changes"
    "help"
    "exit"

v1: Basic parser + integration. Use neuralink_voice_empire_v2.py for full build (grok voice empire command full build etc).
Educational. 
"""

import subprocess
import sys
import re
from datetime import datetime

def run_ledger(cmd_args):
    """Run the empire sales ledger with given args."""
    base = ["python3", "analytics/empire_sales_ledger.py"]
    try:
        result = subprocess.run(base + cmd_args, capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("stderr:", result.stderr)
    except Exception as e:
        print(f"Error running ledger: {e}")

def run_marketer(product=None, target="ecom", urgent=True):
    """Run empire marketer for a product."""
    if not product:
        product = "Empire Starter Bundle"
    cmd = ["python3", "tools/empire_marketer.py", "--product", product, "--target", target]
    if urgent:
        cmd.append("--urgent")
    try:
        print(f"Running marketer for {product}...")
        result = subprocess.run(cmd, capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
    except Exception as e:
        print(f"Error: {e}")

def add_ledger_entry(amount=0, notes="Voice command v1 action"):
    """Quick add to ledger."""
    cmd = ["add", "--type", "income", "--category", "Digital Product", "--amount", str(amount), "--notes", notes]
    run_ledger(cmd)

def show_status():
    run_ledger(["summary"])

def show_help():
    print("""
Grok Voice Empire Command v1 - Available voice commands (type naturally):

- show empire status / dashboard / summary
- run marketer for [product]  (e.g. bundle, freelancer, solar)
- add ledger entry [amount] for [notes]
- launch triple / daily max / week 1 physical
- continuous daily max (starts hourly loop for ongoing max)
- commit changes
- help
- exit / quit

Examples:
  "show status"
  "run marketer for empire bundle"
  "add ledger 29 for cleveland ga sale"
  "week 1 physical"
  "commit now"
""")

def parse_and_execute(voice_input: str):
    voice = voice_input.lower().strip()
    if not voice:
        return

    if any(x in voice for x in ["exit", "quit", "stop"]):
        print("Exiting Grok Voice Empire Command v1.")
        sys.exit(0)

    if any(x in voice for x in ["help", "what can you do"]):
        show_help()
        return

    if any(x in voice for x in ["status", "summary", "dashboard", "overview"]):
        print("Fetching live empire status...")
        show_status()
        return

    if "marketer" in voice or "launch" in voice or "post" in voice:
        product = "Empire Starter Bundle"
        if "freelancer" in voice:
            product = "Freelancer Profit OS"
        elif "solar" in voice:
            product = "Solar Empire Expansion Pack"
        elif "adhd" in voice:
            product = "ADHD Focus OS"
        elif "ecom" in voice:
            product = "Ecom Profit Dashboard"
        elif "content" in voice:
            product = "Content Calendar OS"
        elif "hooks" in voice:
            product = "Hooks Prompt Pack"
        target = "ecom"
        if "freelancer" in voice:
            target = "freelancers"
        elif "adhd" in voice:
            target = "adhd"
        run_marketer(product, target, urgent=True)
        return

    if "add" in voice and ("ledger" in voice or "sale" in voice or "entry" in voice):
        amount = 0
        match = re.search(r"(\d+)", voice)
        if match:
            amount = float(match.group(1))
        notes = "Voice command v1: " + voice_input
        if "cleveland" in voice:
            notes += " - Cleveland GA"
        if "budget" in voice:
            notes += " - budget focus"
        add_ledger_entry(amount, notes)
        return

    if "commit" in voice or "save" in voice or "finalize" in voice:
        print("Committing empire changes...")
        add_ledger_entry(0, f"gb commit via voice command v1 at {datetime.now().isoformat()}")
        print("Commit logged. Run 'gb commit' or update files as needed.")
        return

    if "continuous daily max" in voice or "daily max continuous" in voice:
        print("🚀 Starting CONTINUOUS DAILY MAX mode...")
        add_ledger_entry(0, "Voice command: started continuous daily max for empire (Cleveland GA budget + full stack)")
        while True:
            print("[Continuous Daily Max] Running marketer for Bundle, Freelancer, Tesla, Voice Full Product...")
            run_marketer("Empire Starter Bundle", "ecom", True)
            run_marketer("Freelancer Profit OS", "freelancers", True)
            run_marketer("Tesla Training Revival", "ecom", True)
            run_marketer("Grok Voice Empire Command Full Product", "ecom", True)
            add_ledger_entry(0, "Continuous daily max cycle executed (Bundle + Freelancer + Tesla + Voice Full)")
            print("Cycle complete. Sleeping 3600s (1 hour). Type Ctrl+C to stop or new command.")
            import time
            time.sleep(3600)
        return
    if "daily max" in voice or "maximize" in voice or "week 1" in voice:
        print("Triggering daily max / Week 1 Physical...")
        run_marketer("Empire Starter Bundle", "ecom", True)
        run_marketer("Freelancer Profit OS", "freelancers", True)
        run_marketer("Tesla Training Revival", "ecom", True)
        add_ledger_entry(0, "Voice-triggered Week 1 physical + daily max for empire (Cleveland GA focus)")
        return

    if "network message" in voice or "neuralink tesla" in voice or "xai" in voice:
        print("Recalling grok network message neuralink tesla xai...")
        print("See marketing/urgent_x_posts_for_omgawdmadeit1.md for the full thread tying Grok (xAI) + Neuralink + Tesla.")
        add_ledger_entry(0, "Voice command: accessed network message neuralink tesla xai")
        return

    if "triple-threat" in voice or "triple threat voice" in voice or "voice-edition" in voice or "triple threat voice-edition" in voice:
        print("🚀 TRIPLE-THREAT VOICE-EDITION ACTIVATED")
        print("Launching: Empire Bundle + Tesla Training + Neuralink Voice v2")
        run_marketer("Empire Starter Bundle", "ecom", True)
        run_marketer("Tesla Training Revival", "ecom", True)
        run_marketer("Grok Neuralink Voice Empire Command v2", "ecom", True)
        add_ledger_entry(0, "gb triple-threat voice-edition via voice: full triple launched (Bundle + Tesla + Voice)")
        print("Triple threat voice edition complete. God mode stack ready.")
        return

    # Default
    print(f"Understood: '{voice_input}' but no exact match in v1 parser.")
    print("Try 'help' for available commands. Logging as general note.")
    add_ledger_entry(0, "Voice command v1 received: " + voice_input)

def main():
    print("=" * 60)
    print("GROK VOICE EMPIRE COMMAND v1")
    print("Natural language interface for Digital Product Empire")
    print("Type commands as if speaking. 'help' for options. 'exit' to quit.")
    print("=" * 60)
    print("Current empire status snapshot:")
    show_status()
    print("New: Try 'continuous daily max' for ongoing empire max (loops hourly).")

    while True:
        try:
            voice = input("\n🎤 Voice> ").strip()
            if not voice:
                continue
            parse_and_execute(voice)
        except (KeyboardInterrupt, EOFError):
            print("\nExiting voice command v1.")
            break

if __name__ == "__main__":
    main()
