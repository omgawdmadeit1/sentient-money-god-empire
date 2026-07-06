#!/usr/bin/env python3
"""
Ecom / Creator Hooks Prompt Pack — Real generator.
Produces structured JSON + MD + PDF (fpdf2) with 40+ categorized example prompts.
Full disclaimers. Educational templates only.

Run: python generate_hooks_pack.py
"""

from openpyxl import Workbook  # not needed, but openpyxl is there
from fpdf import FPDF
import json
import os
import datetime

PRODUCT_NAME = "Ecom & Creator Hooks Prompt Pack"
VERSION = "1.0"
DATE = "2026-06-16"

DISCLAIMER_TEXT = """DISCLAIMER AND LIMITATION OF LIABILITY (EDUCATIONAL/INFORMATIONAL ONLY)

This prompt pack (JSON, MD, PDF) is provided STRICTLY for educational, informational, and personal organizational / creative drafting purposes only.

It does NOT constitute financial, legal, tax, investment, marketing, advertising, copywriting, or professional advice of any kind.

No specific results, conversion rates, sales, engagement, revenue, ROAS, or outcomes are promised, implied, or guaranteed. Example hooks or outputs are illustrative starting points only. Actual results depend entirely on your offer, audience, creative execution, platform, testing, compliance, timing, and many factors outside control.

You are solely responsible for all copy you use, all claims you make, required disclosures (#ad, #affiliate, etc.), IP/copyright, platform TOS compliance, advertising regulations, taxes on any revenue, and consequences.

These are EXAMPLE prompt structures and templates only. Customize heavily, review every output critically for accuracy and legality. LLMs can hallucinate or produce non-compliant language.

LICENSE: Limited revocable non-exclusive non-transferable personal / internal / client-work use license. You may edit for your own use. Resale or redistribution of the unmodified pack or prompts is prohibited. No ownership of underlying methods transferred.

All sales final (instant digital). Use at your own risk. Consult qualified professionals (attorney, CPA, ad compliance expert) for your jurisdiction and business.

By downloading or using any file in this pack, you acknowledge you have read, understood, and agree to this disclaimer and the full terms in the product ZIP and related empire files.

Digital Product Empire — Iteration 1. All real templates. No hype."""

# 42 real example prompts (structured)
PROMPTS = [
    {"id":1,"cat":"Pain Point / Problem Agitation","title":"Ecom Product Problem Hook","prompt":"My product solves [SPECIFIC PAIN e.g. slow manual order tracking for Etsy sellers]. Audience: [e.g. small Etsy sellers doing $3-15k/mo]. Generate 5 scroll-stopping hooks for [PLATFORM e.g. Meta ads / IG Reel / TikTok] that name the pain vividly in the first line without hype. Keep under 18 words where possible. Output as list."},
    {"id":2,"cat":"Pain Point / Problem Agitation","title":"Creator Burnout Pain","prompt":"Creator problem: [e.g. spending 4hrs/day on content repurposing with no system]. Generate 4 hooks for X/IG/TikTok that use a specific time or frustration number + relatable micro-scenario. Tone: empathetic peer, not guru."},
    {"id":3,"cat":"Curiosity / Pattern Interrupt","title":"Counter-Intuitive Stat Hook","prompt":"Real data point from my ecom/creator work: [e.g. 'one SKU at 38% margin outsold the rest 3:1 after we stopped discounting']. Turn into 6 curiosity hooks for different platforms (ad headline, caption, email sub, Reel open). No numbers in hook if platform penalizes; imply instead."},
    {"id":4,"cat":"Curiosity / Pattern Interrupt","title":"'I Was Wrong About' Hook","prompt":"Common ecom/creator belief I tested and nuance-shifted: [e.g. 'more products = more sales']. Create 3 contrarian hooks + 1-line proof angle. Suitable for educational + offer mix."},
    {"id":5,"cat":"Story / Personal","title":"Mini Origin Story Hook","prompt":"My short true story (3-5 sentences): [PASTE REAL ANECDOTE about problem or win]. Turn into 4 platform hooks that lead with the human moment and tease the lesson or product without spoiling. First-person."},
    {"id":6,"cat":"Story / Personal","title":"Customer Story / Result Snippet Hook","prompt":"Real customer or user result (with permission or anonymized): [e.g. 'Sarah cut her weekly admin from 6hrs to 45min using the dashboard']. Create 5 hook variations: 2 for ads, 2 social proof posts, 1 email. Keep honest — include what they did + tool role."},
    {"id":7,"cat":"Offer / Value Stack","title":"Specific Offer Breakdown Hook","prompt":"My current offer details (price, what included, bonus): [e.g. $47 Notion OS + 50 prompts + XLSX matrix + lifetime updates]. Generate 4 value-stack hooks for [PLATFORM] that lead with outcome or time saved, mention price naturally late or in subhead. Non-sleazy."},
    {"id":8,"cat":"Offer / Value Stack","title":"Limited / Bonus Stack Hook","prompt":"Current bonus or scarcity element (real): [e.g. 'first 30 get private repurposing walkthrough call recording']. 3 hooks that use the real bonus as the closer without fake urgency."},
    {"id":9,"cat":"Social Proof / Authority","title":"'After X Units / Time' Proof","prompt":"Real milestone: [e.g. 'sold 187 units of the new widget in 11 days' or 'this template used by 340+ creators']. Turn into 4 proof-led hooks for ads and organic. Accurate numbers only."},
    {"id":10,"cat":"Social Proof / Authority","title":"Testimonial Slice Hook","prompt":"Real quote from customer/reader: [PASTE 1-2 sentences]. Shorten to hook length + attribute (first name + result if relevant). 3 platform versions (ad, post, story)."},
    {"id":11,"cat":"Question / Engagement","title":"Specific Audience Question Hook","prompt":"Real question my audience asks often: [e.g. 'How do I choose between two similar suppliers when margins are close?']. Create 4 question hooks that promise the answer in the post/caption/video. Not yes/no."},
    {"id":12,"cat":"Question / Engagement","title":"'How Many of You...' Poll Hook","prompt":"Common behavior or struggle in niche: [e.g. 'still manually copying order data into 3 tools']. Turn into 3 poll-style or 'how many of you' hooks for IG stories / X / LinkedIn. Good for data collection too."},
    {"id":13,"cat":"Number / Specificity","title":"Exact Number + Result Hook","prompt":"Specific number from my data or process: [e.g. 'the 3 questions I ask every supplier before I pay a deposit']. 5 hooks using the exact number + implied or stated result. Vary platforms."},
    {"id":14,"cat":"Number / Specificity","title":"Time or Money Saved Number","prompt":"Real measured improvement: [e.g. 'cut ad creative production time by 64% using the batch repurposing workflow']. 4 hooks. Be precise; disclose if self-reported or approximate."},
    {"id":15,"cat":"Ecom Ad Specific (Meta/TikTok)","title":"Ecom Problem + Product as Solution (Short)","prompt":"Product: [NAME + 1 key benefit]. Biggest friction for buyers: [e.g. 'finding matching hardware without 3 tabs open']. 6 ad-style hooks (primary text or headline) for static or video. Under 20 words preferred. Include one with price or offer tease."},
    {"id":16,"cat":"Ecom Ad Specific","title":"Feature → Benefit → Proof Hook","prompt":"Feature: [e.g. auto-sync to Shopify + Etsy]. Benefit for user: [time + error reduction]. Real proof element: [e.g. 'used by 120+ multi-channel sellers']. Generate 4 benefit-forward hooks for ads."},
    {"id":17,"cat":"Creator Content Specific","title":"Creator Hook for Repurposing / Systems","prompt":"Creator system pain or win: [e.g. 'repurposing one 12-min video into 9 pieces in under 90 min']. 5 hooks for X, IG, TikTok, LinkedIn that sell the system or template without overclaiming."},
    {"id":18,"cat":"Creator Content Specific","title":"Behind the Scenes / Process Hook","prompt":"Real process detail most people skip: [e.g. 'the 7-tab Notion setup I use before I ever open Canva']. Turn into 4 curiosity + value hooks for creator audience."},
    {"id":19,"cat":"Email Specific","title":"Email Subject + Preview Hook Pair","prompt":"Email goal: [e.g. promote new Notion content calendar OS to past buyers]. Core value: [PASTE]. Generate 5 subject lines (under 50 chars) + matching preview text (under 80 chars). Mix story, number, curiosity, direct."},
    {"id":20,"cat":"Email Specific","title":"Abandoned Cart / Win-Back Email Hook","prompt":"Cart or sequence context: [e.g. 'left the $29 Freelancer Dashboard in cart 3 days ago']. 3 email openers + subject that remind value without guilt or fake scarcity."},
    {"id":21,"cat":"YouTube / Long Video","title":"YouTube Title + Hook (Thumbnail Text)","prompt":"Video topic: [e.g. 'exact workflow I used to launch 3 digital products in 6 weeks while working full time']. Generate 4 title options (under 70 chars) + 3 thumbnail text overlays (under 6 words, big readable). Curiosity + specificity."},
    {"id":22,"cat":"YouTube / Long Video","title":"Video Description Hook + CTA","prompt":"Video content summary: [PASTE KEY POINTS]. Write first 2 lines of description (hook + value promise) + natural CTA paragraph for link in description or pinned comment. Include timestamps suggestion if sections known."},
    {"id":23,"cat":"Hook Formulas (AIDA Lite / PAS)","title":"PAS Formula Hook Pack","prompt":"Problem: [specific]. Agitate: [cost or emotion of living with it]. Solution (my thing): [OFFER]. Generate 5 PAS-structured hooks for [PLATFORM] using this real info. Vary length and directness."},
    {"id":24,"cat":"Hook Formulas","title":"AIDA Lite for Ads / Posts","prompt":"Attention (hook): [your idea]. Interest: [2-3 facts]. Desire: [transformation or relief]. Action: [what to do next, soft]. Fill real details for [PRODUCT/OFFER] and output 4 AIDA hooks."},
    {"id":25,"cat":"Platform Length Constraints","title":"Character-Limited Hooks (X/Ads/Reels)","prompt":"Core message: [IDEA]. Create 8 hooks max 110 characters (for X + ad headlines) and 4 spoken first-3-second versions for Reels/TikTok. Prioritize pattern interrupt + clarity."},
    {"id":26,"cat":"Bundle / Cross-Sell","title":"Bundle Hook (Multiple Products)","prompt":"Bundle contents (real): [e.g. Content Calendar OS ($29) + Ecom Hooks Pack ($19) = $39 bundle]. Individual value if bought separate: [sum]. Generate 3 bundle hooks that emphasize the combined workflow or time saved vs buying separate."},
    {"id":27,"cat":"Bundle / Cross-Sell","title":"Upsell / Next Step Hook","prompt":"Buyer just got [PRODUCT e.g. the Repurposing OS]. Logical next: [e.g. the Ecom Hooks pack or Freelancer Profit OS for tracking creation time]. 3 natural 'if you liked X, here's Y' hooks for email or post-purchase page."},
    {"id":28,"cat":"Evergreen / Seasonal","title":"Evergreen Hook (Non-Dated)","prompt":"Timeless angle in niche: [e.g. 'the sourcing checklist that works whether tariffs go up or down']. 4 hooks that feel fresh in any month. Good for pinning or ads year-round."},
    {"id":29,"cat":"Evergreen / Seasonal","title":"Light Seasonal Without Gimmick","prompt":"Real tie-in for [UPCOMING DATE e.g. back-to-school or Q3 planning]: [how it connects to your offer]. 3 hooks that use the season lightly as context, not the main point."},
    {"id":30,"cat":"Objection Handling","title":"Price / 'Too Expensive' Objection Hook","prompt":"Common objection: [e.g. 'I can just use Notion free templates']. Your real differentiator / time saved proof: [e.g. 'the pre-built formulas + 55 prompts + matrix saved me 11 hours in month 1']. 4 hooks that address value vs cost without attacking free options."},
    {"id":31,"cat":"Objection Handling","title":"'I Don't Have Time' Objection","prompt":"Time objection reality: [e.g. 'the people who use the calendar say the first setup took 25 min and paid back in week 1 repurposing time']. 3 hooks that flip the time objection into time created."},
    {"id":32,"cat":"Niche Specific Ecom (POD / Physical)","title":"POD / Etsy Specific Hook","prompt":"POD or Etsy reality: [e.g. 'mockups that actually show the print on the exact product variant buyers search for']. Generate 5 hooks for Pinterest / IG / Etsy SEO descriptions that speak to the specific friction of print-on-demand sellers."},
    {"id":33,"cat":"Niche Specific Ecom","title":"Inventory / Ad Spend Hook","prompt":"Ecom operator pain: [e.g. 'not knowing which ad set actually made the $47 profit after returns and fees']. 4 hooks for dashboards or tools that solve visibility."},
    {"id":34,"cat":"Creator Tools / OS","title":"Notion / Tool Workflow Hook","prompt":"Tool + workflow: [e.g. 'the exact 4-database setup I use to go from idea to 9 repurposed pieces without opening another app']. 5 hooks for creator productivity audience."},
    {"id":35,"cat":"Creator Tools / OS","title":"Prompt Pack Specific Hook","prompt":"Prompt pack value: [e.g. '55 ready-to-edit prompts that turned my one good thread into 2 weeks of content']. 4 hooks for selling or using the prompt pack itself."},
    {"id":36,"cat":"Compliance / Honest","title":"Honest Disclosure Hook Template","prompt":"Offer context: [e.g. 'affiliate link to the tool I actually use daily, I earn a commission at no extra cost to you']. Generate 2 hooks + 1 disclosure line that can be appended to any promo post. Keeps it clean and platform-safe."},
    {"id":37,"cat":"Compliance / Honest","title":"Result Claim Sanitizer","prompt":"Claim you want to make: [e.g. 'made $4.2k last month from digital products']. Rewrite as honest, non-misleading version with context/timeframe/effort note + 'your results will vary' framing. 3 versions for different platforms."},
    {"id":38,"cat":"Testing / Iteration","title":"Hook Test Set Generator","prompt":"Winning hook so far: [PASTE]. Generate a test set of 5 variations that change only ONE variable (number, story length, specificity, question vs statement, visual cue). Label the variable being tested."},
    {"id":39,"cat":"Testing / Iteration","title":"Low Performing Hook Fixer","prompt":"Hook that underperformed + context: [PASTE HOOK + PLATFORM + ROUGH METRICS]. Suggest 3 rewrites that keep the core offer/idea but fix possible issues (length, curiosity gap, specificity, tone mismatch)."},
    {"id":40,"cat":"Full Funnel / Sequence","title":"Hook Sequence (Awareness → Consideration → Offer)","prompt":"Audience stage: Awareness (new to problem), Consideration (know the problem, comparing solutions), Offer/Decision. For [OFFER]: generate 1 hook per stage + suggested format (ad / organic post / email). Keep consistent voice."},
    {"id":41,"cat":"Full Funnel / Sequence","title":"Retargeting Hook (Saw Content, Not Bought)","prompt":"Content they saw: [TITLE OR TOPIC]. Offer they didn't buy yet: [OFFER]. 3 retargeting hooks that reference the value they already got for free + natural next step. Warm tone."},
    {"id":42,"cat":"Bonus / Maintenance","title":"Voice + Offer Alignment Check","prompt":"Your real brand voice (3 bullets): [e.g. direct, numbers OK, self-deprecating, practical]. Draft hook: [PASTE]. Rewrite to match voice exactly while keeping the offer promise. Score 1-10 on alignment + 1 sentence why."},
]

def create_json():
    data = {
        "product": PRODUCT_NAME,
        "version": VERSION,
        "date": DATE,
        "disclaimer": DISCLAIMER_TEXT,
        "total_prompts": len(PROMPTS),
        "usage": "Replace [BRACKETS] with your real details. Run in LLM. Edit output heavily. These are starting examples only. Full legal in every file.",
        "prompts": PROMPTS
    }
    with open("Ecom_Creator_Hooks_Prompt_Pack.json", "w") as f:
        json.dump(data, f, indent=2)
    print("JSON created with", len(PROMPTS), "prompts")

def create_md():
    md = f"""# {PRODUCT_NAME} — Example Prompt Pack (40+ Prompts)
## Educational Templates for LLM-Assisted Hook & Copy Drafting Only

**{DATE} | Version {VERSION} | Digital Product Empire**

{DISCLAIMER_TEXT}

## How to Use This Pack
1. Copy prompt.
2. Replace every [BRACKET] with your actual niche, numbers, story, offer details.
3. Paste into your preferred LLM.
4. Iterate 1-2 times.
5. **Heavily edit** the output for your voice, accuracy, compliance, and platform rules.
6. Test small. Log real performance in your own trackers.
7. Never publish raw AI text.

**42 prompts** across categories below (full text in the JSON for copy-paste ease; this MD has categories + examples).

### Pain Point / Problem Agitation (1-2)
Example (full in JSON): "My product solves [SPECIFIC PAIN...]. Generate 5 scroll-stopping hooks..."

### Curiosity / Pattern Interrupt (3-4)
...

### Story / Personal + Proof (5-6, 9-10)
...

### Offer / Value + Bundle (7-8, 26-27)
...

### Ecom Ad + Creator Specific (15-18, 32-35)
...

### Email / YouTube / Longform (19-22)
...

### Formulas, Constraints, Objections, Compliance, Testing, Funnel (23-25, 28-31, 36-42)
Full 42 in the accompanying .json (machine readable) and PDF.

**Use with the Content Calendar + Repurposing OS** for maximum leverage: generate hooks in the calendar, repurpose winning hooks across formats.

All real files include repeated disclaimers. Log sales of this pack in empire_sales_ledger.py as "Digital Product".

Repo: https://github.com/omgawdmadeit1/digital-product-empire
"""
    with open("Ecom_Creator_Hooks_Prompt_Pack.md", "w") as f:
        f.write(md)
    print("MD created")

def create_pdf():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, PRODUCT_NAME, ln=True, align="C")
    pdf.set_font("Helvetica", "", 9)
    pdf.multi_cell(0, 5, f"Version {VERSION} | {DATE}\nDigital Product Empire — Educational Templates Only\n\n")
    pdf.set_font("Helvetica", "", 8)
    # Truncated disclaimer for PDF length
    short_disc = DISCLAIMER_TEXT[:1800] + "\n\n[Full disclaimers repeated in JSON, MD, and ZIP. See product files.]"
    pdf.multi_cell(0, 4, short_disc)
    pdf.ln(3)
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "42 Example Prompt Starters (Full verbatim text in JSON)", ln=True)
    pdf.set_font("Helvetica", "", 8)
    for p in PROMPTS[:25]:  # first 25 to keep PDF reasonable
        pdf.multi_cell(0, 3.8, f"\n{p['id']}. [{p['cat']}] {p['title']}\n{p['prompt'][:220]}...\n")
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 6, "Remaining Prompts (see JSON for complete 42)", ln=True)
    pdf.set_font("Helvetica", "", 8)
    for p in PROMPTS[25:]:
        pdf.multi_cell(0, 3.5, f"{p['id']}. {p['cat']} — {p['title']}")
    pdf.ln(4)
    pdf.multi_cell(0, 4, "\n\nIMPORTANT: These are EXAMPLE structures only. Edit all outputs. No performance claims. Full legal above and in all files. All sales final.")
    pdf.output("Ecom_Creator_Hooks_Prompt_Pack.pdf")
    print("PDF created (fpdf2)")

if __name__ == "__main__":
    create_json()
    create_md()
    create_pdf()
    print("✅ Ecom/Creator Hooks Prompt Pack real files generated (JSON + MD + PDF).")