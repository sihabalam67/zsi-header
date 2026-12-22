#!/usr/bin/env python3
"""Data for ep24 "America Owes $40 Trillion. To Whom?" -> channel/data/ep24_numbers.json (+ ep24_*.csv).

Plain curl only (no browser user-agent). Every download lands in channel/data/ep24_raw/ (untrusted data: parsed as
JSON/CSV/text only). Run with:  python3 -I channel/fetch_ep24.py  [--offline]   (--offline = reuse the saved raw files)

Sources (all official):
  Treasury Fiscal Data API  debt_to_penny (total / held by the public / intragovernmental), debt_outstanding (fiscal
                            year ends since 1790), avg_interest_rates, interest_expense (fiscal years), OFS-2 estimated
                            ownership (Treasury Bulletin), MTS Table 6 Schedule D (trust fund holdings)
  Treasury TIC              slt_table5.txt  Major Foreign Holders of Treasury Securities
  Federal Reserve H.4.1     U.S. Treasury securities held outright (week ended Wednesday)
  Census Bureau             NST-EST2026-ALLDATA.csv  (Vintage 2026, July 1, 2026 resident population)
  uscurrency.gov / BEP / NASA   a note is 6.14 x 2.61 in; weighs about one gram; the Moon is 238,855 miles away (avg)
"""
import csv
import html
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
RAW = os.path.join(DATA, 'ep24_raw')
FD = 'https://api.fiscaldata.treasury.gov/services/api/fiscal_service'
URLS = {
    'penny_latest.json': f'{FD}/v2/accounting/od/debt_to_penny?sort=-record_date&page[size]=400',
    'debt_outstanding.json': f'{FD}/v2/accounting/od/debt_outstanding?sort=-record_date&page[size]=300',
    'avg_rate_total_hist.json': f'{FD}/v2/accounting/od/avg_interest_rates?filter=security_desc:eq:'
                                'Total%20Interest-bearing%20Debt&sort=-record_date&page[size]=400',
    'avg_rates_latest.json': f'{FD}/v2/accounting/od/avg_interest_rates?sort=-record_date&page[size]=20',
    'ofs2.json': f'{FD}/v1/accounting/tb/ofs2_estimated_ownership_treasury_securities?sort=-record_date&page[size]=120',
    'mts6d_nov2026.json': f'{FD}/v1/accounting/mts/mts_table_6d?filter=record_date:eq:2026-11-30&page[size]=300',
    'slt_table5.txt': 'https://ticdata.treasury.gov/resource-center/data-chart-center/tic/Documents/slt_table5.txt',
    'h41.htm': 'https://www.federalreserve.gov/releases/h41/current/h41.htm',
    'NST-EST2026-ALLDATA.csv': 'https://www2.census.gov/programs-surveys/popest/datasets/2020-2026/state/totals/'
                               'NST-EST2026-ALLDATA.csv',
    'usc_100.html': 'https://www.uscurrency.gov/denominations/100',
    'bep_faqs.html': 'https://www.bep.gov/currency/faqs',
    'nasa_moon.html': 'https://science.nasa.gov/moon/facts/',
}
for _y in (2016, 2021, 2022, 2023, 2024, 2025, 2026):
    URLS[f'interest_fy{_y}.json'] = (f'{FD}/v2/accounting/od/interest_expense?filter=record_date:eq:{_y}-09-30'
                                     '&page[size]=100')


def get(name):
    path = os.path.join(RAW, name)
    if '--offline' not in sys.argv:
        r = subprocess.run(['curl', '-sgL', '-m', '90', '-o', path + '.part', '-w', '%{http_code}', URLS[name]],
                           capture_output=True, text=True)
        if r.stdout == '200' and os.path.getsize(path + '.part') > 200:
            os.replace(path + '.part', path)
        else:
            print(f'  {name}: HTTP {r.stdout}, keeping the saved copy')
            if os.path.exists(path + '.part'):
                os.remove(path + '.part')
    return path


def text_of(path):
    s = open(path, encoding='utf-8', errors='ignore').read()
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))


def main():
    os.makedirs(RAW, exist_ok=True)
    N = {'fetched': '2026-12-22'}

    # ---- Debt to the Penny: the latest day and the split ------------------------------------------------------------
    pen = json.load(open(get('penny_latest.json')))['data']
    rows = sorted(((r['record_date'], float(r['tot_pub_debt_out_amt']), float(r['debt_held_public_amt']),
                    float(r['intragov_hold_amt'])) for r in pen), reverse=True)
    d, tot, pub, intra = rows[0]
    assert abs(pub + intra - tot) < 1.0, (pub, intra, tot)
    N['penny'] = {'date': d, 'total': tot, 'public': pub, 'intragov': intra}
    yago = [r for r in rows if r[0] <= f'{int(d[:4]) - 1}{d[4:]}'][0]
    N['penny_year_ago'] = {'date': yago[0], 'total': yago[1]}
    with open(os.path.join(DATA, 'ep24_debt_to_penny.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['record_date', 'total_public_debt', 'held_by_public', 'intragovernmental'])
        w.writerows(rows)
    # growth per day over the last ~year of daily data in the file (first and last record)
    first = rows[-1]
    N['penny_first_in_file'] = {'date': first[0], 'total': first[1]}

    # ---- Fiscal-year-end debt since 1790 ----------------------------------------------------------------------------
    do = json.load(open(get('debt_outstanding.json')))['data']
    fy = {int(r['record_date'][:4]): float(r['debt_outstanding_amt']) for r in do}
    N['fy_debt'] = {str(y): fy[y] for y in (1946, 1982, 1990, 2000, 2008, 2016, 2020, 2026)}
    N['first_trillion_fy'] = min(y for y in fy if fy[y] >= 1e12)
    jump = max((fy[y] - fy[y - 1], y) for y in fy if y - 1 in fy)
    N['biggest_fy_jump'] = [jump[1], jump[0]]
    with open(os.path.join(DATA, 'ep24_debt_by_fiscal_year.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['fiscal_year_end', 'debt_outstanding'])
        w.writerows(sorted(fy.items()))

    # ---- Average interest rate on all interest-bearing debt -----------------------------------------------------------
    ar = json.load(open(get('avg_rate_total_hist.json')))['data']
    rates = sorted((r['record_date'], float(r['avg_interest_rate_amt'])) for r in ar)
    low = min(rates, key=lambda z: z[1])
    N['avg_rate'] = {'latest': rates[-1], 'low': low, 'nov2021': [r for r in rates if r[0] == '2021-11-30'][0],
                     'nov2016': [r for r in rates if r[0] == '2016-11-30'][0]}
    lat = json.load(open(get('avg_rates_latest.json')))['data']
    bills = [r for r in lat if r['security_desc'] == 'Treasury Bills' and r['record_date'] == rates[-1][0]][0]
    N['avg_rate']['bills_latest'] = [bills['record_date'], float(bills['avg_interest_rate_amt'])]
    with open(os.path.join(DATA, 'ep24_avg_interest_rate.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['record_date', 'avg_rate_total_interest_bearing_debt_pct'])
        w.writerows(rates)

    # ---- Interest expense by fiscal year (public issues vs. government account series) ------------------------------
    ie = {}
    for y in (2016, 2021, 2022, 2023, 2024, 2025, 2026):
        r = json.load(open(get(f'interest_fy{y}.json')))['data']
        assert all(x['record_date'] == f'{y}-09-30' for x in r) and len(r) > 20
        pubi = sum(float(x['fytd_expense_amt']) for x in r if x['expense_catg_desc'] == 'INTEREST EXPENSE ON PUBLIC ISSUES')
        gas = sum(float(x['fytd_expense_amt']) for x in r if x['expense_catg_desc'] == 'INTEREST EXPENSE ON GOVT ACCOUNT SERIES')
        assert abs(pubi + gas - sum(float(x['fytd_expense_amt']) for x in r)) < 1
        ie[str(y)] = {'public': pubi, 'gov_accounts': gas}
    N['interest'] = ie
    with open(os.path.join(DATA, 'ep24_interest_expense.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['fiscal_year', 'interest_on_public_issues', 'interest_on_government_account_series'])
        for y, v in ie.items():
            w.writerow([y, round(v['public'], 2), round(v['gov_accounts'], 2)])

    # ---- OFS-2: estimated ownership (latest quarter with the full split) --------------------------------------------
    of = json.load(open(get('ofs2.json')))['data']
    by = {}
    for r in of:
        if r['securities_bil_amt'] not in ('null', None, ''):
            by.setdefault(r['end_of_month'], {})[r['securities_owner']] = float(r['securities_bil_amt'])
    full = max(m for m, v in by.items() if 'Mutual Funds' in v and 'Foreign And International' in v)
    o = by[full]
    parts = ['Depository Institutions', 'U.S. Savings Bonds', 'Pension Funds - Private',
             'Pension Funds - State And Local Governments', 'Insurance Companies', 'Mutual Funds',
             'State And Local Governments', 'Foreign And International', 'Other Investors']
    assert abs(sum(o[p] for p in parts) - o['Total Privately Held']) < 0.6, (sum(o[p] for p in parts), o['Total Privately Held'])
    assert abs(o['Total Privately Held'] + o['Federal Reserve And Government Accounts'] - o['Total Public Debt']) < 0.6
    N['ofs2'] = {'end_of_month': full, 'billions': o}
    with open(os.path.join(DATA, 'ep24_ownership_ofs2.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['end_of_month', 'owner', 'billions'])
        for m in sorted(by):
            for k, v in by[m].items():
                w.writerow([m, k, v])

    # ---- MTS Table 6 Schedule D: trust funds that hold Treasury securities (end of November 2026) -------------------
    m6 = json.load(open(get('mts6d_nov2026.json')))['data']
    desc = {r['classification_id']: r['classification_desc'] for r in m6}

    def bal(name, parent=None):
        hit = [r for r in m6 if r['classification_desc'].strip() == name and r['close_month_acct_bal_amt'] != 'null'
               and (parent is None or desc.get(r['parent_id'], '').strip() == parent)]
        assert len(hit) == 1, (name, len(hit))
        return float(hit[0]['close_month_acct_bal_amt'])

    tf = {'oasi': bal('Federal Old-Age and Survivors Insurance Trust Fund'),
          'di': bal('Federal Disability Insurance Trust Fund'),
          'military': bal('Military Retirement Fund'),
          'civil_service': bal('Treasury Securities', 'Civil Service Retirement and Disability Fund'),
          'grand_total': bal('Grand Total')}
    N['trust_funds_nov2026'] = tf

    # ---- TIC Table 5: major foreign holders ----------------------------------------------------------------------------
    lines = open(get('slt_table5.txt'), encoding='utf-8', errors='ignore').read().splitlines()
    hdr = [l for l in lines if l.startswith('Country')][0].split('\t')
    months = [h for h in hdr[1:] if re.match(r'\d{4}-\d{2}$', h)]
    tic = {}
    for l in lines:
        p = l.split('\t')
        if len(p) > len(months) and p[0] and p[0] != 'Country' and re.match(r'^[\d.]+$', p[1].strip() or 'x'):
            tic[p[0].strip()] = {months[i]: float(p[i + 1]) for i in range(len(months)) if p[i + 1].strip()}
    m0, m12 = months[0], months[12]
    N['tic'] = {'month': m0, 'year_ago': m12,
                'holders': {k: [v[m0], v.get(m12)] for k, v in tic.items()}}
    with open(os.path.join(DATA, 'ep24_foreign_holders.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['country'] + months)
        for k, v in tic.items():
            w.writerow([k] + [v.get(m, '') for m in months])

    # ---- Fed H.4.1: Treasury securities held outright (Wednesday level) ------------------------------------------------
    t = text_of(get('h41.htm'))
    wk = re.search(r'Week ended ([A-Z][a-z]{2} \d{1,2}, \d{4})', t).group(1)
    m = re.search(r'U\.S\. Treasury securities ([\d,]+) ([+-]) [\d,]+ ([+-]) ([\d,]+) ([\d,]+) Bills', t)
    fed_wed = float(m.group(5).replace(',', '')) * 1e6     # Wednesday level, millions -> dollars
    fed_yoy = (1 if m.group(3) == '+' else -1) * float(m.group(4).replace(',', '')) * 1e6   # week average vs a year ago
    m2 = re.search(r'U\.S\. Treasury securities 2 Holdings (?:[\d,]+ ){6}([\d,]+)', t)
    assert float(m2.group(1).replace(',', '')) * 1e6 == fed_wed
    N['fed'] = {'week_ended': wk, 'treasuries_wed': fed_wed, 'week_avg_change_vs_year_ago': fed_yoy}

    # ---- Census Vintage 2026 population --------------------------------------------------------------------------------
    pop = [r for r in csv.DictReader(open(get('NST-EST2026-ALLDATA.csv'), encoding='latin-1')) if r['NAME'] == 'United States'][0]
    N['population'] = {'vintage': 2026, 'date': '2026-07-01', 'pop': int(pop['POPESTIMATE2026'])}

    # ---- physical facts (quoted phrases asserted, so a changed page fails loudly) ------------------------------------
    assert 'measuring 6.14 x 2.61 inches' in text_of(get('usc_100.html'))
    assert 'The approximate weight of a note, regardless of denomination is one gram' in text_of(get('bep_faqs.html'))
    assert 'The Moon is an average of 238,855 miles (384,400 kilometers) away' in text_of(get('nasa_moon.html'))
    N['note'] = {'length_in': 6.14, 'width_in': 2.61, 'grams': 1.0}
    N['moon_miles'] = 238855

    # ---- derived numbers ------------------------------------------------------------------------------------------------
    T = tot
    foreign = tic['Grand Total'][m0] * 1e9
    us_rest = pub - fed_wed - foreign
    N['pie'] = {'intragov': intra, 'fed': fed_wed, 'foreign': foreign, 'us_investors': us_rest,
                'shares_pct': {k: v / T * 100 for k, v in (('intragov', intra), ('fed', fed_wed), ('foreign', foreign),
                                                              ('us_investors', us_rest))}}
    notes = T / 100
    miles = notes * N['note']['length_in'] / 12 / 5280
    N['scale'] = {'notes_100': notes, 'ribbon_miles': miles, 'moon_trips': miles / N['moon_miles'],
                  'tonnes': notes * N['note']['grams'] / 1e6,
                  'count_years_1_per_sec': T / (365.25 * 86400),
                  'trillion_count_years': 1e12 / (365.25 * 86400),
                  'million_in_100s_kg': 1e6 / 100 * N['note']['grams'] / 1000}
    pp = T / N['population']['pop']
    i26 = ie['2026']['public']
    N['per_person'] = {'debt': pp, 'interest_public_fy2026': i26 / N['population']['pop'], 'notes_100': pp / 100}
    N['interest_per'] = {'day': i26 / 365, 'hour': i26 / 365 / 24, 'second': i26 / 365 / 86400}
    json.dump(N, open(os.path.join(DATA, 'ep24_numbers.json'), 'w'), indent=1)
    print(json.dumps({k: N[k] for k in ('penny', 'pie', 'scale', 'per_person', 'interest_per', 'fed', 'population')},
                     indent=1))


if __name__ == '__main__':
    main()
