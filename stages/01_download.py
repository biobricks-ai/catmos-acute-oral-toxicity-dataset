import requests
import os

url = "https://zenodo.org/records/3300664/files/LD50_PublicCollectedData.xlsx?download=1"
output_path = "download/LD50_PublicCollectedData.xlsx"

os.makedirs(os.path.dirname(output_path), exist_ok=True)

print(f"Downloading from {url}...")
response = requests.get(url, allow_redirects=True)
response.raise_for_status()

with open(output_path, "wb") as f:
    f.write(response.content)

print(f"Downloaded to {output_path}")
