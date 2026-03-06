import json
import csv
from datetime import datetime

try:
    import gspread
    from google.oauth2.service_account import Credentials
    GSPREAD_AVAILABLE = True
except ImportError:
    GSPREAD_AVAILABLE = False
    print("⚠️  gspread tidak tersedia, menggunakan mode CSV")

SCOPES = ['https://www.googleapis.com/auth/spreadsheets', 'https://www.googleapis.com/auth/drive']

class SheetsManager:
    def __init__(self, credentials_file='credentials.json'):
        self.creds_file = credentials_file
        self.client = None
        
        if GSPREAD_AVAILABLE:
            try:
                creds = Credentials.from_service_account_file(credentials_file, scopes=SCOPES)
                self.client = gspread.authorize(creds)
                print("✓ Google Sheets connected")
            except Exception as e:
                print(f"⚠️  Sheets error: {e}, fallback ke CSV")
    
    def get_data(self, sheet_id, worksheet='Sheet1'):
        if self.client:
            try:
                sheet = self.client.open_by_key(sheet_id)
                return sheet.worksheet(worksheet).get_all_records()
            except Exception as e:
                print(f"Sheets error: {e}, fallback ke CSV")
        
        # Fallback ke CSV
        try:
            with open('data.csv', 'r') as f:
                reader = csv.DictReader(f)
                return list(reader)
        except FileNotFoundError:
            print("⚠️  File data.csv belum ada!")
            print("Download dari Google Sheets: File → Download → CSV")
            return []
    
    def append_row(self, sheet_id, row, worksheet='Sheet1'):
        if self.client:
            try:
                sheet = self.client.open_by_key(sheet_id)
                sheet.worksheet(worksheet).append_row(row)
                return True
            except Exception as e:
                print(f"Sheets error: {e}, simpan ke CSV")
        
        # Fallback ke CSV
        with open('data.csv', 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(row)
        print("✓ Data disimpan ke data.csv")
        return True
