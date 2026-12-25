"""Short "Pick One: Which Price Fell 93% Since 2000?" (Fri Dec 25, 2026). NO NARRATION (text + music): ElevenLabs is at
90.8%, above the 80% stop line. Format "Pick One" (2nd use, new topic and new look: toy-shop shelf at night, three glass
display jars). Devices: Pick-a-Pod countdown, Price Arrows (each jar tints green when its price fell, red when it rose),
Shrinking $100 bill. Numbers: BLS Consumer Price Index via FRED, not seasonally adjusted, Jan 2000 vs Nov 2026:
CUUR0000SERE01 toys, CUUR0000SEEE01 computers/peripherals/smart home assistants, CUUR0000SETA01 new vehicles, CPIAUCNS all
items. The index counts quality changes (a 2026 laptop is compared like-for-like). Usage: python3 build_timeline.py"""
import csv, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
def val(s, d):
    for r in csv.reader(open(os.path.join(HERE, 'raw', s + '.csv'))):
        if r[0] == d: return float(r[1])
    raise KeyError(s + d)
A, B = '2000-01-01', '2026-11-01'
ch = {s: val(s, B) / val(s, A) - 1 for s in ['CUUR0000SERE01', 'CUUR0000SEEE01', 'CUUR0000SETA01', 'CPIAUCNS']}
pc = {k: round(v * 100) for k, v in ch.items()}
assert pc == {'CUUR0000SERE01': -72, 'CUUR0000SEEE01': -93, 'CUUR0000SETA01': 26, 'CPIAUCNS': 99}, pc
D = dict(toys=pc['CUUR0000SERE01'], comp=pc['CUUR0000SEEE01'], cars=pc['CUUR0000SETA01'], all=pc['CPIAUCNS'],
         comp100=round(100 * (1 + ch['CUUR0000SEEE01'])),
         sources=['U.S. Bureau of Labor Statistics, Consumer Price Index (via FRED): CUUR0000SERE01, CUUR0000SEEE01, '
                  'CUUR0000SETA01, CPIAUCNS; not seasonally adjusted; Jan 2000 vs Nov 2026'])
assert D['comp100'] == 7
beats = [0.0, 2.8, 3.8, 4.8, 6.0, 9.0, 12.0, 16.0, 20.0]
total = 24.0
json.dump(dict(total=total, beats=beats, lines=[], data=D, mouth=[0.0] * int(total * 30 + 2)),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
np.save(os.path.join(HERE, 'voice.npy'), np.zeros(int(total * 44100), np.float32))
print('ok', D)
