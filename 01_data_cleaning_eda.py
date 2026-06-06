"""
=============================================================
  India Retail Analytics — Data Cleaning & EDA
  Author : [Your Name]
  Date   : 2024
=============================================================
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings("ignore")

# ── 1. Load Raw Data ──────────────────────────────────────
df = pd.read_csv("../data/raw/sales_raw.csv")
print("Shape:", df.shape)
print("\nColumns:\n", df.columns.tolist())
print("\nData Types:\n", df.dtypes)
print("\nMissing Values:\n", df.isnull().sum())
print("\nDuplicates:", df.duplicated().sum())

# ── 2. Clean ─────────────────────────────────────────────
df["Date"] = pd.to_datetime(df["Date"])
df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce")
df["Units_Sold"] = pd.to_numeric(df["Units_Sold"], errors="coerce")
df.drop_duplicates(inplace=True)
df.dropna(subset=["Order_ID", "Revenue", "Date"], inplace=True)
df["Profit_Margin_%"] = round((df["Revenue"] / (df["Unit_Price"] * df["Units_Sold"])) * 100, 2)

# ── 3. Feature Engineering ────────────────────────────────
df["Week_Number"] = df["Date"].dt.isocalendar().week.astype(int)
df["Day_of_Week"] = df["Date"].dt.day_name()
df["Is_Weekend"] = df["Day_of_Week"].isin(["Saturday", "Sunday"]).astype(int)
df["Revenue_per_Unit"] = round(df["Revenue"] / df["Units_Sold"], 2)

# ── 4. KPI Summary ────────────────────────────────────────
print("\n===== KEY BUSINESS METRICS =====")
print(f"Total Revenue       : Rs. {df['Revenue'].sum():>15,.0f}")
print(f"Total Orders        : {len(df):>15,}")
print(f"Avg Order Value     : Rs. {df['Revenue'].mean():>15,.2f}")
print(f"Total Units Sold    : {df['Units_Sold'].sum():>15,}")
print(f"Unique Customers    : {df['Customer_ID'].nunique():>15,}")
print(f"Return Rate         : {(df['Return_Status']=='Yes').mean()*100:>14.1f}%")
print(f"Avg Rating          : {df['Rating'].mean():>15.2f}")

print("\n--- Revenue by Category ---")
print(df.groupby("Category")["Revenue"].sum().sort_values(ascending=False).apply(lambda x: f"Rs.{x:,.0f}"))

print("\n--- Top 5 Cities by Revenue ---")
print(df.groupby("City")["Revenue"].sum().sort_values(ascending=False).head(5).apply(lambda x: f"Rs.{x:,.0f}"))

print("\n--- Sales Channel Share ---")
print(df.groupby("Channel")["Revenue"].sum().apply(lambda x: f"Rs.{x:,.0f}"))

print("\n--- Payment Mode Preference ---")
print(df["Payment_Mode"].value_counts())

# ── 5. Save cleaned data ──────────────────────────────────
df.to_csv("../data/processed/sales_cleaned.csv", index=False)
print("\n✅ Cleaned data saved → data/processed/sales_cleaned.csv")
