#!/usr/bin/env python3
"""Data for ep17 (S&P 500 one step from a 10% correction, Dec 10 2026 = November CPI day).

Everything comes from FRED's public CSV endpoint (https://fred.stlouisfed.org/graph/fredgraph.csv?id=SERIES&cosd=...):
  SP500 (S&P 500 daily close; FRED keeps ~10 years), NASDAQCOM, VIXCLS, DGS10, MORTGAGE30US,
  CPIAUCSL (CPI all items SA), CPIAUCNS (NSA, for year-over-year), CUSR0000SETB01 (gasoline SA),
  CUSR0000SAF11 (food at home SA).
Computes the day's moves, the distance from the record close, and the evergreen part: every time since the start of
FRED's SP500 history that the S&P closed 10%+ below its record close, how deep it went and how long it took to close
back at the old record. Saves channel/data/ep17_numbers.json (+ the raw CSVs in channel/data/ep17_raw/).

    python3 channel/fetch_ep17.py
"""
import csv
import datetime as dt
import io
import json
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'data', 'ep17_raw')
OUT = os.path.join(HERE, 'data', 'ep17_numbers.json')
URL = 'https://fred.stlouisfed.org/graph/fredgraph.csv?id={}&cosd={}'
SERIES = {'SP500': '2015-01-01', 'NASDAQCOM': '2026-01-01', 'VIXCLS': '2026-01-01', 'DGS10': '2026-11-01',
          'MORTGAGE30US': '2026-10-01', 'CPIAUCSL': '2025-09-01', 'CPIAUCNS': '2025-09-01',
          'CUSR0000SETB01': '2026-08-01', 'CUSR0000SAF11': '2026-08-01'}
os.makedirs(RAW, exist_ok=True)


def fred(sid, start):
    url = URL.format(sid, start)
    txt = urllib.request.urlopen(url, timeout=60).read().decode()
    open(os.path.join(RAW, f'{sid}.csv'), 'w').write(txt)
    rows = []
    for r in list(csv.reader(io.StringIO(txt)))[1:]:
        if len(r) == 2 and r[1] not in ('', '.'):
            rows.append((r[0], float(r[1])))
    return url, rows


src, data = {}, {}
for sid, start in SERIES.items():
    url, rows = fred(sid, start)
    src[sid] = {'url': url, 'first': rows[0][0], 'last': rows[-1][0], 'n': len(rows)}
    data[sid] = rows
    print(f'{sid:15s} {rows[0][0]} .. {rows[-1][0]}  last {rows[-1][1]}  n={len(rows)}')

DAY, PREV = '2026-12-10', '2026-12-09'


def val(sid, d):
    return dict(data[sid])[d]


def pct(a, b):
    return (b / a - 1) * 100


out = {'fetched': dt.datetime.now(dt.UTC).isoformat(timespec='seconds'), 'source': 'FRED, Federal Reserve Bank of St. Louis',
       'sources': src, 'day': DAY}

# ---- the day
for sid, key in (('SP500', 'sp500'), ('NASDAQCOM', 'nasdaq')):
    rows = data[sid]
    a, b = val(sid, PREV), val(sid, DAY)
    upto = [(d, v) for d, v in rows if d <= DAY]
    rec_d, rec_v = max(upto, key=lambda r: r[1])
    yr = [(d, v) for d, v in upto if d >= '2026-01-01']
    worse = sorted([(d, round(pct(p, v), 2)) for (pd_, p), (d, v) in zip(yr, yr[1:]) if pct(p, v) < pct(a, b)])
    out[key] = {'prev_close': a, 'close': b, 'day_pct': round(pct(a, b), 2), 'record_close': rec_v,
                'record_date': rec_d, 'below_record_pct': round(pct(rec_v, b), 2),
                'worse_days_2026': worse, 'n_2026_trading_days': len(yr)}

# Nasdaq's lowest close since its record and S&P's lowest close since its record (has the S&P been 10% down already?)
for sid, key in (('SP500', 'sp500'), ('NASDAQCOM', 'nasdaq')):
    since = [(d, v) for d, v in data[sid] if out[key]['record_date'] <= d <= DAY]
    lo_d, lo_v = min(since, key=lambda r: r[1])
    out[key]['low_since_record'] = {'date': lo_d, 'close': lo_v,
                                    'below_record_pct': round(pct(out[key]['record_close'], lo_v), 2)}
    out[key]['correction_line'] = round(out[key]['record_close'] * 0.9, 2)

# ---- context
vix = dict(data['VIXCLS'])
out['vix'] = {'close': vix[DAY], 'prev': vix.get(PREV), 'max_2026': max(data['VIXCLS'], key=lambda r: r[1])}
d10 = [(d, v) for d, v in data['DGS10'] if d >= '2026-12-01']
out['dgs10'] = {'december': d10, 'min': min(v for _, v in d10), 'max': max(v for _, v in d10), 'on_day': dict(d10).get(DAY)}
out['mortgage30'] = {'rows': data['MORTGAGE30US'][-4:], 'on_day': dict(data['MORTGAGE30US']).get(DAY)}

# ---- November CPI
cpi = dict(data['CPIAUCSL'])
cpin = dict(data['CPIAUCNS'])
gas = dict(data['CUSR0000SETB01'])
food = dict(data['CUSR0000SAF11'])
N, O, N25 = '2026-11-01', '2026-10-01', '2025-11-01'
out['cpi'] = {'month': 'November 2026', 'all_mm_sa': round(pct(cpi[O], cpi[N]), 2),
              'all_yy_nsa': round(pct(cpin[N25], cpin[N]), 1),
              'gasoline_mm_sa': round(pct(gas[O], gas[N]), 1), 'food_home_mm_sa': round(pct(food[O], food[N]), 2),
              'index': {'CPIAUCSL': [cpi[O], cpi[N]], 'CPIAUCNS': [cpin[N25], cpin[N]], 'gas': [gas[O], gas[N]],
                        'food_home': [food[O], food[N]]}}

# ---- evergreen: every 10%+ fall from a record close in FRED's SP500 history
sp = data['SP500']
eps, peak_d, peak_v, in_ep, ep = [], sp[0][0], sp[0][1], False, None
for d, v in sp:
    if v >= peak_v:
        if in_ep:  # closed back at (or above) the old record: episode over
            ep['recovered'] = d
            eps.append(ep)
            in_ep, ep = False, None
        peak_d, peak_v = d, v
        continue
    dd = pct(peak_v, v)
    if not in_ep and dd <= -10:
        in_ep = True
        ep = {'record_date': peak_d, 'record_close': peak_v, 'crossed_10': d, 'low_date': d, 'low_close': v}
    if in_ep and v < ep['low_close']:
        ep['low_date'], ep['low_close'] = d, v
if in_ep:
    ep['recovered'] = None
    eps.append(ep)


def days(a, b):
    return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days


for e in eps:
    e['depth_pct'] = round(pct(e['record_close'], e['low_close']), 1)
    e['days_to_low'] = days(e['record_date'], e['low_date'])
    if e['recovered']:
        e['days_record_to_record'] = days(e['record_date'], e['recovered'])
        e['months_record_to_record'] = round(e['days_record_to_record'] / 30.44, 1)
        e['days_low_to_record'] = days(e['low_date'], e['recovered'])
        e['months_low_to_record'] = round(e['days_low_to_record'] / 30.44, 1)
    e['bear_20'] = e['depth_pct'] <= -20
out['history'] = {'series_start': sp[0][0], 'note': 'FRED SP500 keeps about 10 years of daily closes; a record means the '
                  'highest close since the series starts.', 'episodes': eps}
print(json.dumps(out['sp500'], indent=1))
print(json.dumps(out['nasdaq'], indent=1))
print(json.dumps({k: out[k] for k in ('vix', 'dgs10', 'mortgage30', 'cpi')}, indent=1))
for e in eps:
    print(e)
json.dump(out, open(OUT, 'w'), indent=1)
print('saved', OUT)
