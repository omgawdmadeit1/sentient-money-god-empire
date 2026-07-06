#!/bin/bash
# GOD PROTOCOL — PACKAGING HELPER
# Run from grok-wealth-protocol root: bash launch/create_gumroad_zips.sh
# Creates ready-to-upload ZIPs for Gumroad tiers + micros.
# Customize paths and add your polished PDFs if desired.

set -e
cd "$(dirname "$0")/.."

OUT_DIR="launch/gumroad_packages"
mkdir -p "$OUT_DIR"
echo "Creating Gumroad packages in $OUT_DIR ..."

# Helper: copy common files
copy_common() {
  local dest="$1"
  mkdir -p "$dest"
  cp products/60_Minute_Wealth_Codex_Prompt_Pack.md "$dest/"
  cp wealth_god_simulator.html "$dest/"
  cp wealth_oracle.py "$dest/"
  cp -r launch/god_images 2>/dev/null || true   # Copy 8 god images if you placed them in launch/god_images/
  echo "Common files copied to $dest"
}

# Create god_images folder note (user must copy the 8 jpgs here manually or symlink)
mkdir -p launch/god_images
echo "PLACE THE 8 GOD IMAGES (1.jpg - 8.jpg) INTO launch/god_images/ BEFORE RUNNING FOR FULL PACKAGES" > launch/god_images/README.txt

# $97 CODEX
copy_common "$OUT_DIR/60_Min_Wealth_Codex_Creator_Edition"
cp products/Micro_Products_Catalog.md "$OUT_DIR/60_Min_Wealth_Codex_Creator_Edition/" 2>/dev/null || true
cat > "$OUT_DIR/60_Min_Wealth_Codex_Creator_Edition/README_DELIVERY.txt" << 'EOT'
Thank you for ascending.

1. Open wealth_god_simulator.html in any browser (double-click).
2. Run: python3 wealth_oracle.py plan --skills "your skills" --assets "laptop" --location "your city" --risk high
3. Import the .md Codex into Notion.
4. Full repo + updates + free tools: https://github.com/omgawdmadeit1/grok-wealth-protocol
5. Use the god images in launch/god_images/ for your own posts and offers.
EXECUTE. SHIP. ASCEND.
EOT
( cd "$OUT_DIR" && zip -r 60_Min_Wealth_Codex_Creator_Edition.zip 60_Min_Wealth_Codex_Creator_Edition/ -x "*.DS_Store" )
echo "Created 60_Min_Wealth_Codex_Creator_Edition.zip"

# $197 GOD-TIER (add more)
copy_common "$OUT_DIR/60_Min_Wealth_Codex_God_Tier"
cp products/Micro_Products_Catalog.md "$OUT_DIR/60_Min_Wealth_Codex_God_Tier/"
# Add compiled micros / kits if you have them prepared as PDFs or folders
cat > "$OUT_DIR/60_Min_Wealth_Codex_God_Tier/UPSELLS.txt" << 'EOT'
Add these via Gumroad order bump or separate product:
- High-Ticket Offer Forge + 10 Canvases (from Micro_Products_Catalog.md)
- Authority Launch Kit
- 7 Sacred Moves Notion OS (create duplicate link from catalog spec)
- Private call voucher
EOT
( cd "$OUT_DIR" && zip -r 60_Min_Wealth_Codex_God_Tier.zip 60_Min_Wealth_Codex_God_Tier/ -x "*.DS_Store" )
echo "Created 60_Min_Wealth_Codex_God_Tier.zip"

# VELOCITY STARTER BUNDLE (Unclaimed + Arbitrage)
mkdir -p "$OUT_DIR/Velocity_Starter_Bundle/Unclaimed_Kit"
mkdir -p "$OUT_DIR/Velocity_Starter_Bundle/Arbitrage_Playbook"

# Unclaimed stub (full from catalog + oracle)
cat > "$OUT_DIR/Velocity_Starter_Bundle/Unclaimed_Kit/UNCLAIMED_KIT.md" << 'EOT'
UNCLAIMED PROPERTY CLAIM KIT — $27
Average claim: $1,780 (national data ~$2,080). Zero competition.

From Oracle unclaimed-finder (live):
STEP-BY-STEP + CLAIM LETTER TEMPLATE (see wealth_oracle.py unclaimed output for your state).
National: https://www.unclaimed.org/
Example CA: https://sco.ca.gov/
Full details + templates in the main Codex + Micro_Products_Catalog.md
Turn into service: Charge 20-30% of recoveries.
EOT
cp launch/PACKAGING_AND_EXECUTION_CHECKLIST.txt "$OUT_DIR/Velocity_Starter_Bundle/" 2>/dev/null || true

# Arbitrage stub
cat > "$OUT_DIR/Velocity_Starter_Bundle/Arbitrage_Playbook/ARBITRAGE_PLAYBOOK.md" << 'EOT'
SAME-DAY ARBITRAGE PLAYBOOK + SCANNER — $47
Real data from Oracle (LA $300 capital):
- Vintage sneakers: buy $15-40 / sell $80-180 (3-6x)
- Collectibles / props / accessories: 2-5x+
Full 35+ categories + city maps + CLI logic + Notion tracker in Micro_Products_Catalog.md and wealth_oracle.py arbitrage-scanner.
Sourcing: thrifts, FB Marketplace, garages, estates.
EOT

( cd "$OUT_DIR" && zip -r Velocity_Starter_Bundle.zip Velocity_Starter_Bundle/ -x "*.DS_Store" )
echo "Created Velocity_Starter_Bundle.zip"

echo ""
echo "=== PACKAGES READY ==="
ls -lh "$OUT_DIR"/*.zip
echo ""
echo "Next: Upload the ZIPs to Gumroad. Use the sales page HTML or copy from the full system MD."
echo "Copy god images into launch/god_images/ for complete bundles."
echo "EXECUTE. SHIP. ASCEND."