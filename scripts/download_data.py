
import urllib.request
import zipfile
from pathlib import Path

# Project paths
RAW_FOLDER = Path("data/raw")
RAW_FOLDER.mkdir(parents=True, exist_ok=True)

# UCI online retail II dataset
url = "https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip"

zip_path = RAW_FOLDER / "online_retail_II.zip"

print("Downloading Online Retail II dataset...")

urllib.request.urlretrieve(url, zip_path)

print("Download completed!")

# extract ZIP file
print("Extracting dataset...")

with zipfile.ZipFile(zip_path, "r") as zip_ref:
    zip_ref.extractall(RAW_FOLDER)

print("Extraction completed!")

print("\nFiles in raw folder:")

for file in RAW_FOLDER.iterdir():
    print(file.name)

print("\nRaw data acquisition completed!")
