
import pandas as pd
import os

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(BASE_DIR, "data", "retail-sales-raw.csv")
OUTPUT_FILE = os.path.join(BASE_DIR, "output", "analysis_workbook.xlsx")

print("RETAIL SALES AND PROFIT ANALYSIS")
print("=" * 40)

# Load dataset
df = pd.read_csv(INPUT_FILE)

# Standardize category names and remove hidden whitespace
df["category"] = (
    df["category"]
    .astype(str)
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
    .str.title()
)

print("Total Records:", len(df))

# Convert date column
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Identify valid rows
valid = df.dropna(
    subset=[
        "date",
        "region",
        "category",
        "quantity",
        "unit_price",
        "unit_cost",
        "returned"
    ]
).copy()


import pandas as pd

# Create temporary test data
test_data = pd.DataFrame({
    "quantity": [5, -2, 3],
    "unit_price": [100, 200, 150],
    "unit_cost": [60, 120, 90],
    "returned": [0, 0, 1]
})

print("BEFORE VALIDATION")
print(test_data)

# Apply the same validation rules as the main script
valid = test_data.copy()

valid = valid[
    (valid["quantity"] > 0) &
    (valid["unit_price"] >= 0) &
    (valid["unit_cost"] >= 0) &
    (valid["returned"].isin([0, 1]))
].copy()

print("\nAFTER VALIDATION")
print(valid)

print("\nTEST RESULT")
if len(valid) == 2 and not (valid["quantity"] <= 0).any():
    print("PASS: Negative quantity was excluded.")
else:
    print("FAIL: Validation did not work.")


# Create month column
valid["month"] = valid["date"].dt.to_period("M").astype(str)

# Identify returned and non-returned transactions
sales_data = valid[valid["returned"] == 0].copy()

# Calculate KPIs
sales_data["net_sales"] = (
    sales_data["quantity"] * sales_data["unit_price"]
)

sales_data["cost"] = (
    sales_data["quantity"] * sales_data["unit_cost"]
)

sales_data["gross_profit"] = (
    sales_data["net_sales"] - sales_data["cost"]
)

# Overall KPIs
net_sales = sales_data["net_sales"].sum()
total_cost = sales_data["cost"].sum()
gross_profit = net_sales - total_cost

if net_sales != 0:
    gross_margin = (gross_profit / net_sales) * 100
else:
    gross_margin = None

return_rate = (
    valid["returned"].sum() / len(valid) * 100
    if len(valid) > 0 else None
)

# Group by month
monthly = sales_data.groupby("month").agg(
    net_sales=("net_sales", "sum"),
    cost=("cost", "sum"),
    gross_profit=("gross_profit", "sum")
).reset_index()

# Group by region
regional = sales_data.groupby("region").agg(
    net_sales=("net_sales", "sum"),
    cost=("cost", "sum"),
    gross_profit=("gross_profit", "sum")
).reset_index()

# Group by category
category = sales_data.groupby("category").agg(
    net_sales=("net_sales", "sum"),
    cost=("cost", "sum"),
    gross_profit=("gross_profit", "sum")
).reset_index()

# Group by month and category
monthly_category = sales_data.groupby(
    ["month", "category"]
).agg(
    net_sales=("net_sales", "sum"),
    cost=("cost", "sum"),
    gross_profit=("gross_profit", "sum")
).reset_index()

# KPI summary
summary = pd.DataFrame({
    "KPI": [
        "Valid Transactions",
        "Returned Transactions",
        "Net Sales",
        "Total Cost",
        "Gross Profit",
        "Gross Margin %",
        "Return Rate %"
    ],
    "Value": [
        len(valid),
        int(valid["returned"].sum()),
        net_sales,
        total_cost,
        gross_profit,
        gross_margin,
        return_rate
    ]
})

# Save analysis workbook
os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="KPI Summary", index=False)
    monthly.to_excel(writer, sheet_name="Monthly Analysis", index=False)
    regional.to_excel(writer, sheet_name="Regional Analysis", index=False)
    category.to_excel(writer, sheet_name="Category Analysis", index=False)
    monthly_category.to_excel(
        writer, sheet_name="Monthly Category", index=False
    )

print("Net Sales:", net_sales)
print("Gross Profit:", gross_profit)
print("Gross Margin %:", gross_margin)
print("Return Rate %:", return_rate)

print("Analysis completed!")
print("Saved to:", OUTPUT_FILE)
