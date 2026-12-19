"""Short "$1,144 House Payment in 2021 = $2,125 Today" (Sat Dec 19, 2026). Penny Storybook, sunny pastel suburban street (new look).
Devices: Twin Houses (2021 house vs 2026 house, almost the same size), Payment Tower (stack of monthly bills that grows),
Rate Dial (2.65% -> 7.15%). Narrator: stock ElevenLabs voice "Brian" (owner decision Dec 18), v2, Shorts speed.
Assumptions said in the description: median-priced house, 20% down, 30-year fixed, principal + interest only (no taxes/insurance).
Sources: Freddie Mac PMMS 30-yr rate: 2.65% on Jan 7, 2021 (lowest since 2020), 7.15% on Dec 17, 2026.
Median sales price of houses sold (Census/HUD, FRED MSPUS): Q1 2021 $355,000; Q3 2026 $393,300 (latest quarter).
Usage: python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
D = json.load(open(os.path.join(HERE, 'data.json')))
def pay(P, r, n=360):
    i = r / 1200
    return P * i / (1 - (1 + i) ** -n)
(d0, r0), (d1, r1) = D['rate_low'], D['rate_now']
(q0, p0), (q1, p1) = D['price21'], D['price_now']
assert (d0, r0, d1, r1) == ('2021-01-07', 2.65, '2026-12-17', 7.15) and (q0, p0, q1, p1) == ('2021-01-01', 355000, '2026-07-01', 393300)
m0, m1 = pay(p0 * .8, r0), pay(p1 * .8, r1)
assert round(m0) == 1144 and round(m1) == 2125 and round((p1 / p0 - 1) * 100) == 11 and round((m1 / m0 - 1) * 100) == 86
assert round((m0 * 360 - p0 * .8) / 1000) == 128 and round((m1 * 360 - p1 * .8) / 1000) == 450
LINES = [
    "!The same kind of house payment went from eleven hundred forty-four dollars to twenty-one twenty-five.",
    "In January 2021, the typical home sold for three hundred fifty-five thousand, and mortgage rates hit two point six five percent.",
    "With twenty percent down, the monthly payment was eleven hundred forty-four dollars.",
    "Today the typical home sells for three hundred ninety-three thousand. Only eleven percent more.",
    "But the rate is seven point one five percent. So the payment is twenty-one twenty-five a month.",
    "Over thirty years, that's four hundred fifty thousand dollars in interest, instead of one hundred twenty-eight thousand.",
    "Could you afford that payment today?",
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
