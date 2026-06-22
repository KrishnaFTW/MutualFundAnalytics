import pandas as pd
import os

base_dir = os.path.dirname(os.path.abspath(__file__))

fund_master = pd.read_csv(
    os.path.join(base_dir, "data", "raw", "01_fund_master.csv")
)

nav_history = pd.read_csv(
    os.path.join(base_dir, "data", "raw", "02_nav_history.csv")
)

# Replace column names if different
fund_codes = set(fund_master.iloc[:, 0])
nav_codes = set(nav_history.iloc[:, 0])

missing_codes = fund_codes - nav_codes

print("Fund Master Codes:", len(fund_codes))
print("NAV History Codes:", len(nav_codes))
print("Missing Codes:", len(missing_codes))

if len(missing_codes) == 0:
    print("All AMFI codes are valid.")
else:
    print("Missing Codes:")
    print(missing_codes)