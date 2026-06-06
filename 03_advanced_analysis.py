"""
=============================================================
  India Retail Analytics — Advanced Analysis
  Cohort Analysis | RFM | Trend Decomposition | Insights
=============================================================
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings("ignore")

df = pd.read_csv("../data/processed/sales_cleaned.csv", parse_dates=["Date"])

print("=" * 60)
print("  INDIA RETAIL ANALYTICS — ADVANCED INSIGHTS REPORT")
print("=" * 60)

# ── 1. Quarterly YoY Comparison ───────────────────────────
print("\n📅 QUARTERLY YoY COMPARISON")
print("-" * 50)
qtr = df.groupby(["Year","Quarter"])["Revenue"].sum().unstack(0)
qtr["YoY_Growth_%"] = round((qtr[2024] - qtr[2023]) / qtr[2023] * 100, 2)
print(qtr.to_string())

# ── 2. Top 10 Products ───────────────────────────────────
print("\n\n🏆 TOP 10 PRODUCTS BY REVENUE")
print("-" * 50)
top_products = (df.groupby(["Product","Category"])
                  .agg(Orders=("Order_ID","count"),
                       Revenue=("Revenue","sum"))
                  .sort_values("Revenue", ascending=False)
                  .head(10))
top_products["Revenue_L"] = top_products["Revenue"].apply(lambda x: f"Rs.{x/100000:.1f}L")
print(top_products[["Revenue_L","Orders"]].to_string())

# ── 3. Weekend vs Weekday ────────────────────────────────
print("\n\n📆 WEEKEND vs WEEKDAY ANALYSIS")
print("-" * 50)
df["Is_Weekend"] = df["Day_of_Week"].isin(["Saturday","Sunday"])
wknd = df.groupby("Is_Weekend").agg(
    Orders=("Order_ID","count"),
    Revenue=("Revenue","sum"),
    Avg_Value=("Revenue","mean")
).rename(index={True:"Weekend", False:"Weekday"})
wknd["Revenue"] = wknd["Revenue"].apply(lambda x: f"Rs.{x:,.0f}")
wknd["Avg_Value"] = wknd["Avg_Value"].apply(lambda x: f"Rs.{x:,.0f}")
print(wknd.to_string())

# ── 4. Discount Effectiveness ────────────────────────────
print("\n\n💸 DISCOUNT EFFECTIVENESS ANALYSIS")
print("-" * 50)
bins = [-1, 0, 10, 20, 30]
labels = ["No Discount","1-10%","11-20%","21-25%"]
df["Discount_Band"] = pd.cut(df["Discount_%"], bins=bins, labels=labels)
disc = df.groupby("Discount_Band", observed=True).agg(
    Orders=("Order_ID","count"),
    Revenue=("Revenue","sum"),
    Avg_Rating=("Rating","mean"),
    Return_Rate=("Return_Status", lambda x: (x=="Yes").mean()*100)
).round(2)
print(disc.to_string())

# ── 5. Customer Repeat Purchase ──────────────────────────
print("\n\n👤 CUSTOMER PURCHASE FREQUENCY")
print("-" * 50)
cust_freq = df.groupby("Customer_ID")["Order_ID"].count()
print(f"One-time buyers      : {(cust_freq == 1).sum():,} ({(cust_freq==1).mean()*100:.1f}%)")
print(f"2-3 purchases        : {((cust_freq >= 2) & (cust_freq <= 3)).sum():,}")
print(f"4+ purchases         : {(cust_freq >= 4).sum():,}")
print(f"Avg purchases/cust   : {cust_freq.mean():.2f}")
print(f"Max purchases        : {cust_freq.max()}")

# ── 6. Category × Channel Matrix ─────────────────────────
print("\n\n📊 CATEGORY × CHANNEL REVENUE MATRIX (₹ Lakhs)")
print("-" * 50)
matrix = df.pivot_table(
    index="Category", columns="Channel",
    values="Revenue", aggfunc="sum"
) / 100000
print(matrix.round(1).to_string())

# ── 7. State-wise Market Share ───────────────────────────
print("\n\n🗺️  STATE-WISE MARKET SHARE")
print("-" * 50)
state_rev = df.groupby("State")["Revenue"].sum().sort_values(ascending=False)
total = state_rev.sum()
state_share = pd.DataFrame({
    "Revenue": state_rev.apply(lambda x: f"Rs.{x/100000:.1f}L"),
    "Share_%": (state_rev/total*100).round(2)
})
print(state_share.head(10).to_string())

# ── 8. Monthly Growth Rate ───────────────────────────────
print("\n\n📈 MONTHLY REVENUE GROWTH RATE (2024)")
print("-" * 50)
monthly = df[df["Year"]==2024].groupby("Month")["Revenue"].sum()
month_order = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
monthly = monthly.reindex([m for m in month_order if m in monthly.index])
monthly_growth = monthly.pct_change() * 100
for m, g in monthly_growth.dropna().items():
    arrow = "📈" if g > 0 else "📉"
    print(f"  {m:>4}: {arrow} {g:+.1f}%")

# ── 9. Save processed summary ────────────────────────────
summary = df.groupby(["Year","Quarter","Category","Channel"]).agg(
    Orders=("Order_ID","count"),
    Revenue=("Revenue","sum"),
    Units=("Units_Sold","sum"),
    Avg_Discount=("Discount_%","mean"),
    Avg_Rating=("Rating","mean")
).reset_index().round(2)
summary.to_csv("../data/processed/sales_summary.csv", index=False)
print("\n✅ Summary saved → data/processed/sales_summary.csv")
