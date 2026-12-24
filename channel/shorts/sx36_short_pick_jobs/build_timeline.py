"""Short "Pick One: Which Job Grew by 3.2 Million?" (Thu Dec 24, 2026). NO NARRATION (text + music): ElevenLabs is above the
80% stop line (90.8%). NEW FORMAT "PICK ONE" (owner tip Dec 24: viewers choose a glass pod before the reveal). Look: game-show
stage with three glass pods (new). Devices: Pick-a-Pod countdown, Pod Meters (jobs gained/lost fill or drain each pod), Half
Bar (health care's share of all new jobs). Numbers: BLS Current Employment Statistics via FRED (seasonally adjusted, thousands
of jobs), Feb 2020 (last month before COVID) vs Nov 2026: CES6562000001 health care & social assistance, MANEMP manufacturing,
USINFO information (tech, media, telecom), PAYEMS all nonfarm jobs. Usage: python3 build_timeline.py"""
import csv, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
def val(s, d):
    for r in csv.reader(open(os.path.join(HERE, 'raw', s + '.csv'))):
        if r[0] == d: return float(r[1])
    raise KeyError(s + d)
A, B = '2020-02-01', '2026-11-01'
ch = {s: (val(s, B) - val(s, A)) * 1000 for s in ['CES6562000001', 'MANEMP', 'USINFO', 'PAYEMS']}
assert round(ch['CES6562000001'] / 1e6, 1) == 3.2 and round(ch['MANEMP'], -3) == -46000 and round(ch['USINFO'], -3) == -171000
share = ch['CES6562000001'] / ch['PAYEMS']
assert round(ch['PAYEMS'] / 1e6, 1) == 6.9 and round(share * 100) == 47
D = dict(health=ch['CES6562000001'], factory=ch['MANEMP'], tech=ch['USINFO'], total=ch['PAYEMS'], share=share,
         sources=['U.S. Bureau of Labor Statistics, Current Employment Statistics (via FRED): CES6562000001, MANEMP, USINFO, '
                  'PAYEMS; seasonally adjusted; Feb 2020 vs Nov 2026'])
beats = [0.0, 2.8, 3.8, 4.8, 6.0, 9.0, 12.0, 16.0, 20.0]
total = 24.0
json.dump(dict(total=total, beats=beats, lines=[], data=D, mouth=[0.0] * int(total * 30 + 2)),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
np.save(os.path.join(HERE, 'voice.npy'), np.zeros(int(total * 44100), np.float32))
print('ok', {k: round(v) for k, v in ch.items()}, round(share * 100, 1))
