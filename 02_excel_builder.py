"""
India Retail Analytics — Excel Workbook Builder
Creates a professional multi-sheet Excel analytics file
"""

import pandas as pd
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import (Font, PatternFill, Alignment, Border, Side,
                              GradientFill)
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.chart.series import DataPoint
from openpyxl.formatting.rule import ColorScaleRule, DataBarRule
import warnings
warnings.filterwarnings("ignore")

# ── Load cleaned data ─────────────────────────────────────
df = pd.read_csv("../data/processed/sales_cleaned.csv", parse_dates=["Date"])

# ── Style helpers ─────────────────────────────────────────
SAFFRON   = "FF6600"
NAVY      = "003366"
LIGHT_BG  = "FFF3E0"
GREEN     = "1B5E20"
WHITE     = "FFFFFF"
GREY_BG   = "F5F5F5"
DARK_GREY = "424242"

def header_style(cell, bg=NAVY, fg=WHITE, size=11, bold=True):
    cell.font  = Font(bold=bold, color=fg, size=size, name="Calibri")
    cell.fill  = PatternFill("solid", fgColor=bg)
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

def data_style(cell, bold=False, align="center"):
    cell.font  = Font(name="Calibri", size=10, bold=bold)
    cell.alignment = Alignment(horizontal=align, vertical="center")

def thin_border():
    side = Side(style="thin", color="CCCCCC")
    return Border(left=side, right=side, top=side, bottom=side)

def fmt_inr(val):
    if val >= 1e7:  return f"₹{val/1e7:.2f} Cr"
    if val >= 1e5:  return f"₹{val/1e5:.2f} L"
    return f"₹{val:,.0f}"

wb = Workbook()
wb.remove(wb.active)   # remove default sheet

# ==============================================================
# SHEET 1 — DASHBOARD (KPI Summary)
# ==============================================================
ws1 = wb.create_sheet("📊 Dashboard")
ws1.sheet_view.showGridLines = False
ws1.column_dimensions["A"].width = 3

# Title banner
ws1.merge_cells("B1:N2")
ws1["B1"] = "🇮🇳  INDIA RETAIL ANALYTICS — EXECUTIVE DASHBOARD  (2023–2024)"
ws1["B1"].font = Font(name="Calibri", size=16, bold=True, color=WHITE)
ws1["B1"].fill = PatternFill("solid", fgColor=SAFFRON)
ws1["B1"].alignment = Alignment(horizontal="center", vertical="center")

# KPI cards row
kpis = [
    ("TOTAL REVENUE", fmt_inr(df["Revenue"].sum()), NAVY),
    ("TOTAL ORDERS",  f"{len(df):,}", "1A237E"),
    ("UNIQUE CUSTOMERS", f"{df['Customer_ID'].nunique():,}", "004D40"),
    ("AVG ORDER VALUE", fmt_inr(df["Revenue"].mean()), "4A148C"),
    ("RETURN RATE", f"{(df['Return_Status']=='Yes').mean()*100:.1f}%", "B71C1C"),
    ("AVG RATING", f"{df['Rating'].mean():.2f} ⭐", "E65100"),
]
col_starts = [2, 4, 6, 8, 10, 12]
for (label, value, color), col in zip(kpis, col_starts):
    ws1.merge_cells(start_row=4, start_column=col, end_row=4, end_column=col+1)
    ws1.merge_cells(start_row=5, start_column=col, end_row=5, end_column=col+1)
    lc = ws1.cell(row=4, column=col, value=label)
    vc = ws1.cell(row=5, column=col, value=value)
    lc.font  = Font(name="Calibri", size=9, bold=True, color="888888")
    lc.alignment = Alignment(horizontal="center")
    vc.font  = Font(name="Calibri", size=14, bold=True, color=color)
    vc.alignment = Alignment(horizontal="center")
    for r in [4, 5]:
        for c in range(col, col+2):
            ws1.cell(r, c).fill = PatternFill("solid", fgColor="F9F9F9")

ws1.row_dimensions[4].height = 20
ws1.row_dimensions[5].height = 28

# ==============================================================
# SHEET 2 — RAW DATA (first 200 rows for Excel demo)
# ==============================================================
ws2 = wb.create_sheet("📁 Raw Data")
sample = df.head(200).copy()
headers = list(sample.columns)

for ci, h in enumerate(headers, 1):
    cell = ws2.cell(row=1, column=ci, value=h)
    header_style(cell, bg=NAVY)
    ws2.column_dimensions[get_column_letter(ci)].width = 16

for ri, row in enumerate(sample.itertuples(index=False), 2):
    bg = LIGHT_BG if ri % 2 == 0 else WHITE
    for ci, val in enumerate(row, 1):
        cell = ws2.cell(row=ri, column=ci, value=val)
        cell.fill = PatternFill("solid", fgColor=bg)
        data_style(cell)
        cell.border = thin_border()

ws2.freeze_panes = "A2"
ws2.auto_filter.ref = f"A1:{get_column_letter(len(headers))}1"

# ==============================================================
# SHEET 3 — CATEGORY ANALYSIS
# ==============================================================
ws3 = wb.create_sheet("📦 Category Analysis")
ws3.sheet_view.showGridLines = False

cat_df = df.groupby("Category").agg(
    Orders=("Order_ID","count"),
    Units_Sold=("Units_Sold","sum"),
    Total_Revenue=("Revenue","sum"),
    Avg_Order_Value=("Revenue","mean"),
    Avg_Discount=("Discount_%","mean"),
    Avg_Rating=("Rating","mean"),
    Returns=("Return_Status", lambda x: (x=="Yes").sum())
).reset_index()
cat_df["Revenue_Share_Pct"] = round(cat_df["Total_Revenue"]*100/cat_df["Total_Revenue"].sum(),2)
cat_df["Return_Rate_Pct"]   = round(cat_df["Returns"]*100/cat_df["Orders"],2)
cat_df = cat_df.sort_values("Total_Revenue", ascending=False)

ws3["B2"] = "Category Performance Analysis"
ws3["B2"].font = Font(name="Calibri", size=14, bold=True, color=NAVY)

headers_c = ["Category","Orders","Units Sold","Total Revenue (₹)","Avg Order Value",
             "Avg Discount %","Avg Rating","Return Rate %","Revenue Share %"]
for ci, h in enumerate(headers_c, 2):
    cell = ws3.cell(row=4, column=ci, value=h)
    header_style(cell, bg=SAFFRON)
    ws3.column_dimensions[get_column_letter(ci)].width = 20

row_data = [
    [r.Category, r.Orders, r.Units_Sold, round(r.Total_Revenue,0),
     round(r.Avg_Order_Value,0), round(r.Avg_Discount,1),
     round(r.Avg_Rating,2), r.Return_Rate_Pct, r.Revenue_Share_Pct]
    for r in cat_df.itertuples()
]
for ri, row in enumerate(row_data, 5):
    bg = "FFF8E1" if ri % 2 == 0 else WHITE
    for ci, val in enumerate(row, 2):
        cell = ws3.cell(row=ri, column=ci, value=val)
        cell.fill = PatternFill("solid", fgColor=bg)
        data_style(cell)
        cell.border = thin_border()

# Bar Chart — Revenue by Category
chart3 = BarChart()
chart3.title = "Revenue by Category"
chart3.style = 10
chart3.y_axis.title = "Revenue (₹)"
chart3.x_axis.title = "Category"
data_ref = Reference(ws3, min_col=6, max_col=6, min_row=4, max_row=4+len(row_data))
cats_ref = Reference(ws3, min_col=2, min_row=5, max_row=4+len(row_data))
chart3.add_data(data_ref, titles_from_data=True)
chart3.set_categories(cats_ref)
chart3.shape = 4
ws3.add_chart(chart3, "B16")

# ==============================================================
# SHEET 4 — MONTHLY TREND
# ==============================================================
ws4 = wb.create_sheet("📈 Monthly Trend")
ws4.sheet_view.showGridLines = False

month_order = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
monthly = df.groupby(["Year","Month"]).agg(
    Orders=("Order_ID","count"),
    Revenue=("Revenue","sum")
).reset_index()
monthly["Month"] = pd.Categorical(monthly["Month"], categories=month_order, ordered=True)
monthly = monthly.sort_values(["Year","Month"])

ws4["B2"] = "Monthly Revenue Trend (2023 vs 2024)"
ws4["B2"].font = Font(name="Calibri", size=14, bold=True, color=NAVY)

hdrs = ["Year","Month","Orders","Revenue (₹)"]
for ci, h in enumerate(hdrs, 2):
    cell = ws4.cell(row=4, column=ci, value=h)
    header_style(cell, bg=NAVY)
    ws4.column_dimensions[get_column_letter(ci)].width = 18

for ri, r in enumerate(monthly.itertuples(), 5):
    bg = "E8EAF6" if r.Year == 2023 else "E8F5E9"
    vals = [r.Year, r.Month, r.Orders, round(r.Revenue, 0)]
    for ci, v in enumerate(vals, 2):
        cell = ws4.cell(row=ri, column=ci, value=v)
        cell.fill = PatternFill("solid", fgColor=bg)
        data_style(cell)
        cell.border = thin_border()

# Line Chart
lc = LineChart()
lc.title = "Monthly Revenue Trend"
lc.style = 10
lc.y_axis.title = "Revenue (₹)"
lc.x_axis.title = "Month"
rev_ref = Reference(ws4, min_col=5, max_col=5, min_row=4, max_row=4+len(monthly))
lc.add_data(rev_ref, titles_from_data=True)
ws4.add_chart(lc, "G4")

# ==============================================================
# SHEET 5 — CITY & STATE
# ==============================================================
ws5 = wb.create_sheet("🗺️ City-State")
ws5.sheet_view.showGridLines = False

city_df = df.groupby(["City","State"]).agg(
    Orders=("Order_ID","count"),
    Revenue=("Revenue","sum"),
    Avg_Rating=("Rating","mean"),
    Return_Rate=("Return_Status", lambda x: round((x=="Yes").mean()*100,2))
).reset_index().sort_values("Revenue", ascending=False)

ws5["B2"] = "City & State Performance"
ws5["B2"].font = Font(name="Calibri", size=14, bold=True, color=NAVY)

hdrs5 = ["City","State","Orders","Revenue (₹)","Avg Rating","Return Rate %"]
for ci, h in enumerate(hdrs5, 2):
    cell = ws5.cell(row=4, column=ci, value=h)
    header_style(cell, bg=GREEN, fg=WHITE)
    ws5.column_dimensions[get_column_letter(ci)].width = 20

for ri, r in enumerate(city_df.itertuples(), 5):
    bg = "E8F5E9" if ri % 2 == 0 else WHITE
    vals = [r.City, r.State, r.Orders, round(r.Revenue,0),
            round(r.Avg_Rating,2), r.Return_Rate]
    for ci, v in enumerate(vals, 2):
        cell = ws5.cell(row=ri, column=ci, value=v)
        cell.fill = PatternFill("solid", fgColor=bg)
        data_style(cell)
        cell.border = thin_border()

# Color scale on Revenue column
from openpyxl.formatting.rule import ColorScaleRule
ws5.conditional_formatting.add(
    f"E5:E{4+len(city_df)}",
    ColorScaleRule(start_type="min", start_color="FFCCCC",
                   mid_type="percentile", mid_value=50, mid_color="FFFF99",
                   end_type="max", end_color="00CC44")
)

# ==============================================================
# SHEET 6 — PAYMENT & CHANNEL
# ==============================================================
ws6 = wb.create_sheet("💳 Payment & Channel")
ws6.sheet_view.showGridLines = False

pay_df = df.groupby("Payment_Mode").agg(
    Transactions=("Order_ID","count"),
    Revenue=("Revenue","sum")
).reset_index().sort_values("Transactions", ascending=False)
pay_df["Txn_Share_Pct"] = round(pay_df["Transactions"]*100/pay_df["Transactions"].sum(),1)

ws6["B2"] = "Payment Mode & Channel Analysis"
ws6["B2"].font = Font(name="Calibri", size=14, bold=True, color=NAVY)

hdrs6 = ["Payment Mode","Transactions","Revenue (₹)","Txn Share %"]
for ci, h in enumerate(hdrs6, 2):
    cell = ws6.cell(row=4, column=ci, value=h)
    header_style(cell, bg="4A148C", fg=WHITE)
    ws6.column_dimensions[get_column_letter(ci)].width = 20

for ri, r in enumerate(pay_df.itertuples(), 5):
    bg = "F3E5F5" if ri % 2 == 0 else WHITE
    vals = [r.Payment_Mode, r.Transactions, round(r.Revenue,0), r.Txn_Share_Pct]
    for ci, v in enumerate(vals, 2):
        cell = ws6.cell(row=ri, column=ci, value=v)
        cell.fill = PatternFill("solid", fgColor=bg)
        data_style(cell)
        cell.border = thin_border()

# Pie chart
pie = PieChart()
pie.title = "Payment Mode Distribution"
pie_data = Reference(ws6, min_col=3, max_col=3, min_row=4, max_row=4+len(pay_df))
pie_cats = Reference(ws6, min_col=2, min_row=5, max_row=4+len(pay_df))
pie.add_data(pie_data, titles_from_data=True)
pie.set_categories(pie_cats)
pie.style = 10
ws6.add_chart(pie, "G4")

# ==============================================================
# SHEET 7 — RFM Segments
# ==============================================================
ws7 = wb.create_sheet("👥 RFM Segments")
ws7.sheet_view.showGridLines = False

latest = df["Date"].max()
rfm = df.groupby("Customer_ID").agg(
    Recency=("Date", lambda x: (latest - x.max()).days),
    Frequency=("Order_ID", "count"),
    Monetary=("Revenue", "sum")
).reset_index()

rfm["R"] = pd.qcut(rfm["Recency"],   5, labels=[5,4,3,2,1])
rfm["F"] = pd.qcut(rfm["Frequency"].rank(method="first"), 5, labels=[1,2,3,4,5])
rfm["M"] = pd.qcut(rfm["Monetary"],  5, labels=[1,2,3,4,5])
rfm["RFM_Score"] = rfm["R"].astype(int) + rfm["F"].astype(int) + rfm["M"].astype(int)

def segment(score):
    if score >= 13: return "Champions"
    if score >= 10: return "Loyal Customers"
    if score >= 7:  return "Potential Loyalists"
    if score >= 5:  return "At Risk"
    return "Lost Customers"

rfm["Segment"] = rfm["RFM_Score"].apply(segment)

ws7["B2"] = "RFM Customer Segmentation"
ws7["B2"].font = Font(name="Calibri", size=14, bold=True, color=NAVY)

seg_colors = {
    "Champions": "1B5E20", "Loyal Customers": "2E7D32",
    "Potential Loyalists": "F57F17", "At Risk": "E65100",
    "Lost Customers": "B71C1C"
}
seg_summary = rfm.groupby("Segment").agg(
    Customers=("Customer_ID","count"),
    Avg_Recency=("Recency","mean"),
    Avg_Frequency=("Frequency","mean"),
    Avg_Monetary=("Monetary","mean"),
    Total_Revenue=("Monetary","sum")
).reset_index().sort_values("Total_Revenue", ascending=False)

hdrs7 = ["Segment","Customers","Avg Recency (days)","Avg Frequency","Avg Spend (₹)","Total Revenue (₹)"]
for ci, h in enumerate(hdrs7, 2):
    cell = ws7.cell(row=4, column=ci, value=h)
    header_style(cell, bg="263238", fg=WHITE)
    ws7.column_dimensions[get_column_letter(ci)].width = 22

for ri, r in enumerate(seg_summary.itertuples(), 5):
    color = seg_colors.get(r.Segment, GREY_BG)
    vals = [r.Segment, r.Customers, round(r.Avg_Recency,0),
            round(r.Avg_Frequency,1), round(r.Avg_Monetary,0), round(r.Total_Revenue,0)]
    for ci, v in enumerate(vals, 2):
        cell = ws7.cell(row=ri, column=ci, value=v)
        if ci == 2:
            cell.font = Font(name="Calibri", size=10, bold=True, color=WHITE)
            cell.fill = PatternFill("solid", fgColor=color)
        else:
            cell.fill = PatternFill("solid", fgColor="FAFAFA")
            data_style(cell)
        cell.border = thin_border()
        cell.alignment = Alignment(horizontal="center", vertical="center")

# ── Save ──────────────────────────────────────────────────
output_path = "../excel/India_Retail_Analytics.xlsx"
wb.save(output_path)
print(f"✅ Excel workbook saved → {output_path}")
