import pandas as pd
import sys

try:
    df = pd.read_parquet("brick/data.parquet")
    print(f"Read parquet successfully. Rows: {len(df)}")
    print(f"Columns: {df.columns.tolist()}")
except Exception as e:
    print(f"Error reading parquet: {e}")
    sys.exit(1)
