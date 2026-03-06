"""
Printer Thermal WOYA Manager
Support: USB dan Bluetooth (RFCOMM)
"""

from datetime import datetime

try:
    from escpos.printer import Bluetooth
    from escpos.exceptions import Error
    ESCPOS_AVAILABLE = True
except ImportError:
    ESCPOS_AVAILABLE = False
    print("⚠️  python-escpos tidak tersedia, mode simulasi print")

try:
    from PIL import Image
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

try:
    import qrcode
    QR_AVAILABLE = True
except ImportError:
    QR_AVAILABLE = False

class ThermalPrinter:
    def __init__(self, printer_type='bluetooth', bt_address='00:00:00:00:00:00', width=48):
        self.width = width
        self.printer = None
        self.printer_type = printer_type
        self.simulation = not ESCPOS_AVAILABLE
        
        if self.simulation:
            print("⚠️  Mode SIMULASI print - data akan ditampilkan saja")
            return
        
        try:
            if printer_type == 'bluetooth':
                print(f"Connecting to Bluetooth {bt_address}...")
                self.printer = Bluetooth(bt_address)
                print(f"✓ Printer Bluetooth connected!")
        except Exception as e:
            print(f"⚠️  Printer error: {e}")
            self.simulation = True
            print("→ Mode SIMULASI aktif")
    
    def print_header(self, title, subtitle=""):
        if self.simulation:
            print(f"\n{'='*40}")
            print(f"  {title}")
            if subtitle:
                print(f"  {subtitle}")
            print(f"{'='*40}")
            return
        
        self.printer.set(align='center', bold=True, double_height=True)
        self.printer.text(title[:20] + "\n")
        self.printer.set(align='center', bold=False, double_height=False)
        if subtitle:
            self.printer.text(subtitle + "\n")
        self.printer.text("=" * (self.width // 2) + "\n")
    
    def print_text(self, text, align='left', bold=False):
        if self.simulation:
            print(f"  {text}")
            return
        
        self.printer.set(align=align, bold=bold)
        self.printer.text(text + "\n")
    
    def print_line(self, left, right):
        if self.simulation:
            print(f"  {left} ... {right}")
            return
        
        space = self.width - len(left) - len(right)
        if space < 0:
            space = 1
        self.printer.text(f"{left}{' ' * space}{right}\n")
    
    def print_items(self, items):
        total = 0
        for item in items:
            name = item['name'][:self.width-15]
            qty = item['qty']
            price = item['price']
            subtotal = qty * price
            total += subtotal
            
            if self.simulation:
                print(f"  {name}")
                print(f"    {qty} x Rp {price:,} = Rp {subtotal:,}")
            else:
                self.printer.text(f"{name}\n")
                self.print_line(f"  {qty} x Rp {price:,}", f"Rp {subtotal:,}")
        
        if self.simulation:
            print(f"  {'-'*30}")
            print(f"  TOTAL: Rp {total:,}")
        else:
            self.printer.text("-" * (self.width // 2) + "\n")
            self.printer.set(bold=True)
            self.print_line("TOTAL", f"Rp {total:,}")
            self.printer.set(bold=False)
        
        return total
    
    def print_qr(self, data, size=5):
        if self.simulation:
            print(f"  [QR CODE: {data}]")
            return
        
        if not QR_AVAILABLE or not PIL_AVAILABLE:
            self.printer.text(f"QR: {data}\n")
            return
        
        try:
            qr = qrcode.QRCode(version=1, box_size=size, border=2)
            qr.add_data(data)
            qr.make(fit=True)
            img = qr.make_image(fill_color="black", back_color="white")
            img = img.resize((250, 250), Image.LANCZOS)
            self.printer.image(img)
        except Exception as e:
            self.printer.text(f"QR: {data}\n")
    
    def print_footer(self, messages=[]):
        if self.simulation:
            print(f"  {'-'*30}")
            for msg in messages:
                print(f"  {msg}")
            print(f"{'='*40}\n")
            return
        
        self.printer.text("\n")
        self.printer.set(align='center')
        for msg in messages:
            self.printer.text(msg + "\n")
        self.printer.text("\n\n\n")
    
    def cut(self):
        if self.simulation:
            print("  [CUT PAPER]\n")
            return
        self.printer.cut()
    
    def close(self):
        if self.printer:
            self.printer.close()

def find_bluetooth_printer():
    print("\n📱 Scan Bluetooth...")
    try:
        import subprocess
        result = subprocess.run(['bluetoothctl', 'devices'], capture_output=True, text=True)
        print(result.stdout if result.stdout else "Pair manual dengan: bluetoothctl")
    except:
        print("Install bluetoothctl dulu: sudo apt install bluetooth")

if __name__ == '__main__':
    find_bluetooth_printer()
