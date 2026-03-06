import json
import csv
from datetime import datetime

class SheetsManager:
    """Simplified Sheets Manager - tanpa external dependencies"""
    
    def __init__(self, credentials_file='credentials.json'):
        self.creds_file = credentials_file
        
    def get_data(self, sheet_id, worksheet='Sheet1'):
        """Baca dari CSV export manual"""
        try:
            with open('data.csv', 'r') as f:
                reader = csv.DictReader(f)
                return list(reader)
        except FileNotFoundError:
            print("\n⚠️  File data.csv belum ada!")
            print("Cara download:")
            print(f"1. Buka: https://docs.google.com/spreadsheets/d/{sheet_id}/edit")
            print("2. File → Download → CSV")
            print("3. Simpan sebagai 'data.csv' di folder ini")
            return []
    
    def append_row(self, sheet_id, row, worksheet='Sheet1'):
        """Tambah ke CSV lokal (sinkron manual ke sheets)"""
        with open('data.csv', 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(row)
        print("✓ Data disimpan ke data.csv (sync ke Google Sheets manual)")
        return True
