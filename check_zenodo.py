import requests
import json

record_id = "3300664"
url = f"https://zenodo.org/api/records/{record_id}"

try:
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    print("Files found:")
    for file in data.get('files', []):
        print(f"Name: {file['key']}, Link: {file['links']['self']}")
except Exception as e:
    print(f"Error checking Zenodo API: {e}")
