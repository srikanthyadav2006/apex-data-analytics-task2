import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
import os

# =========================================================
# CREATE REQUIRED FOLDERS
# =========================================================

os.makedirs("../visualizations", exist_ok=True)
os.makedirs("../reports", exist_ok=True)
os.makedirs("../dashboard_mockup", exist_ok=True)

# =========================================================
# LOAD DATASET
# =========================================================

df = pd.read_csv("../dataset/cleaned_superstore.csv")

print("=" * 70)
print("TASK 2 - EXPLORATORY DATA ANALYSIS")
print("=" * 70)

# =========================================================
# DATASET INFORMATION
# =========================================================

print("\nFIRST 5 ROWS")
print(df.head())

print("\nDATASET INFO")
print(df.info())

# =========================================================
# DESCRIPTIVE STATISTICS
# =========================================================

statistics = df.describe()

print("\nDESCRIPTIVE STATISTICS")
print(statistics)

# Save descriptive statistics
statistics.to_csv("../reports/descriptive_statistics.csv")

# =========================================================
# KPI CALCULATIONS
# =========================================================

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order ID'].nunique()
average_discount = df['Discount'].mean()

kpi_summary = f"""
==================================================
KEY PERFORMANCE INDICATORS
==================================================

Total Sales      : {total_sales}

Total Profit     : {total_profit}

Total Orders     : {total_orders}

Average Discount : {average_discount}

==================================================
"""

print(kpi_summary)

# Save KPI summary
with open("../reports/kpi_summary.txt", "w") as file:
    file.write(kpi_summary)

# =========================================================
# VISUALIZATIONS
# =========================================================

sns.set()

# ---------------------------------------------------------
# SALES DISTRIBUTION
# ---------------------------------------------------------

plt.figure(figsize=(8,5))

sns.histplot(df['Sales'], bins=30)

plt.title("Sales Distribution")

plt.savefig("../visualizations/sales_distribution.png")

plt.close()

# ---------------------------------------------------------
# PROFIT DISTRIBUTION
# ---------------------------------------------------------

plt.figure(figsize=(8,5))

sns.histplot(df['Profit'], bins=30)

plt.title("Profit Distribution")

plt.savefig("../visualizations/profit_distribution.png")

plt.close()

# ---------------------------------------------------------
# ORDERS BY REGION
# ---------------------------------------------------------

plt.figure(figsize=(8,5))

sns.countplot(x='Region', data=df)

plt.title("Orders by Region")

plt.savefig("../visualizations/orders_by_region.png")

plt.close()

# ---------------------------------------------------------
# SALES BY CATEGORY
# ---------------------------------------------------------

category_sales = df.groupby('Category')['Sales'].sum()

plt.figure(figsize=(8,5))

category_sales.plot(kind='bar')

plt.title("Sales by Category")

plt.savefig("../visualizations/sales_by_category.png")

plt.close()

# ---------------------------------------------------------
# SALES VS PROFIT
# ---------------------------------------------------------

plt.figure(figsize=(8,5))

sns.scatterplot(
    x='Sales',
    y='Profit',
    data=df
)

plt.title("Sales vs Profit")

plt.savefig("../visualizations/sales_vs_profit.png")

plt.close()

# ---------------------------------------------------------
# DISCOUNT VS PROFIT
# ---------------------------------------------------------

plt.figure(figsize=(8,5))

sns.scatterplot(
    x='Discount',
    y='Profit',
    data=df
)

plt.title("Discount vs Profit")

plt.savefig("../visualizations/discount_vs_profit.png")

plt.close()

# ---------------------------------------------------------
# CORRELATION HEATMAP
# ---------------------------------------------------------

numeric_df = df.select_dtypes(include=['int64', 'float64'])

plt.figure(figsize=(10,6))

sns.heatmap(
    numeric_df.corr(),
    annot=True
)

plt.title("Correlation Heatmap")

plt.savefig("../visualizations/correlation_heatmap.png")

plt.close()

# ---------------------------------------------------------
# PAIRPLOT
# ---------------------------------------------------------

pairplot = sns.pairplot(
    df[['Sales', 'Profit', 'Quantity', 'Discount']]
)

pairplot.savefig("../visualizations/pairplot.png")

plt.close()

print("\nVISUALIZATIONS GENERATED SUCCESSFULLY")

# =========================================================
# SQL DATABASE
# =========================================================

conn = sqlite3.connect("../reports/superstore.db")

df.to_sql(
    "superstore",
    conn,
    if_exists="replace",
    index=False
)

# =========================================================
# SQL QUERIES
# =========================================================

queries = {

    "Top 5 Products by Sales":
    """
    SELECT "Product Name", SUM(Sales) AS Total_Sales
    FROM superstore
    GROUP BY "Product Name"
    ORDER BY Total_Sales DESC
    LIMIT 5;
    """,

    "Top Regions by Profit":
    """
    SELECT Region, SUM(Profit) AS Total_Profit
    FROM superstore
    GROUP BY Region
    ORDER BY Total_Profit DESC;
    """,

    "Monthly Sales Trend":
    """
    SELECT "Order Month", SUM(Sales) AS Monthly_Sales
    FROM superstore
    GROUP BY "Order Month"
    ORDER BY "Order Month";
    """,

    "Category Wise Sales":
    """
    SELECT Category, SUM(Sales) AS Total_Sales
    FROM superstore
    GROUP BY Category
    ORDER BY Total_Sales DESC;
    """,

    "Average Discount by Segment":
    """
    SELECT Segment, AVG(Discount) AS Avg_Discount
    FROM superstore
    GROUP BY Segment;
    """
}

# =========================================================
# SAVE SQL RESULTS
# =========================================================

sql_output = open("../reports/sql_query_results.txt", "w")

for title, query in queries.items():

    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    result = pd.read_sql_query(query, conn)

    print(result)

    sql_output.write("\n\n")
    sql_output.write("=" * 70)
    sql_output.write("\n")
    sql_output.write(title)
    sql_output.write("\n")
    sql_output.write("=" * 70)
    sql_output.write("\n")

    sql_output.write(result.to_string())

sql_output.close()

conn.close()

# =========================================================
# EDA REPORT
# =========================================================

eda_report = f"""
============================================================
TASK 2 - EXPLORATORY DATA ANALYSIS REPORT
============================================================

PROJECT OVERVIEW
------------------------------------------------------------
This project focuses on Exploratory Data Analysis
using the Superstore Sales Dataset.

TOOLS USED
------------------------------------------------------------
- Python
- Pandas
- Matplotlib
- Seaborn
- SQLite

ANALYSIS PERFORMED
------------------------------------------------------------
1. Descriptive Statistics
2. Univariate Analysis
3. Multivariate Analysis
4. SQL Business Analysis
5. KPI Analysis

VISUALIZATIONS GENERATED
------------------------------------------------------------
1. Sales Distribution
2. Profit Distribution
3. Orders by Region
4. Sales by Category
5. Sales vs Profit
6. Discount vs Profit
7. Correlation Heatmap
8. Pairplot

BUSINESS INSIGHTS
------------------------------------------------------------
1. Technology category generated high sales.
2. Discounts negatively affected profits.
3. Some regions generated strong profits.

KEY PERFORMANCE INDICATORS
------------------------------------------------------------
Total Sales       : {total_sales}

Total Profit      : {total_profit}

Total Orders      : {total_orders}

Average Discount  : {average_discount}

============================================================
PROJECT COMPLETED SUCCESSFULLY
============================================================
"""

with open("../reports/eda_report.txt", "w") as report:
    report.write(eda_report)

print("\nEDA REPORT GENERATED SUCCESSFULLY")

# =========================================================
# DASHBOARD MOCKUP IMAGE
# =========================================================

plt.figure(figsize=(10,6))

plt.text(0.1, 0.8, f"Total Sales: {round(total_sales,2)}", fontsize=15)
plt.text(0.1, 0.6, f"Total Profit: {round(total_profit,2)}", fontsize=15)
plt.text(0.1, 0.4, f"Total Orders: {total_orders}", fontsize=15)
plt.text(0.1, 0.2, f"Average Discount: {round(average_discount,2)}", fontsize=15)

plt.axis('off')

plt.savefig("../dashboard_mockup/dashboard_mockup.png")

plt.close()

print("\nDASHBOARD MOCKUP GENERATED SUCCESSFULLY")

# =========================================================
# FINAL MESSAGE
# =========================================================

print("\n" + "=" * 70)
print("TASK 2 COMPLETED SUCCESSFULLY")
print("=" * 70)

print("""
Generated Outputs:

VISUALIZATIONS
---------------
1. sales_distribution.png
2. profit_distribution.png
3. orders_by_region.png
4. sales_by_category.png
5. sales_vs_profit.png
6. discount_vs_profit.png
7. correlation_heatmap.png
8. pairplot.png

REPORTS
---------------
1. descriptive_statistics.csv
2. sql_query_results.txt
3. kpi_summary.txt
4. eda_report.txt
5. superstore.db

DASHBOARD
---------------
1. dashboard_mockup.png

All outputs generated automatically.
""")