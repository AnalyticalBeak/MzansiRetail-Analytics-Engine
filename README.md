# 🇿🇦 MzansiRetail Analytics Engine

[![Live Interactive Dashboard](https://img.shields.io/badge/Power_BI-Interactive_Report-yellow?style=for-the-badge&logo=powerbi)](https://app.powerbi.com/view?r=eyJrIjoiNTk1N2ZkMjktM2NlMi00NTdiLTg3NDEtZGY1MjM2YzVlNTliIiwidCI6IjMyZWIxYjBhLWMwMmItNDBjNC04MzNiLTU4MjMxNWFiOTMzNiJ9)

## 📌 Project Overview
**MzansiRetail Analytics Engine** is an enterprise-grade, end-to-end data engineering portfolio project built by **AnalyticalBeak**. It showcases a professional data architecture spanning a Python automated ETL pipeline, a PostgreSQL data warehouse (`retail_analytics_db`), advanced SQL analytical views, and an executive-level Power BI report tailored to the South African retail market.

👉 **[Click Here to Launch Full-Screen Interactive MzansiRetail Dashboard](https://app.powerbi.com/view?r=eyJrIjoiNTk1N2ZkMjktM2NlMi00NTdiLTg3NDEtZGY1MjM2YzVlNTliIiwidCI6IjMyZWIxYjBhLWMwMmItNDBjNC04MzNiLTU4MjMxNWFiOTMzNiJ9)**

---

## 📸 Dashboard Preview

![Executive Sales Dashboard Preview](./dashboard_preview.png)

---

## 🛠️ Data Architecture & Engineering Pipeline

### 1. Python ETL & PostgreSQL Data Warehouse (`retail_analytics_db`)
- **Python Automation (`etl_pipeline.py`):** Configured with robust authentication and mock data generation to seed relational tables.
- **Star Schema Relational Tables:** Fully populated relational core featuring 6 core tables (`Transactions`, `Customers`, `Products`, `Stores`, and dynamic date/calendar dimensions).
- **Advanced SQL Views (`analytics_views.sql`):** Engineered custom PostgreSQL analytical views:
  - `vw_customer_rfm`: Computes Recency, Frequency, and Monetary scores to segment South African consumer behavior.
  - `vw_store_sales_performance`: Aggregates regional performance across local storefronts and provinces (Gauteng, Western Cape, KwaZulu-Natal).

### 2. Star Schema Data Model (Power BI Desktop)
High-performance Star Schema data model utilizing a $1:*$ relationship strategy connecting dimension tables to the central fact table:
- `Transactions` (Fact Table)
- `Customers` (Dimension Table via `CustomerID`)
- `Products` (Dimension Table via `ProductID`)
- `Stores` (Dimension Table via `StoreID`)
- `Dim_Date` (Dimension Table via `Date`)

---

## 🧮 Key DAX Measures Created

To analyze the business process without affecting data storage performance, all key business metrics were calculated using explicit DAX measures stored in a dedicated `_Measures` table:

```dax
-- 1. Total Revenue
Total Revenue = 
SUMX(
    Transactions,
    Transactions[Quantity] * RELATED(Products[UnitPrice]) * (1 - Transactions[Discount])
)
```

```dax
-- 2. Total Cost
Total Cost = 
SUMX(
    Transactions,
    Transactions[Quantity] * RELATED(Products[CostPrice])
)
```

```dax
-- 3. Total Profit
Total Profit = [Total Revenue] - [Total Cost]
```

```dax
-- 4. Profit Margin %
Profit Margin % = 
DIVIDE([Total Profit], [Total Revenue], 0)
```

```dax
-- 5. Total Orders
Total Orders = DISTINCTCOUNT(Transactions[TransactionID])
```
## 💡 Insight & advice

* **Customer Retention & Win-Back:** Customers from lower-scoring retention groups (`Potential Loyalist` and `At Risk`) account for **16.3%** of past sales (**R 217,350** total; R 214,500 Potential Loyalist and R 2,850 At Risk). Offering a targeted win-back incentive to re-engage these 18 customers can help preserve meaningful recurring revenue.
* **Store and outlet price promotions:** Whilst high selling stores/ outlets support leading edge sales performance – price promotions differ between stores. Analysing price promotion levels on low margin products assists to safeguard net profits.
* **Areas for growth:** Monitoring sales volumes and average spend within specific geographical areas (Gauteng, Western Cape and KwaZulu Natal) enables identification of where to optimally deploy localised sales offers and manage product supply to maximise benefit.

## ⚙️ Setup & Run Order

1. Install python packages.
```bash
pip install -r requirements.txt
```
2. Set-up and populate database
Edit the database details within etl_pipeline.py. Then execute this script to set up the database (called retail_analytics_db) and import the South African retail data:
```bash
python etl_pipeline.py
```
3. Generate analysis views
Run analytics_views.sql on retail_analytics_db to produce vw_customer_rfm and vw_store_sales_performance.
4. View Power BI dashboard
Launch Power BI desktop and open MzansiRetail_Dashboard.pbix (or open the online version of this report – see link at the top of this web page).
