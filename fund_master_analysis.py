import pandas as pd
import os

base_dir = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.join(
    base_dir,
    "data",
    "raw",
    "01_fund_master.csv"
)

df = pd.read_csv(file_path)

print("Columns:")
print(df.columns)

print("\nUnique values per column:")
for col in df.columns:
    print(f"\n{col}: {df[col].nunique()}")