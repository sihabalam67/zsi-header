"""Short "Median Household Income in 3D: Every State" (Tue Dec 29, 2026). NO NARRATION (text + music): ElevenLabs 90.8%.
Look: 3D tile-grid map of the US (one square per state, extruded by income), night-blue sky (new). Devices: Rising
Tile Map, Top-3 / Bottom callouts, Gap Bracket. Idea from GLOBEAT's 3D money map outlier (Dec 29 research), our build.
Numbers: U.S. Census Bureau, Current Population Survey (CPS ASEC), median household income by state, 2025, current
dollars, via FRED series MEHOINUS<ST>A646N; U.S. total MEHOINUSA646N. Raw CSVs in raw/. Usage: python3 build_timeline.py"""
import csv, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
GRID = {'AK': (0, 0), 'ME': (10, 0), 'VT': (9, 1), 'NH': (10, 1),
        'WA': (0, 2), 'ID': (1, 2), 'MT': (2, 2), 'ND': (3, 2), 'MN': (4, 2), 'IL': (5, 2), 'WI': (6, 2), 'MI': (7, 2), 'NY': (8, 2), 'RI': (9, 2), 'MA': (10, 2),
        'OR': (0, 3), 'NV': (1, 3), 'WY': (2, 3), 'SD': (3, 3), 'IA': (4, 3), 'IN': (5, 3), 'OH': (6, 3), 'PA': (7, 3), 'NJ': (8, 3), 'CT': (9, 3),
        'CA': (0, 4), 'UT': (1, 4), 'CO': (2, 4), 'NE': (3, 4), 'MO': (4, 4), 'KY': (5, 4), 'WV': (6, 4), 'VA': (7, 4), 'MD': (8, 4), 'DE': (9, 4),
        'AZ': (1, 5), 'NM': (2, 5), 'KS': (3, 5), 'AR': (4, 5), 'TN': (5, 5), 'NC': (6, 5), 'SC': (7, 5), 'DC': (8, 5),
        'OK': (3, 6), 'LA': (4, 6), 'MS': (5, 6), 'AL': (6, 6), 'GA': (7, 6), 'HI': (0, 7), 'TX': (3, 7), 'FL': (8, 7)}
assert len(GRID) == 51
def last(st):
    r = list(csv.reader(open(os.path.join(HERE, 'raw', st + '.csv'))))[-1]
    assert r[0] == '2025-01-01', (st, r); return int(float(r[1]))
inc = {st: last(st) for st in GRID}
us = last('US')
rank = sorted(inc, key=inc.get, reverse=True)
assert us == 87460 and rank[:3] == ['MA', 'MD', 'WA'] and rank[-1] == 'MS', (us, rank[:3], rank[-1])
assert (inc['MA'], inc['MD'], inc['WA'], inc['MS']) == (118500, 116300, 112600, 57840)
D = dict(inc=inc, grid=GRID, us=us, top=rank[:3], bottom=rank[-1], gap=inc['MA'] - inc['MS'],
         sources=['U.S. Census Bureau, CPS ASEC median household income by state, 2025 (current dollars), via FRED'])
beats = [0.0, 3.0, 8.0, 11.5, 15.0, 18.5, 22.0]
total = 26.0
json.dump(dict(total=total, beats=beats, lines=[], data=D, mouth=[0.0] * int(total * 30 + 2)),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
np.save(os.path.join(HERE, 'voice.npy'), np.zeros(int(total * 44100), np.float32))
print('ok', us, rank[:3], rank[-1], D['gap'])
