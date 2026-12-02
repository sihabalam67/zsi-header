#!/usr/bin/env python3
"""Numbers for ep16 (Social Security at 62 vs 67 vs 70). Writes channel/data/ep16_numbers.json.

Every rule comes from an official text fetched now, and every number in the episode is plain arithmetic on those rules:
- 20 CFR 404.409 (full retirement age 67 for people born 1/2/1960 and later), 404.410 (reduction: 5/9 of 1% for each
  of the first 36 early months, 5/12 of 1% for each month after that), 404.313 (delayed retirement credit 2/3 of 1% a
  month for people born after 1/1/1943, up to age 70), 404.430 (earnings test: excess earnings = 50% above the exempt
  amount before the full-retirement-age year), 404.412 (withheld months are taken back out of the reduction at full
  retirement age). Source: the official eCFR API (www.ecfr.gov), which publishes SSA's regulations.
- SSA's notice "Cost-of-Living Increase and Other Determinations for 2027" (Federal Register, Oct 26 2026, docket
  SSA-2026-1024): COLA 3.6% for December 2026 benefits payable January 2027; 2027 earnings-test exempt amount
  $2,130 a month (12x = annual). Source: the Federal Register API + the GPO (govinfo.gov) PDF of that issue.
- ssa.gov itself refuses this machine (HTTP 403, Akamai "Access Denied", Dec 2 2026), so the average retired-worker
  benefit from SSA's monthly statistical snapshot could NOT be fetched: it is recorded as missing and left out.

    python3 channel/fetch_ep16.py
"""
import datetime as dt
import html
import io
import json
import os
import re
import subprocess
import tempfile
import urllib.request
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'data', 'ep16_numbers.json')
ECFR_DATE = '2026-11-20'
ECFR = 'https://www.ecfr.gov/api/versioner/v1/full/{d}/title-20.xml?part=404&section={s}'
FR_API = 'https://www.federalregister.gov/api/v1/documents/2026-21796.json'
UA = {'User-Agent': 'coin-theory-fetch/1.0', 'Accept-Encoding': 'gzip'}


def get(url, binary=False):
    import gzip
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
        if r.headers.get('Content-Encoding') == 'gzip':
            data = gzip.decompress(data)
    return data if binary else data.decode('utf-8', 'replace')


def plain(xml):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', xml))).strip()


def need(text, phrase):
    assert phrase in text, f'missing in source text: {phrase!r}'
    return phrase


now = dt.datetime.now(dt.UTC).isoformat(timespec='seconds')
src = {}
cfr = {}
for s in ('404.409', '404.410', '404.313', '404.430', '404.412'):
    url = ECFR.format(d=ECFR_DATE, s=s)
    cfr[s] = plain(get(url))
    src[s] = {'url': url, 'fetched': now, 'title': cfr[s][:90]}

# --- rules, each checked word for word in the regulation text --------------------------------------------------
need(cfr['404.409'], '1/2/1960 and later 67 years')
need(cfr['404.409'], 'You may receive old-age, wife\'s or husband\'s benefits at age 62')
need(cfr['404.410'], 'The reduction is 5/9 of 1 percent for each of the first 36 months and 5/12 of 1 percent for each '
                     'month in excess of 36')
need(cfr['404.313'], 'After 1/1/1943 2 ⁄ 3 of 1%')
need(cfr['404.313'], 'ending with the month you attain age 70')
need(cfr['404.430'], 'excess earnings for a taxable year are 50 percent of your earnings')
need(cfr['404.412'], 'Months subject to deduction under § 404.415 or § 404.417')

FRA, EARLY, LATE = 67, 62, 70
early_months = (FRA - EARLY) * 12                                    # 60
red = F(5, 9) * 36 + F(5, 12) * (early_months - 36)                  # percent
drc_month = F(2, 3)                                                  # percent per month
drc_year = drc_month * 12
drc_70 = drc_month * (LATE - FRA) * 12
pct = {62: 100 - red, 63: 100 - (F(5, 9) * 36 + F(5, 12) * 12), 64: 100 - F(5, 9) * 36,
       65: 100 - F(5, 9) * 24, 66: 100 - F(5, 9) * 12, 67: F(100), 68: 100 + drc_year, 69: 100 + 2 * drc_year,
       70: 100 + drc_70}
assert red == 30 and drc_year == 8 and drc_70 == 24 and pct[62] == 70 and pct[70] == 124

# --- the COLA notice -----------------------------------------------------------------------------------------
fr = json.loads(get(FR_API))
assert fr['title'] == 'Cost-of-Living Increase and Other Determinations for 2027'
assert fr['agencies'][0]['name'] == 'Social Security Administration'
need(fr['abstract'], '3.6 percent cost-of-living increase in Social Security benefits effective December 2026')
pdf = get(fr['pdf_url'], binary=True)
with tempfile.NamedTemporaryFile(suffix='.pdf') as tf:
    tf.write(pdf)
    tf.flush()
    notice = re.sub(r'\s+', ' ', subprocess.run(['pdftotext', tf.name, '-'], capture_output=True, text=True).stdout)
need(notice, 'OASDI monthly benefits will increase by 3.6 percent for individuals eligible for December 2026 '
             'benefits, payable in January 2027')
need(notice, 'will be $2,130 for beneficiaries who will attain their Normal Retirement Age (NRA)')
need(notice, 'The annual exempt amounts are exactly 12 times the monthly amounts')
COLA = 3.6
RET_MONTH = 2130
src['cola_2027'] = {'url': fr['html_url'], 'api': FR_API, 'pdf': fr['pdf_url'], 'published': fr['publication_date'],
                    'fetched': now, 'agency': 'Social Security Administration', 'docket': 'SSA-2026-1024'}

# --- made-up example: a $2,000 benefit at 67 (round number, NOT an average) -----------------------------------
PIA = 2000
ben = {a: float(PIA * pct[a] / 100) for a in (62, 67, 70)}            # 1400, 2000, 2480 (already whole dollars)


def total_by(age, start):
    """Sum of monthly checks from the month you start until the month before `age` (no COLA, no interest)."""
    return ben[start] * max(0, (age - start) * 12)


def breakeven(a, b):
    """Age (in years) when starting at b catches up with starting at a (a < b), in today's dollars."""
    head = ben[a] * (b - a) * 12
    months = head / (ben[b] - ben[a])
    return b + months / 12


BE = {'62v67': breakeven(62, 67), '67v70': breakeven(67, 70), '62v70': breakeven(62, 70)}
totals = {age: {s: total_by(age, s) for s in (62, 67, 70)} for age in (66, 70, 75, 80, 85, 90)}

# break-even does not depend on the size of the benefit: check with another made-up amount
for p in (1000, 3500):
    b2 = {a: p * float(pct[a]) / 100 for a in (62, 67)}
    assert abs(67 + b2[62] * 60 / (b2[67] - b2[62]) / 12 - BE['62v67']) < 1e-9

out = {
    'fetched': now,
    'sources': src,
    'missing': {
        'average_retired_worker_benefit': 'SSA Monthly Statistical Snapshot (www.ssa.gov/policy/docs/quickfacts/'
                                          'stat_snapshot/) returned HTTP 403 Access Denied to this machine on '
                                          f'{now[:10]}; left out of the video.',
    },
    'rules': {'fra_born_1960_plus': FRA, 'earliest_age': EARLY, 'latest_credit_age': LATE,
              'reduction_at_62_pct': float(red), 'drc_per_year_pct': float(drc_year), 'pct_of_pia': {str(k): float(v) for k, v in pct.items()},
              'cola_2027_pct': COLA, 'cola_effective': 'December 2026 benefits, payable January 2027',
              'earnings_test_2027_monthly': RET_MONTH, 'earnings_test_2027_annual': RET_MONTH * 12,
              'earnings_test_withhold': '50% of earnings above the exempt amount ($1 for every $2)'},
    'example': {'pia_at_67': PIA, 'monthly': {str(k): v for k, v in ben.items()},
                'breakeven_age': BE, 'totals_by_age': {str(a): {str(s): v for s, v in d.items()} for a, d in totals.items()}},
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(out, open(OUT, 'w'), indent=1)
print('wrote', OUT)
print('pct of PIA', {k: float(v) for k, v in pct.items()})
print('example', ben, 'break-even', {k: round(v, 3) for k, v in BE.items()})
for a, d in totals.items():
    print('  totals by', a, d)
