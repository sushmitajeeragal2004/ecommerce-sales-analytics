# 📊 E-Commerce Sales Analytics (Python + SQL)

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange)
![License](https://img.shields.io/badge/License-MIT-green)

A Python-based data analytics project that simulates an e-commerce business by generating synthetic sales data, storing it in a SQLite database, analyzing it using SQL and Pandas, and visualizing business insights with Matplotlib.

---

# Overview

Businesses generate thousands of transactions every day. This project demonstrates how raw sales data can be transformed into meaningful business insights using **Python**, **SQL**, **SQLite**, **Pandas**, and **Matplotlib**.

The project automatically generates realistic e-commerce data, stores it in a relational database, performs analytical SQL queries, and creates visual reports that help answer important business questions.

---

# Features

- Generate realistic e-commerce sales data
- Store data in a SQLite relational database
- Perform SQL-based sales analysis
- Calculate monthly revenue trends
- Identify top-selling products
- Analyze revenue by category
- Calculate repeat customer rate
- Find top customers by lifetime spending
- Generate charts automatically
- Export business insights to a report

---

# Tech Stack

- Python 3
- SQLite
- SQL
- Pandas
- Matplotlib
- Faker

---

# Project Structure

```text
ecommerce-sales-analytics/
│
├── src/
│   ├── generate_data.py
│   └── analysis.py
│
├── data/
│   └── ecommerce.db
│
├── charts/
│   ├── monthly_revenue.png
│   ├── top_products.png
│   └── category_share.png
│
├── insights_summary.txt
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🗄 Database Schema

```
customers
│
├── customer_id
├── name
├── city
└── signup_date

products
│
├── product_id
├── name
├── category
└── price

orders
│
├── order_id
├── customer_id
└── order_date

order_items
│
├── order_item_id
├── order_id
├── product_id
├── quantity
└── unit_price
```

The project follows a normalized relational database design where **Orders** and **Order Items** are stored separately, similar to real-world e-commerce systems.

---

# Project Workflow

```text
                          START
                            │
                            ▼
                Run generate_data.py
                            │
                            ▼
          Generate Synthetic E-commerce Data
                            │
        ┌───────────────────┼───────────────────┐
        ▼                   ▼                   ▼
   Customers           Products             Orders
                                                │
                                                ▼
                                          Order Items
                            │
                            ▼
             Store Data in SQLite Database
                    ecommerce.db
                            │
                            ▼
                 Run analysis.py Script
                            │
                            ▼
              Connect to SQLite Database
                            │
                            ▼
               Execute SQL Analytical Queries
                            │
        ┌───────────────┬───────────────┬───────────────┬───────────────┐
        ▼               ▼               ▼               ▼
 Monthly Revenue   Top Products   Category Share   Top Customers
        │               │               │               │
        └───────────────┴───────────────┴───────────────┘
                            │
                            ▼
              Load Results into Pandas DataFrames
                            │
                            ▼
                 Perform Data Analysis
                            │
                            ▼
           Generate Charts using Matplotlib
                            │
      ┌──────────────┬──────────────┬──────────────┐
      ▼              ▼              ▼
Monthly Revenue   Top Products   Category Share
     Chart            Chart          Pie Chart
                            │
                            ▼
          Generate Business Insights Report
                insights_summary.txt
                            │
                            ▼
                           END
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/sushmitajeeragal2004/ecommerce-sales-analytics.git
```

Move into the project directory

```bash
cd ecommerce-sales-analytics
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Project

### Step 1 – Generate Database

```bash
python src/generate_data.py
```

This script creates

```
data/ecommerce.db
```

---

### Step 2 – Run Analysis

```bash
python src/analysis.py
```

The program automatically

- Connects to the SQLite database
- Executes SQL queries
- Analyzes sales data
- Generates charts
- Creates a business insights report

---

# Analysis Performed

The project answers important business questions such as:

- What is the monthly revenue trend?
- Which products generate the highest revenue?
- Which product categories perform best?
- Who are the highest-value customers?
- What percentage of customers are repeat buyers?
- What is the total revenue generated?

---

# Output

After execution, the project generates:

```
charts/
│
├── monthly_revenue.png
├── top_products.png
└── category_share.png

insights_summary.txt
```

---

# Sample Output

## Monthly Revenue Trend

![Monthly Revenue](charts/monthly_revenue.png)

---

## Top 10 Products

![Top Products](charts/top_products.png)

---

## Revenue by Category

![Category Share](charts/category_share.png)

---

# Key Business Insights

The generated report includes:

- Total Revenue
- Best Performing Month
- Top Revenue Product
- Highest Revenue Category
- Repeat Customer Rate
- Top 5 Customers by Lifetime Spending

---

# Skills Demonstrated

- Python Programming
- SQL Queries
- SQLite Database
- Relational Database Design
- Pandas Data Analysis
- Data Visualization
- Business Analytics
- Data Processing
- Report Generation

---

# Future Improvements

- Streamlit Dashboard
- Power BI Dashboard
- Sales Forecasting using Machine Learning
- Customer Segmentation
- Product Recommendation System
- Interactive Plotly Visualizations
- Export Reports to Excel and PDF

---

# Author

Sushmita Jeeragal

- GitHub: https://github.com/sushmitajeeragal2004
- LinkedIn: https://www.linkedin.com/in/sushmita-jeeragal-b66866321/

---

# ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.

---