import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_FILE = os.path.join(BASE_DIR, "data", "retail-sales-raw.csv")

df = pd.read_csv(INPUT_FILE)

print("ORIGINAL CATEGORY VALUES:")
print("=" * 40)

for value in df["category"].unique():
    print(repr(value))

print("\nCATEGORY VALUES AFTER CLEANING:")
print("=" * 40)

cleaned = (
    df["category"]
    .astype(str)
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
    .str.title()
)

for value in cleaned.unique():
    print(repr(value))