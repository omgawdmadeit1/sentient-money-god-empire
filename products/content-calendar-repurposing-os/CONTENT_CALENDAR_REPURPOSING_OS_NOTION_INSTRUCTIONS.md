# Content Calendar + Repurposing OS — Real Notion Template Instructions
## Educational / Organizational Template Only — Full Legal Disclaimers Embedded

**Version**: 1.0 | **Date**: 2026-06-16 | **Part of Digital Product Empire (Iteration 1 of 42)**

**THIS IS A TEMPLATE AND ORGANIZATIONAL STRUCTURE ONLY. IT DOES NOT CONSTITUTE FINANCIAL, LEGAL, TAX, INVESTMENT, MARKETING, OR PROFESSIONAL ADVICE OF ANY KIND.**

No specific results, engagement numbers, revenue, time savings, virality, or outcomes are promised, implied, or guaranteed. Historical or example data (if any) are illustrative only. Your results depend entirely on your individual effort, skills, niche, audience, platform algorithms (which change), timing, content quality, compliance with platform TOS, and factors outside any control.

You are solely responsible for your use of these materials, any content you create/publish, compliance with all applicable laws (copyright, advertising, disclosures, platform rules, taxes on any income), and any consequences. These are ready-to-duplicate structures and example prompts for personal organizational and learning use only. Customize at your own risk.

**LICENSE GRANT (TEMPLATE / EXAMPLE USE ONLY)**: Limited, revocable, non-exclusive, non-transferable, non-sublicensable license to download, duplicate, edit, and use these Notion structures, instructions, and related prompt examples for your personal, internal, or client-work purposes only. You may modify for your own use. You do not receive ownership of underlying ideas, methods, or structures. Resale or redistribution of the unmodified product (or substantially similar copies) is prohibited. Attribution appreciated but not required for personal use. License terminates on breach.

**UPDATES & AS-IS**: Provided as-is. No obligation to update. Platform features and best practices change; verify independently.

**PROFESSIONAL CONSULTATION**: For business, tax, legal, advertising, or regulated activities, consult qualified attorney, CPA, or advisor. Not a substitute.

**LIMITATION OF LIABILITY**: To maximum extent permitted by law, creators not liable for any damages (direct, indirect, lost profits, data, opportunity, etc.) arising from use. All sales final due to instant digital delivery.

By downloading, accessing, duplicating, or using this product (instructions, schema, Notion DB structure, prompts, XLSX), you acknowledge you have read, understood, and agree to this disclaimer and all terms in the accompanying files (LEGAL-READ-FIRST.txt or equivalent in ZIP).

**Sources note**: Notion features current as of 2026; exact click paths may vary slightly — use Notion search/help for latest UI.

---

## What You Get (Factual Deliverables)
- This detailed instructions file (DB schema via SQL DDL + property definitions, exact view configurations, sample data, setup steps).
- 50+ example prompt structures (separate MD + JSON pack) for LLM-assisted ideation, repurposing, hook writing, calendar planning.
- Simple Repurposing Matrix XLSX (platforms × formats cross-reference with effort estimates and example workflows).
- Full disclaimers repeated in every file.
- Gumroad kit ZIP for delivery.

**No Notion "duplicate link" provided here** (user creates their own private duplicate for control/privacy). Use the schema below to create 1:1 in <2 minutes. Instructions are self-contained.

**MCP / Tool note (real build log)**: During the real product build (2026-06-16), the available grok_com_notion MCP tools (notion-create-database etc.) were invoked via search_tool + use_tool to attempt direct creation of a live "Content Calendar + Repurposing OS (Template)" DB in the connected workspace (using the exact SQL DDL schema printed below, with title + description containing disclaimers). The call failed with "Auth required, when send initialize request" (MCP server handshake). Per task: "Update the real Notion DB via tools if possible or note." — Noted here. Full detailed schema + view configs + step-by-step manual instructions provided below so any buyer can create an identical real private DB in their own Notion account in minutes (no reliance on external tools or accounts). This is the complete real deliverable. No simulation of DB contents.

---

## Step-by-Step: Create Your Real Personal Content Calendar + Repurposing OS in Notion (5-10 min)

1. Open Notion. Create a new page titled "Content Calendar + Repurposing OS — My Workspace (Template)".
2. On that page, type `/database` → "Database - Inline" or "Full page database".
3. Name it "Content Calendar".
4. **Instead of manual columns, use the exact schema DDL below** (fastest, most accurate):
   - In Notion, you can paste column definitions or use the "Create database from..." but for precision: create empty table DB, then use `/` properties or edit DB properties to match names/types exactly (or use advanced: if you have Notion API access or MCP, paste the CREATE TABLE).
   - Recommended: Manually add properties matching the list below (copy-paste names). Takes ~3 min.

**Exact Schema (SQL DDL — copy for reference or Notion API/MCP tools)**:
```sql
CREATE TABLE (
  "Content Title" TITLE,
  "Idea / Hook" RICH_TEXT,
  "Platforms" MULTI_SELECT('X/Twitter':blue,'LinkedIn':green,'Instagram':pink,'TikTok':red,'YouTube':purple,'Email':orange,'Blog':gray,'Threads':yellow,'Podcast':brown),
  "Content Type" SELECT('Thread':blue,'Carousel':green,'Short Video':red,'Long Video':purple,'Post':yellow,'Email':orange,'Blog Post':gray,'Story':pink,'Reel':red),
  "Status" SELECT('Backlog':gray,'Planned':blue,'In Draft':yellow,'Scheduled':orange,'Published':green,'Repurposed':purple),
  "Publish Date" DATE,
  "Original Source URL" URL,
  "Key Hook" RICH_TEXT,
  "Full Script / Body" RICH_TEXT,
  "Performance Notes" RICH_TEXT,
  "Repurposing Notes" RICH_TEXT,
  "Tags" MULTI_SELECT('evergreen':green,'educational':blue,'story':orange,'offer':red,'promo':pink,'behind-scenes':yellow,'case-study':purple),
  "Effort Est (hrs)" NUMBER,
  "Engagement Goal" NUMBER [FORMAT 'number']
)
```

**Property Details (for manual setup)**:
- Content Title: Title (required, auto).
- Idea / Hook: Text (short description or core idea).
- Platforms: Multi-select — add exactly the options listed (colors optional but match for visual).
- Content Type: Select — add the 9 options with suggested colors.
- Status: Select — the 6 workflow stages.
- Publish Date: Date (use for calendar views).
- Original Source URL: URL (link to original tweet/video if repurposing from existing).
- Key Hook: Text (the primary attention-grabber line).
- Full Script / Body: Text (paste full thread, caption, email body, script here — or link to Google Doc).
- Performance Notes: Text (after publish: "12.4k views, 312 likes, 47 saves, 9 DMs; best at 2pm ET").
- Repurposing Notes: Text (e.g., "Turned X thread into 5 IG carousels + LinkedIn post + email; added 3 case examples").
- Tags: Multi-select — standard content themes.
- Effort Est (hrs): Number (your estimate before starting; actual vs planned later).
- Engagement Goal: Number (e.g., target views or saves — for your own tracking only; no promises).

Add any extra personal properties you want (checkbox "Evergreen?", relation to "Assets DB", etc.).

5. **Add the exact Views** (critical for OS feel). In the DB ... menu → "Add view":
   Use the DSL guidance from Notion (or manual UI filters/sorts/group). Exact recommended:

   - **Main Table View** (default): Name "All Content". Type: Table. SHOW all properties or prioritize: Content Title, Platforms, Content Type, Status, Publish Date, Key Hook, Effort Est. Sort: Publish Date descending. Freeze title column.

   - **Calendar View**: Name "Publishing Calendar". Type: Calendar. CALENDAR BY "Publish Date". SHOW: Content Title, Platforms, Status, Key Hook. Group or color by Status or Platforms. Filter: Publish Date is not empty.

   - **Board / Kanban by Status**: Name "Workflow Board". Type: Board. GROUP BY "Status" (order: Backlog → Planned → In Draft → Scheduled → Published → Repurposed). SORT BY Publish Date. SHOW: Content Title, Platforms (badges), Content Type, Key Hook, Effort Est. Filter example: Status != Repurposed (or keep all).

   - **Platform-Focused Table**: Name "By Platform". Type: Table. FILTER: Platforms contains "X/Twitter" (duplicate this view  for other key platforms or use one and filter live). Or use Group by Platforms if supported in your plan. Add "Repurposing Queue" filtered view: Status = Published or Repurposed; Repurposing Notes is empty.

   - **This Week / Upcoming**: Name "This Week". Type: List or Table. FILTER: Publish Date is within current week (or use relative dates). SORT: Publish Date ascending.

   - **Performance Review**: Name "Published & Insights". FILTER: Status = Published. SORT: Publish Date desc. Useful columns visible: Performance Notes, Platforms, Tags, Effort Est.

   - Optional: Gallery view for visual content ideas if you attach images/covers.

6. **Populate with your real data + examples** (start small, 5-10 rows). Use the prompt pack (separate files) to generate initial backlog via your LLM of choice:
   - Prompt example (from pack): "Using [MY NICHE: e.g. solo ecom founder], generate 8 content ideas for a 30-day calendar focused on repurposing. Output as Notion-ready: one per line 'Title | Primary Platform | Type | Hook idea | Effort est | Tags'."
   - Paste outputs into rows. Fill Status=Backlog initially.

7. **Daily/Weekly Use (Example Personal Workflow)**:
   - Weekly planning: Use Calendar or This Week view. Drag to schedule. Use prompts for "repurpose this published thread into 4 new formats".
   - Creation: Open row, fill Key Hook + Full Script. Use repurposing prompts on existing published rows.
   - Publish day: Update Status=Published, add Original Source URL if applicable.
   - Post-publish: Add Performance Notes (copy real analytics numbers). Update Repurposing Notes when you spin off new pieces.
   - Review: Monthly "Performance Review" view + XLSX matrix to spot what repurposed best (your data only).

8. **Repurposing OS Specifics**:
   - When a row reaches Published, duplicate the page (Notion duplicate) or create linked entries for "repurposed versions" (add a self-relation property if advanced: "Repurposed From" RELATION to same DB).
   - Or simply use "Repurposing Notes" + new rows with "Original Source URL" pointing back.
   - Use the XLSX repurposing matrix (included) alongside for cross-platform mapping and effort scoring.
   - Export filtered views as CSV for backup or Google Sheets sync.

9. **Privacy & Control**: All your data stays in your Notion workspace. No sharing required. Duplicate the entire page/DB for clients (with license restrictions noted).

10. **Export / Backup**: Notion ... → Export → Markdown & CSV (includes DB). Or use the XLSX for lightweight matrix view.

**Sample Starter Rows** (add 3-5 of these manually or via LLM + paste; examples only — replace with your real ideas):
- Content Title: "5 micro-habits that 3x my focus as solo founder"
  Idea/Hook: "Tiny daily anchors beat big overhauls"
  Platforms: X/Twitter, LinkedIn, Email
  Content Type: Thread
  Status: Published
  Publish Date: 2026-06-10
  Key Hook: "I stopped trying to 'fix' my ADHD and started stacking 5-minute resets instead."
  Tags: evergreen, educational
  Effort Est: 1.5
  Performance Notes: "X: 28k impressions, 410 RTs; LI: 9.2k views; Email: 41% open, 12 replies. Repurposed into 3 carousels."

- (Add your own real backlog items next.)

---

## Bundling With Other Empire Products
This OS pairs perfectly with Ecom/Creator Hooks Prompt Pack (same family) and existing dashboards (time tracking for content creation hours in Freelancer Profit OS, ad ROI if promoting content).

---

## Full Disclaimer (Repeated)
[See top of this file + separate LEGAL sections in all deliverables. All the same: educational templates only; no advice; no results promised; user sole responsibility; limited license; all sales final; consult professionals.]

**End of Notion Instructions**. Duplicate the DB yourself now using the schema. Use the prompt pack + XLSX immediately. Log any real sales of this product in empire_sales_ledger.py (category "Digital Product").

Repo: https://github.com/omgawdmadeit1/digital-product-empire
All real. User executes.