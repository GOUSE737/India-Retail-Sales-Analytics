# 🇮🇳 India Retail Sales Analytics (2023–2024)

> **End-to-End Data Analytics Project** | MySQL · Excel · Tableau · Power BI · Python

---

## 📌 Project Overview

This project performs a **comprehensive analysis of retail sales data** across 15 major Indian cities, covering 2 years (2023–2024) with **5,000+ transactions** worth **₹17.6 Crores** in revenue.

The analysis spans the complete data analytics workflow — from raw data generation and SQL querying, to Excel dashboards, Tableau visualizations, and Power BI reports — making it a full-stack analytics portfolio project.

---

## 🎯 Business Problem

A mid-size Indian retail company wants to:
1. Understand **which product categories drive the most revenue**
2. Identify **top-performing cities and states**
3. Analyse **customer demographics and buying behavior**
4. Detect **seasonal trends** and quarterly YoY growth
5. Segment customers using **RFM analysis**
6. Evaluate **discount effectiveness** and return rates

---

## 📊 Key Findings

| Metric | Value |
|--------|-------|
| 💰 Total Revenue | ₹17.63 Crores |
| 📦 Total Orders | 5,000 |
| 👥 Unique Customers | 2,439 |
| 🛒 Avg Order Value | ₹35,255 |
| ⭐ Avg Rating | 4.03 / 5 |
| 🔁 Return Rate | 12.7% |

### 🔑 Top Insights
- **Electronics dominates** with 73.8% of total revenue
- **UPI is the #1 payment mode** (35% of all transactions)
- **Maharashtra leads** state-wise with 20.4% market share
- **Q1 2024 saw 26.7% YoY growth** — strongest quarter
- **Online channel** generates the highest revenue (₹6.77 Cr)
- **39.6% customers** are one-time buyers — retention opportunity

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|------|---------|
| 🐍 Python (Pandas, NumPy, OpenPyXL) | Data generation, cleaning, EDA, Excel automation |
| 🗄️ MySQL | Database schema, complex queries, stored procedures |
| 📊 Microsoft Excel | Multi-sheet workbook with pivot tables, charts, conditional formatting |
| 📈 Tableau | Interactive geographic and trend dashboards |
| ⚡ Power BI | Executive dashboards with DAX measures & custom theme |

---

## 📁 Project Structure

```
IndiaRetailAnalytics/
│
├── 📂 data/
│   ├── raw/
│   │   ├── sales_raw.csv              # 5,000 transaction records
│   │   └── generate_data.py           # Data generation script
│   └── processed/
│       ├── sales_cleaned.csv          # Cleaned + feature-engineered data
│       └── sales_summary.csv          # Aggregated KPI summary
│
├── 📂 sql/
│   └── 01_schema_and_queries.sql      # Schema, 12 analytical queries, RFM, stored procedure
│
├── 📂 excel/
│   └── India_Retail_Analytics.xlsx    # 7-sheet professional workbook
│
├── 📂 tableau/
│   └── Tableau_Dashboard_Guide.md     # Step-by-step dashboard setup guide
│
├── 📂 powerbi/
│   ├── PowerBI_Dashboard_Guide.md     # DAX measures & report guide
│   └── india_theme.json               # Custom Power BI color theme
│
├── 📂 notebooks/
│   ├── 01_data_cleaning_eda.py        # Data cleaning & exploratory analysis
│   ├── 02_excel_builder.py            # Automated Excel workbook generator
│   └── 03_advanced_analysis.py        # RFM, cohort, trend analysis
│
├── 📂 reports/
│   └── (Add dashboard screenshots here)
│
├── 📂 docs/
│   └── Data_Dictionary.md             # Column definitions
│
└── README.md
```

---

## 🚀 How to Run

### Prerequisites
```bash
pip install pandas numpy openpyxl
```

### Step 1 — Generate Raw Data
```bash
cd data/raw
python generate_data.py
```

### Step 2 — Clean & EDA
```bash
cd notebooks
python 01_data_cleaning_eda.py
```

### Step 3 — Build Excel Workbook
```bash
python 02_excel_builder.py
```

### Step 4 — Advanced Analysis
```bash
python 03_advanced_analysis.py
```

### Step 5 — MySQL Setup
```sql
-- Run in MySQL Workbench or CLI:
source sql/01_schema_and_queries.sql
```

### Step 6 — Tableau
Follow: `tableau/Tableau_Dashboard_Guide.md`

### Step 7 — Power BI
Follow: `powerbi/PowerBI_Dashboard_Guide.md`

---

## 🗄️ Database Schema

```
dim_customer ──┐
dim_product  ──┼── fact_sales
dim_location ──┘
```

**fact_sales** contains all 5,000 transactions with FK references to dimension tables (Star Schema design).

---

## 📈 Excel Workbook Sheets

| Sheet | Content |
|-------|---------|
| 📊 Dashboard | KPI summary cards |
| 📁 Raw Data | First 200 rows with filters |
| 📦 Category Analysis | Revenue, orders, discounts by category + bar chart |
| 📈 Monthly Trend | YoY monthly comparison + line chart |
| 🗺️ City-State | Geographic performance with color scale |
| 💳 Payment & Channel | Payment mode breakdown + pie chart |
| 👥 RFM Segments | Customer segmentation table |

---

## 🧮 SQL Highlights

- **Star Schema** with 3 dimension tables + 1 fact table
- **12 analytical queries** covering KPIs, trends, rankings
- **RFM segmentation** using window functions (NTILE)
- **YoY comparison** using CASE + GROUP BY
- **Stored procedure** for dynamic monthly reports
- **Views** for executive summary

---

## 📊 Dashboard Previews

> *Add screenshots of your Tableau and Power BI dashboards here*

| Dashboard | Tools |
|-----------|-------|
| Sales Overview | Power BI |
| Geographic Analysis | Tableau + Power BI |
| Customer Segmentation | Tableau |
| Monthly Trend | Excel + Power BI |

---

## 📚 Data Dictionary

| Column | Type | Description |
|--------|------|-------------|
| Order_ID | String | Unique order identifier (ORD10001+) |
| Date | Date | Transaction date (2023-01-01 to 2024-12-31) |
| Customer_ID | String | Unique customer identifier (CUST1000-3999) |
| City | String | One of 15 major Indian cities |
| State | String | Indian state |
| Category | String | Product category (5 categories) |
| Product | String | Specific product name |
| Unit_Price | Float | Original MRP in ₹ |
| Units_Sold | Int | Quantity purchased (1-10) |
| Discount_% | Int | Discount applied (0/5/10/15/20/25) |
| Revenue | Float | Net revenue after discount |
| Payment_Mode | String | UPI/Credit Card/Debit Card/Cash/EMI/Net Banking |
| Channel | String | Online/In-Store/Mobile App |
| Rating | Int | Customer rating (1-5) |
| Return_Status | String | Yes/No |

---

## 🤝 Connect With Me

- 💼 **LinkedIn**: [Your LinkedIn URL]
- 🐙 **GitHub**: [Your GitHub URL]
- 📧 **Email**: [Your Email]

---

## 📜 License

This project is open source under the [MIT License](LICENSE).

---

*Built with ❤️ as a Data Analytics Portfolio Project | India Retail Domain*
