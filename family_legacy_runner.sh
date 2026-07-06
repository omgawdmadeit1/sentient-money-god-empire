#!/bin/bash
# FAMILY LEGACY AUTOMATED RUNNER
# For Joseph's wife - minimal intervention. Run weekly or via cron.
# chmod +x family_legacy_runner.sh
# Usage: ./family_legacy_runner.sh

cd /home/joseph/grok-wealth-protocol || exit 1

echo "=== FAMILY LEGACY RUNNER - $(date) ==="
echo "Checking family wealth status..."

# 1. Ledger summary
echo "--- LEDGER SUMMARY ---"
python3 wealth_ledger.py summary

# 2. Unclaimed scan for key states (add your states)
echo "--- UNCLAIMED CHECK (key states) ---"
for state in CA TX FL NY GA; do
  echo "Scanning $state..."
  python3 wealth_oracle.py unclaimed --state $state --name "Joseph Taylor" --format pretty 2>/dev/null | head -5
done

# 3. Family offer generation
echo "--- FAMILY OFFER IDEAS ---"
python3 wealth_oracle.py offer --niche "Family Legacy Education Grants Unclaimed Passive" 2>/dev/null | head -10

# 4. Package refresh if needed (for new bundles)
echo "--- BUNDLE STATUS ---"
ls -l practical-wealth-toolkit*20260704*.zip 2>/dev/null || echo "Run package_for_sale.sh to refresh"

echo "=== END RUNNER ==="
echo "Next: Check Gumroad, file any unclaimed matches at missingmoney.com, update 529s."
echo "Wife note: All passive once set. Re-run monthly or when prompted."
