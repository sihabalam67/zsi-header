"""Short "1959 vs Now: Where $100 of Spending Goes" (Sun Dec 27, 2026). NO NARRATION (text + music): ElevenLabs at 90.8%.
Look: one giant paper receipt on a store counter (new). Devices: Receipt Bar Race (each receipt line is a bar that morphs
from 1959 to 2026 and re-sorts by size), Year Counter, Before/After callouts. Idea from Data Is Beautiful's bar race
(Dec 27 research), our own build. Numbers: BEA personal consumption expenditures (PCE) by type, quarterly, seasonally
adjusted annual rates, via FRED; share = category / total PCE (PCEC), 1959 Q1 vs 2026 Q3: housing & utilities
DHUTRC1Q027SBEA, health care DHLCRC1Q027SBEA, food at home DFXARC1Q027SBEA, food services & hotels DFSARC1Q027SBEA,
clothing & shoes DCLORC1Q027SBEA, gasoline & energy goods DGOERC1Q027SBEA. PCE health care includes care paid on
households' behalf by insurers, Medicare and Medicaid. Usage: python3 build_timeline.py"""
import csv, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
def val(s, d):
    for r in csv.reader(open(os.path.join(HERE, 'raw', s + '.csv'))):
        if r[0] == d: return float(r[1])
    raise KeyError(s + d)
A, B = '1959-01-01', '2026-07-01'
CATS = [('HOUSING', 'DHUTRC1Q027SBEA'), ('HEALTH CARE', 'DHLCRC1Q027SBEA'), ('GROCERIES', 'DFXARC1Q027SBEA'),
        ('EATING OUT', 'DFSARC1Q027SBEA'), ('CLOTHES', 'DCLORC1Q027SBEA'), ('GAS & ENERGY', 'DGOERC1Q027SBEA')]
rows = [dict(name=n, a=round(100 * val(s, A) / val('PCEC', A), 1), b=round(100 * val(s, B) / val('PCEC', B), 1)) for n, s in CATS]
got = {r['name']: (r['a'], r['b']) for r in rows}
assert got == {'HOUSING': (16.6, 18.0), 'HEALTH CARE': (4.7, 17.2), 'GROCERIES': (19.8, 7.0), 'EATING OUT': (6.1, 7.1),
               'CLOTHES': (8.0, 2.7), 'GAS & ENERGY': (4.9, 2.3)}, got
D = dict(rows=rows, sources=['U.S. Bureau of Economic Analysis, personal consumption expenditures by type (via FRED), '
                             'shares of total PCE, 1959 Q1 vs 2026 Q3'])
beats = [0.0, 3.5, 8.0, 11.0, 14.0, 17.0, 20.5]
total = 24.0
json.dump(dict(total=total, beats=beats, lines=[], data=D, mouth=[0.0] * int(total * 30 + 2)),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
np.save(os.path.join(HERE, 'voice.npy'), np.zeros(int(total * 44100), np.float32))
print('ok', got)
