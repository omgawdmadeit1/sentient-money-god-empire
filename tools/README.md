# Empire Tools for Marketing and Selling NOW

## empire_marketer.py
Real CLI to generate targeted X posts, ad prompts, update marketing files, log to ledger, push GitHub, redeploy store.

Usage (from repo root):
python3 tools/empire_marketer.py --product "Empire Starter Bundle" --target "ecom" --urgent

Run from your real machine with the repo cloned. It outputs ready posts for your @omgawdmadeit1 X. Post them to drive sales. Attach generated ads.

## gumroad_uploader.py
Real tool using Gumroad API (as per the provided docs) to list, create, upload real zips, enable products on your real Gumroad.

Requires real access_token (get from your Gumroad account OAuth, edit_products scope).

Usage:
python3 tools/gumroad_uploader.py --token YOUR_REAL_GUMROAD_TOKEN --action create --product "Empire Starter Bundle"

It will:
- Upload the real zip via presign/complete/attach.
- Create the product as draft with correct name, price, description from sales/ files, tags, etc.
- Return product ID and short_url.
- Log to ledger.

Then:
gumroad products enable <ID> or use --action enable

Once live on Gumroad, update the live store with the real short_url (edit store/index.html replace placeholders, commit, redeploy).

For crypto: Use the crypto-pay page with your real wallets.

All real. User posts from X, buyers pay real, you approve sales, log real income.

Run these tools now to get products on Gumroad and posts ready. Sale can happen immediately after you post and list.

## voice_empire_command_v1.py
Grok Voice Empire Command v1 - Natural language / simulated voice CLI for empire control.

Usage (from repo root):
python3 tools/voice_empire_command_v1.py

Then speak/type commands like:
- "show empire status"
- "run marketer for bundle"
- "add ledger entry 29 for cleveland ga budget sale"
- "daily max"
- "commit changes"
- "help"
- "exit"

It integrates directly with empire_sales_ledger.py and empire_marketer.py. v1 parser is rule-based; future versions can add real mic input (speech_recognition) + smarter Grok NLP.

## Quick Start for Sale Now
1. cd to repo (e.g. /home/joseph/digital-product-empire or your clone path)
2. Run marketer for posts.
3. Post from real X @omgawdmadeit1 with links to live store.
4. Run uploader with your real Gumroad token to create products (uploads zips).
5. Enable on Gumroad (or via tool).
6. Update store with real Gumroad links if wanted.
7. Buyers buy -> you approve -> log in ledger.
8. Use voice command v1 for hands-free daily max control.

No sims. Real tools for real sells. Get it now!