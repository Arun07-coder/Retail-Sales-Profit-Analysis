
import pandas as pd

# Test 1: Verify sales calculation
quantity = 5
unit_price = 100
expected_sales = 500

actual_sales = quantity * unit_price

print("TEST 1: Sales Calculation")
print("Expected:", expected_sales)
print("Actual:", actual_sales)
print("Result:", "PASS" if expected_sales == actual_sales else "FAIL")
print()


# Test 2: Verify gross profit calculation
sales = 1000
cost = 700
expected_profit = 300

actual_profit = sales - cost

print("TEST 2: Gross Profit Calculation")
print("Expected:", expected_profit)
print("Actual:", actual_profit)
print("Result:", "PASS" if expected_profit == actual_profit else "FAIL")
print()


# Test 3: Verify gross margin calculation
sales = 1000
profit = 250
expected_margin = 25

actual_margin = (profit / sales) * 100

print("TEST 3: Gross Margin Calculation")
print("Expected:", expected_margin)
print("Actual:", actual_margin)
print("Result:", "PASS" if expected_margin == actual_margin else "FAIL")
print()
