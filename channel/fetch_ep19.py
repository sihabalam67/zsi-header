#!/usr/bin/env python3
"""Data for ep19 (bitcoin fell 64% from its record: what a drop like this does to an ordinary $1,000, and what the
two earlier crashes in the same price record show).

Price: FRED series CBBTCUSD (Coinbase Bitcoin, U.S. dollars, daily, 5 PM PT snapshot, not seasonally adjusted),
public CSV https://fred.stlouisfed.org/graph/fredgraph.csv?id=CBBTCUSD&cosd=2014-01-01 (series starts 2014-12-01).
Fed: DFEDTARU / DFEDTARL (federal funds target range, upper/lower limit) from FRED, cross-checked against the
FOMC statement of Dec 9 2026 (federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm).
Saves channel/data/ep19_numbers.json (+ raw CSVs in channel/data/ep19_raw/).

    python3 channel/fetch_ep19.py
"""
import csv
import datetime as dt
import io
import json
import os
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'data', 'ep19_raw')
OUT = os.path.join(HERE, 'data', 'ep19_numbers.json')
URL = 'https://fred.stlouisfed.org/graph/fredgraph.csv?id={}&cosd={}'
NOW = '2026-12-16'
os.makedirs(RAW, exist_ok=True)


def fred(sid, start):
    url = URL.format(sid, start)
    for attempt in range(4):
        txt = urllib.request.urlopen(url, timeout=90).read().decode()
        if txt.startswith('observation_date'):
            break
        time.sleep(5 * (attempt + 1))
    else:
        raise SystemExit(f'{sid}: FRED did not return a CSV')
    open(os.path.join(RAW, f'{sid}.csv'), 'w').write(txt)
    rows = [(r[0], float(r[1])) for r in list(csv.reader(io.StringIO(txt)))[1:] if len(r) == 2 and r[1] not in ('', '.')]
    return url, rows


def days(a, b):
    return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days


url, rows = fred('CBBTCUSD', '2014-01-01')
rows = [(d, v) for d, v in rows if d <= NOW]
P = dict(rows)


def peak(a, b):
    return max(((v, d) for d, v in rows if a <= d <= b))


def trough(a, b):
    return min(((v, d) for d, v in rows if a <= d <= b))


def back_above(after, level):
    return next((d, v) for d, v in rows if d > after and v > level)


crashes = {}
for key, (a, b, c) in {'c2017': ('2017-01-01', '2018-01-31', '2019-06-30'),
                       'c2021': ('2021-01-01', '2022-01-31', '2023-06-30')}.items():
    pv, pd_ = peak(a, b)
    tv, td = trough(pd_, c)
    rd, rv = back_above(td, pv)
    crashes[key] = {'peak': pv, 'peak_date': pd_, 'low': tv, 'low_date': td, 'drop_pct': round((tv / pv - 1) * 100, 1),
                    'k1000_low': round(1000 * tv / pv), 'back_date': rd, 'back_price': rv,
                    'days_peak_to_low': days(pd_, td), 'days_peak_to_back': days(pd_, rd)}

pv, pd_ = max((v, d) for d, v in rows)  # record close in the whole series
lv, ld = trough(pd_, NOW)
now = P[NOW]
prev_lower = [(d, v) for d, v in rows if d < '2026-12-01' and v <= lv][-1]
chg = [(rows[i][1] / rows[i - 1][1] - 1, rows[i][0], rows[i - 1][1], rows[i][1]) for i in range(1, len(rows))]
worst = min(c for c in chg if c[1] >= '2026-12-01')
worse_before = [c for c in chg if c[0] <= worst[0] and c[1] < worst[1]][-1]
mid_low = trough('2026-01-01', '2026-08-31')
reb_peak = peak(mid_low[1], '2026-11-30')
buy = {d: round(1000 * now / P[d]) for d in ('2021-01-01', '2022-01-01', '2023-01-01', '2024-01-01', '2025-01-01',
                                              '2026-01-01', pd_)}
cur = {'peak': pv, 'peak_date': pd_, 'now': now, 'now_date': NOW, 'drop_pct': round((now / pv - 1) * 100, 1),
       'k1000_now': round(1000 * now / pv, 2), 'low': lv, 'low_date': ld, 'low_drop_pct': round((lv / pv - 1) * 100, 1),
       'prev_lower_date': prev_lower[0], 'prev_lower': prev_lower[1],
       'dec1': P['2026-12-01'], 'month_pct': round((now / P['2026-12-01'] - 1) * 100, 1),
       'jan1': P['2026-01-01'], 'ytd_pct': round((now / P['2026-01-01'] - 1) * 100, 1),
       'big_day': worst[1], 'big_day_pct': round(worst[0] * 100, 1), 'big_day_from': worst[2], 'big_day_to': worst[3],
       'worse_day_before': worse_before[1], 'worse_day_before_pct': round(worse_before[0] * 100, 1),
       'mid_low': mid_low[0], 'mid_low_date': mid_low[1], 'rebound_peak': reb_peak[0], 'rebound_date': reb_peak[1],
       'days_since_peak': days(pd_, NOW), 'comeback_pct': round((pv / now - 1) * 100, 1), 'buy_1000': buy,
       'series_start': rows[0][0], 'series_start_price': rows[0][1]}

fed = {}
for sid in ('DFEDTARU', 'DFEDTARL'):
    furl, frows = fred(sid, '2024-01-01')
    fed[sid] = {'url': furl, 'dec8': dict(frows).get('2026-12-08'), 'dec10': dict(frows).get('2026-12-10'),
                'last': frows[-1]}
    changes = [(frows[i][0], frows[i - 1][1], frows[i][1]) for i in range(1, len(frows)) if frows[i][1] != frows[i - 1][1]]
    fed[sid]['changes'] = changes[-6:]
    time.sleep(1)

out = {'fetched': dt.datetime.now(dt.UTC).isoformat(timespec='seconds'),
       'source': 'FRED, Federal Reserve Bank of St. Louis: Coinbase Bitcoin (CBBTCUSD), daily close',
       'url': url, 'last': rows[-1][0], 'n': len(rows), 'current': cur, 'crashes': crashes, 'fed': fed,
       'fomc_statement': {'url': 'https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm',
                          'date': '2026-12-09',
                          'quote': 'The Committee decided to raise the target range for the federal funds rate by 1/4 '
                                   'percentage point to 4 to 4-1/4 percent', 'vote': '12-0'}}
json.dump(out, open(OUT, 'w'), indent=1)
print(json.dumps({k: out[k] for k in ('current', 'crashes')}, indent=1))
print(json.dumps(fed, indent=1)[:1500])
print('wrote', OUT)
