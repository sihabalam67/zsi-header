#!/usr/bin/env python3
"""Data for ep20 (your car loan at every level: what a $20K-$60K new-car loan costs per month and in total interest).

All from FRED's public CSV endpoint (Federal Reserve Board G.19 consumer credit, quarterly-month observations;
BLS CES via FRED for pay). BLS's own API is blocked on this network, so only series FRED carries are used.
  RIFLPBCIANM60NM  finance companies, new car loan, 60-month, average rate (%)        latest Aug 2026
  RIFLPBCIANM72NM  finance companies, new car loan, 72-month, average rate (%)        latest Aug 2026
  TERMCBAUTO48NS   commercial banks, new car loan, 48-month, average rate (%)          latest Aug 2026
  CEU0500000003    average hourly earnings, all employees, total private, NSA ($/hour)  latest Nov 2026
  CUUR0000SETA01   CPI-U new vehicles, NSA (fetched for the description only)
Saves channel/data/ep20_numbers.json (+ raw CSVs in channel/data/ep20_raw/).

    python3 channel/fetch_ep20.py
"""
import csv
import datetime as dt
import io
import json
import os
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'data', 'ep20_raw')
OUT = os.path.join(HERE, 'data', 'ep20_numbers.json')
URL = 'https://fred.stlouisfed.org/graph/fredgraph.csv?id={}&cosd={}'
os.makedirs(RAW, exist_ok=True)


def fred(sid, start='2015-01-01'):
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


def payment(principal, rate_pct, months):
    """Standard amortization: fixed monthly payment for a loan of `principal` at `rate_pct` APR over `months`."""
    r = rate_pct / 100 / 12
    return principal * r / (1 - (1 + r) ** -months)


def schedule(principal, rate_pct, months):
    """Month-by-month (interest, principal, balance)."""
    r, m, b, out = rate_pct / 100 / 12, payment(principal, rate_pct, months), principal, []
    for _ in range(months):
        i = b * r
        b -= m - i
        out.append((i, m - i, b))
    return out


series = {}
for sid in ('RIFLPBCIANM60NM', 'RIFLPBCIANM72NM', 'TERMCBAUTO48NS', 'CEU0500000003', 'CUUR0000SETA01'):
    url, rows = fred(sid)
    series[sid] = {'url': url, 'last': rows[-1], 'rows': rows}
    time.sleep(1)

R60 = series['RIFLPBCIANM60NM']['last'][1]
R72 = series['RIFLPBCIANM72NM']['last'][1]
R48 = series['TERMCBAUTO48NS']['last'][1]
WAGE = series['CEU0500000003']['last'][1]
r60 = dict(series['RIFLPBCIANM60NM']['rows'])
y21 = [(d, v) for d, v in series['RIFLPBCIANM60NM']['rows'] if d[:4] == '2021']
low21 = min(y21, key=lambda dv: dv[1])
hi = max(series['RIFLPBCIANM60NM']['rows'], key=lambda dv: dv[1])

levels = []
for P in (20000, 30000, 40000, 50000, 60000):
    m = payment(P, R60, 60)
    sch = schedule(P, R60, 60)
    levels.append({'price': P, 'pay': round(m, 2), 'interest': round(m * 60 - P, 2), 'total': round(m * 60, 2),
                   'hours': round(m / WAGE, 1), 'first_int': round(sch[0][0], 2), 'first_prin': round(sch[0][1], 2),
                   'yr1_int': round(sum(x[0] for x in sch[:12]), 2), 'bal_12': round(sch[11][2], 2),
                   'pay72': round(payment(P, R72, 72), 2), 'int72': round(payment(P, R72, 72) * 72 - P, 2),
                   'pay48': round(payment(P, R48, 48), 2), 'int48': round(payment(P, R48, 48) * 48 - P, 2),
                   'pay21': round(payment(P, low21[1], 60), 2), 'int21': round(payment(P, low21[1], 60) * 60 - P, 2),
                   'int_less1': round(payment(P, R60 - 1, 60) * 60 - P, 2)})

out = {'fetched': dt.datetime.now(dt.UTC).isoformat(timespec='seconds'),
       'source': 'FRED, Federal Reserve Bank of St. Louis (Federal Reserve G.19 consumer credit; BLS CES)',
       'rates': {'r60': R60, 'r60_date': series['RIFLPBCIANM60NM']['last'][0], 'r72': R72,
                 'r72_date': series['RIFLPBCIANM72NM']['last'][0], 'r48_bank': R48,
                 'r48_date': series['TERMCBAUTO48NS']['last'][0], 'low_2021': low21, 'high_since_2015': hi,
                 'nov_2019': r60.get('2019-11-01')},
       'wage': {'value': WAGE, 'date': series['CEU0500000003']['last'][0]},
       'cpi_new_vehicles': {'last': series['CUUR0000SETA01']['last'],
                            'nov_2019': dict(series['CUUR0000SETA01']['rows']).get('2019-11-01')},
       'levels': levels,
       'urls': {k: v['url'] for k, v in series.items()}}
json.dump(out, open(OUT, 'w'), indent=1)
print(json.dumps({k: out[k] for k in ('rates', 'wage', 'cpi_new_vehicles')}, indent=1))
for lv in levels:
    print(lv)
print('wrote', OUT)
