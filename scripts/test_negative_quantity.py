
import pandas as pd

test_data = pd.DataFrame({
    "quantity": [5, -2, 3],
    "unit_price": [100, 200, 150],
    "unit_cost": [60, 120, 90],
    "returned": [0, 0, 1]
})

print("BEFORE VALIDATION:")
print(test_data)

valid = test_data.copy()

valid = valid[
    (valid["quantity"] > 0) &
    (valid["unit_price"] >= 0) &
    (valid["unit_cost"] >= 0) &
    (valid["returned"].isin([0, 1]))
].copy()

print("\nAFTER VALIDATION:")
print(valid)

print("\nTEST RESULT:")

if len(valid) == 2 and not (valid["quantity"] <= 0).any():
    print("PASS: Negative quantity was excluded.")
else:
    print("FAIL: Validation did not work.")
