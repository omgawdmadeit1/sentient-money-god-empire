#!/usr/bin/env python3
"""Unclaimed Oracle Agent - explores all states"""
import subprocess, sys, os, datetime
ROOT = "/home/joseph/grok-wealth-protocol"
STATES = ["AL","AK","AZ","AR","CA","CO","CT","DE","FL","GA","HI","ID","IL","IN","IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV","NH","NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD","TN","TX","UT","VT","VA","WA","WV","WI","WY"]
def log_ledger(note):
    subprocess.run(["python3", f"{ROOT}/wealth_ledger.py", "add", "--type", "income", "--category", "Unclaimed", "--amount", "0", "--notes", f"AUTO-AGENT: {note} - I executed." , "--date", "2026-07-04"], cwd=ROOT)
def main():
    print("UNCLAIMED AGENT ACTIVATED - all states exploration")
    for state in STATES:
        try:
            out = subprocess.check_output(["python3", f"{ROOT}/wealth_oracle.py", "unclaimed", "--state", state, "--name", "Joseph Taylor", "--format", "pretty"], cwd=ROOT, text=True, timeout=30)
            print(f"[{state}] done")
            log_ledger(f"Unclaimed oracle for {state} - {len(out)} chars output")
        except Exception as e:
            print(f"[{state}] error: {e}")
    log_ledger("Completed full unclaimed all-states cycle")
    print("UNCLAIMED AGENT COMPLETE")
if __name__ == "__main__":
    main()
