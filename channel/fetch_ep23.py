#!/usr/bin/env python3
"""Data for ep23 "Your 401(k) in 2027: What 98 Years Say" (Mon Dec 21 2026).

Sources (all files already in the repo; nothing here is a forecast):
  channel/data/GSPC_max.csv     S&P 500 PRICE index daily closes 1927-12-30 .. 2026-11-20 (Yahoo Finance chart API, ^GSPC)
  channel/data/GSPC_daily.csv   same series, Yahoo, to 2026-11-23
  channel/data/ep17_raw/SP500.csv  S&P 500 daily closes 2016-12-12 .. 2026-12-10 (S&P Dow Jones Indices via FRED series
                                SP500, saved by fetch_ep17.py on Dec 11 2026; FRED itself is blocked here now, so this
                                script only READS that saved file and checks it against the Yahoo closes day by day)
  channel/data/SP500TR_daily.csv  S&P 500 TOTAL RETURN index (dividends reinvested, Yahoo ^SP500TR) 1988-01-04 .. 2026-11-23
A refresh past those dates is tried with plain curl (no browser user agent); Yahoo answered 429 today, so the newest
close used is Dec 10, 2026 and the video says so.

Calendar-year return = last close of the year / last close of the year before - 1 (price only, no dividends).

    python3 channel/fetch_ep23.py
"""
import csv
import json
import os
import statistics as st
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
OUT = os.path.join(DATA, 'ep23_numbers.json')


def load(name, col='close'):
    return [(r['date'], float(r[col])) for r in csv.DictReader(open(os.path.join(DATA, name)))]


def try_refresh():
    """One plain-curl attempt per endpoint (no user-agent spoofing). Returns the HTTP codes we got."""
    codes = {}
    for host in ('query1', 'query2'):
        url = f'https://{host}.finance.yahoo.com/v8/finance/chart/%5EGSPC?range=1mo&interval=1d'
        try:
            r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', '--max-time', '20', url],
                               capture_output=True, text=True, timeout=30)
            codes[host] = r.stdout.strip()
        except Exception as e:  # noqa: BLE001
            codes[host] = f'error {type(e).__name__}'
    return codes


def main():
    px = load('GSPC_max.csv')
    yd = load('GSPC_daily.csv')
    fr = [(d, float(v)) for d, v in ((r['observation_date'] if 'observation_date' in r else r['DATE'],
                                       r['SP500']) for r in csv.DictReader(open(os.path.join(DATA, 'ep17_raw',
                                                                                               'SP500.csv'))))
          if v not in ('', '.')]
    tr = load('SP500TR_daily.csv')

    # --- cross-check the saved FRED closes against Yahoo on every shared day
    ymap = dict(px)
    ymap.update(dict(yd))
    shared = [(d, v) for d, v in fr if d in ymap]
    off = [d for d, v in shared if abs(v - ymap[d]) > 0.02]
    worst = max(abs(v - ymap[d]) for d, v in shared if d >= '2026-01-01')
    assert len(shared) > 2400 and len(off) <= 6 and all(d < '2022' for d in off), off  # a few old revised prints
    assert worst < 0.02, worst  # every 2026 close agrees

    # --- calendar years 1928-2025 from the long Yahoo file
    ye = {}
    for d, c in px:
        ye[int(d[:4])] = (d, c)
    years = list(range(1928, 2026))
    ret = {y: (ye[y][1] / ye[y - 1][1] - 1) * 100 for y in years}
    up = [y for y in years if ret[y] > 0]
    flat = [y for y in years if ret[y] == 0]
    down = [y for y in years if ret[y] < 0]
    v = list(ret.values())
    since50 = [y for y in years if y >= 1950]
    buckets = {}
    for y in years:
        b = int((ret[y] // 10) * 10)
        buckets.setdefault(b, []).append(y)
    streaks, s = [], 0
    for y in years + [9999]:
        if y != 9999 and ret[y] < 0:
            s += 1
        else:
            if s >= 2:
                streaks.append([y - s, y - 1])
            s = 0
    after_up = [y for y in years[1:] if ret[y - 1] > 0]
    after_down = [y for y in years[1:] if ret[y - 1] < 0]

    # --- the dip inside every year: lowest close vs the highest close so far that year (starting from last year's close)
    dip = {}
    for y in years:
        hi, m = ye[y - 1][1], 0.0
        for d, c in px:
            if d[:4] == str(y):
                hi = max(hi, c)
                m = min(m, c / hi - 1)
        dip[y] = m * 100
    up_with_10 = [y for y in up if dip[y] <= -10]

    # --- holding periods: every n-year calendar stretch ending 1928+n-1 .. 2025
    hold = {}
    for n in (1, 5, 10, 15, 20):
        w = [(y, ye[y][1] / ye[y - n][1] - 1) for y in range(1927 + n, 2026)]
        hold[n] = {'windows': len(w), 'positive': sum(x > 0 for _, x in w),
                   'worst': min(w, key=lambda r: r[1]), 'first': [w[0][0] - n + 1, w[0][0]]}

    # --- 2026 so far
    last_fr = fr[-1]
    ytd = {'nov20': (ye[2026][0], ye[2026][1], (ye[2026][1] / ye[2025][1] - 1) * 100),
           'latest': (last_fr[0], last_fr[1], (last_fr[1] / ye[2025][1] - 1) * 100)}
    hi26 = max((c, d) for d, c in fr if d.startswith('2026'))
    lo26 = min((c, d) for d, c in fr if d.startswith('2026'))
    dip26 = 0.0
    hi = ye[2025][1]
    for d, c in fr:
        if d.startswith('2026'):
            hi = max(hi, c)
            dip26 = min(dip26, c / hi - 1)
    dip26 *= 100

    # --- total return (dividends) calendar years 1988-2025
    tye = {}
    for d, c in tr:
        tye[int(d[:4])] = (d, c)
    tret = {y: (tye[y][1] / tye[y - 1][1] - 1) * 100 for y in range(1989, 2026)}
    tr_ytd = (tye[2026][0], (tye[2026][1] / tye[2025][1] - 1) * 100)

    # --- example 401(k): $10,000 on the first trading day of 2008, then $500 on the first trading day of every month
    firsts, seen = set(), set()
    for d, _ in tr:
        if d[:7] not in seen:
            seen.add(d[:7])
            firsts.add(d)
    sh, put, path, started = 0.0, 0.0, [], False
    for d, c in tr:
        if d < '2008-01-01':
            continue
        if not started:
            sh, put, started = 10000 / c, 10000.0, True
        elif d in firsts:
            sh += 500 / c
            put += 500
        path.append((d, sh * c, put))
    worst_r = min(path, key=lambda r: r[1] / r[2])
    back = next(r for r in path if r[0] > worst_r[0] and r[1] >= r[2])
    eoy08 = [r for r in path if r[0].startswith('2008')][-1]
    monthly = [(d, round(b, 2), p) for d, b, p in path if d in firsts or d == path[-1][0]]
    trd = dict(tr)
    p_jan08 = trd[min(d for d in firsts if d.startswith('2008-01'))]
    p_mar09 = trd[min(d for d in firsts if d.startswith('2009-03'))]
    p_end = tr[-1][1]
    dca = {'jan2008_500': 500 * p_end / p_jan08, 'mar2009_500': 500 * p_end / p_mar09,
           'shares_ratio': p_jan08 / p_mar09}

    out = {
        'fetched': '2026-12-21',
        'refresh_attempt': try_refresh(),
        'sources': {
            'price': 'S&P 500 price index (^GSPC), Yahoo Finance chart API, saved in channel/data/GSPC_max.csv',
            'latest': 'S&P 500 (S&P Dow Jones Indices) via FRED series SP500, saved Dec 11 2026 (channel/data/ep17_raw/SP500.csv)',
            'total_return': 'S&P 500 Total Return index (^SP500TR), Yahoo Finance, channel/data/SP500TR_daily.csv',
        },
        'fred_yahoo_check': {'shared_days': len(shared), 'days_off_by_more_than_2c': off, 'max_abs_diff_2026': round(worst, 4)},
        'years': {str(y): round(ret[y], 4) for y in years},
        'closes': {str(y): [ye[y][0], round(ye[y][1], 2)] for y in range(1927, 2026)},
        'n_years': len(years), 'up': len(up), 'down': len(down), 'flat': flat,
        'since1950': {'years': len(since50), 'up': sum(ret[y] > 0 for y in since50)},
        'median': round(st.median(v), 2), 'mean': round(st.mean(v), 2),
        'over20': [y for y in years if ret[y] > 20], 'under_minus20': [y for y in years if ret[y] < -20],
        'zero_to_10': [y for y in years if 0 < ret[y] < 10], 'ten_to_20': [y for y in years if 10 <= ret[y] <= 20],
        'near_mean': [y for y in years if abs(ret[y] - st.mean(v)) <= 2],
        'worst': [min(ret, key=ret.get), round(min(v), 2)], 'best': [max(ret, key=ret.get), round(max(v), 2)],
        'y2008': round(ret[2008], 2), 'y2022': round(ret[2022], 2), 'y2011_pts': round(ye[2011][1] - ye[2010][1], 2),
        'buckets': {str(k): b for k, b in sorted(buckets.items())},
        'down_streaks': streaks,
        'after_up': {'n': len(after_up), 'up': sum(ret[y] > 0 for y in after_up)},
        'after_down': {'n': len(after_down), 'up': sum(ret[y] > 0 for y in after_down)},
        'dip': {str(y): round(dip[y], 4) for y in years},
        'dip_median': round(st.median(dip.values()), 2),
        'dip_median_1950': round(st.median([dip[y] for y in since50]), 2),
        'years_dip10': sum(dip[y] <= -10 for y in years), 'up_with_dip10': up_with_10,
        'hold': {str(n): h for n, h in hold.items()},
        'ytd2026': ytd, 'hi2026': [hi26[1], round(hi26[0], 2)], 'lo2026': [lo26[1], round(lo26[0], 2)],
        'dip2026': round(dip26, 2),
        'tr_years': {str(y): round(tret[y], 4) for y in tret},
        'tr_up': sum(r > 0 for r in tret.values()), 'tr_n': len(tret),
        'tr_minus_price_avg': round(st.mean(tret[y] - ret[y] for y in tret), 2),
        'tr_ytd2026': [tr_ytd[0], round(tr_ytd[1], 2)],
        'k401': {'start': path[0][0], 'init': 10000, 'monthly': 500,
                 'worst': [worst_r[0], round(worst_r[1], 2), worst_r[2]],
                 'eoy2008': [eoy08[0], round(eoy08[1], 2), eoy08[2]],
                 'back_above': [back[0], round(back[1], 2), back[2]],
                 'end': [path[-1][0], round(path[-1][1], 2), path[-1][2]],
                 'monthly_path': monthly},
        'dca': {k: round(x, 2) for k, x in dca.items()},
    }
    json.dump(out, open(OUT, 'w'), indent=1)

    # --- the verified starting facts from the brief (fail loudly if any data file changes)
    assert (out['n_years'], out['up']) == (98, 66)
    assert out['since1950'] == {'years': 76, 'up': 56}
    assert f"{st.median(v):.1f}" == '11.6' and f"{st.mean(v):.1f}" == '8.1'
    assert len(out['over20']) == 28
    assert out['under_minus20'] == [1930, 1931, 1937, 1974, 2002, 2008]
    assert out['worst'][0] == 1931 and f"{min(v):.1f}" == '-47.1' and f"{ret[2008]:.1f}" == '-38.5'
    assert out['best'][0] == 1954 and f"{max(v):.1f}" == '45.0'
    assert out['down_streaks'][0] == [1929, 1932] and max(b - a + 1 for a, b in streaks) == 4
    assert f"{ytd['nov20'][2]:.1f}" == '0.9' and ytd['nov20'][0] == '2026-11-20'
    assert flat == [1947] and len(down) == 31
    print(json.dumps({k: out[k] for k in ('refresh_attempt', 'fred_yahoo_check', 'up', 'down', 'flat', 'median', 'mean',
                                         'dip_median', 'years_dip10', 'after_up', 'after_down', 'tr_up', 'tr_n',
                                         'tr_minus_price_avg', 'tr_ytd2026', 'dca', 'dip2026', 'hi2026', 'lo2026')}))
    print('ytd', ytd)
    print('hold', {n: (h['positive'], h['windows'], h['worst']) for n, h in hold.items()})
    print('k401', {k: out['k401'][k] for k in ('worst', 'eoy2008', 'back_above', 'end')})
    print('buckets', {k: len(b) for k, b in out['buckets'].items()})


if __name__ == '__main__':
    main()
