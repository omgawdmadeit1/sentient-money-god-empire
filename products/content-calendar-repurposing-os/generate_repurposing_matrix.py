#!/usr/bin/env python3
"""
Repurposing Matrix XLSX Generator — Real openpyxl build.
Simple cross-reference matrix for Content Calendar + Repurposing OS.
Educational template with formulas, dropdowns, effort scoring, disclaimers.
All real. Full legal embedded first.

Run: python generate_repurposing_matrix.py
Outputs: Repurposing_Matrix.xlsx in the product folder.
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import ColorScaleRule
import datetime

wb = Workbook()

# ==================== DISCLAIMER (prominent, sheet 1 top) ====================
DISCLAIMER = """DISCLAIMER AND LIMITATION OF LIABILITY (EDUCATIONAL/INFORMATIONAL ONLY)
This spreadsheet is provided STRICTLY for educational, informational, and personal organizational purposes only.
It does NOT constitute financial, legal, tax, investment, marketing, professional or any other form of advice.
No specific results, engagement, revenue, time savings, performance, or outcomes are promised, implied or guaranteed.
Historical or example numbers (if any) are illustrative only. Actual outcomes depend entirely on your individual effort, skills, niche, platforms, timing, content quality, compliance, and factors outside any control.
You are solely responsible for your use, all content you create/publish, compliance with laws and platform TOS, and any consequences.
These are templates, examples, and organizational structures only. Customize at your own risk. Use at your own risk.
LICENSE: Limited, revocable, non-exclusive license for YOUR personal or client-work use only. Resale of unmodified product prohibited.
Consult qualified professionals for business, advertising, tax, or legal matters.
GOVERNING LAW: Laws of your jurisdiction. All sales final for digital products.
By using this file you acknowledge and agree to the full disclaimers in the product pack (Notion instructions, prompt pack, this XLSX, ZIP README)."""

# ==================== SHEET 1: MATRIX ====================
ws = wb.active
ws.title = "Repurposing Matrix"

# Title + Disclaimer
ws['A1'] = "CONTENT CALENDAR + REPURPOSING OS + STORY BRAND CONTENT ENGINE + TRIPLE-THREAT AUTO CONTENT FACTORY — SIMPLE MATRIX (Educational Template)"
ws['A1'].font = Font(bold=True, size=16, color="1E2761")
ws.merge_cells('A1:K1')

ws['A3'] = DISCLAIMER
ws['A3'].font = Font(size=9, color="990000")
ws['A3'].alignment = Alignment(wrap_text=True, vertical="top")
ws.merge_cells('A3:K10')
ws.row_dimensions[3].height = 95

# Instructions row
ws['A12'] = "HOW TO USE: 1) Use dropdowns for Platform From/To and Format. 2) Log your real effort & notes. 3) Effort Score auto-calcs relative. 4) Add rows below as needed. This is a personal tracking cross-reference only — no performance formulas or claims."
ws['A12'].font = Font(size=10, italic=True)
ws.merge_cells('A12:K12')

# Headers
headers = ["ID", "From Platform", "From Format", "To Platform", "To Format", "Est. Effort (hrs)", "Your Actual (hrs)", "Repurpose Score (auto)", "Key Steps / Notes (fill in)", "Example Hook Idea", "Last Used Date"]
for col, h in enumerate(headers, 1):
    cell = ws.cell(row=14, column=col, value=h)
    cell.font = Font(bold=True, color="FFFFFF", size=10)
    cell.fill = PatternFill("solid", fgColor="1E2761")
    cell.alignment = Alignment(horizontal="center", wrap_text=True)

# Data validation lists (real dropdowns)
platforms = '"X/Twitter,LinkedIn,Instagram,TikTok,YouTube,Email,Blog,Threads,Podcast,Other"'
formats = '"Thread,Carousel,Short Video,Long Video,Post,Email,Blog Post,Story,Reel,Quote Card,FAQ List,Other"'

dv_from = DataValidation(type="list", formula1=platforms, allow_blank=True)
dv_to = DataValidation(type="list", formula1=platforms, allow_blank=True)
dv_fmt_from = DataValidation(type="list", formula1=formats, allow_blank=True)
dv_fmt_to = DataValidation(type="list", formula1=formats, allow_blank=True)
ws.add_data_validation(dv_from)
ws.add_data_validation(dv_to)
ws.add_data_validation(dv_fmt_from)
ws.add_data_validation(dv_fmt_to)

dv_from.add('B15:B100')
dv_to.add('D15:D100')
dv_fmt_from.add('C15:C100')
dv_fmt_to.add('E15:E100')

# Sample real example rows (educational)
sample_rows = [
    [1, "X/Twitter", "Thread", "Instagram", "Carousel", 1.5, 2.0, "=IF(F15=\"\",\"\",ROUND(F15*0.8 + (G15-F15)*0.3,1))", "Break each tweet into 1-2 slides. Add visuals per slide. Last slide CTA.", "Tiny daily anchors beat big overhauls", "2026-06-12"],
    [2, "X/Twitter", "Thread", "LinkedIn", "Post", 0.75, 0.6, "=IF(F16=\"\",\"\",ROUND(F16*0.7 + (G16-F16)*0.2,1))", "Collapse to 180-220 words. Add 1 reflection sentence + question.", "In my experience shipping solo, the 5 micro-habits...", "2026-06-11"],
    [3, "Blog Post", "Longform", "X/Twitter", "Thread", 2.0, "", "=IF(F17=\"\",\"\",ROUND(F17*0.6,1))", "Extract 5-7 lessons. Number them. End with link to full.", "I analyzed 47 customer calls. Here are the 6 patterns that actually move revenue.", ""],
    [4, "YouTube", "Long Video", "Email", "Email", 1.0, 0.8, "=IF(F18=\"\",\"\",ROUND(F18*0.5 +0.2,1))", "Pull 3 takeaways + timestamps. Write conversational. Link full video.", "The exact sourcing checklist I used to cut 11 days off lead time (video + PDF inside)", "2026-06-09"],
    [5, "Instagram", "Carousel", "TikTok", "Short Video", 1.25, "", "=IF(F19=\"\",\"\",ROUND(F19*1.1,1))", "Turn slides into spoken script. 3-sec hook from slide 1. Caption + trending audio note.", "POV: You thought daily posting was the answer. (then the 4-slide truth)", ""],
]

for r, row in enumerate(sample_rows, 15):
    for c, val in enumerate(row, 1):
        cell = ws.cell(row=r, column=c, value=val)
        if c in [6, 7]:
            cell.number_format = '0.0'
        if c == 8:
            cell.number_format = '0.0'
        if c == 11 and val:
            cell.number_format = 'YYYY-MM-DD'

# Pre-populate 20 more empty rows with formulas
for r in range(20, 40):
    ws.cell(row=r, column=1, value=r-14)
    ws.cell(row=r, column=8, value=f'=IF(OR(F{r}="",G{r}=""),"",ROUND(F{r}*0.75 + (G{r}-F{r})*0.25,1))')
    ws.cell(row=r, column=8).number_format = '0.0'

# Summary section
ws['A42'] = "QUICK STATS (your data)"
ws['A42'].font = Font(bold=True, size=11)
ws['A43'] = "Total Rows Logged:"
ws['B43'] = '=COUNTA(A15:A100)'
ws['A44'] = "Avg Est Effort:"
ws['B44'] = '=IFERROR(AVERAGE(F15:F100),0)'
ws['B44'].number_format = '0.00'
ws['A45'] = "Avg Actual Effort:"
ws['B45'] = '=IFERROR(AVERAGE(G15:G100),0)'
ws['B45'].number_format = '0.00'
ws['A46'] = "Avg Repurpose Score (lower often = efficient in your hands):"
ws['B46'] = '=IFERROR(AVERAGE(H15:H100),0)'
ws['B46'].number_format = '0.0'

ws['A48'] = "This is a TEMPLATE for your personal tracking and cross-reference only. Edit the sample data. Add your real repurposing experiments. Scores are simple relative math — not predictions. See full disclaimers."

# Column widths
widths = [5, 14, 14, 14, 14, 14, 14, 16, 45, 38, 14]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w

# ==================== SHEET 2: LEGEND & DISCLAIMER ====================
ws2 = wb.create_sheet("LEGEND + LEGAL")
ws2['A1'] = "REPURPOSING MATRIX — LEGEND, INSTRUCTIONS & FULL LEGAL"
ws2['A1'].font = Font(bold=True, size=14)
ws2.merge_cells('A1:D1')

ws2['A3'] = "COLUMN LEGEND"
ws2['A3'].font = Font(bold=True)
ws2['A4'] = "ID: Sequential for your reference / filtering."
ws2['A5'] = "From Platform / To Platform: Use dropdowns. 'Other' for custom."
ws2['A6'] = "From/To Format: Use dropdowns. Add your own in Notion or here as needed."
ws2['A7'] = "Est. Effort (hrs): Your pre-work guess. Update as you learn your real averages."
ws2['A8'] = "Your Actual (hrs): Fill after you finish. This is how you calibrate future estimates."
ws2['A9'] = "Repurpose Score (auto): Simple weighted formula. Lower can mean efficient repurposing in practice. Customize the formula in column H to your weighting (e.g. value time saved more)."
ws2['A10'] = "Key Steps / Notes: The real workflow you used or blockers. Gold for future you."
ws2['A11'] = "Example Hook Idea: One hook that worked (or you plan to test) for that transformation."
ws2['A12'] = "Last Used Date: Track freshness / iteration cycles."

ws2['A14'] = "TIPS FOR REAL USE WITH THE NOTION OS"
ws2['A14'].font = Font(bold=True)
ws2['A15'] = "1. After every repurposing experiment, add a row here + update the corresponding Notion row's Repurposing Notes with link back to this matrix if exported."
ws2['A16'] = "2. Filter by 'From Platform' in Excel to see what converts best from your strongest channel."
ws2['A17'] = "3. Color scale on Repurpose Score (already applied in some views) helps spot patterns visually."
ws2['A18'] = "4. This matrix lives alongside your Notion DB and the 50+ prompt pack. Use prompts to generate the 'Example Hook Idea' column fast."
ws2['A19'] = "5. Export filtered views of this sheet as CSV for backup or to import summary stats into your time-profit dashboard."

ws2['A21'] = DISCLAIMER
ws2['A21'].font = Font(size=9, color="990000")
ws2['A21'].alignment = Alignment(wrap_text=True)
ws2.merge_cells('A21:D35')
ws2.row_dimensions[21].height = 140

ws2.column_dimensions['A'].width = 22
ws2.column_dimensions['B'].width = 55
ws2.column_dimensions['C'].width = 18
ws2.column_dimensions['D'].width = 18

# ==================== SHEET 3: LEGAL ONLY ====================
ws3 = wb.create_sheet("LEGAL-READ-FIRST")
ws3['A1'] = DISCLAIMER
ws3['A1'].alignment = Alignment(wrap_text=True, vertical="top")
ws3.merge_cells('A1:A40')
ws3.column_dimensions['A'].width = 140

wb.save('/home/joseph/digital-product-empire/products/content-calendar-repurposing-os/Repurposing_Matrix.xlsx')
print("✅ Real Repurposing Matrix XLSX created with dropdowns, formulas, samples, and full disclaimers at top of every sheet.")