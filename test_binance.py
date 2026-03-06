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

query_string = f'timestamp={timestamp}&recvWindow={recvWindow}'
signature = hmac.new(secret.encode('utf-8'), query_string.encode('utf-8'), hashlib.sha256).hexdigest()

url = f'https://testnet.binance.vision/api/v3/account?{query_string}&signature={signature}'

req = urllib.request.Request(url, headers={'X-MBX-APIKEY': api_key})

with urllib.request.urlopen(req) as response:
    print(response.read().decode())
