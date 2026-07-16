# Customer Segmentation & Retention Analytics (E-commerce)

RFM-based customer segmentation and cohort retention analysis on 800K+ real UK e-commerce transactions, with a Power BI dashboard and a business-facing recommendation memo.

## 📊 Dashboard

![Dashboard walkthrough](assets/retail_dashboard_demo.gif)

Full PDF export (all 4 pages, including the retention heatmap): [`assets/retail_dashboard.pdf`](assets/retail_dashboard.pdf) · Editable file: [`Retail_Dashboard.pbix`](Retail_Dashboard.pbix)

## 📌 Business Question

*Which customers should this retailer prioritize retaining, and which segments are worth the marketing spend?*

## 🏗️ Architecture

```
Raw transactions (Online Retail II, UCI/Kaggle — 1,067,371 rows)
        │
        ▼
clean_and_segment.py (Python, pandas)
   • drops rows with no Customer_ID, flags cancelled orders
   • removes data-entry errors, dedupes
   • computes RFM (Recency, Frequency, Monetary) scores
   • segments customers into 6 tiers via quintile scoring
        │
        ▼
SQLite (processed/retail.db) + clean CSVs
        │
        ├──► sql_analysis.sql      (window functions, CTEs, cohort logic)
        ├──► cohort_export.py      (period-based cohort retention table)
        ├──► Excel                 (pivot dashboard, independent validation)
        └──► Power BI              (4-page dashboard, DAX, cohort heatmap)
                │
                ▼
        recommendation_memo.md (business-facing findings & actions)
```

## 🔑 Key Insights

*(All figures computed directly from 797,815 cleaned transaction records — see `sql_analysis.sql` and `recommendation_memo.md` for full detail)*

- **Revenue is highly concentrated**: the top 25% of customers (Champions segment) generate **69.2%** of total revenue (£12.02M of £17.37M).
- **The highest-ROI retention target isn't who you'd expect**: At-Risk customers have a higher average lifetime value (**£3,089.79**) than Loyal customers (£2,596.84) — they haven't churned by preference, they've gone dormant. This is the strongest actionable finding in the project (see memo for the full recommendation).
- **Month-1 retention is 23.15%** (cohort-weighted) — roughly 3 in 4 first-time customers never return, which frames retention as the central growth lever, not acquisition.
- **Geographic concentration risk**: 82.8% of revenue comes from the UK alone.
- **Product quality signal**: several SKUs (e.g., Cherry Lights variants) show 32-63% cancellation rates, well above the general baseline — a candidate for a listing/quality-team follow-up, not just a sales metric.
- **Seasonal pattern**: revenue consistently spikes Sept-Nov each year (pre-holiday buying), with a 6-month forecast built into the dashboard.

## 🛠️ Tech Stack

Python (pandas) · SQLite · SQL (window functions, CTEs, HAVING) · Microsoft Excel (PivotTables) · Power BI (DAX, Power Query, conditional formatting)

## 📂 Repository Structure

```
customer-segmentation-retention/
├── clean_and_segment.py       # ETL + RFM segmentation
├── cohort_export.py           # period-based cohort retention export
├── sql_analysis.sql           # 8 analytical queries
├── recommendation_memo.md     # business-facing recommendation
├── retail_analysis.xlsx       # Excel pivot dashboard
├── Retail_Dashboard.pbix      # Power BI file
├── requirements.txt
├── assets/
│   ├── retail_dashboard.pdf
│   └── retail_dashboard_demo.gif
└── processed/                 # generated CSVs + retail.db (gitignored)
```

## ▶️ How to Run

```bash
git clone https://github.com/<your-username>/customer-segmentation-retention.git
cd customer-segmentation-retention

python -m venv venv && source venv/bin/activate
pip install -r requirements.txt

# Download "Online Retail II" from Kaggle/UCI into data/online_retail_II.csv, then:
python clean_and_segment.py --input data/online_retail_II.csv --out-dir processed
python cohort_export.py --db processed/retail.db --out processed/cohort_retention.csv
sqlite3 processed/retail.db < sql_analysis.sql
```

Open `Retail_Dashboard.pbix` in Power BI Desktop and refresh the data source to point at your local `processed/` folder.

## 📌 What I Learned

- Applying RFM segmentation as a real business technique, not just a clustering exercise — and validating it two independent ways (pandas quintile scoring vs. a pure-SQL rule-based check)
- Building a proper cohort retention table (period-based, not calendar-based) — the difference between a portfolio piece and a production-quality analysis
- Writing findings as a prioritized, ROI-ranked business recommendation instead of just presenting charts
- Debugging Power BI's conditional-formatting rendering behavior on export to get a reliable, presentable final asset

## 👨‍💻 Author

Sriguhan K — [LinkedIn](https://linkedin.com/in/sri-guhan-1ba29126a) · [GitHub](https://github.com/sriguhan)
