#!/usr/bin/env python3
"""
MENU UTAMA - Google Sheets + Thermal Printer
"""

from sheets_manager import SheetsManager
from printer_manager import ThermalPrinter
from datetime import datetime

SHEET_ID = '1vAziFJo_2JN9wuhlfsF3kKQ_ibTaD3ScPSWOrkQEBwE'

def clear_screen():
    print('\033[2J\033[H')

def print_menu():
    print("=" * 50)
    print("  SHEETS + PRINTER MANAGER")
    print("=" * 50)
    print("1. Lihat Data Sheet")
    print("2. Tambah Data")
    print("3. Print Struk")
    print("4. Test Print QR")
    print("5. Keluar")
    print("=" * 50)

def view_data(sheets):
    print("\nDATA SHEET")
    print("=" * 50)
    try:
        data = sheets.get_data(SHEET_ID)
        if not data:
            print("Data kosong!")
            return
        
        headers = list(data[0].keys())
        print(" | ".join(headers[:5]))
        print("-" * 50)
        
        for row in data[:10]:
            values = [str(row.get(h, ''))[:12] for h in headers[:5]]
            print(" | ".join(values))
        
        print(f"\nTotal: {len(data)} baris")
    except Exception as e:
        print(f"Error: {e}")
    input("\nEnter untuk lanjut...")

def add_data(sheets):
    print("\nTAMBAH DATA")
    print("=" * 50)
    
    tanggal = datetime.now().strftime("%Y-%m-%d")
    nama = input("Nama item: ")
    qty = input("Qty: ")
    harga = input("Harga: ")
    
    row = [tanggal, nama, qty, harga]
    
    try:
        sheets.append_row(SHEET_ID, row)
        print("Data berhasil ditambahkan!")
    except Exception as e:
        print(f"Error: {e}")
    input("\nEnter untuk lanjut...")

def print_struk_manual(printer):
    print("\nPRINT STRUK MANUAL")
    print("=" * 50)
    
    toko = input("Nama Toko: ") or "TOKO SAYA"
    
    items = []
    print("\nMasukkan item (kosongkan nama untuk selesai):")
    while True:
        nama = input("Nama item: ")
        if not nama:
            break
        qty = int(input("Qty: "))
        harga = int(input("Harga: "))
        items.append({'name': nama, 'qty': qty, 'price': harga})
    
    if not items:
        print("Tidak ada item!")
        return
    
    print_struk(printer, toko, items)

def print_struk_dari_sheets(printer, sheets):
    print("\nPRINT DARI GOOGLE SHEETS")
    print("=" * 50)
    
    try:
        data = sheets.get_data(SHEET_ID)
        if not data:
            print("Data kosong!")
            return
        
        print(f"\nTotal {len(data)} baris data:")
        print("-" * 50)
        
        # Tampilkan data (max 10)
        for i, row in enumerate(data[:10], 1):
            no_surat = row.get('NO SURAT BONGKAR', f'Row{i}')
            print(f"{i}. {no_surat}")
        
        if len(data) > 10:
            print(f"... dan {len(data)-10} baris lainnya")
        
        pilih = input("\nPilih nomer yang mau diprint (atau 0 untuk batal): ")
        if pilih == '0' or not pilih:
            return
        
        idx = int(pilih) - 1
        if idx < 0 or idx >= len(data):
            print("Nomor tidak valid!")
            return
        
        row = data[idx]
        
        # Format print dari data sheets
        toko = row.get('NAMA TOKO', 'TOKO')
        
        print(f"\nData yang akan diprint:")
        print(f"No Surat: {row.get('NO SURAT BONGKAR', '-')}")
        print(f"Toko: {toko}")
        print(f"Tanggal: {row.get('TANGGAL', '-')}")
        
        confirm = input("\nPrint sekarang? (y/n): ")
        if confirm.lower() != 'y':
            return
        
        # Print header info
        printer.print_header(toko, row.get('TANGGAL', datetime.now().strftime("%d-%m-%Y")))
        
        # Print detail surat bongkar
        printer.print_text(f"No Surat: {row.get('NO SURAT BONGKAR', '-')}", bold=True)
        printer.print_text(f"Pemilik: {row.get('PEMILIK', '-')}")
        printer.print_text(f"Alamat: {row.get('ALAMAT', '-')}")
        printer.print_text(f"No HP: {row.get('NO HP', '-')}")
        printer.print_text(f"Kota: {row.get('KOTA', '-')}")
        printer.print_text(f"Wilayah: {row.get('WILAYAH', '-')}")
        printer.print_text(f"Kecamatan: {row.get('KECAMATAN', '-')}")
        printer.print_text(f"Kelurahan: {row.get('KELURAHAN', '-')}")
        
        # Print QR code dengan no surat
        printer.print_qr(row.get('NO SURAT BONGKAR', 'TEST'))
        
        printer.print_footer(["SURAT BONGKAR", "Terima kasih!"])
        printer.cut()
        print("✓ Print berhasil!")
        
    except Exception as e:
        print(f"Error: {e}")
    input("\nEnter untuk lanjut...")

def print_struk(printer, toko="TOKO SAYA", items=[]):
    print("\nPrinting...")
    try:
        printer.print_header(toko, datetime.now().strftime("%d-%m-%Y %H:%M"))
        if items:
            total = printer.print_items(items)
            printer.print_qr(f"Total: Rp {total}")
        printer.print_footer(["Terima kasih!"])
        printer.cut()
        print("✓ Print berhasil!")
    except Exception as e:
        print(f"Error print: {e}")
    input("\nEnter untuk lanjut...")

def test_print(printer):
    print("\nTEST PRINT")
    print("=" * 50)
    
    try:
        printer.print_header("TEST", datetime.now().strftime("%H:%M"))
        printer.printer.text("Printer OK!\n")
        printer.print_qr("Test OK")
        printer.cut()
        print("Test print berhasil!")
    except Exception as e:
        print(f"Error: {e}")
    input("\nEnter untuk lanjut...")

def setup_printer():
    print("\nSETUP PRINTER BLUETOOTH")
    print("=" * 50)
    
    # Scan dulu
    from printer_manager import find_bluetooth_printer
    find_bluetooth_printer()
    
    bt_mac = input("\nMasukkan MAC address printer WOYA (contoh: 00:12:34:56:78:90): ")
    if not bt_mac:
        return None
    
    width = input("Ukuran kertas? (58/80): ") or "58"
    width = 32 if width == "58" else 48
    
    try:
        printer = ThermalPrinter(printer_type='bluetooth', bt_address=bt_mac, width=width)
        return printer
    except Exception as e:
        print(f"Error: {e}")
        return None

def main():
    print("Connecting to Google Sheets...")
    
    try:
        sheets = SheetsManager()
        print("✓ Google Sheets connected")
    except Exception as e:
        print(f"✗ Sheets error: {e}")
        sheets = None
    
    print("\n" + "=" * 50)
    print("PRINTER SETUP")
    print("=" * 50)
    print("1. USB")
    print("2. Bluetooth (WOYA)")
    printer_choice = input("Pilih: ")
    
    if printer_choice == '2':
        printer = setup_printer()
    else:
        try:
            printer = ThermalPrinter(printer_type='usb', width=32)
        except:
            printer = None
    
    input("\nEnter untuk mulai...")
    
    while True:
        clear_screen()
        print_menu()
        pilih = input("Pilih: ")
        
        if pilih == '1':
            if sheets: view_data(sheets)
        elif pilih == '2':
            if sheets: add_data(sheets)
        elif pilih == '3':
            if printer: print_struk(printer)
        elif pilih == '4':
            if printer: test_print(printer)
        elif pilih == '5':
            print("Bye!")
            break
    
    if printer:
        printer.close()

if __name__ == '__main__':
    main()
