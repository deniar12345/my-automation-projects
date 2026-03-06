#!/usr/bin/env python3
"""Test koneksi Google Sheets"""

from sheets_manager import SheetsManager

SHEET_ID = '1vAziFJo_2JN9wuhlfsF3kKQ_ibTaD3ScPSWOrkQEBwE'

try:
    print("Connecting to Google Sheets...")
    sheets = SheetsManager()
    print("✓ Connected!")
    
    print("\nFetching data...")
    data = sheets.get_data(SHEET_ID)
    
    if data:
        print(f"✓ Data loaded: {len(data)} rows")
        print(f"\nHeaders: {list(data[0].keys())}")
        print(f"\nFirst 3 rows:")
        for row in data[:3]:
            print(row)
    else:
        print("Sheet kosong atau belum ada data")
        
except Exception as e:
    print(f"✗ Error: {e}")
    print("\nPastikan:")
    print("1. credentials.json di folder yang sama")
    print("2. Sheet sudah di-share ke truk-bot-service@carbide-primer-413916.iam.gserviceaccount.com")
    print("3. Google Sheets API sudah di-enable")
