# Power BI Dashboard — India Retail Analytics
## Complete Setup & DAX Measures Guide

---

## 📥 Step 1 — Import Data

1. Open **Power BI Desktop** (free download from Microsoft)
2. **Home → Get Data → Text/CSV**
3. Select: `data/processed/sales_cleaned.csv`
4. Click **Transform Data** (Power Query Editor opens)

### Power Query Transformations:
- Change `Date` column type → **Date**
- Change `Revenue`, `Unit_Price`, `Selling_Price` → **Decimal Number**
- Change `Units_Sold`, `Discount_%`, `Rating` → **Whole Number**
- **Close & Apply**

---

## 📅 Step 2 — Create Date Table (Best Practice)

In **Modeling tab → New Table**:

```dax
Date_Table = 
ADDCOLUMNS(
    CALENDAR(DATE(2023,1,1), DATE(2024,12,31)),
    "Year",        YEAR([Date]),
    "Month_Num",   MONTH([Date]),
    "Month_Name",  FORMAT([Date], "MMM"),
    "Quarter",     "Q" & ROUNDUP(MONTH([Date])/3, 0),
    "Week_Num",    WEEKNUM([Date]),
    "Day_Name",    FORMAT([Date], "DDD"),
    "Is_Weekend",  IF(WEEKDAY([Date],2) >= 6, "Weekend", "Weekday")
)
```

Then **create relationship**: `Date_Table[Date]` → `sales_cleaned[Date]`

---

## 📐 Step 3 — DAX Measures

Create these in **Modeling → New Measure**:

### Core KPIs
```dax
Total Revenue = SUM(sales_cleaned[Revenue])

Total Orders = COUNTROWS(sales_cleaned)

Avg Order Value = DIVIDE([Total Revenue], [Total Orders])

Total Units Sold = SUM(sales_cleaned[Units_Sold])

Unique Customers = DISTINCTCOUNT(sales_cleaned[Customer_ID])
```

### Return & Rating
```dax
Return Rate % = 
DIVIDE(
    COUNTROWS(FILTER(sales_cleaned, sales_cleaned[Return_Status] = "Yes")),
    [Total Orders]
) * 100

Avg Rating = AVERAGE(sales_cleaned[Rating])
```

### YoY Comparison
```dax
Revenue LY = 
CALCULATE([Total Revenue], SAMEPERIODLASTYEAR(Date_Table[Date]))

YoY Growth % = 
DIVIDE([Total Revenue] - [Revenue LY], [Revenue LY]) * 100

YoY Growth Arrow = 
IF([YoY Growth %] > 0, "▲ " & FORMAT([YoY Growth %], "0.0") & "%",
   "▼ " & FORMAT(ABS([YoY Growth %]), "0.0") & "%")
```

### Running Total
```dax
Revenue Running Total = 
CALCULATE(
    [Total Revenue],
    FILTER(
        ALLSELECTED(Date_Table[Date]),
        Date_Table[Date] <= MAX(Date_Table[Date])
    )
)
```

### Revenue Contribution %
```dax
Revenue % of Total = 
DIVIDE([Total Revenue], CALCULATE([Total Revenue], ALL(sales_cleaned)))
```

### Discount Analysis
```dax
Avg Discount % = AVERAGE(sales_cleaned[Discount_%])

Revenue Lost to Discounts = 
SUMX(sales_cleaned, 
    sales_cleaned[Unit_Price] * sales_cleaned[Units_Sold] - sales_cleaned[Revenue]
)
```

---

## 📊 Step 4 — Report Pages

### Page 1: Executive Summary
| Visual | Type | Fields |
|--------|------|--------|
| Total Revenue | Card | [Total Revenue] |
| Total Orders | Card | [Total Orders] |
| Avg Order Value | Card | [Avg Order Value] |
| Return Rate | Card | [Return Rate %] |
| Revenue by Month | Line Chart | Date[Month_Name] vs [Total Revenue] by Year |
| Revenue by Category | Donut Chart | Category vs [Total Revenue] |
| Top Cities | Bar Chart | City vs [Total Revenue] (Top N filter = 10) |

### Page 2: Product & Category Deep Dive
| Visual | Type | Fields |
|--------|------|--------|
| Category Matrix | Matrix | Category rows, Year columns, Revenue values |
| Units Sold Trend | Area Chart | Month vs Units_Sold by Category |
| Discount vs Revenue | Scatter | Discount% X axis, Revenue Y axis, Category legend |
| Top 10 Products | Bar Chart | Product vs Revenue (Top 10 filter) |

### Page 3: Geography
| Visual | Type | Fields |
|--------|------|--------|
| India Map | Filled Map | State field, Revenue as color saturation |
| City Table | Table | City, State, Orders, Revenue, Avg Rating |
| State Treemap | Treemap | State → City, Revenue size |

### Page 4: Customer Insights
| Visual | Type | Fields |
|--------|------|--------|
| Age Group Donut | Donut | Age_Group vs [Total Orders] |
| Gender Revenue | Clustered Bar | Gender by Age_Group vs Revenue |
| Payment Mode | Pie Chart | Payment_Mode vs [Total Orders] |
| Channel Comparison | Clustered Column | Channel vs Revenue, Orders |
| Rating Distribution | Histogram | Rating vs Count |

---

## 🎨 Step 5 — Theme & Branding

### Apply Custom Theme (JSON):
Save as `india_theme.json` and apply via **View → Themes → Browse**:

```json
{
  "name": "India Retail Analytics",
  "dataColors": [
    "#FF6600", "#003366", "#1B5E20", "#4A148C",
    "#B71C1C", "#E65100", "#006064", "#827717"
  ],
  "background": "#FFFFFF",
  "foreground": "#003366",
  "tableAccent": "#FF6600",
  "visualStyles": {
    "*": {
      "*": {
        "fontFamily": [{"value": "Segoe UI"}]
      }
    }
  }
}
```

### Visual Formatting Tips:
- All card backgrounds: `#FFF3E0` (light saffron)
- Chart titles: Bold, 14pt, Navy `#003366`
- Report background: White `#FFFFFF`
- Add India map as background image for Geography page
- Slicer: Year, Quarter, Category (place on all pages)

---

## 🔄 Step 6 — Slicers & Interactions

Add these **slicers** on every page:
1. Year (2023, 2024)
2. Quarter (Q1-Q4)
3. Category (multi-select)
4. Channel
5. City (search-enabled)

**Edit Interactions**: Make sure slicers filter all visuals on the page.

---

## 💾 Step 7 — Save & Share

1. Save as `India_Retail_Analytics.pbix`
2. **Publish to Power BI Service** (free with Microsoft account):
   - Home → Publish → Select workspace
3. **Export PDF** for static sharing: File → Export → PDF
4. Take **screenshots** of each page → save to `reports/` for GitHub

---

## 📌 Key DAX Tips for Beginners

| Concept | Example |
|---------|---------|
| SUM | `SUM(table[column])` |
| COUNT | `COUNTROWS(table)` |
| AVERAGE | `AVERAGE(table[column])` |
| FILTER | `CALCULATE(measure, FILTER(table, condition))` |
| DIVIDE (safe) | `DIVIDE(numerator, denominator, 0)` |
| IF logic | `IF(condition, "true result", "false result")` |

---

*Power BI file: `powerbi/India_Retail_Analytics.pbix`*
*Theme file: `powerbi/india_theme.json`*
