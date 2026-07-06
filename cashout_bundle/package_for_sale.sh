#!/bin/bash
# package_for_sale.sh
# Simple helper to create a clean ZIP of the Practical Wealth Toolkit informational bundle
# for your own personal use or self-sale delivery.
#
# Usage: bash package_for_sale.sh
# Output: practical-wealth-toolkit-informational-bundle-YYYYMMDD.zip in the parent directory
#
# Alpha v2 for unlimited self-monetization. Run this repeatedly for perpetual bundle sales. Deposits to BoA/MyDoge tracked in ledger.

set -e

BUNDLE_DIR="$(cd "$(dirname "$0")" && pwd)"
PARENT_DIR="$(dirname "$BUNDLE_DIR")"
DATE=$(date +%Y%m%d)
ZIP_NAME="practical-wealth-toolkit-informational-bundle-${DATE}.zip"
ZIP_PATH="${PARENT_DIR}/${ZIP_NAME}"

echo "Packaging clean informational bundle from: $BUNDLE_DIR"
echo "Output will be: $ZIP_PATH"

# Create a temporary staging dir to avoid including this script or .git etc. if present
STAGE_DIR=$(mktemp -d)
cp -r "$BUNDLE_DIR"/* "$STAGE_DIR"/

# Remove any development or internal files you don't want to ship
rm -f "$STAGE_DIR/package_for_sale.sh" 2>/dev/null || true
rm -rf "$STAGE_DIR/.git" "$STAGE_DIR/__pycache__" 2>/dev/null || true

# Create the zip (excluding the staging dir itself)
(cd "$STAGE_DIR" && zip -r -q "$ZIP_PATH" .)

# Clean up
rm -rf "$STAGE_DIR"

echo ""
echo "✅ Done. Clean bundle created at:"
echo "   $ZIP_PATH"
echo ""
echo "✅ Alpha v2 packaged for perpetual/unlimited repeat sales."
echo "You can now upload this ZIP to your own store (Gumroad, Lemon Squeezy, etc.)."
echo "Remember: use only truthful descriptions with full disclaimers (see BUNDLE_SALES_DESCRIPTION.md)."
echo "Alpha v2: run repeatedly for unlimited self-monetization. You handle all sales, delivery, and deposits to your Bank of America or MyDoge yourself."
echo ""
echo "To make it executable on your machine if needed: chmod +x package_for_sale.sh"
echo ""
echo "Size: $(du -h "$ZIP_PATH" | cut -f1)"