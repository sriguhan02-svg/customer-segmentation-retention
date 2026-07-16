# Customer Segmentation & Retention Analytics (E-commerce)

RFM-based customer segmentation and cohort retention analysis on **800K+ real UK e-commerce transactions**, combining **Python, SQL, Excel, and Power BI** to identify high-value customer segments, measure customer retention, and generate business recommendations.

---

## 📊 Dashboard

![Retail Dashboard Demo](assets/retail_dashboard_demo.gif)

**Full Dashboard (PDF):** `assets/retail_dashboard.pdf`

**Editable Power BI Report:** `Retail_Dashboard.pbix`

---

## 📌 Business Question

**Which customers should this retailer prioritize retaining, and which customer segments deliver the highest return on marketing investment?**

---

## 🏗️ Project Architecture

```text
Online Retail II Dataset (1,067,371 transactions)
                │
                ▼
      clean_and_segment.py
      (Python + pandas ETL)
        • Cleans missing data
        • Removes duplicates
        • Flags cancelled orders
        • Computes RFM metrics
        • Assigns customer segments
                │
                ▼
        SQLite Database
     (processed/retail.db)
                │
      ┌─────────┴─────────┐
      │                   │
      ▼                   ▼
SQL Analysis         Excel Validation
(sql/sql_analysis.sql)   (processed/retail_analysis.xlsx)
      │
      ▼
Power BI Dashboard
(Retail_Dashboard.pbix)
      │
      ▼
Business Recommendation Memo
(reports/recommendation_memo.md)
```

---

## 🔑 Key Insights

The analysis was performed on **797,815 cleaned transaction records** after removing invalid and incomplete transactions.

### Revenue Concentration

- The **Champions** segment generates **69.2% of total revenue**.
- Revenue contribution:
  - **£12.02M** out of **£17.37M** total revenue.

### Highest ROI Retention Opportunity

The most valuable finding wasn't the highest-spending customers.

**At-Risk customers** have an average lifetime value of **£3,089.79**, which is **higher than Loyal customers (£2,596.84)**.

This indicates these customers have gone dormant rather than permanently churned, making them the strongest target for retention campaigns.

### Customer Retention

- Month-1 retention: **23.15%**
- Approximately **3 out of every 4 first-time customers never return**, making retention the retailer's biggest growth opportunity.

### Geographic Concentration Risk

- **82.8% of revenue** comes from the **United Kingdom**, indicating heavy dependence on a single market.

### Product Quality Signal

Several SKUs (including Cherry Lights variants) show cancellation rates between **32% and 63%**, indicating possible product-quality or listing issues requiring investigation.

### Seasonal Trend

Revenue consistently peaks between **September and November**, and the dashboard includes a **6-month revenue forecast** to support planning.

---

## 📈 Dashboard Highlights

### Executive Overview
- KPI cards
- Revenue trend
- Revenue by country
- Customer segmentation overview

### Customer Segmentation
- RFM analysis
- Segment revenue contribution
- Customer Lifetime Value (LTV)
- Segment distribution

### Cohort Retention
- Period-based cohort retention heatmap
- Monthly retention analysis

### Forecast & Risk Analysis
- Revenue forecasting
- Product cancellation rates
- Geographic revenue concentration

---

## 🛠️ Technology Stack

- Python
- pandas
- SQLite
- SQL
- Microsoft Excel
- Power BI
- DAX
- Power Query
- Git
- GitHub

---

## 📂 Repository Structure

```text
customer-segmentation-retention/
│
├── assets/
│   ├── retail_dashboard.pdf
│   └── retail_dashboard_demo.gif
│
├── processed/
│   └── retail_analysis.xlsx
│
├── reports/
│   └── recommendation_memo.md
│
├── sql/
│   └── sql_analysis.sql
│
├── clean_and_segment.py
├── Retail_Dashboard.pbix
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ▶️ How to Run

```bash
git clone https://github.com/sriguhan02-svg/customer-segmentation-retention.git
cd customer-segmentation-retention

python -m venv venv

# macOS/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate

pip install -r requirements.txt

# Place the Online Retail II dataset inside data/
python clean_and_segment.py --input data/online_retail_II.csv --out-dir processed

sqlite3 processed/retail.db < sql/sql_analysis.sql
```

Open **Retail_Dashboard.pbix** in Power BI Desktop and refresh the data source to your local `processed/` folder.

---

## 📚 Skills Demonstrated

- Customer Segmentation (RFM Analysis)
- Data Cleaning & ETL
- SQL Analytics
- Window Functions
- Common Table Expressions (CTEs)
- Cohort Retention Analysis
- Business KPI Development
- Forecasting in Power BI
- Dashboard Design
- Business Recommendation Writing
- Version Control using Git & GitHub

---

## 📖 What I Learned

- Applied RFM segmentation to solve a real business problem.
- Combined Python, SQL, Excel, and Power BI into an end-to-end analytics workflow.
- Built dashboards focused on business decisions rather than only visualizations.
- Converted analytical findings into actionable business recommendations.
- Improved data storytelling and stakeholder communication through documentation.

---

## 👨‍💻 Author

**Sriguhan K**

- GitHub: https://github.com/sriguhan02-svg
- LinkedIn: https://www.linkedin.com/in/sri-guhan-1ba29126a/

