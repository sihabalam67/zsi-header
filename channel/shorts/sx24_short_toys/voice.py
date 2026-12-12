"""Short "Toys Jumped 8.7%: Most Since 1981" (Sat Dec 12, 2026). Penny Storybook, toy-store shelf look (new, Christmas red/green).
Devices: the Price-Tag Staircase (31 hanging tags, 1996-2026, each = what $100 of 1996 toys cost that November),
the Year Rewind counter (2026 -> 1981), the Shrinking Gift Pile (loop question).
Voice test: eleven_v3 at tempo 1.06 (alternating; sx23 was v2). No long video today (Saturday, no fresh news).
Source (pulled Dec 12, 2026): FRED CUUR0000SERE01, CPI-U Toys, not seasonally adjusted (BLS).
Nov 1996 127.8 (all-time peak), Nov 2025 27.558, Nov 2026 29.959 (+8.71% y/y). Largest 12-month rise since Feb 1981 (9.35%);
Mar 1981 was 8.51%. Nov-to-Nov declines in 26 of the 29 years 1997-2025 (rises: 2021, 2022, 2025).
Usage: ELEVENLABS_MODEL=eleven_v3 EL_TEMPO=1.06 python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
B = json.load(open(os.path.join(HERE, 'bars.json')))
U = dict(zip(B['years'], B['usd']))
assert round(B['yoy_2026_11'], 1) == 8.7
assert round(U[2025]) == 22 and round(U[2026], 2) == 23.44 and U[1996] == 100.0
assert sum(1 for y in range(1997, 2026) if U[y] < U[y - 1]) == 26
LINES = [
    "!Toys just got eight point seven percent pricier in one year.",
    "That's the biggest yearly jump since nineteen eighty-one.",
    "For almost thirty years, toys got cheaper nearly every year.",
    "A hundred dollars of toys in 1996 cost about twenty-two dollars last year.",
    "This November? Twenty-three dollars and forty-four cents.",
    "Still cheap. But the long slide just flipped.",
    "Is your toy list getting shorter this Christmas?",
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
json.dump(dict(total=total, lines=out, bars=B, mouth=[round(float(x), 3) for x in np.minimum(1, env / env.max() * 1.8)]),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
print('total', round(total, 2), [round(l['start'], 2) for l in out])
