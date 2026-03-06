# Setup Linux + Bluetooth WOYA + Google Sheets

## 1. Install Dependencies

```bash
# Update system
sudo apt update

# Install Python & pip
sudo apt install python3 python3-pip python3-venv

# Install Bluetooth tools
sudo apt install bluetooth bluez blueman rfcomm

# Buat virtual environment (recommended)
cd thermal_printer
python3 -m venv venv
source venv/bin/activate

# Install Python packages
pip install -r requirements.txt
```

## 2. Setup Bluetooth Printer WOYA

### Nyalain Printer
- Tekan tombol power sampai lampu LED biru kedip (mode pairing)

### Pair di Linux
```bash
# Scan device
bluetoothctl scan on

# Tunggu sampe muncul:
# [NEW] Device XX:XX:XX:XX:XX:XX WOYA-XXXX

# Pair
cd /root/.openclaw/workspace/thermal_printer
bluetoothctl pair XX:XX:XX:XX:XX:XX
bluetoothctl trust XX:XX:XX:XX:XX:XX
bluetoothctl connect XX:XX:XX:XX:XX:XX

# Cek sudah connect
bluetoothctl devices
```

### Setup RFCOMM (buat virtual serial port)
```bash
# Bind printer ke /dev/rfcomm0
sudo rfcomm bind 0 XX:XX:XX:XX:XX:XX 1

# Cek port
ls -la /dev/rfcomm0

# Test koneksi
sudo chmod 666 /dev/rfcomm0
```

**Auto-bind tiap boot:**
```bash
sudo nano /etc/systemd/system/rfcomm-woya.service
```

Isi:
```ini
[Unit]
Description=RFCOMM for WOYA Printer
After=bluetooth.service
Requires=bluetooth.service

[Service]
Type=simple
ExecStart=/usr/bin/rfcomm bind 0 XX:XX:XX:XX:XX:XX 1
ExecStop=/usr/bin/rfcomm release 0
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable:
```bash
sudo systemctl enable rfcomm-woya.service
sudo systemctl start rfcomm-woya.service
```

## 3. Setup Google Sheets

### Buat Service Account
1. Buka https://console.cloud.google.com
2. Create new project → "SheetsPrinter"
3. APIs & Services → Enable:
   - Google Sheets API
   - Google Drive API
4. Credentials → Create Service Account
5. Download JSON → rename jadi `credentials.json`
6. Pindah ke folder project:
   ```bash
   cp ~/Downloads/credentials.json .
   ```

### Share Sheet
1. Buka https://docs.google.com/spreadsheets/d/1vAziFJo_2JN9wuhlfsF3kKQ_ibTaD3ScPSWOrkQEBwE
2. Share → Add people
3. Masukkan email dari `credentials.json` (client_email)
4. Permission: Editor

## 4. Jalankan

```bash
cd /root/.openclaw/workspace/thermal_printer
source venv/bin/activate
python3 main.py
```

**Pilih:**
- `2` → Bluetooth
- Masukkan MAC address printer
- Pilih `58` (kertas 58mm) atau `80` (80mm)

## 5. Troubleshooting

### Permission denied /dev/rfcomm0
```bash
sudo chmod 666 /dev/rfcomm0
# atau
sudo usermod -a -G dialout $USER
```

### Bluetooth disconnected
```bash
bluetoothctl connect XX:XX:XX:XX:XX:XX
rfcomm bind 0 XX:XX:XX:XX:XX:XX 1
```

### ModuleNotFoundError
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Test Bluetooth manual
```python
python3 -c "
from escpos.printer import Bluetooth
p = Bluetooth('XX:XX:XX:XX:XX:XX')
p.text('Test OK!\n')
p.cut()
"
```

## File Structure
```
thermal_printer/
├── venv/                    # Virtual environment
├── credentials.json           # Google Service Account
├── requirements.txt
├── sheets_manager.py
├── printer_manager.py
├── main.py
└── README-LINUX.md         # File ini
```

---
**Siap pakai!** 🤙
