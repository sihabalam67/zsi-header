"""Short "Americans Save Just $4.20 of Every $100" (Sat Dec 26, 2026). NO NARRATION (text + music): ElevenLabs at 90.8%, above
the 80% stop line. NOT a Pick One (avoid a 3rd in a row). Look: kitchen table at night with a piggy bank (new). Devices:
100-Coin Grid (100 coins = $100 of after-tax income; the spent ones fly into a shopping bag, the saved ones drop into the
piggy), Saving-Rate Thermometer through four years. Numbers: BEA personal saving rate (% of disposable personal income) via
FRED series PSAVERT, monthly, seasonally adjusted: Nov 2026 4.2, May 1975 17.3, Jul 2005 1.4 (lowest on record since 1959),
Apr 2020 31.8 (highest). Usage: python3 build_timeline.py"""
import csv, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
rows = [(r[0], float(r[1])) for r in list(csv.reader(open(os.path.join(HERE, 'raw', 'PSAVERT.csv'))))[1:] if r[1] not in ('', '.')]
v = dict(rows)
assert v['2026-11-01'] == 4.2 and rows[-1][0] == '2026-11-01'
assert max(rows, key=lambda r: r[1]) == ('2020-04-01', 31.8) and min(rows, key=lambda r: r[1]) == ('2005-07-01', 1.4)
assert v['1975-05-01'] == 17.3 and rows[0][0] == '1959-01-01'
D = dict(now=4.2, y1975=17.3, y2005=1.4, y2020=31.8,
         sources=['U.S. Bureau of Economic Analysis, personal saving rate (% of disposable personal income), via FRED '
                  'PSAVERT; monthly, seasonally adjusted; Jan 1959 - Nov 2026'])
beats = [0.0, 2.5, 6.5, 9.0, 11.0, 13.0, 15.0, 17.5]
total = 22.0
json.dump(dict(total=total, beats=beats, lines=[], data=D, mouth=[0.0] * int(total * 30 + 2)),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
np.save(os.path.join(HERE, 'voice.npy'), np.zeros(int(total * 44100), np.float32))
print('ok', D['now'])
