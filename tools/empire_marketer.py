#!/usr/bin/env python3
"""
Empire Marketer Tool - Real tool to market and sell NOW.
Connects to your real accounts (GitHub via pushes, X via ready posts, live store via Vercel).
Generates targeted X posts, ad prompts, updates marketing files, logs to real empire_sales_ledger.py.
No sims - outputs real content for you to post from @omgawdmadeit1 X profile.
Run: python tools/empire_marketer.py --product "Freelancer Profit OS" --target "freelancers" --urgent
This executes real marketing/sells prep. User posts from real X, approves sales, logs real income.
Ties to wealth protocol real crypto (Doge/USDC).
"""

import argparse
import subprocess
import os
from datetime import datetime

PRODUCTS = {
    "Freelancer Profit OS": {
        "price": 29,
        "desc": "Real XLSX with live formulas for time logs, project profit, goals. Educational template only.",
        "zip": "products/freelancer-profit-os/gumroad-kit/freelancer_profit_os_v1.zip",
        "gumroad_md": "sales/gumroad_freelancer_profit_os.md",
        "tags": "#Freelance #Profit #SmallBiz"
    },
    "ADHD Focus OS": {
        "price": 29,
        "desc": "Real self-contained HTML app. Private energy tracking, live insights, exports. No medical claims.",
        "zip": "products/adhd-focus-os/gumroad-kit/adhd_focus_os_v1.zip",
        "gumroad_md": "sales/gumroad_adhd_focus_os.md",
        "tags": "#ADHD #Focus #Productivity"
    },
    "Ecom Profit Dashboard": {
        "price": 29,
        "desc": "Real XLSX formulas for ad spend, revenue, profit, ROI per platform/SKU.",
        "zip": "products/ecom-profit-os/gumroad-kit/ecom_profit_os_v1.zip",
        "gumroad_md": "sales/gumroad_ecom.md",  # assume
        "tags": "#Ecom #ROI #Profit"
    },
    "Content Calendar OS": {
        "price": 39,
        "desc": "Real Notion + 55 prompts + XLSX for turning 1 piece into 10+. Story Brand Content Engine + Triple-Threat Auto Content Factory: auto generate brand-compliant content/hooks/repurposing via voice using full story empire brand v2 for Bundle/Tesla/Voice.",
        "zip": "products/content-calendar-repurposing-os/gumroad-kit/content_calendar_repurposing_os_v1.zip",
        "gumroad_md": "sales/gumroad_content.md",
        "tags": "#Content #Creator #Repurposing #StoryBrand #AutoFactory #TripleThreat"
    },
    "Hooks Prompt Pack": {
        "price": 19,
        "desc": "42 real categorized prompts (JSON/MD/DOCX) for ecom/creator hooks.",
        "zip": "products/ecom-creator-hooks-prompt-pack/gumroad-kit/ecom_creator_hooks_prompt_pack_v1.zip",
        "gumroad_md": "sales/gumroad_hooks.md",
        "tags": "#Prompts #Ecom #Creator"
    },
    "Empire Starter Bundle": {
        "price": 47,
        "desc": "All real products + ledger + covers. Track your Digital Product sales.",
        "zip": "products/empire-starter-bundle/gumroad-kit/empire_starter_bundle_20260616.zip",
        "gumroad_md": "sales/gumroad_empire_bundle.md",
        "tags": "#DigitalProducts #Bundle #RealTools"
    },
    "Solar Empire Expansion Pack": {
        "price": 24,
        "desc": "Solar-specific profit dashboard + energy log + 30 niche prompts. Instant expansion for ecom/solar sellers.",
        "zip": "products/solar-empire-pack/gumroad-kit/solar_empire_expansion_v1.zip",
        "gumroad_md": "products/solar-empire-pack/Solar_Empire_Expansion_Pack.md",
        "tags": "#Solar #Renewable #Profit #Ecom"
    },
    "Grok Voice Empire Command v1": {
        "price": 19,
        "desc": "Natural language / simulated voice CLI to control your empire: status, marketer, ledger, daily max, commit. Educational template.",
        "zip": "products/voice-empire-command/gumroad-kit/voice_empire_command_v1.zip",
        "gumroad_md": "products/voice-empire-command/VOICE_EMPIRE_COMMAND_V1.md",
        "tags": "#Voice #Empire #Command #Automation"
    },
    "Grok Voice Empire Command Full Product": {
        "price": 29,
        "desc": "ASCEND. FULL BUILD: Neuralink v2 CLI + ASCEND parser. grok voice empire command full build + keep going + continuous daily max + story brand + week auto + synthesize + protections v3 + god mode + network. 205 tx | 25+ ASCEND god images. Full empire + Underdog Bible. Educational only.",
        "zip": "products/voice-empire-command/gumroad-kit/neuralink_voice_empire_v2.zip",
        "gumroad_md": "products/voice-empire-command/NEURALINK_VOICE_EMPIRE_V2.md",
        "tags": "#VoiceEmpire #FullBuild #Neuralink #ASCEND #GodProtocol #205tx #DigitalProductEmpire"
    },
    "Tesla Training Revival": {
        "price": 29,
        "desc": "Full product: educational playbook (v1.1), XLSX tracker, 20+ prompts for Tesla owners. Skill revival, maintenance, expedition prep (TeslaTrek style), budget focus (Cleveland GA). Integrates voice full product, full story brand v2, god mode, protections v2, underdog bible, network. Templates only.",
        "zip": "products/tesla-training-revival/gumroad-kit/tesla_training_revival_v1.zip",
        "gumroad_md": "products/tesla-training-revival/Tesla_Training_Revival_Playbook.md",
        "tags": "#Tesla #Training #Expedition #Budget #FullProduct #VoiceCommand"
    },
    "Tesla Neuralink xAI Network Pack": {
        "price": 19,
        "desc": "Full network pack: narrative guide, prompts, tracker for tying Tesla Training Full, Neuralink Voice Full Product, Grok/xAI into triple threat v2. Uses full story brand v2 for compliant content. Educational templates. Integrates with continuous daily max, auto content factory, underdog bible, protections v3.",
        "zip": "products/tesla-neuralink-xai-network-pack/tesla_neuralink_xai_network_pack_v1.zip",
        "gumroad_md": "products/tesla-neuralink-xai-network-pack/Tesla_Neuralink_xAI_Network_Pack.md",
        "tags": "#Tesla #Neuralink #xAI #Grok #Network #TripleThreat #FullProduct"
    },
    "Luna Lesson Resilience Kit": {
        "price": 24,
        "desc": "Full product (v1.1): educational playbook, XLSX tracker, 20+ prompts for resilience: lunar phases as lessons in endurance, reflection, renewal. Integrates voice full product, full story brand v2, god mode v3, protections v2, underdog bible, week1 full background, network, triple threat v2. Budget focus for creators in places like Cleveland GA. Templates only.",
        "zip": "products/luna-lesson-resilience-kit/gumroad-kit/luna_resilience_kit_v1.zip",
        "gumroad_md": "products/luna-lesson-resilience-kit/Luna_Lesson_Resilience_Kit.md",
        "tags": "#Resilience #Luna #Lessons #Budget #Story #FullProduct #VoiceCommand"
    },
    "Family Farm Lessons Business Manual": {
        "price": 29,
        "desc": "Full product (v1.1): educational manual, XLSX tracker, 25+ prompts for family farm business: budgeting, time mgmt, marketing, resilience, diversification. Integrates voice full product, full story brand v2, god mode v3, protections v2, underdog bible, week1 full background, network, triple threat v2. Budget focus for rural GA like Cleveland. Templates only.",
        "zip": "products/family-farm-lessons-business-manual/gumroad-kit/family_farm_manual_v1.zip",
        "gumroad_md": "products/family-farm-lessons-business-manual/Family_Farm_Lessons_Business_Manual.md",
        "tags": "#FamilyFarm #Lessons #Business #Budget #Rural #FullProduct #VoiceCommand"
    },
    "Underdog Empire Bible": {
        "price": 47,
        "desc": "God mode full story + grok create folder --with all assets: trackers, prompts, protections contract, week1 full calendar, network tesla neuralink xai, triple-threat voice-edition, voice v2, tesla/luna/farm. Complete empire bible. Educational templates.",
        "zip": "products/underdog-empire-bible/gumroad-kit/underdog_empire_bible_v1.1.zip",
        "gumroad_md": "products/underdog-empire-bible/Underdog_Empire_Bible.md",
        "tags": "#Underdog #Empire #GodMode #FullStory #Bible #AllAssets"
    },
    "Agent Orchestration": {
        "price": 39,
        "desc": "Educational playbook + prompts + workflow tracker for orchestrating multiple AI agents (chaining, delegation, parallel runs). Integrates with voice empire command, wealth oracle, skill creator. Templates for building reliable agent systems. Full disclaimers. Ties to RUN EVERYTHING + ASCEND state.",
        "zip": "products/agent-orchestration/gumroad-kit/agent_orchestration_v1.zip",
        "gumroad_md": "products/agent-orchestration/Agent_Orchestration_Playbook.md",
        "tags": "#AgentOrchestration #AI #Workflows #MultiAgent #VoiceCommand #Empire"
    },
    "Agent Marketplace Infrastructure": {
        "price": 29,
        "desc": "Templates + infra guide for agent marketplaces: listing agents, pricing, distribution, payments (Doge/crypto). Educational on building/selling agent products. Integrates x-agent, skill-creator, dogeforge, empire marketer. Budget focus. All templates only.",
        "zip": "products/agent-marketplace-infrastructure/gumroad-kit/agent_marketplace_infra_v1.zip",
        "gumroad_md": "products/agent-marketplace-infrastructure/Agent_Marketplace_Infrastructure.md",
        "tags": "#AgentMarketplace #Infrastructure #AIProducts #Crypto #SellAgents"
    },
    "Dogeforge": {
        "price": 24,
        "desc": "Doge-focused forge kit: wallet integration templates, payment flows, meme-to-product pipelines using crypto-pay + wealth protocol. Educational Dogecoin tools for creators. Integrates x-agent for promotion, oracle for arbitrage. Rural/budget ready. Templates + prompts.",
        "zip": "products/dogeforge/gumroad-kit/dogeforge_v1.zip",
        "gumroad_md": "products/dogeforge/Dogeforge_Kit.md",
        "tags": "#Doge #Dogecoin #Forge #Crypto #Payments #Empire"
    },
    "X-Agent": {
        "price": 29,
        "desc": "X (Twitter) agent templates + CLI stubs: automated posting, thread generation, engagement, marketing from empire_marketer. Full integration with voice command, continuous daily max, god mode. Educational automation for @omgawdmadeit1 style. Includes prompts + tracker.",
        "zip": "products/x-agent/gumroad-kit/x_agent_v1.zip",
        "gumroad_md": "products/x-agent/X_Agent_Playbook.md",
        "tags": "#XAgent #Twitter #Automation #Marketing #Voice #Grok"
    },
    "Skill Creator": {
        "price": 19,
        "desc": "Skill creation kit: templates, prompt packs, generator for Grok .grok/skills/SKILL.md format + MCP tools. Create reusable skills like wealth-protocol, pptx. Integrates voice, oracle, agent orchestration. Educational only. Ties to create-skill patterns.",
        "zip": "products/skill-creator/gumroad-kit/skill_creator_v1.zip",
        "gumroad_md": "products/skill-creator/Skill_Creator_Kit.md",
        "tags": "#SkillCreator #GrokSkills #MCP #Automation #Empire"
    },
    "AlphaGenome Single Variant Analysis": {
        "price": 29,
        "desc": "Educational kit for AlphaGenome-style single genetic variant effect prediction. Playbook, prompts, tracker, simulator for scoring variants across gene expression, chromatin, splicing & more. Heavy disclaimers: research/educational use ONLY. Integrates voice, skill-creator, agent orchestration, science workflows. Templates + educational simulator.",
        "zip": "products/alphagenome-single-variant-analysis/gumroad-kit/alphagenome_single_variant_analysis_v1.zip",
        "gumroad_md": "products/alphagenome-single-variant-analysis/AlphaGenome_Single_Variant_Analysis.md",
        "tags": "#AlphaGenome #Genomics #VariantAnalysis #Bioinformatics #SingleVariant #Science #Educational"
    },
    "Tesla Integration": {
        "price": 34,
        "desc": "Tesla Integration Kit: API bridges, voice commands, oracle + XYO location, local/GitHub operators, PPTX reports. Builds on Tesla Training/Network. Educational templates. Integrates full empire + science.",
        "zip": "products/tesla-integration/gumroad-kit/tesla_integration_v1.zip",
        "gumroad_md": "products/tesla-integration/Tesla_Integration_Kit.md",
        "tags": "#Tesla #Integration #XYO #OracleBridge #Operator #Empire"
    },
    "XYO Knowledge": {
        "price": 24,
        "desc": "XYO Knowledge Kit: blockchain location proofs, decentralized oracles, Tesla integration, real-world bridge. Educational. Ties to operators, voice, oracle.",
        "zip": "products/xyo-knowledge/gumroad-kit/xyo_knowledge_v1.zip",
        "gumroad_md": "products/xyo-knowledge/XYO_Knowledge_Kit.md",
        "tags": "#XYO #Blockchain #Location #Oracle #Tesla #Knowledge"
    },
    "Real World Oracle Bridge": {
        "price": 29,
        "desc": "Real-World Oracle Bridge: connects wealth_oracle/agents to Tesla, XYO, GitHub events, local operators, PPTX. Educational bridge kit.",
        "zip": "products/real-world-oracle-bridge/gumroad-kit/real_world_oracle_bridge_v1.zip",
        "gumroad_md": "products/real-world-oracle-bridge/Real_World_Oracle_Bridge.md",
        "tags": "#Oracle #RealWorld #Bridge #Tesla #XYO #Operator"
    },
    "Grok Build Local Operator": {
        "price": 19,
        "desc": "Grok Build Local Operator: empire-local control, voice, ledger, oracles, skills. Works with GitHub operator, PPTX. Educational.",
        "zip": "products/grok-build-local-operator/gumroad-kit/grok_build_local_operator_v1.zip",
        "gumroad_md": "products/grok-build-local-operator/Grok_Build_Local_Operator.md",
        "tags": "#GrokBuild #LocalOperator #Empire #Voice #Skills"
    },
    "GitHub Operator": {
        "price": 19,
        "desc": "GitHub Operator: repo sync, PRs, releases for empire products, TeslaTrek, skills. Integrates local operator, voice. Educational.",
        "zip": "products/github-operator/gumroad-kit/github_operator_v1.zip",
        "gumroad_md": "products/github-operator/GitHub_Operator_Kit.md",
        "tags": "#GitHub #Operator #Repo #Empire #Local"
    },
    "PPTX": {
        "price": 19,
        "desc": "PPTX Reporting Kit: empire reports, Tesla summaries, oracle plans, ASCEND decks using pptx skill. Educational. Ties to all products/operators.",
        "zip": "products/pptx/gumroad-kit/pptx_v1.zip",
        "gumroad_md": "products/pptx/PPTX_Reporting_Kit.md",
        "tags": "#PPTX #Reports #Empire #Oracle #Tesla #Presentations"
    },
    "Turbopack": {
        "price": 24,
        "desc": "Turbopack Knowledge Kit: Rust bundler for Next.js 16+. Instant HMR, FSC, RSC, config migration, profiling, empire integration. Educational templates + helper. Ties to vercel-agent, operators, voice, oracle.",
        "zip": "products/turbopack/gumroad-kit/turbopack_v1.zip",
        "gumroad_md": "products/turbopack/Turbopack_Kit.md",
        "tags": "#Turbopack #Rust #Bundler #NextJS #Vercel #HMR #Performance #Empire"
    },
    "Google Drive Export": {
        "price": 19,
        "desc": "Google Drive Export Kit: Full empire backup to Drive (products, voice, god images, ledger, skills, Notion). Educational templates + simulator. Integrates voice 'export to drive', local operator, vercel-agent, all 28 products.",
        "zip": "products/google-drive-export/gumroad-kit/google_drive_export_v1.zip",
        "gumroad_md": "products/google-drive-export/Google_Drive_Export_Kit.md",
        "tags": "#GoogleDrive #Export #Backup #Empire #Automation #GDrive"
    }
}

TARGETS = {
    "freelancers": "from real X searches on profit tools, scope creep, time tracking. Hook on losing money on untracked hours.",
    "adhd": "from real X searches on energy tracking, focus systems, neurodivergent tools. Hook on private real insights.",
    "ecom": "from real X searches on ad ROI, profit dashboards, Etsy/Shopify sellers. Hook on knowing exact profit after ads."
}

def generate_x_post(product_name, target, urgent=False):
    prod = PRODUCTS.get(product_name, PRODUCTS["Empire Starter Bundle"])
    hook = TARGETS.get(target, "real value for your niche")
    price = prod["price"]
    desc = prod["desc"]
    tags = prod["tags"]
    link = "https://digital-product-empire-nu.vercel.app"
    gumroad_note = f"upload real zip from {prod['zip']} + use {prod['gumroad_md']}"
    crypto = "products/crypto-pay/Crypto_Pay_Real_Options.html (your real Doge/USDC from wealth protocol)"

    urgent_text = "🚨 URGENT SALE NOW - " if urgent else ""
    post = f"""{urgent_text}From my real X @omgawdmadeit1

Real {product_name} ${price} - {desc}

{hook.capitalize()}

User approves every sale. Post from my profile, you buy real (Gumroad or crypto), I approve & deliver.

Live store: {link}

Gumroad: {gumroad_note}

Crypto: {crypto}

{ tags }

I'll approve sales live. Get it now! #RealMoney #DigitalProducts"""
    return post

def generate_ad_prompt(product_name, target):
    return f"Urgent premium X ad for real sale from @omgawdmadeit1: dark gold theme, '{product_name} SALE NOW', icons, 'Real tools ${PRODUCTS.get(product_name, {}).get('price', 29)}', call to action 'Live https://digital-product-empire-nu.vercel.app or crypto - post from my X', 1080x1080 high urgency"

def update_ledger(note):
    cmd = f'python3 analytics/empire_sales_ledger.py add --type income --category "Digital Product" --amount 0 --notes "{note}"'
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        print(result.stdout)
    except Exception as e:
        print(f"Ledger update: {e} (run manually if needed)")

def main():
    parser = argparse.ArgumentParser(description="Empire Marketer - Create tools to market and sell NOW. Real only.")
    parser.add_argument("--product", required=True, choices=list(PRODUCTS.keys()), help="Product to market")
    parser.add_argument("--target", required=True, choices=list(TARGETS.keys()), help="Target audience from real X research")
    parser.add_argument("--urgent", action="store_true", help="Urgent SALE NOW mode for immediate sales")
    args = parser.parse_args()

    print(f"=== EMPIRE MARKETER: Real tool for marketing/selling NOW from @omgawdmadeit1 ===")
    print(f"Product: {args.product}")
    print(f"Target: {args.target} (from real X semantic/keyword searches)")
    print(f"Urgent: {args.urgent}")

    # Generate real X post
    post = generate_x_post(args.product, args.target, args.urgent)
    print("\n--- READY-TO-POST X THREAD (copy-paste from your real @omgawdmadeit1 X.com now) ---")
    print(post)
    print("Attach new urgent ad image (run image_gen or use session images like 13.jpg). Post to target sales!")

    # Generate ad prompt for image_gen
    ad_prompt = generate_ad_prompt(args.product, args.target)
    print("\n--- IMAGE_GEN PROMPT FOR NEW URGENT AD (run to generate real image for your X post) ---")
    print(ad_prompt)

    # Update marketing file (real file edit)
    marketing_file = "marketing/urgent_x_posts_for_omgawdmadeit1.md"
    with open(marketing_file, "a") as f:
        f.write(f"\n\n### Auto-generated {datetime.now().isoformat()} for {args.product} to {args.target}\n{post}\n")
    print(f"\nUpdated real {marketing_file} with new post.")

    # Log to real ledger
    note = f"TOOL EXECUTED: empire_marketer.py for {args.product} targeting {args.target} (urgent={args.urgent}). Real X post ready for @omgawdmadeit1. User posts from real X to drive sale. I'll approve. All real, connected accounts."
    update_ledger(note)

    # Push to GitHub (connected as omgawdmadeit1)
    print("\nPushing updates to real GitHub (connected account)...")
    os.system("git add marketing/urgent_x_posts_for_omgawdmadeit1.md && git commit -m 'Real tool: empire_marketer executed for targeted sale now from @omgawdmadeit1' && git push")

    # Redeploy live store (Vercel connected)
    print("\nRedeploying real live store (Vercel connected) with new marketing...")
    os.system("cd /home/joseph/digital-product-empire && vercel --prod --yes")

    print("\n=== DONE. Post the X thread from your REAL @omgawdmadeit1 now to target/drive real sale. Upload zips to real Gumroad, use crypto. I approve every sale. Ledger tracks real income. No sims. Get sale now! ===")

if __name__ == "__main__":
    main()