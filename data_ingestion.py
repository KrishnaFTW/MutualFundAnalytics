import pandas as pd
import os

# Get current script location
base_dir = os.path.dirname(os.path.abspath(__file__))

# Build absolute path to data/raw
data_path = os.path.join(base_dir, "data", "raw")

print("Reading files from:", data_path)

files = [f for f in os.listdir(data_path) if f.endswith(".csv")]

for file in files:
    print("\n" + "=" * 50)
    print(f"Dataset: {file}")

    df = pd.read_csv(os.path.join(data_path, file))

    print("Shape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())