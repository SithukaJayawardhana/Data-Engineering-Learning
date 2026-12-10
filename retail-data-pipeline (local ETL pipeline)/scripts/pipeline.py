
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


# 1. EXTRACT
def extract():
    df = pd.read_csv(DATA_DIR / "sales.csv")
    print("Extracted records:", len(df))
    return df


# 2. TRANSFORM
def transform(df):

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove missing required values
    df = df.dropna(
        subset=["order_id", "branch", "product",
                "quantity", "unit_price"]
    )

    # Remove invalid quantities and prices
    df = df[
        (df["quantity"] > 0) &
        (df["unit_price"] > 0)
    ].copy()

    # Standardize branch names
    df["branch"] = (
        df["branch"].str.strip().str.title()
    )

    # Calculate revenue
    df["revenue"] = (
        df["quantity"] * df["unit_price"]
    )

    print("Cleaned records:", len(df))
    return df


# 3. AGGREGATE
def aggregate(df):

    summary = (
        df.groupby("branch", as_index=False)
          ["revenue"].sum()
    )

    return summary


# 4. LOAD
def load(clean_data, summary):

    clean_data.to_csv(
        DATA_DIR / "clean_sales.csv",
        index=False
    )

    summary.to_csv(
        DATA_DIR / "branch_revenue.csv",
        index=False
    )

    print("Data loaded successfully!")


# PIPELINE ORCHESTRATION
def run_pipeline():

    raw_data = extract()

    clean_data = transform(raw_data)

    summary = aggregate(clean_data)

    load(clean_data, summary)

    print("\nBranch Revenue:")
    print(summary.to_string(index=False))

    print("\nPipeline completed!")


if __name__ == "__main__":
    run_pipeline()
