"""Short "Eggs Got CHEAPER Since 1980 (in minutes of work)" (Mon Dec 7, 2026). Penny Storybook family, grocery-aisle look (new).
Devices: the Work Stopwatch (price shown as minutes of work), the Then/Now shelf tags, the House Hourglass.
Voice test: eleven_multilingual_v2 at native speed (EL_SPEED default), alternating with v3 (sx18).
Sources (pulled Dec 7, 2026), wage = FRED AHETPI, avg hourly earnings, production & nonsupervisory workers:
- Jan 1980: eggs APU0000708111 $0.879/doz, bread APU0000702111 $0.501/lb, gas APU000074714 $1.131/gal, wage $6.57
- Oct 2026: eggs $2.320, bread $1.861, gas $4.454, wage $32.78
- House: FRED MSPUS median sales price Q1 1980 $63,700 (wage Q1 avg $6.63); Q3 2026 $393,300 (wage Q3 avg $32.54)
Usage: python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
m = lambda p, w: p / w * 60
assert round(m(.879, 6.57)) == 8 and round(m(2.320, 32.78), 1) == 4.2
assert round(m(.501, 6.57), 1) == 4.6 and round(m(1.861, 32.78), 1) == 3.4
assert round(m(1.131, 6.57)) == 10 and round(m(4.454, 32.78), 1) == 8.2
H80, H26 = 63700 / 6.63, 393300 / ((32.42 + 32.55 + 32.64) / 3)
assert 9550 < H80 < 9650 and 12050 < H26 < 12150
LINES = [
    "!In 1980, a dozen eggs cost eight minutes of work.",
    "Today? Just over four minutes. Half the time.",
    "Bread: four and a half minutes then. Three and a half now.",
    "A gallon of gas: ten minutes then. About eight now.",
    "So in work time, the grocery store got cheaper.",
    "But a house? About ninety-six hundred hours of work in 1980.",
    "Today, over twelve thousand.",
    "Eggs or the house: which one hurts you more?",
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
    a = E.voice_post(a)  # cap long pauses (cache keeps the raw API audio)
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
json.dump(dict(total=total, lines=out, mouth=[round(float(x), 3) for x in np.minimum(1, env / env.max() * 1.8)]),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
print('total', round(total, 2), [round(l['start'], 2) for l in out])
