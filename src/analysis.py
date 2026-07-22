"""
analysis.py
-----------
This script connects to the SQLite e-commerce database,
runs SQL queries using Pandas, generates business insights,
creates charts, and saves a summary report.

Run:
    python src/analysis.py
"""

import sqlite3
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------------------------------
# Project Paths
# -------------------------------------------------------

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# SQLite database location
DB_PATH = BASE_DIR / "data" / "ecommerce.db"

# Folder to save generated charts
CHARTS_DIR = BASE_DIR / "charts"
CHARTS_DIR.mkdir(exist_ok=True)

# -------------------------------------------------------
# Matplotlib Configuration
# -------------------------------------------------------

# Default chart size
plt.rcParams["figure.figsize"] = (9, 5)

# Make chart titles bold
plt.rcParams["axes.titleweight"] = "bold"


def get_conn():
    """
    Create and return a connection to the SQLite database.
    """
    return sqlite3.connect(DB_PATH)


def monthly_revenue(conn):
    """
    Calculate monthly revenue from all orders.

    Revenue = Quantity × Unit Price

    Creates:
        monthly_revenue.png
    """

    # SQL query to calculate revenue month-wise
    q = """
    SELECT strftime('%Y-%m', o.order_date) AS month,
           ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    GROUP BY month
    ORDER BY month;
    """

    # Load SQL result into a DataFrame
    df = pd.read_sql_query(q, conn)

    # Create line chart
    plt.figure()
    plt.plot(df["month"], df["revenue"], marker="o", color="#2563EB")

    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue (₹)")
    plt.xticks(rotation=60)

    plt.tight_layout()

    # Save chart
    plt.savefig(CHARTS_DIR / "monthly_revenue.png", dpi=140)

    plt.close()

    return df


def top_products(conn):
    """
    Find the Top 10 products based on total revenue.

    Creates:
        top_products.png
    """

    # SQL query to calculate product-wise revenue
    q = """
    SELECT p.name,
           p.category,
           SUM(oi.quantity) AS units_sold,
           ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue
    FROM order_items oi
    JOIN products p
        ON p.product_id = oi.product_id
    GROUP BY p.product_id
    ORDER BY revenue DESC
    LIMIT 10;
    """

    df = pd.read_sql_query(q, conn)

    # Create horizontal bar chart
    plt.figure()
    plt.barh(df["name"][::-1], df["revenue"][::-1], color="#2563EB")

    plt.title("Top 10 Products by Revenue")
    plt.xlabel("Revenue (₹)")

    plt.tight_layout()

    # Save chart
    plt.savefig(CHARTS_DIR / "top_products.png", dpi=140)

    plt.close()

    return df


def category_share(conn):
    """
    Calculate revenue contribution of each product category.

    Creates:
        category_share.png
    """

    # SQL query to calculate revenue category-wise
    q = """
    SELECT p.category,
           ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue
    FROM order_items oi
    JOIN products p
        ON p.product_id = oi.product_id
    GROUP BY p.category
    ORDER BY revenue DESC;
    """

    df = pd.read_sql_query(q, conn)

    # Create pie chart
    plt.figure()

    plt.pie(
        df["revenue"],
        labels=df["category"],
        autopct="%1.1f%%",
        colors=plt.cm.Blues_r(range(40, 40 + 40 * len(df), 40))
    )

    plt.title("Revenue Share by Category")

    plt.tight_layout()

    # Save chart
    plt.savefig(CHARTS_DIR / "category_share.png", dpi=140)

    plt.close()

    return df


def repeat_customer_rate(conn):
    """
    Calculate the percentage of customers
    who placed more than one order.
    """

    q = """
    SELECT ROUND(
        100.0 *
        COUNT(CASE WHEN order_count > 1 THEN 1 END)
        / COUNT(*), 2
    ) AS repeat_pct
    FROM (
        SELECT customer_id,
               COUNT(*) AS order_count
        FROM orders
        GROUP BY customer_id
    );
    """

    return pd.read_sql_query(q, conn)["repeat_pct"].iloc[0]


def top_customers(conn):
    """
    Find the Top 5 customers based on
    lifetime spending.
    """

    q = """
    SELECT c.name,
           c.city,
           COUNT(DISTINCT o.order_id) AS total_orders,
           ROUND(SUM(oi.quantity * oi.unit_price), 2) AS lifetime_spend
    FROM customers c
    JOIN orders o
        ON o.customer_id = c.customer_id
    JOIN order_items oi
        ON oi.order_id = o.order_id
    GROUP BY c.customer_id
    ORDER BY lifetime_spend DESC
    LIMIT 5;
    """

    return pd.read_sql_query(q, conn)


def main():
    """
    Main function.

    Executes all analysis,
    generates charts,
    prints insights,
    and saves a summary report.
    """

    # Connect to the database
    conn = get_conn()

    # Run all analytical queries
    rev_df = monthly_revenue(conn)
    top_df = top_products(conn)
    cat_df = category_share(conn)
    repeat_pct = repeat_customer_rate(conn)
    top_cust_df = top_customers(conn)

    # Close database connection
    conn.close()

    # Calculate overall business metrics
    total_revenue = rev_df["revenue"].sum()

    best_month = rev_df.loc[rev_df["revenue"].idxmax()]

    best_product = top_df.iloc[0]

    best_category = cat_df.iloc[0]

    # Prepare summary report
    summary_lines = [
        "E-COMMERCE SALES ANALYTICS — KEY INSIGHTS",
        "=" * 45,
        f"Total revenue analyzed        : Rs. {total_revenue:,.2f}",
        f"Best performing month         : {best_month['month']} (Rs. {best_month['revenue']:,.2f})",
        f"Top product by revenue        : {best_product['name']} (Rs. {best_product['revenue']:,.2f})",
        f"Top category by revenue       : {best_category['category']} (Rs. {best_category['revenue']:,.2f})",
        f"Repeat customer rate          : {repeat_pct}%",
        "",
        "Top 5 customers by lifetime spend:",
    ]

    # Add each top customer to the report
    for _, row in top_cust_df.iterrows():
        summary_lines.append(
            f"  - {row['name']} ({row['city']}): "
            f"Rs. {row['lifetime_spend']:,.2f} "
            f"across {row['total_orders']} orders"
        )

    # Convert report into text
    summary_text = "\n".join(summary_lines)

    # Display summary in terminal
    print(summary_text)

    # Save summary to a text file
    with open(BASE_DIR / "insights_summary.txt", "w") as f:
        f.write(summary_text + "\n")

    print(f"\nCharts saved to: {CHARTS_DIR}")


# Entry point of the program
if __name__ == "__main__":
    main()