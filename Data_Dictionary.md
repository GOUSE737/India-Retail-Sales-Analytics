# 📚 Data Dictionary — India Retail Analytics

## Dataset: sales_raw.csv / sales_cleaned.csv

| Column | Data Type | Description | Example |
|--------|-----------|-------------|---------|
| Order_ID | String | Unique order identifier | ORD10001 |
| Date | Date | Transaction date (YYYY-MM-DD) | 2023-03-15 |
| Month | String | Abbreviated month | Mar |
| Year | Integer | Transaction year | 2023 |
| Quarter | String | Business quarter | Q1 |
| Customer_ID | String | Anonymized customer ID | CUST1234 |
| Gender | String | Customer gender | Male / Female / Other |
| Age_Group | String | Customer age bracket | 26-35 |
| City | String | Transaction city | Hyderabad |
| State | String | Indian state | Telangana |
| Channel | String | Purchase channel | Online / In-Store / Mobile App |
| Category | String | Product category | Electronics |
| Product | String | Product name | OnePlus Phone 12 |
| Unit_Price | Float | Original MRP (₹) | 24999.00 |
| Units_Sold | Integer | Quantity purchased | 1–10 |
| Discount_% | Integer | Discount percentage applied | 0/5/10/15/20/25 |
| Selling_Price | Float | Price after discount (₹) | 22499.10 |
| Revenue | Float | Total revenue for order (₹) | 22499.10 |
| Payment_Mode | String | Payment method used | UPI |
| Rating | Integer | Customer satisfaction (1–5) | 4 |
| Return_Status | String | Order returned | Yes / No |

## Engineered Columns (in sales_cleaned.csv)

| Column | Description |
|--------|-------------|
| Week_Number | ISO week number of transaction |
| Day_of_Week | Name of day (Monday-Sunday) |
| Is_Weekend | 1 = Saturday/Sunday, 0 = Weekday |
| Revenue_per_Unit | Revenue ÷ Units_Sold |
| Profit_Margin_% | (Revenue / Unit_Price × Units_Sold) × 100 |

## Summary: sales_summary.csv

Aggregated at Year × Quarter × Category × Channel level with:
Orders, Revenue, Units, Avg_Discount, Avg_Rating

## Cities & States Mapping

| City | State | Zone |
|------|-------|------|
| Mumbai | Maharashtra | West |
| Pune | Maharashtra | West |
| Nagpur | Maharashtra | West |
| Delhi | Delhi | North |
| Jaipur | Rajasthan | North |
| Lucknow | Uttar Pradesh | North |
| Bengaluru | Karnataka | South |
| Hyderabad | Telangana | South |
| Chennai | Tamil Nadu | South |
| Visakhapatnam | Andhra Pradesh | South |
| Kolkata | West Bengal | East |
| Ahmedabad | Gujarat | West |
| Surat | Gujarat | West |
| Bhopal | Madhya Pradesh | Central |
| Indore | Madhya Pradesh | Central |
