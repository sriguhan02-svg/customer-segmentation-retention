"""
Online Retail II — Cleaning + RFM Segmentation Pipeline

USAGE:
    python clean_and_segment.py --input online_retail_II.csv --out-dir processed
"""

import argparse
import logging
import sqlite3
from pathlib import Path

import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
log = logging.getLogger(__name__)


def load_raw(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, encoding="ISO-8859-1")
    df.columns = [c.strip().replace(" ", "_") for c in df.columns]
    log.info(f"Loaded {len(df):,} raw rows")
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Every drop/fix is logged so the process is documented, not hidden."""
    before = len(df)

    # 1. Drop rows with no CustomerID — can't attribute to a customer, useless for RFM
    df = df.dropna(subset=["Customer_ID"])
    log.info(f"Dropped {before - len(df):,} rows with missing Customer_ID")

    # 2. Cancelled orders: Invoice starting with 'C' — exclude from revenue, keep for return-rate analysis
    df["is_cancelled"] = df["Invoice"].astype(str).str.startswith("C")
    cancelled_count = df["is_cancelled"].sum()
    log.info(f"Flagged {cancelled_count:,} cancelled-order rows (kept, flagged not dropped)")

    # 3. Remove non-positive price/quantity on non-cancelled rows (data errors, not real transactions)
    before2 = len(df)
    bad = (~df["is_cancelled"]) & ((df["Quantity"] <= 0) | (df["Price"] <= 0))
    df = df[~bad]
    log.info(f"Dropped {before2 - len(df):,} rows with non-positive price/qty on non-cancelled orders")

    # 4. Standardize country names
    df["Country"] = df["Country"].str.strip().replace({"EIRE": "Ireland", "RSA": "South Africa"})

    # 5. Deduplicate exact duplicate rows
    before3 = len(df)
    df = df.drop_duplicates()
    log.info(f"Dropped {before3 - len(df):,} exact duplicate rows")

    # 6. Parse date, compute line revenue
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["Revenue"] = df["Quantity"] * df["Price"]

    df["Customer_ID"] = df["Customer_ID"].astype(int)
    log.info(f"Final clean row count: {len(df):,}")
    return df


def compute_rfm(df: pd.DataFrame) -> pd.DataFrame:
    """RFM = Recency, Frequency, Monetary — the standard segmentation technique."""
    valid = df[~df["is_cancelled"]]
    snapshot_date = valid["InvoiceDate"].max() + pd.Timedelta(days=1)

    rfm = valid.groupby("Customer_ID").agg(
        recency=("InvoiceDate", lambda x: (snapshot_date - x.max()).days),
        frequency=("Invoice", "nunique"),
        monetary=("Revenue", "sum"),
    ).reset_index()

    # Score 1-5 on each dimension (5 = best) using quintiles
    rfm["r_score"] = pd.qcut(rfm["recency"], 5, labels=[5, 4, 3, 2, 1]).astype(int)
    rfm["f_score"] = pd.qcut(rfm["frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    rfm["m_score"] = pd.qcut(rfm["monetary"], 5, labels=[1, 2, 3, 4, 5]).astype(int)
    rfm["rfm_score"] = rfm["r_score"] + rfm["f_score"] + rfm["m_score"]

    def tier(row):
        if row.r_score >= 4 and row.f_score >= 4:
            return "Champions"
        if row.r_score >= 4 and row.f_score < 4:
            return "New/Promising"
        if row.r_score >= 3 and row.f_score >= 3:
            return "Loyal"
        if row.r_score <= 2 and row.f_score >= 4:
            return "At Risk"
        if row.r_score <= 2 and row.f_score <= 2:
            return "Lost"
        return "Needs Attention"

    rfm["segment"] = rfm.apply(tier, axis=1)
    log.info("Segment counts:\n" + rfm["segment"].value_counts().to_string())
    return rfm


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--out-dir", default="processed")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    df = load_raw(Path(args.input))
    df = clean(df)
    rfm = compute_rfm(df)

    conn = sqlite3.connect(out_dir / "retail.db")
    df.to_sql("transactions", conn, if_exists="replace", index=False)
    rfm.to_sql("customer_rfm", conn, if_exists="replace", index=False)
    conn.close()

    df.to_csv(out_dir / "transactions_clean.csv", index=False)
    rfm.to_csv(out_dir / "customer_rfm.csv", index=False)

    log.info(f"Done. SQLite DB + CSVs written to {out_dir}/")


if __name__ == "__main__":
    main()