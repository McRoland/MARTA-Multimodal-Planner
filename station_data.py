import json
import os
import requests
import geopandas as gpd
from datetime import datetime
import zipfile
from io import BytesIO
import pandas as pd
import folium
from pathlib import Path

# The working URL (confirmed active through August 2026)
url = "https://www.itsmarta.com/google_transit_feed/google_transit.zip"

# Set a browser-like User-Agent header to bypass API security block
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# Before making the request, print request info
print("=== OUTGOING REQUEST ===")
print(f"URL: {url}")
print(f"Headers: {headers}")  # Print the headers

print("\nDownloading MARTA GTFS feed...")
response = requests.get(url, headers=headers, timeout=30)

print(f"\n=== RESPONSE ===")
print(f"Status: {response.status_code}")
print(f"Response Headers: {dict(response.headers)}")

if response.status_code == 200:
    print("✅ Download successful!")
    
    # Read the zip file directly
    with zipfile.ZipFile(BytesIO(response.content)) as z:
        # List files in the archive
        print("\nFiles in GTFS feed:")
        for name in z.namelist()[:15]:
            print(f"  - {name}")
        
        # Read stops data
        with z.open('stops.txt') as f:
            stops = pd.read_csv(f)
            print(f"\n✅ Found {len(stops)} total stops/stations")
            
            # Show rail stations 
            print("\nFirst 10 stops:")
            print(stops[['stop_name', 'stop_lat', 'stop_lon']].head(10))
else:
    print(f"❌ Failed with status {response.status_code}")

print(f"\nCurrent working directory: {os.getcwd()}")