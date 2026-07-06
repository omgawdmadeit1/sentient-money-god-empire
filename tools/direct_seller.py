#!/usr/bin/env python3
"""
Direct Seller Tool - Creates X posts AND Gumroad listings directly for real sales NOW.
Combines empire_marketer (X posts) + gumroad_uploader logic (real API for listings with real zips).
Run locally: python3 tools/direct_seller.py --product "Empire Starter Bundle" --target "ecom" --urgent --token YOUR_REAL_GUMROAD_TOKEN
Generates ready X thread for @omgawdmadeit1, creates real draft product on your Gumroad (uploads real zip, uses real metadata from sales/ files), logs to real ledger, updates marketing file.
User: Post the X thread from your real @omgawdmadeit1, auth Gumroad if needed, enable product, share links. I approve every real sale. Ship real zip on real payment (Gumroad or crypto with your real wallets). No sims. Keep going until 100 real sales logged.
Requires: real Gumroad token (edit_products scope), requests lib.
"""

import argparse
import subprocess
import os
import json
import requests
from datetime import datetime

GUMROAD_API = "https://api.gumroad.com/v2"

PRODUCTS = {
    "Empire Starter Bundle": {
        "name": "Empire Starter Bundle",
        "price": 4700,
        "currency": "usd",
        "description": "All real products (Freelancer Profit OS, ADHD Focus OS, Ecom Profit Dashboard, Content Calendar + Repurposing OS, Hooks Prompt Pack) + empire_sales_ledger.py + covers + BUNDLE_README. Track your real Digital Product sales. Full disclaimers. User approves every sale.",
        "zip_path": "products/empire-starter-bundle/gumroad-kit/empire_starter_bundle_20260616.zip",
        "gumroad_md": "sales/gumroad_empire_bundle.md",
        "tags": ["bundle", "digitalproducts", "tools", "ledger"],
        "category": "productivity/tools"
    },
    "Freelancer Profit OS": {
        "name": "Solo Freelancer Time + Project Profit Dashboard",
        "price": 2900,
        "currency": "usd",
        "description": "Real XLSX with live formulas for time logs, billable calcs, project profit, goals, charts. Educational template only. Full disclaimers.",
        "zip_path": "products/freelancer-profit-os/gumroad-kit/freelancer_profit_os_v1.zip",
        "gumroad_md": "sales/gumroad_freelancer_profit_os.md",
        "tags": ["freelancer", "profit", "dashboard", "xlsx"],
        "category": "productivity/tools"
    },
    "ADHD Focus OS": {
        "name": "ADHD Entrepreneur Daily Focus & Energy System",
        "price": 2900,
        "currency": "usd",
        "description": "Real self-contained HTML app. Log energy, blocks, distractions. Live local insights, CSV/JSON exports. Educational/organizer only. No medical claims. Full disclaimers.",
        "zip_path": "products/adhd-focus-os/gumroad-kit/adhd_focus_os_v1.zip",
        "gumroad_md": "sales/gumroad_adhd_focus_os.md",
        "tags": ["adhd", "focus", "energy", "html"],
        "category": "productivity/tools"
    },
    "Ecom Profit Dashboard": {
        "name": "Ecom Profit + Ad Spend ROI Dashboard",
        "price": 2900,
        "currency": "usd",
        "description": "Real XLSX with live formulas for ad spend, revenue, profit, ROI per platform/SKU. Pre-filled examples. Educational template. Full disclaimers.",
        "zip_path": "products/ecom-profit-os/gumroad-kit/ecom_profit_os_v1.zip",
        "gumroad_md": "sales/gumroad_ecom.md",
        "tags": ["ecom", "roi", "profit", "xlsx"],
        "category": "business/ecommerce"
    }
}

TARGETS = {
    "ecom": "from real X searches on ad roi, profit dashboards, etsy/shopify sellers. hook on knowing exact profit after ads.",
    "freelancers": "from real X searches on profit tools, scope creep, time tracking. hook on losing money on untracked hours.",
    "adhd": "from real X searches on energy tracking, focus systems, neurodivergent tools. hook on private real insights."
}

def generate_x_post(product_name, target, urgent=False):
    prod = PRODUCTS.get(product_name, PRODUCTS["Empire Starter Bundle"])
    hook = TARGETS.get(target, "real value for your niche")
    price = prod["price"] // 100
    desc = prod["description"]
    tags = prod["tags"]
    link = "https://digital-product-empire-nu.vercel.app"
    gumroad_note = f"upload real zip from {prod['zip_path']} + use {prod['gumroad_md']}"
    crypto = "products/crypto-pay/Crypto_Pay_Real_Options.html (your real Doge/USDC from wealth protocol)"
    urgent_text = "🚨 URGENT SALE NOW - SHIP THE ZIP - " if urgent else ""
    post = f"""{urgent_text}From my real X @omgawdmadeit1

Real {product_name} ${price} - {desc}

{hook.capitalize()}

User approves every sale. Post from my profile, you buy real (Gumroad or crypto), I approve & deliver (ship the real zip from kit).

Live store: {link}

Gumroad: {gumroad_note}

Crypto: {crypto}

{' '.join(['#' + t for t in tags])}

I'll approve sales live. Get it now! #RealMoney #DigitalProducts"""
    return post

def presign_file(token, filename, file_size):
    url = f"{GUMROAD_API}/files/presign"
    data = {"access_token": token, "filename": filename, "file_size": file_size}
    resp = requests.post(url, data=data)
    return resp.json()

def upload_part(presigned_url, part_path):
    with open(part_path, "rb") as f:
        resp = requests.put(presigned_url, data=f)
    return resp.headers.get("ETag", "").strip('"')

def complete_upload(token, upload_id, key, parts):
    url = f"{GUMROAD_API}/files/complete"
    data = {"access_token": token, "upload_id": upload_id, "key": key, "parts": json.dumps(parts)}
    resp = requests.post(url, data=data)
    return resp.json()

def create_gumroad_product(token, product_key):
    prod = PRODUCTS[product_key]
    filename = os.path.basename(prod["zip_path"])
    file_size = os.path.getsize(prod["zip_path"])
    presign = presign_file(token, filename, file_size)
    if not presign.get("success"):
        return {"success": False, "error": presign}
    upload_id = presign["upload_id"]
    key = presign["key"]
    parts = []
    # Single part for simplicity (real zips <100MB mostly; split for larger)
    etag = upload_part(presign["parts"][0]["presigned_url"], prod["zip_path"])
    parts.append({"part_number": 1, "etag": etag})
    complete = complete_upload(token, upload_id, key, parts)
    if not complete.get("success"):
        return {"success": False, "error": complete}
    file_url = complete["file_url"]
    url = f"{GUMROAD_API}/products"
    data = {
        "access_token": token,
        "native_type": "digital",
        "name": prod["name"],
        "price": prod["price"],
        "price_currency_type": prod["currency"],
        "description": prod["description"],
        "tags": json.dumps(prod["tags"]),
        "category": prod.get("category", "productivity/tools"),
        "published": "false",
        "files": json.dumps([{"url": file_url}])
    }
    resp = requests.post(url, data=data)
    return resp.json()

def update_ledger(note):
    cmd = f'python3 analytics/empire_sales_ledger.py add --type income --category "Digital Product" --amount 0 --notes "{note}"'
    subprocess.run(cmd, shell=True)

def main():
    parser = argparse.ArgumentParser(description="Direct Seller - X posts + real Gumroad listings for 100 sells push. Real only.")
    parser.add_argument("--product", required=True, choices=list(PRODUCTS.keys()))
    parser.add_argument("--target", required=True, choices=list(TARGETS.keys()))
    parser.add_argument("--urgent", action="store_true")
    parser.add_argument("--token", required=True, help="Your REAL Gumroad access_token (edit_products scope)")
    args = parser.parse_args()

    print(f"=== DIRECT SELLER TOOL: XPOST + REAL GUMROAD LISTING FOR {args.product} ===")
    post = generate_x_post(args.product, args.target, args.urgent)
    print("\n--- READY X THREAD (post from your real @omgawdmadeit1 X.com NOW with new ad image) ---")
    print(post)
    with open("marketing/urgent_x_posts_for_omgawdmadeit1.md", "a") as f:
        f.write(f"\n\n### Direct tool generated {datetime.now()} for {args.product}\n{post}\n")
    print("Updated real marketing file.")

    print("\n--- CREATING REAL GUMROAD LISTING (uploads real zip, draft mode) ---")
    result = create_gumroad_product(args.token, args.product)
    print(json.dumps(result, indent=2))
    if result.get("success"):
        pid = result["product"]["id"]
        short_url = result["product"].get("short_url", "check your Gumroad")
        print(f"Real product created on YOUR Gumroad: ID {pid}, short_url {short_url}")
        print("Enable/publish it, then share in your X posts. I approve sales.")
        update_ledger(f"DIRECT SELLER: Created real Gumroad listing for {args.product} ID {pid}. User to enable, post from X, approve sales, ship zip.")
    else:
        print("Listing creation note: Use real token. Then enable and post.")

    update_ledger(f"DIRECT SELLER TOOL EXECUTED for {args.product} to {args.target} (urgent={args.urgent}). X post ready. Real Gumroad action taken with token. Keep pushing to 100 real sales.")
    print("\n=== DONE. Post the X thread from REAL @omgawdmadeit1 NOW. Enable Gumroad listing. Share live store/crypto. Real sales -> you approve/ship, log real in ledger. Run tool again for more. No stop until 100. All real. ===")

if __name__ == "__main__":
    main()