"""Basic sales summary using SQLite, pandas, and matplotlib."""

from pathlib import Path
import sqlite3

import matplotlib.pyplot as plt
import pandas as pd


DB_PATH = Path(__file__).with_name("sales_data.db")
CHART_PATH = Path(__file__).with_name("sales_chart.png")

QUERY = """
SELECT
    product,
    SUM(quantity) AS total_qty,
    ROUND(SUM(quantity * price), 2) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;
"""


def fetch_sales_summary(db_path: Path = DB_PATH) -> pd.DataFrame:
    """Run the aggregation query and return results as a DataFrame."""
    if not db_path.exists():
        raise FileNotFoundError(
            f"{db_path} not found. Run build_sales_db.py to create the dataset."
        )

    with sqlite3.connect(db_path) as conn:
        return pd.read_sql_query(QUERY, conn)


def display_results(df: pd.DataFrame) -> None:
    """Print the aggregated sales table and overall totals."""
    print("Sales Summary by Product")
    print(df.to_string(index=False))
    total_qty = int(df["total_qty"].sum())
    total_revenue = df["revenue"].sum()
    print(f"\nTotal units sold: {total_qty}")
    print(f"Total revenue: ${total_revenue:,.2f}")


def plot_revenue_chart(df: pd.DataFrame, chart_path: Path = CHART_PATH) -> Path:
    """Create and save a simple bar chart of revenue by product."""
    ax = df.plot(kind="bar", x="product", y="revenue", legend=False, color="#5A6ACF")
    ax.set_xlabel("Product")
    ax.set_ylabel("Revenue (USD)")
    ax.set_title("Revenue by Product")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(chart_path)
    plt.close()
    return chart_path


def main() -> None:
    df = fetch_sales_summary()
    display_results(df)
    chart_path = plot_revenue_chart(df)
    print(f"\nBar chart saved to {chart_path.resolve()}")


if __name__ == "__main__":
    main()

