# Retail Sales and Profitability Analysis

## Project Overview
This project analyzes simulated retail sales data to evaluate sales performance and profitability across different months, regions, and product categories.

The goal is to calculate key business metrics and identify trends that can support data-driven decision-making.

## Objectives
- Calculate Net Sales
- Calculate Total Cost
- Calculate Gross Profit
- Calculate Gross Margin Percentage
- Calculate Return Rate
- Analyze monthly sales and profitability
- Analyze regional performance
- Analyze category performance
- Generate an Excel analysis workbook

## Tools and Technologies
- Python
- Pandas
- Microsoft Excel / Google Sheets
- VS Code

## Dataset
The project uses a simulated retail sales dataset containing 525 records.

Fields used:
- Date
- Region
- Category
- Quantity
- Unit Price
- Unit Cost
- Returned

## Data Cleaning
- Standardized category names
- Removed leading and trailing whitespace from category labels
- Converted dates into datetime format
- Removed rows with missing required values
- Excluded invalid numeric records
- Excluded returned transactions from sales and profit calculations

## KPI Definitions

Net Sales = Quantity × Unit Price

Total Cost = Quantity × Unit Cost

Gross Profit = Net Sales − Total Cost

Gross Margin % = (Gross Profit / Net Sales) × 100

Return Rate % = Returned Transactions / Valid Transactions × 100

## Overall Results

| KPI | Result |
|---|---:|
| Total Records | 525 |
| Net Sales | 734120.00 |
| Gross Profit | 257901.32 |
| Gross Margin | 35.13% |
| Return Rate | 7.94% |

## Category Findings
- Electronics recorded the highest net sales at ₹196270.
- Electronics generated the highest gross profit at ₹69520.62.
- Home generated gross profit of ₹69342.56.
- Accessories had the lowest net sales among the four categories.

## Workbook Sheets
The generated Excel workbook contains:
1. KPI Summary
2. Monthly Analysis
3. Regional Analysis
4. Category Analysis
5. Monthly Category

## Project Structure

Retail_Profit_sales -2/
- data/
  - retail-sales-raw.csv
  - data-dictionary.csv
- scripts/
  - analyze_sales.py
  - check_categories.py
- output/
  - analysis_workbook.xlsx
- validation/
  - validation_results.csv
- README.md

## How to Run

Install required packages:

```bash
pip install pandas openpyxl
```

Run the analysis:

```bash
python scripts/analyze_sales.py
```

The output workbook will be saved in the output folder.

## Assumptions
- Returned transactions are excluded from net sales and gross profit calculations.
- Quantity and price values are treated as numeric.
- Category labels are standardized before grouping.
- Gross profit is calculated as sales revenue minus product cost.

## Limitations
- The dataset is simulated and may not reflect real retail business performance.
- The analysis does not include operating expenses, taxes, or shipping costs.
- Gross profit is not equivalent to net profit.
- The findings are based only on the provided dataset.

## Conclusion
This project demonstrates data cleaning, KPI calculation, grouping, and reporting using Python and Pandas. The results show that Electronics is the leading category in sales and gross profit, while monthly analysis helps identify changing performance trends.

