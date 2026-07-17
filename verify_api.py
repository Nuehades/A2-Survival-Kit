import json
import urllib.request

req = urllib.request.Request(
    'http://127.0.0.1:8002/items',
    data=json.dumps({'name': 'Demo Item', 'description': 'Created from verification'}).encode(),
    headers={'Content-Type': 'application/json'},
    method='POST',
)
with urllib.request.urlopen(req) as response:
    print(response.read().decode())
