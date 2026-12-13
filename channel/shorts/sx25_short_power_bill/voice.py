"""Short "$100 Power Bill in 2020 = $143 Today" (Sun Dec 13, 2026). Penny Storybook, winter-night house look (new: navy sky, string lights).
Devices: the Rolling Utility Bill (total counts $100 -> $143), the Two-Wire Race (electricity vs all prices, 2020 = 100, real November values),
the Light-Bulb Price Tag (cents per kWh).
Why this shape: our best Shorts are "$X then = $Y today" (sx03 1,207 views) and "Your ___" money facts (ep04_short_savings 265).
Voice test: eleven_multilingual_v2 native speed (alternating; sx24 was v3). No long video today (Sunday, no fresh news).
Sources (pulled Dec 13, 2026, FRED, November values, not seasonally adjusted):
CUUR0000SEHF01 CPI-U Electricity: Nov 2015 202.479, Nov 2020 213.787, Nov 2025 294.939, Nov 2026 305.957 (+43.1% since 2020; +5.6% 2015-2020).
CPIAUCNS CPI-U all items: Nov 2015 237.336, Nov 2020 260.229, Nov 2026 336.04 (+29.1% since 2020; +9.6% 2015-2020).
APU000072610 average price, electricity per kWh: Nov 2020 $0.136, Nov 2026 $0.194.
Usage: python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
D = json.load(open(os.path.join(HERE, 'data.json')))
el, al = dict(zip(D['years'], D['elec_idx'])), dict(zip(D['years'], D['all_idx']))
pct = lambda a, b: (a / b - 1) * 100
assert round(el[2026] / el[2020] * 100) == 143 and round(pct(al[2026], al[2020])) == 29
assert pct(el[2020], el[2015]) < 6 < pct(al[2020], al[2015])
assert all(el[y] > el[y - 1] for y in range(2021, 2027))
assert round(pct(el[2026], el[2020]) - pct(al[2026], al[2020])) == 14
assert (D['kwh_2020'], D['kwh_2026']) == (0.136, 0.194)
LINES = [
    "!A hundred dollar power bill in 2020 now costs a hundred forty-three.",
    "Same lights. Same heater. Forty-three percent more.",
    "From 2015 to 2020, power prices rose less than six percent. Slower than everything else.",
    "Then it flipped. Up every single year since.",
    "Everything else got pricier too: up twenty-nine percent.",
    "Your power bill beat that by fourteen points.",
    "One kilowatt hour went from thirteen point six cents to nineteen point four.",
    "Has your power bill jumped this winter?",
]
GAP = 0.25
os.makedirs(os.path.join(HERE, 'vo'), exist_ok=True)
t, out, voice = 0.35, [], []
for i, ln in enumerate(LINES):
    drama = ln.startswith('!')
    toks = E.parse_line(ln.lstrip('!'))
    p = os.path.join(HERE, 'vo', f'{i}.npy')
    a = np.load(p) if os.path.exists(p) else E.speak(toks, exag=0.7 if drama else None)
    np.save(p, a)
    a = E.voice_post(a)
    words, cov = E.align(toks, E.word_times(a), len(a) / E.SR)
    out.append(dict(text=' '.join(dd for dd, _ in toks), start=t, dur=len(a) / E.SR,
                    words=[dict(w=x['w'], s=t + x['s'], e=t + x['e']) for x in words]))
    voice.append((t, a)); t += len(a) / E.SR + GAP
total = t + 0.9
v = np.zeros(int(total * E.SR), np.float32)
for st, a in voice:
    E.place(v, a, st)
np.save(os.path.join(HERE, 'voice.npy'), v)
hop = E.SR // 30
env = np.array([np.sqrt(np.mean(v[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(v) else 0 for i in range(int(total * 30) + 1)])
json.dump(dict(total=total, lines=out, data=D, mouth=[round(float(x), 3) for x in np.minimum(1, env / env.max() * 1.8)]),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
print('total', round(total, 2), [round(l['start'], 2) for l in out])
