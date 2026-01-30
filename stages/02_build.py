import pandas as pd
import os
import sys

input_path = "download/LD50_PublicCollectedData.xlsx"
output_path = "brick/data.parquet"

os.makedirs(os.path.dirname(output_path), exist_ok=True)

print(f"Reading {input_path}...")
try:
    df = pd.read_excel(input_path, engine='openpyxl')
except Exception as e:
    print(f"Error reading Excel: {e}")
    sys.exit(1)

print(f"Columns found: {df.columns.tolist()}")

# Basic cleaning
for col in df.select_dtypes(include=['object']):
    df[col] = df[col].astype(str).str.strip()

# Standardize columns
df.columns = df.columns.str.lower().str.replace(' ', '_').str.replace('-', '_').str.replace('.', '_')

print("Final columns:", df.columns.tolist())

# Identify SMILES
possible_smiles = [c for c in df.columns if 'smiles' in c]
if not possible_smiles:
    print("WARNING: No explicit 'smiles' column found.")
else:
    print(f"SMILES column identified: {possible_smiles[0]}")
    if possible_smiles[0] != 'smiles':
         df = df.rename(columns={possible_smiles[0]: 'smiles'})

print(f"Writing to {output_path}...")
df.to_parquet(output_path, index=False)
print("Done.")
