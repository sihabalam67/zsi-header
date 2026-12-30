"""Short "How Long to Earn $1 Million?" (Wed Dec 30, 2026). NO NARRATION (text + music): ElevenLabs at 90.8%.
Look: a giant glass jar labelled $1,000,000 above a "lifetime ruler" (0 to 100 years) on a sunrise-orange wall (new).
Devices: Lifetime Ruler (markers slide to 15.5, 66 and off the edge), Jar Fill, Year Counter.
Numbers: median usual weekly earnings, full-time wage and salary workers, Q3 2026, $1,239 (BLS CPS via FRED
LES1252881500Q); federal minimum wage $7.25/hour (U.S. Dept. of Labor); U.S. personal saving rate Nov 2026, 4.2%
(BEA via FRED PSAVERT). Simple math, before taxes, spending nothing (the 4.2% case applies the saving rate to that pay
as an illustration). Usage: python3 build_timeline.py"""
import csv, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
def val(name, d):
    for r in csv.reader(open(os.path.join(HERE, 'raw', name))):
        if r[0] == d: return float(r[1])
    raise KeyError(d)
wk = val('LES1252881500Q.csv', '2026-07-01'); assert wk == 1239
assert '7.25' in open(os.path.join(HERE, 'raw', 'dol_federal_min_wage_excerpt.txt')).read()
sr = val('PSAVERT.csv', '2026-11-01'); assert sr == 4.2
year_med = wk * 52; year_min = 7.25 * 40 * 52
y_med = 1e6 / year_med; y_min = 1e6 / year_min; y_save = 1e6 / (year_med * sr / 100)
assert (round(year_med), round(year_min), round(y_med, 1), round(y_min, 1), round(y_save)) == (64428, 15080, 15.5, 66.3, 370)
D = dict(week=wk, year_med=round(year_med), year_min=round(year_min), y_med=round(y_med, 1), y_min=round(y_min),
         y_save=round(y_save), sr=sr,
         sources=['BLS median weekly earnings Q3 2026 (FRED LES1252881500Q)', 'U.S. DOL federal minimum wage $7.25',
                  'BEA personal saving rate Nov 2026 (FRED PSAVERT)'])
beats = [0.0, 3.0, 8.0, 12.0, 16.5, 21.5]
total = 25.0
json.dump(dict(total=total, beats=beats, lines=[], data=D, mouth=[0.0] * int(total * 30 + 2)),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
np.save(os.path.join(HERE, 'voice.npy'), np.zeros(int(total * 44100), np.float32))
print('ok', D)
