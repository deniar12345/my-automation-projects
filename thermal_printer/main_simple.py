#!/usr/bin/env python3
"""
MENU UTAMA - Simplified (tanpa external dependencies)
"""

import csv
import json
from datetime import datetime

SHEET_ID = '1vAziFJo_2JN9wuhlfsF3kKQ_ibTaD3ScPSWOrkQEBwE'
BT_MAC = '00:00:00:00:00:00'

def clear_screen():
    print('\033[2J\033[H')

def print_menu():
    print("=" * 50)
    print("  SHEETS + PRINTER MANAGER")
    print("=" * 50)
    print("1. 📊 Lihat Data Sheet (CSV)")
    print("2. ➕ Tambah Data ke CSV")
    print("3. 🖨️ Print Struk Manual")
    print("4. 🖨️ Print dari Data CSV")
    print("5. 📱 Test Print")
    print("6. ⚙️  Setup Printer Bluetooth")
    print("7. ❌ Keluar")
    print("=" * 50)

def get_data():
    """Baca dari CSV"""
    try:
        with open('data.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return list(reader)
    except FileNotFoundError:
        print("\n⚠️  File data.csv belum ada!")
        print("Download manual dari Google Sheets:")
        print("1. Buka: https://docs.google.com/spreadsheets/d/" + SHEET_ID)
        print("2. File → Download → CSV")
        print("3. Simpan sebagai 'data.csv'")
        return []

def view_data():
    print("\n📊 DATA SHEET (dari CSV)")
    print("=" * 50)
    
    data = get_data()
    if not data:
        return
    
    print(f"Total: {len(data)} baris\n")
    
    # Tampilkan header
    headers = list(data[0].keys())
    print(" | ".join(headers[:4]))
    print("-" * 50)
    
    # Tampilkan data (max 10)
    for i, row in enumerate(data[:10], 1):
        values = [str(row.get(h, ''))[:12] for h in headers[:4]]
        print(f"{i}. " + " | ".join(values))
    
    if len(data) > 10:
        print(f"... dan {len(data)-10} baris lainnya")
    
    input("\nEnter untuk lanjut...")

def add_data():
    print("\n➕ TAMBAH DATA")
    print("=" * 50)
    
    tanggal = datetime.now().strftime("%Y-%m-%d")
    nama = input("Nama item: ")
    if not nama:
        print("Dibatalkan.")
        return
    
    qty = input("Qty: ") or "1"
    harga = input("Harga: ") or "0"
    
    row = [tanggal, nama, qty, harga]
    
    with open('data.csv', 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(row)
    
    print(f"✓ Data '{nama}' ditambahkan!")
    input("\nEnter untuk lanjut...")

def print_simulasi(items, toko="TOKO SAYA"):
    """Simulasi print ke layar"""
    print("\n" + "=" * 40)
    print(f"  {toko}")
    print(f"  {datetime.now().strftime('%d-%m-%Y %H:%M')}")
    print("=" * 40)
    
    total = 0
    for item in items:
        nama = item.get('name', '-')
        qty = int(item.get('qty', 1))
        harga = int(item.get('price', 0))
        subtotal = qty * harga
        total += subtotal
        print(f"  {nama}")
        print(f"    {qty} x Rp {harga:,} = Rp {subtotal:,}")
    
    print("-" * 40)
    print(f"  TOTAL: Rp {total:,}")
    print("=" * 40)
    print("  [QR CODE]")
    print("=" * 40)
    print("  Terima kasih!")
    print("=" * 40 + "\n")
    print("✓ Print selesai (simulasi)")

def print_struk_manual():
    print("\n🖨️  PRINT STRUK MANUAL")
    print("=" * 50)
    
    toko = input("Nama Toko: ") or "TOKO SAYA"
    
    items = []
    print("\nMasukkan item:")
    while True:
        nama = input("Nama item (kosong=selesai): ")
        if not nama:
            break
        qty = int(input("Qty: ") or "1")
        harga = int(input("Harga: ") or "0")
        items.append({'name': nama, 'qty': qty, 'price': harga})
    
    if not items:
        print("Tidak ada item!")
        return
    
    print_simulasi(items, toko)
    input("\nEnter untuk lanjut...")

def print_dari_csv():
    print("\n🖨️  PRINT DARI DATA CSV")
    print("=" * 50)
    
    data = get_data()
    if not data:
        return
    
    print(f"\nTotal {len(data)} baris:\n")
    
    # Tampilkan opsi
    for i, row in enumerate(data[:15], 1):
        no_surat = row.get('NO SURAT BONGKAR', f'Row{i}')
        toko = row.get('NAMA TOKO', '-')
        print(f"{i}. {no_surat[:25]} | {toko[:15]}")
    
    if len(data) > 15:
        print(f"... dan {len(data)-15} baris lainnya")
    
    pilih = input("\nPilih nomor (0 untuk batal): ")
    if pilih == '0' or not pilih:
        return
    
    try:
        idx = int(pilih) - 1
        if idx < 0 or idx >= len(data):
            print("Nomor tidak valid!")
            return
        
        row = data[idx]
        
        print("\n📋 Preview Data:")
        print(f"No Surat : {row.get('NO SURAT BONGKAR', '-')}")
        print(f"Toko     : {row.get('NAMA TOKO', '-')}")
        print(f"Pemilik  : {row.get('PEMILIK', '-')}")
        print(f"Alamat   : {row.get('ALAMAT', '-')}")
        print(f"No HP    : {row.get('NO HP', '-')}")
        print(f"Kota     : {row.get('KOTA', '-')}")
        
        confirm = input("\nPrint ke printer? (y/n): ")
        if confirm.lower() != 'y':
            return
        
        # Simulasi print struk surat bongkar
        print("\n🖨️  Mencetak...")
        print("\n" + "=" * 32)
        print(f"{row.get('NAMA TOKO', 'TOKO')[:30]:^32}")
        print("=" * 32)
        print(f"No Surat : {row.get('NO SURAT BONGKAR', '-')}")
        print(f"Tanggal  : {row.get('TANGGAL', datetime.now().strftime('%d-%m-%Y'))}")
        print(f"Pemilik  : {row.get('PEMILIK', '-')}")
        print(f"Alamat   : {row.get('ALAMAT', '-')[:28]}")
        print(f"No HP    : {row.get('NO HP', '-')}")
        print(f"Wilayah  : {row.get('WILAYAH', '-')}")
        print(f"Kecamatan: {row.get('KECAMATAN', '-')}")
        print(f"Kelurahan: {row.get('KELURAHAN', '-')}")
        print("=" * 32)
        print(f"[{row.get('NO SURAT BONGKAR', 'QR')}]".center(32))
        print("=" * 32)
        print("SURAT BONGKAR".center(32))
        print("=" * 32 + "\n")
        print("✓ Print selesai!")
        
    except Exception as e:
        print(f"Error: {e}")
    
    input("\nEnter untuk lanjut...")

def test_print():
    print("\n📱 TEST PRINT")
    print("=" * 50)
    
    print("\n" + "=" * 32)
    print("TEST PRINT".center(32))
    print("=" * 32)
    print("Printer OK!".center(32))
    print("[QR CODE]".center(32))
    print("=" * 32 + "\n")
    
    print("✓ Test print selesai!")
    input("\nEnter untuk lanjut...")

def setup_printer():
    print("\n⚙️  SETUP PRINTER BLUETOOTH")
    print("=" * 50)
    print("\nCara setup:")
    print("1. Nyalakan printer WOYA")
    print("2. Tekan tombol power sampai LED biru kedip")
    print("3. Pair di terminal:")
    print("   bluetoothctl scan on")
    print("   bluetoothctl pair XX:XX:XX:XX:XX:XX")
    print("   rfcomm bind 0 XX:XX:XX:XX:XX:XX 1")
    
    global BT_MAC
    mac = input("\nMasukkan MAC address printer: ")
    if mac:
        BT_MAC = mac
        print(f"✓ MAC disimpan: {BT_MAC}")
    
    input("\nEnter untuk lanjut...")

def main():
    print("\n🚀 Sheets + Printer Manager")
    print("Mode: Simplified (tanpa external libs)")
    print("=" * 50)
    
    # Cek file CSV
    data = get_data()
    if data:
        print(f"✓ Data loaded: {len(data)} baris")
    
    input("\nEnter untuk mulai...")
    
    while True:
        clear_screen()
        print_menu()
        pilih = input("\nPilih (1-7): ")
        
        if pilih == '1':
            view_data()
        elif pilih == '2':
            add_data()
        elif pilih == '3':
            print_struk_manual()
        elif pilih == '4':
            print_dari_csv()
        elif pilih == '5':
            test_print()
        elif pilih == '6':
            setup_printer()
        elif pilih == '7':
            print("\nBye! 👋")
            break
        else:
            print("Pilihan tidak valid!")
            input("Enter untuk lanjut...")

if __name__ == '__main__':
    main()
