#!/usr/bin/env python3
import hmac
import hashlib
import time
import urllib.request
import json

api_key = 'jDTy3ZWOtBtgN3qWbPo28NVC6uOVmT6deb2lrLraMOBb1PO0J4BEhpudjGUoySSw'
secret = '9z5zakbUqKcgRaDw5lS45ppIBGyS8e74Qg3aLki9aTKzAcWbhs8z50NdoETytv4N'
timestamp = int(time.time() * 1000)
recvWindow = 5000

symbol = 'BTCUSDT'
side = 'BUY'
order_type = 'MARKET'
quoteOrderQty = 100

query_string = f'symbol={symbol}&side={side}&type={order_type}&quoteOrderQty={quoteOrderQty}&timestamp={timestamp}&recvWindow={recvWindow}'
signature = hmac.new(secret.encode('utf-8'), query_string.encode('utf-8'), hashlib.sha256).hexdigest()

url = 'https://testnet.binance.vision/api/v3/order'
body = f'{query_string}&signature={signature}'

req = urllib.request.Request(url, data=body.encode(), method='POST', headers={
    'X-MBX-APIKEY': api_key,
    'Content-Type': 'application/x-www-form-urlencoded'
})

try:
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode())
        print(json.dumps(data, indent=2))
except urllib.error.HTTPError as e:
    print(f'Error: {e.code}')
    print(e.read().decode())
