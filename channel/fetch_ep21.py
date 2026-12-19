#!/usr/bin/env python3
"""Data for ep21 (renting vs buying a home, the real math, for the median US house today).

FRED's CSV endpoint returned 403 Access Denied from this machine on Dec 19 2026, so this script uses:
  - Freddie Mac PMMS (the original source of FRED's MORTGAGE30US), downloaded here:
      https://www.freddiemac.com/pmms/docs/PMMS_history.csv   30-yr fixed, weekly; latest 12/17/2026 = 7.15%
  - FRED CSVs already fetched into the repo by earlier runs (copied unchanged into data/ep21_raw/):
      MSPUS          median sales price of houses sold, quarterly (channel/data/MSPUS.csv; latest Q3 2026 $393,300)
      CSUSHPINSA     S&P Cotality Case-Shiller US national home price index, NSA (channel/data/CSUSHPINSA.csv, to Aug 2026)
      CUUR0000SEHA   CPI-U rent of primary residence, NSA (channel/data/sx28_raw, fetched Dec 16 2026, to Nov 2026)
      CES0500000003  average hourly earnings, total private, SA (channel/data/sx28_raw, fetched Dec 16 2026, to Nov 2026)
      DGS10          10-year Treasury constant-maturity yield, daily (channel/data/ep17_raw, fetched Dec 11 2026)
The same MSPUS Q3 2026 price + PMMS rates (2021 low vs 12/17/2026), 20% down, 30 years, are used by today's Short.

Model (said out loud in the video): 20% down, 30-year fixed at 7.15%, buying costs 3% of the price, selling costs 6%,
property tax 1%, insurance 0.5% and upkeep 1% of the home's value a year (round assumptions, not data), home value
grows at Case-Shiller's 20-year average, rent grows at the rent CPI's 20-year average, the renter's spare cash earns
the 10-year Treasury yield. Taxes on gains, the mortgage-interest deduction and PMI are left out.

    python3 -I channel/fetch_ep21.py
"""
import csv
import datetime as dt
import io
import json
import os
import shutil
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'data', 'ep21_raw')
OUT = os.path.join(HERE, 'data', 'ep21_numbers.json')
PMMS_URL = 'https://www.freddiemac.com/pmms/docs/PMMS_history.csv'
os.makedirs(RAW, exist_ok=True)

CACHED = {'MSPUS': 'MSPUS.csv', 'CSUSHPINSA': 'CSUSHPINSA.csv', 'CUUR0000SEHA': 'sx28_raw/CUUR0000SEHA.csv',
          'CES0500000003': 'sx28_raw/CES0500000003.csv', 'DGS10': 'ep17_raw/DGS10.csv'}


def load(sid):
    dst = os.path.join(RAW, f'{sid}.csv')
    if not os.path.exists(dst):
        shutil.copy(os.path.join(HERE, 'data', CACHED[sid]), dst)
    rows = list(csv.reader(open(dst)))
    assert rows[0][0] == 'observation_date' and rows[0][1] == sid, sid
    return [(r[0], float(r[1])) for r in rows[1:] if len(r) == 2 and r[1] not in ('', '.')]


def pmms():
    dst = os.path.join(RAW, 'PMMS_history.csv')
    if not os.path.exists(dst):
        raise SystemExit(f"download {PMMS_URL} with curl into {dst} first (urllib gets 403)")
        assert txt.startswith('date,pmms30'), 'PMMS: unexpected file'
        open(dst, 'w').write(txt)
    out = []
    for r in list(csv.reader(io.StringIO(open(dst).read())))[1:]:
        if len(r) > 1 and r[1].strip():
            m, d, y = (int(v) for v in r[0].split('/'))
            out.append((f'{y:04d}-{m:02d}-{d:02d}', float(r[1])))
    return out


def pay(loan, rate, n=360):
    r = rate / 100 / 12
    return loan * r / (1 - (1 + r) ** -n)


S = {sid: load(sid) for sid in CACHED}
PM = pmms()
D = {sid: dict(rows) for sid, rows in S.items()}

price_q, price = S['MSPUS'][-1]
price21 = D['MSPUS']['2021-01-01']
peak_q, peak = max(S['MSPUS'], key=lambda r: r[1])
rate_d, rate = PM[-1]
low21 = min((r for r in PM if r[0][:4] == '2021'), key=lambda r: r[1])
rate_hi = max((r for r in PM if r[0] >= '2022-01-01'), key=lambda r: r[1])
tsy_d, tsy = S['DGS10'][-1]
cs, rent, wage = D['CSUSHPINSA'], D['CUUR0000SEHA'], D['CES0500000003']
cs_last = S['CSUSHPINSA'][-1][0]                                   # 2026-08-01
g_home = (cs[cs_last] / cs['2006-08-01']) ** (1 / 20) - 1
g_rent = (rent['2026-11-01'] / rent['2006-11-01']) ** (1 / 20) - 1

A = dict(down=0.20, years=30, buy_cost=0.03, sell_cost=0.06, tax=0.01, ins=0.005, upkeep=0.01)


def simulate(rent0, years, price=price, rate=rate, g_h=g_home, g_r=g_rent, r_inv=tsy / 100, a=A):
    """Month by month, two households with the same cash. Returns (owner wealth, renter wealth, detail)."""
    loan = price * (1 - a['down'])
    m = pay(loan, rate)
    i_m = rate / 100 / 12
    inv_m = (1 + r_inv) ** (1 / 12) - 1
    bal, value, rent_now = loan, price, rent0
    renter = price * (a['down'] + a['buy_cost'])                    # renter keeps the down payment + buying costs
    owner_side = 0.0                                                # owner invests if renting would cost more
    sunk_o = price * a['buy_cost']
    tot_int = tot_rent = 0.0
    for k in range(years * 12):
        interest = bal * i_m
        bal -= m - interest
        own_cost = m + value * (a['tax'] + a['ins'] + a['upkeep']) / 12
        sunk_o += interest + value * (a['tax'] + a['ins'] + a['upkeep']) / 12
        tot_int += interest
        tot_rent += rent_now
        renter *= 1 + inv_m
        owner_side *= 1 + inv_m
        diff = own_cost - rent_now
        if diff > 0:
            renter += diff
        else:
            owner_side -= diff
        value *= (1 + g_h) ** (1 / 12)
        if (k + 1) % 12 == 0:
            rent_now *= 1 + g_r
    owner = value * (1 - a['sell_cost']) - bal + owner_side
    return owner, renter, dict(value=value, bal=bal, tot_int=tot_int, tot_rent=tot_rent, sunk_o=sunk_o, m=m)


def breakeven(years, **kw):
    lo, hi = 100.0, 10000.0
    for _ in range(80):
        mid = (lo + hi) / 2
        o, r, _ = simulate(mid, years, **kw)
        lo, hi = (lo, mid) if r < o else (mid, hi)        # renter behind -> rent too high
    return (lo + hi) / 2


loan = price * 0.8
m_now = pay(loan, rate)
m_21 = pay(price21 * 0.8, low21[1])
first_int = loan * rate / 1200
yr1 = []
b = loan
for k in range(12):
    it = b * rate / 1200
    b -= m_now - it
    yr1.append(it)
monthly_extra = price * (A['tax'] + A['ins'] + A['upkeep']) / 12
own_cost = m_now + monthly_extra
# year-one "money that doesn't come back" for the owner (no buying/selling costs): interest + tax + insurance + upkeep
# + what the down payment would have earned at the Treasury yield
sunk1 = sum(yr1) + price * (A['tax'] + A['ins'] + A['upkeep']) + price * A['down'] * tsy / 100
be = {n: round(breakeven(n), 2) for n in (2, 5, 7, 10, 15)}
be7_rate1 = round(breakeven(7, rate=rate - 1), 2)
be7_flat = round(breakeven(7, g_h=0.0), 2)
be7_hot = round(breakeven(7, g_h=0.045262), 2)   # Case-Shiller average since Aug 2000 (26 years), checked in the episode
race = {}
for R in (be[7], round(be[7] - 300, -2), round(be[7] + 300, -2)):
    rows = []
    for y in range(1, 11):
        o, r, _ = simulate(R, y)
        rows.append((y, round(o, 2), round(r, 2)))
    race[str(R)] = rows
o7, r7, det7 = simulate(be[7], 7)

out = {'fetched': dt.datetime.now(dt.UTC).isoformat(timespec='seconds'),
       'note': 'FRED CSVs cached in repo (FRED 403 on Dec 19) + Freddie Mac PMMS downloaded Dec 19',
       'price': {'q': price_q, 'v': price, 'q1_2021': price21, 'peak': [peak_q, peak]},
       'rate': {'d': rate_d, 'v': rate, 'low21': low21, 'hi_since22': rate_hi},
       'tsy': [tsy_d, tsy], 'g_home': g_home, 'g_rent': g_rent, 'cs_last': cs_last,
       'cs': {'2006-08-01': cs['2006-08-01'], cs_last: cs[cs_last], '2021-01-01': cs['2021-01-01']},
       'rent_idx': {'2006-11-01': rent['2006-11-01'], '2021-01-01': rent['2021-01-01'], '2026-11-01': rent['2026-11-01']},
       'wage': {'2021-01-01': wage['2021-01-01'], '2026-11-01': wage['2026-11-01']},
       'assume': A,
       'm_now': m_now, 'm_21': m_21, 'first_int': first_int, 'yr1_int': sum(yr1), 'bal_12': b,
       'monthly_extra': monthly_extra, 'own_cost': own_cost, 'sunk1': sunk1,
       'breakeven': be, 'be7_rate1': be7_rate1, 'be7_flat': be7_flat, 'be7_hot': be7_hot,
       'race': race, 'det7': det7, 'o7': o7, 'r7': r7,
       'urls': {'PMMS': PMMS_URL, **{k: f'https://fred.stlouisfed.org/series/{k}' for k in CACHED}}}
json.dump(out, open(OUT, 'w'), indent=1)
for k in ('price', 'rate', 'tsy', 'g_home', 'g_rent', 'm_now', 'm_21', 'first_int', 'yr1_int', 'monthly_extra',
          'own_cost', 'sunk1', 'breakeven', 'be7_rate1', 'be7_flat', 'be7_hot', 'det7'):
    print(k, out[k])
print('wrote', OUT)
