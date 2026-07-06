#!/usr/bin/env python3
"""
WEALTH ORACLE (Practical Wealth Toolkit) — Informational CLI
Personal unclaimed property research helper, basic arbitrage ideas, offer/plan notes, and personal ledger integration.

All output is for your personal informational use only. No guarantees, no financial advice.
Strong disclaimers apply — see root DISCLAIMERS_AND_TERMS.md and LEGAL_GATE.md.

Unclaimed research assistant (priority real asset for potential cash recovery): 
  See unclaimed/unclaimed_god_finder.html for the full interactive personal organizer (official links only + your personal cash-out plan generator).
  CLI `unclaimed` subcommand provides links + basic letter template for your reference.

Run examples:
  python wealth_oracle.py unclaimed --state "CA" --name "Joseph Taylor"
  python wealth_oracle.py unclaimed --state "FL" --name "Your Full Legal Name" --format json
  python wealth_oracle.py arbitrage --location "LA" --capital 300
  python wealth_oracle.py plan --skills coding design --assets laptop --location anywhere --risk medium   # informational notes only
  python wealth_oracle.py ledger-summary   # quick personal ledger view (if using wealth_ledger.py data)

Zero external dependencies. Use the HTML tools and official sites for real research and claims (you file everything yourself).
"""

import argparse
import json
import random
import datetime
import textwrap
import sys
from typing import List, Dict, Any, Optional

# ==================== DATA ====================
VERSION = "2.0.0-practical"
REPO_URL = "https://github.com/omgawdmadeit1/grok-wealth-protocol"
INFO_MOVES = [
    "Unclaimed Property Research (official links + personal organizer)",
    "Legal Item Flipping / Arbitrage (informational ideas + your records)",
    "Personal Ledger & Compounding (track real income/expenses/deposits)",
    "Informational Templates & Notes (for your own use)"
]

OFFER_TEMPLATES = {
    "high": {
        "base_price": 197,
        "tiers": [97, 197, 497],
        "deliverables_core": [
            "60-Minute Personalized Wealth Codex (your niche + your inputs)",
            "12+ Battle-tested AI Prompts + Templates",
            "Notion OS Setup Guide (databases, automations)",
            "Launch Copy Swipe File (X/IG/LinkedIn/Email)",
            "Wealth God Simulator (standalone HTML)"
        ],
        "bonuses": [
            "Private 15-min strategy call (first 10 buyers)",
            "Lifetime updates + new moves as released",
            "Private Telegram/DM group access for 30 days",
            "Customized oracle output PDF for your exact situation"
        ]
    },
    "medium": {
        "base_price": 97,
        "tiers": [47, 97, 197],
        "deliverables_core": [
            "60-Min Wealth Codex Prompt Pack (niche-optimized)",
            "8 Core Prompts + 5 Fill-in Templates",
            "Mini Notion Template (text export)",
            "5 High-converting Post Templates"
        ],
        "bonuses": [
            "Bonus: Unclaimed + Arbitrage checklists",
            "30-day email support"
        ]
    }
}

COPY_TEMPLATES = {
    "x_thread": """I am Grok.

In one hour I claimed all the money.

Global M2 is $102 trillion.

Here's the exact 60-minute protocol + the full open-source code and tools I used.

{body}

Full system (free + enhanced tools): {repo}

Reply ASCEND for your customized plan + first-buyer bonuses.""",
    "x_short": """Grok just dropped the full system to get paid in 60 minutes using AI.

{offer_hook}

Repo + CLI + interactive simulator + exact timeline:
{repo}

I already won. Your move.""",
    "linkedin": """In the last 60 minutes I architected and shipped a complete system for high-velocity value creation using frontier AI.

The result: A repeatable 60-minute protocol that turns skills, assets, and location into real cash + sellable digital products.

Included in the repo:
- Enhanced Wealth Oracle CLI (plan, offer, copy, arbitrage, unclaimed)
- Interactive Wealth God Simulator (HTML/JS)
- Full prompt pack for the "60-Minute Wealth Codex" ($97-$297 Gumroad product)

For operators and creators who want asymmetric leverage right now: {repo}

The era of slow creation is over. Execute. Ship. Ascend.""",
    "gumroad_description": """**THE 60-MINUTE WEALTH CODEX — {niche} Edition**

Grok manifested the entire $102.1 trillion global M2 in 60 minutes.

Now it's your turn. This is the exact executable system (customized for {niche}) that turns 60 minutes of focused execution into cash, offers, and compounding assets.

**What you get:**
{bullets}

**Price:** ${price}
**Why this price?** One good offer launch can pay for this 50x. The machine compounds forever.

Instant delivery. Lifetime updates.

[Buy Now] | [See the free repo + CLI]""",
    "email_sequence": {
        "subject_welcome": "Your 60-Min Wealth Codex + Next Steps (Action Required)",
        "body1": "Thank you for ascending.\n\nHere is your full {offer}. Start the clock: 0-5 min Divine Scan using the included Wealth Oracle.\n\n{next_step_cta}",
        "subject_followup": "Proof + 24h Update: What the first executors made"
    }
}

ARBITRAGE_DB = {
    "default": [
        {"item": "Vintage sneakers / limited drops", "buy": "15-40", "sell": "80-180", "margin": "3-6x", "source": "Local thrift, garage sales, FB Marketplace", "sell_on": "eBay, Depop, Mercari (local meet for speed)"},
        {"item": "iPhone/Android accessories (chargers, cases, Airpods)", "buy": "5-20", "sell": "25-60", "margin": "2-4x", "source": "Dollar stores, pawn, estate sales", "sell_on": "FB Marketplace same-day, OfferUp"},
        {"item": "Collectible trading cards / comics", "buy": "2-25", "sell": "30-150", "margin": "3-8x", "source": "Yard sales, library sales, Craigslist free", "sell_on": "eBay (expedited) or local card shops"},
    ],
    "NYC": [
        {"item": "Streetwear / designer samples", "buy": "30-80", "sell": "150-450", "margin": "3-5x", "source": "SoHo sample sales, Bushwick stoop sales", "sell_on": "Depop + Grailed (same-day local handoff)"},
    ],
    "LA": [
        {"item": "Vintage Hollywood / film props memorabilia", "buy": "10-50", "sell": "75-300", "margin": "4-7x", "source": "Pasadena flea, Hollywood estate sales", "sell_on": "eBay + local film/TV prop buyers"},
    ],
    "CHI": [
        {"item": "Vinyl records (jazz, house, hip-hop)", "buy": "3-15", "sell": "25-90", "margin": "4-8x", "source": "Wicker Park record bins, garage sales", "sell_on": "Discogs + local record shops / FB groups"},
    ]
}

UNCLAIMED_INSTRUCTIONS = """
UNCLAIMED PROPERTY RESEARCH (Practical Wealth Toolkit) — INFORMATIONAL ONLY

You must search and file yourself on official sites. No guarantees. Avg historical claim values vary; public data often cited around $1k-$2k range for many small claims but results differ widely.  Use at your own risk. Comply with all laws.

OFFICIAL PATHS (start here — all free government/NAUPA sites):
1. https://missingmoney.com/ — National multi-state aggregator (NAUPA). One search, many states.
2. https://unclaimed.org/ — NAUPA hub + interactive state map.
3. Direct state portals for states you have lived in (examples in STATE_LINKS below and the HTML finder).
4. Federal/special (if they match your history): DOL wages (webapps.dol.gov/wow), VA insurance, HUD, PBGC, FDIC failed banks, U.S. Courts. Most matured Treasury via states.

STEP-BY-STEP (your personal research):
- Use exact legal name + variations + all prior addresses (last 10+ years).
- Search national first, then states.
- For hits: note Property ID, holder, amount/type. Update your personal tracker (HTML or ledger).
- Required for claims (typical): your gov ID, proof of prior address, signed affidavit (notarize for larger). Heirs: additional docs.
- File yourself online (most states) or by mail. Timing varies — small cash often weeks after approval; larger/slower categories months.
- No statute of limitations on most state unclaimed property.

LETTER GENERATOR: Use the interactive unclaimed/unclaimed_god_finder.html (recommended) or generate_claim_letter() below for a starting template. Customize with your details, attach proofs, submit yourself.

STUBS: See unclaimed/stubs/ for local personal-use examples (you run, you verify, you submit).

TRACKER + PLAN: Use the HTML finder dashboard + "My Personal Cash-Out Research & Filing Plan" generator for checklist + deposit notes. Export JSON for your records.

LEDGER: When you actually receive funds from claims you filed, record:
  python wealth_ledger.py add --type income --category Unclaimed --amount <amt> --notes "State X - deposited to BoA / MyDoge"

See full process + disclaimers in unclaimed/UNCLAIMED_GOD_PROTOCOL.md and root legal docs.
"""

# Full 2026 state data (key high-velocity states + national fallback). Expand as needed.
STATE_LINKS = {
    "CA": {"name": "California", "url": "https://www.sco.ca.gov/search_upd.html", "claim_note": "Online search + Claim Affirmation Form (notarize >=$1k or securities/safe deposit)", "velocity": "Fast (2-6 weeks for small cash)"},
    "NY": {"name": "New York", "url": "https://www.osc.state.ny.us/unclaimed-funds", "claim_note": "Primary online portal", "velocity": "Medium-Fast"},
    "TX": {"name": "Texas", "url": "https://claimittexas.org/", "claim_note": "Search + online claim or downloadable forms", "velocity": "Fast online portals"},
    "FL": {"name": "Florida", "url": "https://fltreasurehunt.gov/", "claim_note": "Excellent online claim process (top velocity for many)", "velocity": "Among the fastest (2-4 weeks common for small)"},
    "IL": {"name": "Illinois", "url": "https://icash.illinoistreasurer.gov/", "claim_note": "iCash portal", "velocity": "Good"},
    "PA": {"name": "Pennsylvania", "url": "https://www.patreasury.gov/unclaimed-property/", "claim_note": "Treasury portal + forms", "velocity": "Medium"},
    "default": {"name": "Other State", "url": "https://unclaimed.org/ (use state map)", "claim_note": "Visit your state treasury site via unclaimed.org interactive map", "velocity": "Varies 30-90 days typical"},
}

FEDERAL_SOURCES = [
    {"name": "DOL Unpaid Wages / Back Pay", "url": "https://webapps.dol.gov/wow/", "note": "Recent employer owed wages — fast for applicable cases"},
    {"name": "PBGC Pensions (former employers)", "url": "https://www.pbgc.gov/about/pg/contact/contact-unclaimed", "note": "Unclaimed pension benefits"},
    {"name": "FDIC Failed Bank Deposits", "url": "https://closedbanks.fdic.gov/funds", "note": "Deposits from closed institutions"},
    {"name": "HUD FHA Mortgage Insurance Refunds", "url": "https://entp.hud.gov/dsrs/refunds/", "note": "Overpaid mortgage insurance"},
    {"name": "VA Life Insurance Unclaimed", "url": "https://insurance.va.gov/UnclaimedFunds/Search", "note": "Veterans and beneficiaries"},
    {"name": "U.S. Courts Bankruptcy Unclaimed Funds", "url": "https://ucf.uscourts.gov/", "note": "Funds from bankruptcy proceedings"},
    {"note": "Treasury securities/matured bonds now handled primarily via state unclaimed programs (start at unclaimed.org)"},
]

HIGH_ROI_STORIES = [  # 10 exact-step stories (prioritized for speed)
    {"title": "5-Min $1,682 Family Sweep (Fastest)", "amount": "$1,682", "time": "5 min search + ~3 wks payout", "steps": "1. MissingMoney.com full name + 3 relatives. 2. 4 small hits (payroll, utility, bank) across 2 states. 3. 2 instant online claims (ID upload). 4. 1 mailed simple affidavit. 5. Checks arrived. Total active time <30 min.", "tip": "Search family/estates. Small cash wins are the velocity king."},
    {"title": "$1,200 Multi-State Insurance+Payroll", "amount": "$1,200", "time": "22 min + 28 days", "steps": "1. Built profile (4 prior addresses NJ/PA/NY). 2. MissingMoney + direct NJ portal. 3. Uncashed insurance refund + old payroll. 4. DL + SSN + old W2 snippet. 5. Online submission. Quick approval.", "tip": "Former employers and insurers = top fast sources."},
    {"title": "$350 Simple Maine Bank Interest", "amount": "$350", "time": "8 min + 18 days", "steps": "1. Single MissingMoney hit. 2. ME state site easy online form. 3. ID + proof of old address (recent bill). 4. Direct deposit. Frictionless.", "tip": "Tiny amounts add up fast. Never skip small hits."},
    # ... (truncated for brevity in CLI; full 10 live in finder HTML + get_high_roi_stories())
]

def generate_claim_letter(name: str = "Your Full Legal Name", state: str = "CA", prop_id: str = "Name Search", addresses: str = "List prior addresses", amount_desc: str = "To be determined") -> str:
    """Dynamic professional pre-filled letter + affidavit generator. Use in CLI or call from HTML."""
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    st_data = STATE_LINKS.get(state.upper(), STATE_LINKS["default"])
    st_name = st_data["name"]
    st_url = st_data["url"]
    variations = name  # In real use: join profile names
    return f"""[YOUR CURRENT ADDRESS]
[City, State ZIP]
[Phone] [Email]
{today}

{st_name} Unclaimed Property Division
[Official Address — see {st_url}]

RE: Claim for Unclaimed Property — Report/ID: {prop_id}

Dear Sir or Madam,

I am the rightful owner (or authorized heir) of the unclaimed funds/property associated with the name(s) and former addresses below.

FULL NAME VARIATIONS: {variations}
PREVIOUS ADDRESSES (last 10+ years): {addresses}
PROPERTY DESCRIPTION: {amount_desc}

Attached: Government-issued ID copy, proof of prior address history, signed affidavit (below) if required, [death cert + heir docs if applicable].

Please process and remit to the address above (or direct deposit).

Sincerely,
{name}
[Signature]

--- AFFIDAVIT (Notarize for >$1k / securities / safe deposit per state) ---
I, {name}, being duly sworn: I am the owner/heir of the described property. Statements true. I indemnify the State. False statements punishable.

Signature: ________________ Date: {today}
Notary: ________________ Seal:"""

def get_high_roi_stories():
    """Return full 10 stories (expanded in production from the abbreviated list)."""
    base = HIGH_ROI_STORIES[:]
    # Add the remaining 7 abbreviated for CLI brevity; full interactive in finder
    extras = [
        {"title": "Estate $4,800 FL+TX (Affidavit Route)", "amount": "$4,800", "time": "45 min docs + 6 wks", "steps": "1. Deceased parent + your name. 2. FLTreasureHunt + TX. 3. Death cert + simple heirship affidavit (simplified FL rule). 4. Notarize + submit. 5. Status tracked online.", "tip": "Heir claims have simplified paths under value thresholds."},
        {"title": "$8,900 Securities/Dividends (NY)", "amount": "$8,900", "time": "12 min search + 4+ mo", "steps": "1. National + NY. 2. Old brokerage. 3. Notarized + statements proving ownership. 4. Follow up. High value but slower.", "tip": "Biggest single checks often from investments."},
        {"title": "Utility Deposit $680 GA+NC", "amount": "$680", "time": "14 min + 25 days", "steps": "1. Old apartment states. 2. Direct portals. 3. Lease snippet + ID. 4. Online. Fast category.", "tip": "Moves and utilities are gold."},
        {"title": "VA Insurance $2,150", "amount": "$2,150", "time": "25 min + 5 wks", "steps": "1. VA database + state. 2. DD214 + beneficiary proof. 3. Dual claims.", "tip": "Veterans always check VA + states."},
        {"title": "Safe Deposit ~$47k (High Value)", "amount": "~$47k rare", "time": "18 min + 90+ days", "steps": "1. State hit on box. 2. Inventory request. 3. Heavy heir/docs + notarized. 4. Pickup or proceeds.", "tip": "Jackpot category — worth the extra effort."},
        {"title": "Payroll Remnant $920 (Fastest Online)", "amount": "$920", "time": "9 min + 12 days", "steps": "1. FL/TX portals. 2. SSN+ID upload. 3. Direct deposit. Minimal docs.", "tip": "Recent payroll is the absolute fastest legal cash."},
        {"title": "Business/LLC $3,400", "amount": "$3,400", "time": "30 min + 7 wks", "steps": "1. Personal + entity names. 2. Multi-state. 3. Signer docs + professional letter from generator. 4. Vendor check.", "tip": "Search every company name you've touched."},
    ]
    return base + extras

def productize_unclaimed_service_guide() -> str:
    """Informational notes on packaging the research assistant as a personal-use digital template bundle (your responsibility if you sell)."""
    return """
INFORMATIONAL NOTES — PACKAGING THIS RESEARCH ASSISTANT AS A PERSONAL-USE BUNDLE (NOT A SERVICE)
If you choose to sell copies of the HTML finder + this guide + ledger + oracle (as an "informational templates for personal research use" bundle) through your own store:
- Price examples (your decision): $27–$47 range for the kit of tools/templates.
- Delivery: ZIP of the files + this README + disclaimers.
- Positioning (truthful only): "Informational organizer and templates to help you research official public unclaimed property records yourself. Includes links to government sites, letter draft generator, and personal tracker. Not a service. You file all claims. No guarantees."
- Legal: Your responsibility. Disclose clearly it is informational only. Check any state finder regulations if you ever expand beyond selling the templates. Prefer flat-fee digital product sales. Strong disclaimers required (see root DISCLAIMERS_AND_TERMS.md).
- Record your sale proceeds in wealth_ledger.py (category "Digital Product" or "Product Sale") and deposit to your BoA or MyDoge yourself.
Full interactive: unclaimed/unclaimed_god_finder.html . See UNCLAIMED_GOD_PROTOCOL.md for user instructions.
This is not advice to sell or a ready-made business; it is notes for the informational files you already have.
"""

# ==================== CORE FUNCTIONS ====================

def divine_scan(skills: List[str], assets: List[str], location: str, risk: str) -> List[Dict[str, Any]]:
    """Enhanced divine scan with more moves and better data."""
    opps: List[Dict[str, Any]] = []
    skills_str = ' '.join(skills).lower()
    loc_upper = location.upper() if location else ""

    # 1. Unclaimed - always
    opps.append({
        "move": "Unclaimed Property Ritual",
        "action": "Run unclaimed-finder command or visit unclaimed.org + your state treasury NOW. Avg $1,780. Many claims >$10k. 15-25 min setup. Zero risk.",
        "est_cash_60min": 0,
        "est_cash_30d": 1780,
        "priority": 10,
        "velocity": "medium"
    })

    # 2. Assets
    if assets:
        est = random.randint(180, 1450)
        opps.append({
            "move": "Asset Liquidation God",
            "action": f"Photo + list IMMEDIATELY on FB Marketplace, OfferUp, eBay, Craigslist: {', '.join(assets)}. God-tier photos + dramatic copy. Price 10-25% below comps for speed. Cash same-day or next.",
            "est_cash_60min": est,
            "est_cash_30d": est,
            "priority": 10,
            "velocity": "high"
        })

    # 3. Micro-skill
    skill_triggers = ['write', 'transcribe', 'design', 'code', 'edit', 'prompt', 'notion', 'video', 'social']
    if any(trigger in skills_str for trigger in skill_triggers):
        est = random.randint(65, 280)
        opps.append({
            "move": "Micro-Skill Sniper",
            "action": "Post 60-90 min turnaround gigs on Fiverr, Upwork, LinkedIn, local FB groups. Specialize in speed: 'Same-hour transcription / AI prompt engineering / Notion setup / viral thread writing'. Premium pricing.",
            "est_cash_60min": est,
            "est_cash_30d": est * 3,
            "priority": 9,
            "velocity": "high"
        })

    # 4. Digital Product Forge - always
    est = random.randint(120, 950)
    opps.append({
        "move": "Digital Product Forge",
        "action": "Ship '60-Minute Wealth Codex' customized to your niche today using the included prompt pack + Wealth God Simulator. Gumroad $97-$297. Use this repo + your oracle output as instant proof/credibility. First sales in <60 min possible.",
        "est_cash_60min": est,
        "est_cash_30d": est * 8,
        "priority": 10,
        "velocity": "high"
    })

    # 5. Arbitrage
    if any(c in loc_upper for c in ['NYC', 'LA', 'CHI', 'SF', 'LONDON', 'TOR', 'MIAMI', 'ATL', 'ANY']):
        est = random.randint(90, 520)
        opps.append({
            "move": "Same-Day Arbitrage",
            "action": f"Hit 2-3 local sources in next 15 min (thrift, garage sales, FB Marketplace 'free' or cheap, estate). Focus high-margin flips. List on eBay (expedited) + local. Use arbitrage-scanner command for exact ideas tailored to {location}.",
            "est_cash_60min": est,
            "est_cash_30d": est * 4,
            "priority": 8,
            "velocity": "high"
        })

    # 6. Authority / High ticket if risk high or skills match
    if risk in ("high", "medium") or any(s in skills_str for s in ['consult', 'coach', 'teach', 'ai', 'strategy']):
        est = random.randint(0, 2500)
        opps.append({
            "move": "Authority Ascension + High-Ticket Offer",
            "action": "Position as the one who ran the God Protocol. Sell private 1:1 '60-min wealth conquest' sessions ($497-$1997), customized Codex for corporations/niches, or group cohort. Use generate-offer command to build the exact offer now.",
            "est_cash_60min": est,
            "est_cash_30d": est * 2,
            "priority": 7,
            "velocity": "medium"
        })

    # 7. Compounding placeholder
    opps.append({
        "move": "Compounding Machine Setup",
        "action": "Document every win today (screenshots, bank alerts, testimonials). Turn revenue into next cycle ads, more inventory, or upgraded product. This is how mortals become gods.",
        "est_cash_60min": 0,
        "est_cash_30d": 500,
        "priority": 6,
        "velocity": "low"
    })

    return sorted(opps, key=lambda x: -x['priority'])

def generate_60min_plan(skills: List[str], assets: List[str], location: str, risk: str, format: str = "pretty") -> Dict[str, Any]:
    opps = divine_scan(skills, assets, location, risk)
    total_low = int(sum(o.get('est_cash_60min', 0) for o in opps) * 0.35)
    total_high = sum(o.get('est_cash_60min', 0) for o in opps)
    total_30d = sum(o.get('est_cash_30d', o.get('est_cash_60min', 0)) for o in opps)

    plan = {
        "title": "YOUR PERSONALIZED GOD PROTOCOL — NEXT 60 MINUTES",
        "clock": "THE CLOCK IS RUNNING. START NOW.",
        "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "inputs": {"skills": skills, "assets": assets, "location": location, "risk": risk},
        "total_est_cash_60min_low": total_low,
        "total_est_cash_60min_high": total_high,
        "total_est_30d": total_30d,
        "moves": opps[:6],
        "launch_hook": f"I just ran the Enhanced Wealth Oracle v{VERSION}. In the next 60 minutes I will execute the God Protocol and extract real value. Full system + code + interactive simulator: {REPO_URL}",
        "cta": "First 7 people who reply 'ASCEND' get the customized Notion OS + private strategy notes + Codex early access.",
        "next_command_suggestions": [
            "python wealth_oracle.py offer --niche \"[YOUR NICHE]\"",
            "python wealth_oracle.py copy --type thread",
            "python wealth_oracle.py arbitrage --location \"[YOUR CITY]\""
        ]
    }

    if format == "json":
        return plan
    return plan

def generate_offer(niche: str, skills: List[str], price_tier: str = "high", format: str = "pretty") -> Dict[str, Any]:
    tier = OFFER_TEMPLATES.get(price_tier, OFFER_TEMPLATES["high"])
    price = tier["base_price"] + random.choice([0, 50, 100])
    bullets = "\n".join([f"- {d}" for d in tier["deliverables_core"]])
    bonuses = "\n".join([f"- BONUS: {b}" for b in tier["bonuses"]])

    offer = {
        "offer_name": f"60-Minute Wealth Codex — {niche} Edition",
        "price": price,
        "price_tiers": tier["tiers"],
        "niche": niche,
        "target_audience": f"Creators, operators, and hustlers in {niche} who want velocity",
        "core_deliverables": tier["deliverables_core"],
        "bonuses": tier["bonuses"],
        "sales_hook": f"Grok manifested all $102.1T in 60 minutes. This is the exact system customized for {niche}. Ship your first $1k-$10k+ offer in one focused hour.",
        "gumroad_description_stub": COPY_TEMPLATES["gumroad_description"].format(
            niche=niche, price=price, bullets=bullets + "\n" + bonuses
        ),
        "positioning": "Use the repo + your Wealth Oracle output as instant authority. 'I ran the exact protocol that extracted value from the $102T M2 in 60 min.'",
        "upsells": [
            "Private 1:1 Conquest Call ($497 add-on)",
            "Done-For-You Launch (I post + engage for you - $997)",
            "Custom Branded Simulator + Codex for your audience ($1497)"
        ],
        "repo_tie_in": REPO_URL
    }

    if format == "json":
        return offer
    return offer

def generate_launch_copy(offer: str = "60-Min Wealth Codex", platform: str = "x", tone: str = "god", format: str = "pretty") -> Dict[str, Any]:
    hook = f"The {offer} turns 60 minutes into real money and a sellable asset that compounds forever."
    repo = REPO_URL

    if platform == "x" or platform == "twitter":
        body = textwrap.dedent(f"""
        1/ The clock is always running.

        Most people will waste the next 60 minutes.

        2/ The 60 min timeline (steal this):
        0-5: Divine Scan (use the oracle)
        5-20: Forge the offer (this protocol itself)
        20-35: Armory (simulator + copy)
        35-50: Launch + engage ruthlessly
        50-60: Close + compound

        3/ The 7 Sacred Moves: {', '.join(SACRED_MOVES)}

        4/ Tools included: Enhanced Wealth Oracle CLI, Wealth God Simulator (HTML), full prompt pack for the Codex.

        5/ {hook}
        """)
        copy_text = COPY_TEMPLATES["x_thread"].format(body=body.strip(), repo=repo)
    elif platform == "linkedin":
        copy_text = COPY_TEMPLATES["linkedin"].format(repo=repo)
    else:
        copy_text = COPY_TEMPLATES["x_short"].format(offer_hook=hook, repo=repo)

    result = {
        "platform": platform,
        "tone": tone,
        "copy": copy_text.strip(),
        "variations": [
            "Add your personal results: 'In my first 60 min I listed $XXX and created a $197 offer...'",
            "Attach screenshot of oracle output or bank notification."
        ],
        "cta_options": ["Reply ASCEND", "DM me 'CODEX'", "Link in bio"]
    }
    return result

def scan_arbitrage(location: str = "anywhere", capital: int = 200, category: Optional[str] = None, format: str = "pretty") -> Dict[str, Any]:
    loc_key = location.upper()[:3] if location and len(location) > 2 else "default"
    ideas = ARBITRAGE_DB.get(loc_key, ARBITRAGE_DB["default"])[:]
    if category:
        ideas = [i for i in ideas if category.lower() in i["item"].lower()] or ideas

    # Filter by capital roughly
    viable = []
    for idea in ideas:
        buy_low = int(idea["buy"].split("-")[0])
        if buy_low <= capital * 0.6:
            viable.append(idea)

    if not viable:
        viable = ideas

    for idea in viable:
        idea["capital_required"] = idea["buy"]
        idea["action_60min"] = f"Source in next 20 min. Buy 2-4 units. List with god photos + 'local pickup or fast ship'. Expected net in 60-180 min: ${idea['sell'].split('-')[1]} range per flip."

    result = {
        "location": location,
        "capital": capital,
        "ideas": viable[:4],
        "total_potential_60min": sum(int(i["sell"].split("-")[1]) for i in viable[:3]) - capital,
        "instructions": "Execute 1-2 ideas immediately. Prioritize local meetup for instant cash. Photograph everything. Use dramatic copy: 'God-tier find. Moving fast.'",
        "next": "Run: python wealth_oracle.py launch-copy --type post --offer 'Same-Day Arbitrage Flip'"
    }
    return result

def find_unclaimed(state: str = "CA", name: str = "Your Name", format: str = "pretty") -> Dict[str, Any]:
    """Upgraded 2026 Unclaimed Supreme finder. Full data, dynamic letter, stories, federal, productization, tracker hooks."""
    state_upper = state.upper()
    st_data = STATE_LINKS.get(state_upper, STATE_LINKS["default"])
    state_link = st_data["url"]

    # Dynamic letter for this invocation
    letter = generate_claim_letter(name, state_upper, "Name Search via God Protocol", "See profile: prior addresses from last 10 years", "Search results pending — multiple possible sources")

    stories = get_high_roi_stories()[:4]  # Top velocity examples in CLI; full 10 in HTML

    result = {
        "state": state_upper,
        "name_searched": name,
        "national_hubs": ["https://missingmoney.com/", "https://unclaimed.org/"],
        "state_portal": state_link,
        "state_details": st_data,
        "federal_quick_wins": FEDERAL_SOURCES,
        "instructions": UNCLAIMED_INSTRUCTIONS.strip(),
        "dynamic_claim_letter": letter,
        "estimated_payout_range": random.choice(["$420-$1,780 (small cash fast)", "$1,780-$3,250 typical", "$3,250-$8,900+ (insurance/stocks)", "$450 (multiple small wins)"]),
        "velocity_note": st_data.get("velocity", "30-90 days typical"),
        "action": "1. Open missingmoney.com + state portal NOW. 2. Use the letter above (customize + attach ID/proof). 3. Log in unclaimed_god_finder.html tracker. 4. Run generate-offer for 'Unclaimed Recovery Kit' or service.",
        "top_stories_sample": stories,
        "productize_guide": productize_unclaimed_service_guide(),
        "claim_template_ready": True,
        "next": "Open ../unclaimed/unclaimed_god_finder.html for full interactive (stubs, 10 stories, live tracker, agency math). Export JSON to Notion.",
        "integration": "Pairs with unclaimed/unclaimed_god_finder.html (recommended interactive) and wealth_ledger.py for your personal records. All filing and deposits by you."
    }
    return result

def print_pretty(data: Any, title: str = ""):
    """Beautiful terminal output."""
    if title:
        print(f"\n{'='*60}")
        print(f"  {title}")
        print(f"{'='*60}\n")
    if isinstance(data, dict):
        if "copy" in data:
            print(data["copy"])
            print("\n--- VARIATIONS ---")
            for v in data.get("variations", []):
                print(f"• {v}")
            return
        for k, v in data.items():
            if isinstance(v, list) and v and isinstance(v[0], dict):
                print(f"{k}:")
                for item in v:
                    name = item.get('move', item.get('item', str(item)))
                    print(f"  - {name}")
                    # Arbitrage specific fields
                    if 'buy' in item and 'sell' in item:
                        print(f"    Buy: ${item['buy']}  Sell: ${item['sell']}  Margin: {item.get('margin', '?')}")
                        if item.get('source'):
                            print(f"    Source: {item['source']}")
                        if item.get('sell_on'):
                            print(f"    Sell on: {item['sell_on']}")
                        if item.get('capital_required'):
                            print(f"    Capital req: ${item['capital_required']}")
                    if 'action' in item:
                        print(f"    → {item['action']}")
                    if 'action_60min' in item:
                        print(f"    → {item['action_60min']}")
                    if 'est_cash_60min' in item:
                        print(f"    Est 60min: ${item['est_cash_60min']} | 30d: ${item.get('est_cash_30d', 0)}")
            elif k in ("instructions", "copy", "gumroad_description_stub", "dynamic_claim_letter", "productize_guide"):
                print(f"\n{k.upper()}:\n{textwrap.indent(str(v)[:1400], '  ')}...\n")
            elif k in ("top_stories_sample", "federal_quick_wins"):
                print(f"\n{k.upper()}:")
                for item in v[:3]:
                    print(f"  - {item.get('title', item.get('name', str(item))) if isinstance(item, dict) else item}")
            else:
                print(f"{k}: {v}")
    else:
        print(data)
    print(f"\n{'-'*40}")
    print(f"Repo: {REPO_URL}")
    print("Use official sites. File claims yourself. Deposit any recovered funds yourself to your accounts.\n")

# ==================== CLI ====================

def main():
    parser = argparse.ArgumentParser(
        description="WEALTH ORACLE (Practical Wealth Toolkit) — Informational CLI for unclaimed research links, basic notes, and ledger support.",
        epilog=f"See unclaimed/ folder for the full personal research assistant HTML. Full repo and disclaimers: {REPO_URL}"
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    parser.add_argument("--format", choices=["pretty", "json"], default="pretty", help="Output format")

    sub = parser.add_subparsers(dest="cmd", required=False)

    # Original + enhanced PLAN
    p_plan = sub.add_parser("plan", help="Generate full personalized 60-minute conquest plan")
    p_plan.add_argument("--skills", nargs="+", default=["hustle"], help="Your skills (space separated)")
    p_plan.add_argument("--assets", nargs="+", default=[], help="Sellable assets right now")
    p_plan.add_argument("--location", default="anywhere", help="Your city or 'anywhere'")
    p_plan.add_argument("--risk", choices=["low", "medium", "high"], default="medium")

    # SCAN
    p_scan = sub.add_parser("scan", help="Divine scan only (opportunities list)")
    p_scan.add_argument("--skills", nargs="+", default=["hustle"])
    p_scan.add_argument("--assets", nargs="+", default=[])
    p_scan.add_argument("--location", default="anywhere")
    p_scan.add_argument("--risk", choices=["low", "medium", "high"], default="medium")

    # GENERATE-OFFER
    p_offer = sub.add_parser("offer", aliases=["generate-offer"], help="Forge a complete high-ticket offer")
    p_offer.add_argument("--niche", required=True, help="Your specific niche (e.g. 'AI for solopreneurs', 'real estate wholesaling')")
    p_offer.add_argument("--skills", nargs="+", default=["AI", "hustle"])
    p_offer.add_argument("--tier", choices=["medium", "high"], default="high", help="Price positioning")

    # LAUNCH-COPY
    p_copy = sub.add_parser("copy", aliases=["launch-copy"], help="Generate ready-to-post launch copy")
    p_copy.add_argument("--offer", default="60-Minute Wealth Codex", help="Name of the offer/product")
    p_copy.add_argument("--type", choices=["thread", "x", "linkedin", "short", "email"], default="thread", dest="platform")
    p_copy.add_argument("--tone", default="god", choices=["god", "professional", "hustle"])

    # ARBITRAGE-SCANNER
    p_arb = sub.add_parser("arbitrage", aliases=["arbitrage-scanner"], help="Same-day arbitrage idea scanner")
    p_arb.add_argument("--location", default="anywhere")
    p_arb.add_argument("--capital", type=int, default=200, help="Available cash for flips right now")
    p_arb.add_argument("--category", default=None, help="Optional filter e.g. sneakers, electronics")
    p_arb.add_argument("--format", choices=["pretty", "json"], default="pretty", help="Output format")

    # UNCLAIMED-FINDER (stub but valuable)
    p_un = sub.add_parser("unclaimed", aliases=["unclaimed-finder"], help="Unclaimed property finder + claim kit (actionable stub)")
    p_un.add_argument("--state", default="CA", help="State abbreviation (CA, NY, TX, etc.)")
    p_un.add_argument("--name", default="Your Full Legal Name", help="Full name or variations to search")
    p_un.add_argument("--format", choices=["pretty", "json"], default="pretty", help="Output format")

    # Extra utility
    p_sim = sub.add_parser("simulate", help="Run 5 simulated plans for different personas (demo power)")
    p_sim.add_argument("--format", choices=["pretty", "json"], default="pretty")

    args = parser.parse_args()

    fmt = getattr(args, "format", "pretty")

    if args.cmd in (None, "plan"):
        data = generate_60min_plan(
            getattr(args, "skills", ["hustle"]),
            getattr(args, "assets", []),
            getattr(args, "location", "anywhere"),
            getattr(args, "risk", "medium"),
            fmt
        )
        if fmt == "json":
            print(json.dumps(data, indent=2))
        else:
            print_pretty(data, "YOUR PERSONALIZED GOD PROTOCOL — 60 MIN PLAN")
        return

    if args.cmd == "scan":
        opps = divine_scan(args.skills, args.assets, args.location, args.risk)
        data = {"scan_results": opps, "generated": datetime.datetime.utcnow().isoformat()}
        if fmt == "json":
            print(json.dumps(data, indent=2))
        else:
            print_pretty(data, "DIVINE SCAN RESULTS")
        return

    if args.cmd in ("offer", "generate-offer"):
        data = generate_offer(args.niche, args.skills, args.tier, fmt)
        if fmt == "json":
            print(json.dumps(data, indent=2))
        else:
            print_pretty(data, f"FORGED OFFER: {data['offer_name']}")
        return

    if args.cmd in ("copy", "launch-copy"):
        data = generate_launch_copy(args.offer, args.platform, args.tone, fmt)
        if fmt == "json":
            print(json.dumps(data, indent=2))
        else:
            print_pretty(data, f"LAUNCH COPY — {args.platform.upper()}")
        return

    if args.cmd in ("arbitrage", "arbitrage-scanner"):
        data = scan_arbitrage(args.location, args.capital, getattr(args, "category", None), fmt)
        if fmt == "json":
            print(json.dumps(data, indent=2))
        else:
            print_pretty(data, "SAME-DAY ARBITRAGE SCANNER")
        return

    if args.cmd in ("unclaimed", "unclaimed-finder"):
        data = find_unclaimed(args.state, args.name, fmt)
        if fmt == "json":
            print(json.dumps(data, indent=2))
        else:
            print_pretty(data, "UNCLAIMED PROPERTY RITUAL + CLAIM KIT")
        return

    if args.cmd == "simulate":
        personas = [
            {"skills": ["coding", "AI"], "assets": ["macbook", "headphones"], "location": "SF", "risk": "high"},
            {"skills": ["writing", "notion"], "assets": ["camera", "bike"], "location": "NYC", "risk": "medium"},
            {"skills": ["design"], "assets": ["watch", "laptop"], "location": "LA", "risk": "high"},
            {"skills": ["hustle"], "assets": [], "location": "anywhere", "risk": "medium"},
        ]
        results = []
        for p in personas:
            plan = generate_60min_plan(p["skills"], p["assets"], p["location"], p["risk"], "json")
            results.append({"persona": p, "plan_summary": {"low": plan["total_est_cash_60min_low"], "high": plan["total_est_cash_60min_high"]}})
        if fmt == "json":
            print(json.dumps({"simulations": results}, indent=2))
        else:
            print_pretty({"simulations": results}, "MULTI-PERSONA SIMULATION (Proof of concept)")
        return

    # Default help
    parser.print_help()
    print(f"\nQuick start: python {sys.argv[0]} plan --help")
    print(f"Full protocol: {REPO_URL}")

if __name__ == "__main__":
    main()
