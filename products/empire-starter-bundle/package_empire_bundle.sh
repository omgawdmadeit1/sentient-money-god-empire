#!/bin/bash
# package_empire_bundle.sh
# Adapted from grok-wealth-protocol/cashout_bundle/package_for_sale.sh
# Creates clean dated ZIP of the Empire Starter Bundle for real Gumroad/crypto self-delivery.
# Run from inside the empire-starter-bundle folder.

set -e
BUNDLE_DIR="$(cd "$(dirname "$0")" && pwd)"
PARENT_DIR="$(dirname "$BUNDLE_DIR")"
DATE=$(date +%Y%m%d)
ZIP_NAME="empire-starter-bundle-${DATE}.zip"
ZIP_PATH="${PARENT_DIR}/${ZIP_NAME}"

echo "Packaging Empire Starter Bundle from: $BUNDLE_DIR"
echo "Output: $ZIP_PATH"

STAGE_DIR=$(mktemp -d)
cp -r "$BUNDLE_DIR"/* "$STAGE_DIR"/

# Clean dev / internal
rm -f "$STAGE_DIR/package_empire_bundle.sh" 2>/dev/null || true
rm -rf "$STAGE_DIR/.git" "$STAGE_DIR/__pycache__" "$STAGE_DIR/gumroad-kit" 2>/dev/null || true

(cd "$STAGE_DIR" && zip -r -q "$ZIP_PATH" .)
rm -rf "$STAGE_DIR"

echo "✅ Clean bundle ZIP created: $ZIP_PATH"
echo "Size: $(du -h "$ZIP_PATH" | cut -f1)"
echo "Upload to Gumroad etc. Use truthful educational copy only. Log every real sale in empire_sales_ledger.py (Digital Product category)."
echo "After you move the money yourself: add Personal Deposit entry."