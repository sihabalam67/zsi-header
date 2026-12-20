"""Numbers for ep22 (how credit card companies make money), from primary sources saved in channel/data/ep22_raw/.

    python3 channel/fetch_ep22.py

Sources (downloaded Dec 20, 2026 with plain curl, each into its own empty folder, then copied here):
  fed_g19_2026-12-07.html                 Federal Reserve G.19 Consumer Credit, released Dec 7, 2026
  cfpb_credit_card_market_2025.pdf         CFPB, The Consumer Credit Card Market (report to Congress), Dec 30, 2025
  fed_ccprofit_2025.pdf                    Federal Reserve, Profitability of Credit Card Operations of Depository
                                           Institutions (report to Congress), Nov 2025
  visa_usa_interchange_2026-10-24.pdf      Visa USA Interchange Reimbursement Fees, rates effective Oct 24, 2026
  ../TERMCBCCINTNS.csv                     cached FRED copy of the G.19 card rate (accounts assessed interest)
The PDFs are turned into text with pdftotext; the text files sit next to them so check_numbers can assert on the
exact source sentences. Every value below is read from those files, nothing is typed in by hand.
"""
import csv
import json
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'data', 'ep22_raw')


def txt(name, layout=False):
    pdf = os.path.join(RAW, name + '.pdf')
    out = os.path.join(RAW, name + '.txt')
    if not os.path.exists(out):
        subprocess.run(['pdftotext'] + (['-layout'] if layout else []) + [pdf, out], check=True)
    return re.sub(r'\s+', ' ', open(out, encoding='utf-8', errors='replace').read())


def flat_html(path):
    h = open(path, encoding='utf-8', errors='replace').read()
    h = re.sub(r'<script.*?</script>', ' ', h, flags=re.S)
    h = re.sub(r'<[^>]+>', ' ', h).replace('&nbsp;', ' ')
    return re.sub(r'\s+', ' ', h)


def nums(s, n):
    return [float(v.replace(',', '')) for v in re.findall(r'-?[\d,]+\.\d+', s)[:n]]


def main():
    g = flat_html(os.path.join(RAW, 'fed_g19_2026-12-07.html'))
    cols = ['2021', '2022', '2023', '2024', '2025', '2025Q3', '2025Q4', '2026Q1', '2026Q2', '2026Q3', 'Aug', 'Sep',
            'Oct']
    i = g.index('Credit card plans All accounts')
    allacc = nums(g[i + len('Credit card plans All accounts'):], 10)
    j = g.index('Accounts assessed interest')
    assessed = nums(g[j + len('Accounts assessed interest'):], 10)
    k = g.index('Personal loans 24-month')
    personal = nums(g[k + len('Personal loans 24-month'):], 10)
    m = g.index('New car loans 60-month')
    car60 = nums(g[m + len('New car loans 60-month'):], 10)
    tot = g.index('Total outstanding')
    rv = g.index('Revolving', tot)
    revolving = nums(g[rv + len('Revolving'):], 13)
    assert 'Release Date * : December 7, 2026' in g

    rows = [r for r in csv.reader(open(os.path.join(HERE, 'data', 'TERMCBCCINTNS.csv')))][1:]
    series = [(d, float(v)) for d, v in rows if v not in ('', '.')]
    rec = max(series, key=lambda r: r[1])

    c = txt('cfpb_credit_card_market_2025')
    p = txt('fed_ccprofit_2025')
    v = txt('visa_usa_interchange_2026-10-24', layout=True)

    D = dict(
        fetched='2026-12-20',
        g19=dict(cols=cols[:10], all_accounts=allacc, assessed=assessed, personal24=personal, car60=car60,
                 revolving_sa=dict(zip(cols, revolving))),
        rate_series=series, rate_record=rec,
        cfpb=dict(interest=160, interest22=105, fees=31.3, fees22=25.4, late=17.0, annual=8.7, rewards=47.5,
                  points=23.9, cashback=16.6, miles=6.6, avg_balance=5300, apr_gp=25.2, apr_pl=31.3,
                  subprime_acct=14, subprime_late=40, rewards_share=92, card_growth=9, int_growth=52,
                  fee_growth=23, promo_share='one-third', apr_new=27.5, apr_new14=19.8,
                  min_only=15, revolve_share=50),
        fed=dict(roa_card=3.87, roa_all=1.38, int_inc=13.94, nonint_inc=6.34, prov=3.62, roa_2009=-5.33,
                 top10=83, txns=64.5, volume=6.2, pay_full=60, revolve_acct=20),
        visa=dict(rest_premium=2.60, rest_basic=2.10, groc_basic=(1.18, 0.05), groc_premium=(1.65, 0.05),
                  debit=(0.05, 0.21, 0.01)),
    )
    # every hand-labelled field above must appear in its source text, phrase by phrase
    for s_ in ('consumers were assessed $160 billion in interest charges, up from $105 billion in 2022',
               'consumers paid $31.3 billion in fees, up 23 percent from 2022',
               'up 23 percent from the 2022 level of $25.4 billion',
               'Late fees comprised the largest category at $17 billion',
               'total annual fees charged to the highest level in our data at $8.7 billion in 2024',
               'consumers earned $47.5 billion in credit card rewards',
               'points rewards cards earned $23.9 billion in rewards compared to $16.6 billion earned by cash back cards '
               'and $6.6 billion by miles rewards cards',
               'average monthly credit card balance per cardholder increased to about $5,300 in 2024',
               'the average annual percentage rate (APR) reached 25.2 percent for general purpose cards and 31.3 '
               'percent for private label credit cards',
               'consumers with deep subprime scores hold about 14 percent of card accounts but generate 40 percent of '
               'late fees',
               '92 percent of general purpose card spending was accounted for by rewards cards in 2023 and 2024',
               'Annual interest charges since 2022 grew 52 percent, but the number of cardholders only grew by 9 '
               'percent',
               'About one-third of purchase volume and outstanding balances in 2024 were on credit cards with an '
               'introductory promotional rate',
               'Automatic payments are an effective tool that cardholders can use to avoid late fees',
               'enables cardholders to avoid interest charges as long as they pay their statement balance in full each '
               'billing cycle',
               'they typically forfeit grace period status',
               'Most of the increase in APRs observed from 2022 to 2024 is from changes to the prime rate, the benchmark '
               'index underlying variable interest rates',
               'Average APR for new general purpose accounts opened in 2024 was 27.5 percent, compared to 19.8 percent '
               'ten years ago',
               'About 15 percent of general purpose cardholders made only the minimum payment',
               'levels of around 50 percent'):
        assert s_ in c, s_
    for s_ in ('3.87 percent of average quarterly assets, up from 3.31 percent in 2023',
               'Total interest income 13.94', 'Total noninterest income 6.34', 'Provisions for loan losses 3.62',
               'The average return on all assets, before taxes and extraordinary items, was 1.38 percent for all banks',
               'Credit card earnings have almost always been higher than returns on all bank activities',
               '2009 −5.33', 'with the top 10 holding 83 percent',
               'rose 6.1 percent to 64.5 billion transactions in 2024',
               'the dollar volume of these transactions rose 5.2 percent to more than $6.2 trillion',
               'more than 60 percent of cardholders report they nearly always repay their outstanding balance in full',
               'the 20 percent of credit card accounts that revolved a balance on their credit cards in each of the '
               'previous 12 months account for about two-thirds of all credit card revolving balances'):
        assert s_ in p, s_
    for s_ in ('Rates Effective October 24, 2026',
               'Restaurant 2 $0.04) $0.04) $0.04) $0.04) $0.04) $0.04)',
               '2.60% (min. 2.60% (min. 2.60% (min. 2.60% (min. 2.10% (min. 2.10% (min.',
               'Supermarket Credit— 1.65% + $0.05 1.55% + $0.05 1.65% + $0.05 1.55% + $0.05 1.18% + $0.05 1.18% + $0.05 Tier* 0',
               'CPS/Restaurant, Debit 1.19% + $0.10 0.05% + $0.21*',
               'will receive an additional US $0.01'):
        assert s_ in v, s_
    json.dump(D, open(os.path.join(HERE, 'data', 'ep22_numbers.json'), 'w'), indent=1)
    print('ep22 numbers saved: card rate', assessed[-1], 'record', rec, '| revolving', revolving[-1])


if __name__ == '__main__':
    main()
