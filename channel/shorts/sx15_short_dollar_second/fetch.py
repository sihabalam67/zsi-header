"""Numbers for the "$1 Every Second" Short. U.S. debt: Treasury Fiscal Data, Debt to the Penny (total public debt
outstanding). Everything else is arithmetic at $1 per second (365.25-day years)."""
import json, os, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
URL = ('https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny'
       '?sort=-record_date&page%5Bsize%5D=1&fields=record_date,tot_pub_debt_out_amt')
row = json.load(urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'})))['data'][0]
Y = 365.25 * 86400
d = dict(debt_date=row['record_date'], debt=float(row['tot_pub_debt_out_amt']), million_days=1e6 / 86400,
         billion_years=1e9 / Y, trillion_years=1e12 / Y)
d['debt_years'] = d['debt'] / Y
d['debt_vs_humans'] = d['debt_years'] / 300000  # Homo sapiens ~300,000 years (common scientific estimate)
json.dump(d, open(os.path.join(HERE, 'numbers.json'), 'w'), indent=1)
print(d)
