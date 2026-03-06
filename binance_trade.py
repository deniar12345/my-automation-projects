#!/usr/bin/env python3
"""
Binance Spot Trading - Testnet
Cara pakai: python3 binance_trade.py
"""

import hmac
import hashlib
import time
import urllib.request
import json

# GANTI DENGAN API KEY & SECRET LO
API_KEY = 'jDTy3ZWOtBtgN3qWbPo28NVC6uOVmT6deb2lrLraMOBb1PO0J4BEhpudjGUoySSw'
SECRET = '9z5zakbUqKcgRaDw5lS45ppIBGyS8e74Qg3aLki9aTKzAcWbhs8z50NdoETytv4N'

BASE_URL = 'https://testnet.binance.vision'

def get_signature(query_string):
    return hmac.new(SECRET.encode('utf-8'), query_string.encode('utf-8'), hashlib.sha256).hexdigest()

def place_order(symbol, side, order_type, quantity=None, quote_quantity=None):
    timestamp = int(time.time() * 1000)
    recvWindow = 5000
    
    params = {
        'symbol': symbol,
        'side': side,
        'type': order_type,
        'timestamp': timestamp,
        'recvWindow': recvWindow
    }
    
    if quantity:
        params['quantity'] = quantity
    if quote_quantity:
        params['quoteOrderQty'] = quote_quantity
    if order_type == 'LIMIT':
        params['timeInForce'] = 'GTC'
        params['price'] = input("Masukkan harga: ")
    
    query = '&'.join([f"{k}={v}" for k, v in params.items()])
    signature = get_signature(query)
    query += f'&signature={signature}'
    
    url = f'{BASE_URL}/api/v3/order'
    
    req = urllib.request.Request(
        url,
        data=query.encode(),
        method='POST',
        headers={
            'X-MBX-APIKEY': API_KEY,
            'Content-Type': 'application/x-www-form-urlencoded'
        }
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        return {'error': f'{e.code}', 'message': e.read().decode()}

def check_balance():
    timestamp = int(time.time() * 1000)
    recvWindow = 5000
    
    query = f'timestamp={timestamp}&recvWindow={recvWindow}'
    signature = get_signature(query)
    query += f'&signature={signature}'
    
    url = f'{BASE_URL}/api/v3/account?{query}'
    req = urllib.request.Request(url, headers={'X-MBX-APIKEY': API_KEY})
    
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            balances = [b for b in data['balances'] if float(b['free']) > 0 or float(b['locked']) > 0]
            return balances
    except urllib.error.HTTPError as e:
        return {'error': e.read().decode()}

def get_price(symbol):
    url = f'{BASE_URL}/api/v3/ticker/price?symbol={symbol}'
    try:
        with urllib.request.urlopen(url) as response:
            return json.loads(response.read().decode())
    except Exception as e:
        return {'error': str(e)}

if __name__ == '__main__':
    print("=" * 50)
    print("BINANCE SPOT TRADING - TESTNET")
    print("=" * 50)
    print("\n1. Cek Balance")
    print("2. Cek Harga (BTC/USDT)")
    print("3. Beli BTC (MARKET ORDER - pakai USDT)")
    print("4. Jual BTC (MARKET ORDER)")
    print("5. Exit")
    
    pilihan = input("\nPilih (1-5): ")
    
    if pilihan == '1':
        print("\n--- Balance ---")
        balances = check_balance()
        if isinstance(balances, list):
            for b in balances[:10]:
                print(f"{b['asset']}: {b['free']} (free)")
        else:
            print(balances)
    
    elif pilihan == '2':
        print("\n--- Harga BTC/USDT ---")
        price = get_price('BTCUSDT')
        print(f"Harga: ${price.get('price', 'Error')}")
    
    elif pilihan == '3':
        print("\n--- Beli BTC ---")
        jumlah_usdt = input("Mau beli pakai berapa USDT? (contoh: 100): ")
        confirm = input(f"Konfirmasi: Beli BTC pakai {jumlah_usdt} USDT? (y/n): ")
        if confirm.lower() == 'y':
            result = place_order('BTCUSDT', 'BUY', 'MARKET', quote_quantity=jumlah_usdt)
            print(json.dumps(result, indent=2))
        else:
            print("Dibatalkan.")
    
    elif pilihan == '4':
        print("\n--- Jual BTC ---")
        jumlah_btc = input("Mau jual berapa BTC? (contoh: 0.001): ")
        confirm = input(f"Konfirmasi: Jual {jumlah_btc} BTC? (y/n): ")
        if confirm.lower() == 'y':
            result = place_order('BTCUSDT', 'SELL', 'MARKET', quantity=jumlah_btc)
            print(json.dumps(result, indent=2))
        else:
            print("Dibatalkan.")
    
    else:
        print("Bye!")
