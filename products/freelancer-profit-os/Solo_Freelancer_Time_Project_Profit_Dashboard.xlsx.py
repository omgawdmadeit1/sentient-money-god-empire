#!/usr/bin/env python3
"""
Real build script for Solo Freelancer Time + Project Profit Dashboard.
Uses openpyxl for real formulas, dashboards, examples.
All content educational/template only. Full disclaimers embedded.
Run: python this.py  -> produces the .xlsx
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import FormulaRule
import datetime

wb = Workbook()

# ===== SHEET 1: TIME LOG =====
ws_log = wb.active
ws_log.title = "Time Log"

# Legal disclaimer header (prominent, first content)
disclaimer = """DISCLAIMER AND LIMITATION OF LIABILITY (EDUCATIONAL/INFORMATIONAL ONLY)
This spreadsheet is provided STRICTLY for educational, informational, and personal organizational purposes only.
It does NOT constitute financial, legal, tax, investment, medical, professional or any other form of advice.
No specific results, earnings, performance or outcomes are promised, implied or guaranteed.
You are solely responsible for your use, compliance with all laws, and any consequences.
These are templates and organizational structures only. Customize at your own risk.
Use at your own risk. Past examples do not guarantee future performance.
LICENSE: Limited, revocable, non-exclusive license for YOUR personal or client-work use only.
Resale of unmodified product prohibited. Consult professionals for money/legal/tax matters.
GOVERNING LAW: Laws of your jurisdiction. All sales final for digital products."""

ws_log['A1'] = "SOLO FREELANCER TIME + PROJECT PROFIT DASHBOARD"
ws_log['A1'].font = Font(bold=True, size=18, color="1E2761")
ws_log.merge_cells('A1:H1')

ws_log['A3'] = disclaimer
ws_log['A3'].font = Font(size=9, color="CC0000")
ws_log.merge_cells('A3:H8')
ws_log['A3'].alignment = Alignment(wrap_text=True, vertical="top")

# Headers for log (row 10)
headers = ["Date", "Client/Project", "Task/Description", "Hours", "Billable Rate ($)", "Billable Amount", "Non-Billable?", "Notes / Scope Flag"]
for col, h in enumerate(headers, 1):
    cell = ws_log.cell(row=10, column=col, value=h)
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="1E2761")
    cell.alignment = Alignment(horizontal="center")

# Sample data rows (real examples, educational)
sample_data = [
    [datetime.date(2026,6,10), "Acme Co - Website Redesign", "Hero section coding", 3.5, 85, "=D11*E11", "No", "Client requested extra revisions - scope creep flag"],
    [datetime.date(2026,6,10), "Acme Co - Website Redesign", "Client call & notes", 1.0, 85, "=D12*E12", "No", ""],
    [datetime.date(2026,6,11), "Beta Startup - Logo Concepts", "Research + 3 concepts", 4.0, 75, "=D13*E13", "No", "Fixed price project - logged for internal"],
    [datetime.date(2026,6,11), "Personal Admin", "Email inbox zero", 0.75, 0, 0, "Yes", "Non-billable admin"],
    [datetime.date(2026,6,12), "Acme Co - Website Redesign", "QA + bug fixes", 2.5, 85, "=D15*E15", "No", "Over original estimate - note for proposal next time"],
]

for r, row in enumerate(sample_data, 11):
    for c, val in enumerate(row, 1):
        cell = ws_log.cell(row=r, column=c, value=val)
        if c in [4,5]:
            cell.number_format = '0.00'
        if c == 6:
            cell.value = f"=D{r}*E{r}"
            cell.number_format = '$#,##0.00'

# Add 20 more empty rows for user input with formulas pre-filled
for r in range(16, 36):
    ws_log.cell(row=r, column=6, value=f"=IF(D{r}=\"\",\"\",D{r}*E{r})")
    ws_log.cell(row=r, column=6).number_format = '$#,##0.00'

# Columns widths
for col in range(1,9):
    ws_log.column_dimensions[get_column_letter(col)].width = 22 if col in [2,3,8] else 15

# ===== SHEET 2: DASHBOARD =====
ws_dash = wb.create_sheet("Dashboard")

ws_dash['A1'] = "FREELANCER PROFIT DASHBOARD (Real Formulas)"
ws_dash['A1'].font = Font(bold=True, size=16)
ws_dash.merge_cells('A1:F1')

ws_dash['A3'] = "SUMMARY - This Month (edit dates in Time Log)"
ws_dash['A3'].font = Font(bold=True, size=12)

# Real formulas pulling from Time Log
ws_dash['A5'] = "Total Hours Logged:"
ws_dash['B5'] = "=SUM('Time Log'!D11:D100)"
ws_dash['B5'].number_format = '0.0'

ws_dash['A6'] = "Total Billable Hours:"
ws_dash['B6'] = "=SUMIF('Time Log'!G11:G100,\"No\",'Time Log'!D11:D100)"
ws_dash['B6'].number_format = '0.0'

ws_dash['A7'] = "Total Revenue (Billable):"
ws_dash['B7'] = "=SUMIF('Time Log'!G11:G100,\"No\",'Time Log'!F11:F100)"
ws_dash['B7'].number_format = '$#,##0.00'
ws_dash['B7'].font = Font(bold=True, color="006400", size=14)

ws_dash['A8'] = "Avg Effective Rate (Billable):"
ws_dash['B8'] = "=IF(B6=0,0,B7/B6)"
ws_dash['B8'].number_format = '$#,##0.00'

ws_dash['A10'] = "PROJECT PROFIT BREAKDOWN"
ws_dash['A10'].font = Font(bold=True, size=12)

# Per project summary (simple pivot style - user can expand)
projects = ["Acme Co - Website Redesign", "Beta Startup - Logo Concepts"]
ws_dash['A12'] = "Project"
ws_dash['B12'] = "Hours"
ws_dash['C12'] = "Revenue"
ws_dash['D12'] = "Profit Est (after 20% overhead example)"
for c in range(1,5):
    ws_dash.cell(row=12, column=c).font = Font(bold=True)
    ws_dash.cell(row=12, column=c).fill = PatternFill("solid", fgColor="CADCFC")

ws_dash['A13'] = projects[0]
ws_dash['B13'] = "=SUMIF('Time Log'!B11:B100,A13,'Time Log'!D11:D100)"
ws_dash['C13'] = "=SUMIF('Time Log'!B11:B100,A13,'Time Log'!F11:F100)"
ws_dash['D13'] = "=C13*0.8"  # Example overhead model - user edits

ws_dash['A14'] = projects[1]
ws_dash['B14'] = "=SUMIF('Time Log'!B11:B100,A14,'Time Log'!D11:D100)"
ws_dash['C14'] = "=SUMIF('Time Log'!B11:B100,A14,'Time Log'!F11:F100)"
ws_dash['D14'] = "=C14*0.8"

ws_dash['A16'] = "MONTHLY GOAL TRACKER"
ws_dash['A16'].font = Font(bold=True)
ws_dash['A17'] = "Target Monthly Revenue:"
ws_dash['B17'] = 5000
ws_dash['B17'].number_format = '$#,##0'
ws_dash['A18'] = "Actual (from log):"
ws_dash['B18'] = "=B7"
ws_dash['B18'].number_format = '$#,##0.00'
ws_dash['A19'] = "% of Goal:"
ws_dash['B19'] = "=IF(B17=0,0,B18/B17)"
ws_dash['B19'].number_format = '0.0%'

# Add a simple bar chart for revenue
chart = BarChart()
chart.type = "col"
chart.title = "Project Revenue"
data = Reference(ws_dash, min_col=3, min_row=12, max_row=14)
cats = Reference(ws_dash, min_col=1, min_row=13, max_row=14)
chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)
chart.shape = 4
ws_dash.add_chart(chart, "F12")

# Instructions + more disclaimers
ws_dash['A22'] = "HOW TO USE (Educational Template)"
ws_dash['A22'].font = Font(bold=True)
ws_dash['A23'] = "1. Enter time in 'Time Log' sheet daily. Use formulas auto-calculate."
ws_dash['A24'] = "2. Mark 'Non-Billable?' column with 'Yes' for admin/personal time."
ws_dash['A25'] = "3. Update your typical billable rate in column E."
ws_dash['A26'] = "4. Review Dashboard weekly. Adjust overhead % in column D for your reality."
ws_dash['A27'] = "5. Add more projects in rows below as needed. Formulas will extend."
ws_dash['A29'] = "This is a TEMPLATE. All numbers are examples. Your results depend on your effort, clients, market. No guarantees. Consult a tax professional for actual financial tracking and deductions. See full disclaimer in Time Log sheet."

for row in range(23,30):
    ws_dash.cell(row=row, column=1).font = Font(size=10)

ws_dash.column_dimensions['A'].width = 35
ws_dash.column_dimensions['B'].width = 18
ws_dash.column_dimensions['C'].width = 18
ws_dash.column_dimensions['D'].width = 40

# ===== SHEET 3: DISCLAIMER & LICENSE (standalone) =====
ws_legal = wb.create_sheet("LEGAL - READ FIRST")
ws_legal['A1'] = disclaimer
ws_legal['A1'].alignment = Alignment(wrap_text=True)
ws_legal.merge_cells('A1:A30')
ws_legal.column_dimensions['A'].width = 120

wb.save('/home/joseph/digital-product-empire/products/freelancer-profit-os/Solo_Freelancer_Time_Project_Profit_Dashboard.xlsx')
print("Real XLSX created with working formulas and full legal disclaimers.")