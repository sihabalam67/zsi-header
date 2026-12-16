#!/usr/bin/env python3
"""Data for ep18 (your monthly bills, Nov 2019 vs Nov 2026, item by item; did pay keep up?).

Everything comes from FRED's public CSV endpoint (https://fred.stlouisfed.org/graph/fredgraph.csv?id=SERIES&cosd=...).
November values, not seasonally adjusted (CUUR = CPI-U U.S. city average NSA; APU = BLS average prices; CEU = NSA
average hourly earnings). Base month Nov 2019 (the last November before the pandemic), compare month Nov 2026.
Saves channel/data/ep18_numbers.json (+ the raw CSVs in channel/data/ep18_raw/).

    python3 channel/fetch_ep18.py
"""
import csv
import datetime as dt
import io
import json
import os
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'data', 'ep18_raw')
OUT = os.path.join(HERE, 'data', 'ep18_numbers.json')
URL = 'https://fred.stlouisfed.org/graph/fredgraph.csv?id={}&cosd={}'
START = '2019-01-01'
BASE, NOW = '2019-11-01', '2026-11-01'
# key -> (series id, plain name)
BILLS = {
    'rent': ('CUUR0000SEHA', 'Rent of primary residence'),
    'electric': ('CUUR0000SEHF01', 'Electricity'),
    'heat_gas': ('CUUR0000SEHF02', 'Utility (piped) gas service'),
    'groceries': ('CUUR0000SAF11', 'Food at home'),
    'eating_out': ('CUUR0000SEFV', 'Food away from home'),
    'gasoline': ('CUUR0000SETB01', 'Gasoline (all types)'),
    'used_car': ('CUUR0000SETA02', 'Used cars and trucks'),
    'phone': ('CUUR0000SEED', 'Telephone services'),
}
EXTRA = {
    'toys': ('CUUR0000SERE01', 'Toys'),
    'airfare': ('CUUR0000SETG01', 'Airline fares'),
    'all': ('CPIAUCNS', 'All items'),
    'wage': ('CEU0500000003', 'Average hourly earnings, total private (NSA)'),
    'coffee': ('APU0000717311', 'Coffee, ground roast, per lb'),
    'eggs': ('APU0000708111', 'Eggs, grade A large, per dozen'),
}
os.makedirs(RAW, exist_ok=True)


def fred(sid):
    url = URL.format(sid, START)
    for attempt in range(4):
        txt = urllib.request.urlopen(url, timeout=90).read().decode()
        if txt.startswith('observation_date'):
            break
        time.sleep(5 * (attempt + 1))
    else:
        raise SystemExit(f'{sid}: FRED did not return a CSV')
    open(os.path.join(RAW, f'{sid}.csv'), 'w').write(txt)
    rows = [(r[0], float(r[1])) for r in list(csv.reader(io.StringIO(txt)))[1:] if len(r) == 2 and r[1] not in ('', '.')]
    return url, dict(rows)


out = {'fetched': dt.datetime.now(dt.UTC).isoformat(timespec='seconds'),
       'source': 'FRED, Federal Reserve Bank of St. Louis (U.S. Bureau of Labor Statistics data)',
       'base': BASE, 'now': NOW, 'items': {}, 'sources': {}}
for key, (sid, name) in {**BILLS, **EXTRA}.items():
    url, d = fred(sid)
    b, n = d[BASE], d[NOW]
    yb = d['2025-11-01']
    item = {'id': sid, 'name': name, 'base': b, 'now': n, 'pct': round((n / b - 1) * 100, 1),
            'per100': round(100 * n / b, 2), 'yy_pct': round((n / yb - 1) * 100, 1), 'bill': key in BILLS}
    out['items'][key] = item
    out['sources'][sid] = {'url': url, 'last': max(d), 'n': len(d)}
    print(f"{key:11s} {sid:15s} {b:>9} -> {n:>9}  {item['pct']:+6.1f}%  $100 -> ${item['per100']:.2f}  y/y {item['yy_pct']:+.1f}%")
    time.sleep(1)
json.dump(out, open(OUT, 'w'), indent=1)
print('wrote', OUT)
