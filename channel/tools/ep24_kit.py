#!/usr/bin/env python3
"""Write channel/out/ep24_debt_owners.upload.json from ep24_numbers.json + the rendered chapters.

Run again after the render: until out/ep24_chapters.txt exists the chapters are the script's timing ESTIMATE
(kit gets "chapters_estimated": true and must not be published that way).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, 'out')
D = json.load(open(os.path.join(HERE, 'data', 'ep24_numbers.json')))
P, TIC, O, IE, SC = D['penny'], D['tic']['holders'], D['ofs2']['billions'], D['interest'], D['scale']
TF = D['trust_funds_nov2026']
T = P['total']
FED = D['fed']['treasuries_wed']
FOR = TIC['Grand Total'][0] * 1e9
HOME = P['public'] - FED - FOR

cp = os.path.join(OUT, 'ep24_chapters.txt')
estimated = not os.path.exists(cp)
if estimated:
    sys.path.insert(0, HERE)
    import importlib.util
    spec = importlib.util.spec_from_file_location('ep24', os.path.join(HERE, 'ep24_debt_owners.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    chap, t = [], 0.0
    for sc, (d, _, _) in zip(m.SCENES, m.est_plan()):
        if sc.get('chapter'):
            chap.append(f"{int(t // 60)}:{int(t % 60):02d} {sc['chapter']}")
        t += d
else:
    chap = open(cp).read().strip().splitlines()


def tn(v):
    return f'${v / 1e12:.2f} trillion'


def bn(v):
    return f'${v:,.1f} billion'


desc = f"""America owes {tn(T)}. So who is it actually owed to? Not mostly China. We cut the whole debt like a pie, straight from Treasury's own tables: what the government owes itself, what the Federal Reserve holds, what other countries hold, and the biggest slice of all, held by investors at home. Then what the interest costs, and what it means for your money.

{chr(10).join(chap)}

The numbers:
- Total federal debt: {tn(T)} on December 18, 2026 (Debt to the Penny). Owed to itself (trust funds, intragovernmental): {tn(P['intragov'])}. Held by the public: {tn(P['public'])}
- Per $1 of debt: about 19 cents owed to itself, 11 cents held by the Fed ({tn(FED)}, week ended {D['fed']['week_ended']}), 23 cents held abroad ({tn(FOR)}, October 2026), 47 cents held by investors at home (about {tn(HOME)}: the public total minus the Fed and foreign holders; the three dates differ by up to two months)
- Biggest trust funds holding Treasuries (Nov 30, 2026): Social Security {bn((TF['oasi'] + TF['di']) / 1e9)}, Military Retirement {bn(TF['military'] / 1e9)}, Civil Service Retirement {bn(TF['civil_service'] / 1e9)}. Interest credited to government accounts in FY2026: {bn(IE['2026']['gov_accounts'] / 1e9)}
- Foreign holders, October 2026 (October 2025): Japan {bn(TIC['Japan'][0])} ({bn(TIC['Japan'][1])}), United Kingdom {bn(TIC['United Kingdom'][0])} ({bn(TIC['United Kingdom'][1])}), China {bn(TIC['China, Mainland'][0])} ({bn(TIC['China, Mainland'][1])}). China holds about {TIC['China, Mainland'][0] * 1e9 / T * 100:.1f}% of all federal debt. Governments and central banks: {bn(TIC['Of Which: Foreign Official'][0])} of the foreign total. TIC counts bonds where they are held in custody, so Belgium, the Cayman Islands and Luxembourg rank high
- Investors at home, June 30, 2026 (Treasury Bulletin OFS-2, $ billions): mutual funds {O['Mutual Funds']:,.1f}, banks {O['Depository Institutions']:,.1f}, state and local governments {O['State And Local Governments']:,.1f}, insurance companies {O['Insurance Companies']:,.1f}, private pensions {O['Pension Funds - Private']:,.1f}, state and local pensions {O['Pension Funds - State And Local Governments']:,.1f}, savings bonds {O['U.S. Savings Bonds']:,.1f}, other investors {O['Other Investors']:,.1f}
- Interest on debt held by the public: FY2026 {bn(IE['2026']['public'] / 1e9)} (about $2.9 billion a day, $122 million an hour, $33,881 a second), FY2021 {bn(IE['2021']['public'] / 1e9)}
- Average interest rate on all interest-bearing debt: {D['avg_rate']['low'][1]:.3f}% in January 2022, {D['avg_rate']['latest'][1]:.3f}% in November 2026; Treasury bills {D['avg_rate']['bills_latest'][1]:.3f}%
- Debt at fiscal year end: FY1982 first above $1 trillion; FY2000 {tn(D['fy_debt']['2000'])}; FY2008 {tn(D['fy_debt']['2008'])}; FY2016 {tn(D['fy_debt']['2016'])}; FY2026 {tn(D['fy_debt']['2026'])}. Biggest one-year jump: FY2020, +$4.23 trillion. Last 12 months: +{tn(T - D['penny_year_ago']['total'])}
- Per person: about ${D['per_person']['debt']:,.0f} ({D['population']['pop']:,} people, Census Vintage 2026, July 1, 2026)
- In $100 bills: about 409 billion notes, roughly 409,000 metric tons (a note weighs about 1 gram), laid end to end about 39.6 million miles, Earth to the Moon about 166 times. Counting $1 a second: $1 trillion takes about 31,700 years
Nobody here predicts rates or tells you what to buy.

Sources:
- Treasury, Debt to the Penny: https://fiscaldata.treasury.gov/datasets/debt-to-the-penny/
- Treasury, Historical Debt Outstanding: https://fiscaldata.treasury.gov/datasets/historical-debt-outstanding/
- Treasury, Interest Expense on the Debt: https://fiscaldata.treasury.gov/datasets/interest-expense-debt-outstanding/
- Treasury, Average Interest Rates: https://fiscaldata.treasury.gov/datasets/average-interest-rates-treasury-securities/
- Treasury Bulletin, Ownership of Federal Securities (OFS-2): https://fiscaldata.treasury.gov/datasets/treasury-bulletin/
- Monthly Treasury Statement, Table 6 Schedule D: https://fiscaldata.treasury.gov/datasets/monthly-treasury-statement/
- Treasury TIC, Major Foreign Holders (Table 5): https://ticdata.treasury.gov/resource-center/data-chart-center/tic/Documents/slt_table5.txt
- Federal Reserve H.4.1: https://www.federalreserve.gov/releases/h41/
- Census Bureau, Vintage 2026 population estimates: https://www.census.gov/programs-surveys/popest.html
- $100 note size: https://www.uscurrency.gov/denominations/100 . Note weight: https://www.bep.gov/currency/faqs . Moon distance: https://science.nasa.gov/moon/facts/
Every number is recomputed from these files in our open script (fetch_ep24.py).

Before this video, which slice did you think was the biggest? Tell me in the comments.

Watch next: https://youtu.be/Ddn8-meTbzI
Full series: https://www.youtube.com/playlist?list=PLRmYlGM5ke5U

This video is for education only and is not financial advice.
Original script and animation. Narrated with an AI voice."""

kit = {
    'video': 'channel/out/ep24_debt_owners.mp4',
    'title': 'America Owes $40 Trillion. To Whom?',
    'title_alt': 'Who Owns the $40 Trillion US Debt?',
    'description': desc,
    'tags': ['national debt', 'who owns us debt', 'us debt explained', '40 trillion debt', 'national debt explained',
             'who does america owe', 'does china own us debt', 'treasury bonds explained', 'federal reserve',
             'interest on the national debt', 'social security trust fund', 'debt to the penny', 'coin theory',
             'money explained'],
    'categoryId': 27,
    'thumbnail': 'channel/out/thumbs/ep24_debt_owners_A.jpg',
    'captions': 'channel/out/ep24_debt_owners.en.srt',
    'privacy': 'private',
    'madeForKids': False,
    'syntheticMedia': True,
    'custom_time': True,
    'language': 'en',
    'thumb_bets': {k: f'channel/out/thumbs/ep24_debt_owners_{k}.jpg' for k in 'ABC'},
    'thumb_live': 'channel/out/thumbs/ep24_debt_owners_A.jpg',
}
if estimated:
    kit['chapters_estimated'] = True
assert D['avg_rate']['low'][0] == '2022-01-31' and D['avg_rate']['latest'][0] == '2026-11-30'
assert len(desc) < 5000, len(desc)
assert desc.endswith('This video is for education only and is not financial advice.\n'
                     'Original script and animation. Narrated with an AI voice.')
json.dump(kit, open(os.path.join(OUT, 'ep24_debt_owners.upload.json'), 'w'), indent=1, ensure_ascii=False)
print(len(desc), 'chars', '(chapters ESTIMATED - rerun after render)' if estimated else '')
