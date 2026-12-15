import json
import time
from urllib.request import urlopen
from urllib.error import URLError, HTTPError

base = 'http://127.0.0.1:8000'
for attempt in range(30):
    try:
        with urlopen(base, timeout=2) as r:
            assert 'Kedvezménykalkulátor' in r.read().decode()
        break
    except URLError:
        time.sleep(1)
else:
    raise RuntimeError('Application did not start')
with urlopen(base+'/calculate?price=10000&discount=20') as r:
    assert json.load(r) == {'total':'8000.00','saving':'2000.00'}
try:
    urlopen(base+'/calculate?price=100&discount=101')
except HTTPError as e:
    assert e.code == 400
else:
    raise AssertionError('Invalid input accepted')
print('Smoke tests passed: page, calculation, invalid input')
