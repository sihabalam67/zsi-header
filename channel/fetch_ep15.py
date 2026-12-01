#!/usr/bin/env python3
"""Data for ep15 (the November crash is erased): Yahoo Finance daily CLOSES (via yfinance) for ^GSPC (S&P 500),
^IXIC (Nasdaq Composite), ^VIX (Cboe volatility index) and NVDA, from Sep 1 2026. Saves channel/data/ep15.json.
Also writes channel/data/GSPC_ep15.csv (S&P 500 daily closes since 1927) for the history chapter.

    python3 channel/fetch_ep15.py
"""
import csv
import datetime as dt
import json
import os

import yfinance as yf

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'data', 'ep15.json')
SYMS = {'sp500': '^GSPC', 'nasdaq': '^IXIC', 'vix': '^VIX', 'nvda': 'NVDA'}


def closes(sym, start='2026-09-01'):
    df = yf.Ticker(sym).history(start=start, interval='1d', auto_adjust=False)
    rows = [(str(i.date()), round(float(c), 2)) for i, c in zip(df.index, df['Close']) if c == c]
    # Yahoo sometimes leaves the newest daily bar empty for hours; fill it from the quote's regular-market close
    last = str(df.index[-1].date())
    if rows and rows[-1][0] != last:
        info = yf.Ticker(sym).fast_info
        rows.append((last, round(float(info['lastPrice']), 2)))
        print('  filled', sym, last, 'from the quote:', rows[-1][1])
    return rows


out = {'fetched': dt.datetime.now(dt.UTC).isoformat(timespec='seconds'), 'source': 'Yahoo Finance via yfinance',
       'closes': {k: closes(s) for k, s in SYMS.items()}}
json.dump(out, open(OUT, 'w'), indent=1)
for k, v in out['closes'].items():
    print(k, SYMS[k], 'last', v[-1], 'n', len(v))
    for d, c in v[-12:]:
        print('   ', d, c)

# full S&P 500 history (closes) for the recovery-time count; keep the existing file's format (date,close)
path = os.path.join(HERE, 'data', 'GSPC_ep15.csv')  # GSPC_max.csv stays as ep14 used it
df = yf.Ticker('^GSPC').history(period='max', interval='1d', auto_adjust=False)
rows = [(str(i.date()), round(float(c), 4)) for i, c in zip(df.index, df['Close']) if c == c]
if len(rows) > 20000:
    with open(path, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['date', 'close'])
        w.writerows(rows)
    print('GSPC_ep15.csv', rows[0], '->', rows[-1], len(rows), 'rows')
else:
    print('GSPC history looked short; kept the old file', len(rows))
