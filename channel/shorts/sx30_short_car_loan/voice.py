"""Short "$60,000 Car Loan = $12,205 in Interest" (Fri Dec 18, 2026). Penny Storybook, multi-level parking garage at dusk (new).
Devices: the Garage Ladder (one car per floor, $20K..$60K, interest tag on each), the Interest Odometer (counter rolls up),
the Two Roads (60 vs 72 months as road lengths). Narrator: stock ElevenLabs voice "Brian" (owner decision Dec 18), v2.
Today's long video (ep20) is "car loans at every level". Assumptions said in the description: no down payment, the full price
financed, standard amortization, average rates (each buyer's rate differs).
Source: FRED RIFLPBCIANM60NM (finance-company 60-month new-car loan rate) Aug 2026 7.54%, Feb 2022 4.52% (lowest since 2021);
RIFLPBCIANM72NM (72-month) Aug 2026 7.17%. Pulled Dec 18, 2026.
Usage: python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
D = json.load(open(os.path.join(HERE, 'data.json')))
def pay(P, r, n):
    i = r / 1200
    return P * i / (1 - (1 + i) ** -n)
r60, r72, low = D['r60'][1], D['r72'][1], D['low60']
assert (D['r60'][0], r60, D['r72'][0], r72) == ('2026-08-01', 7.54, '2026-08-01', 7.17) and low == ['2022-02-01', 4.52]
I = lambda P, r, n: pay(P, r, n) * n - P
assert round(I(60000, r60, 60)) == 12205 and round(I(20000, r60, 60)) == 4068 and round(I(40000, r60, 60)) == 8137
assert round(I(60000, low[1], 60)) == 7148 and round(pay(60000, r72, 72)) == 1028 and round(I(60000, r72, 72)) == 14005
LINES = [
    "!A sixty-thousand-dollar car loan now costs twelve thousand two hundred five dollars in interest.",
    "That's five years at seven point five four percent, the average new-car rate at finance companies.",
    "Borrow twenty thousand, and you pay about four thousand in interest. Forty thousand, about eight thousand.",
    "In February 2022, the same sixty-thousand-dollar loan cost about seven thousand one hundred in interest.",
    "Stretch it to six years, and the payment drops to one thousand twenty-eight a month.",
    "But the interest climbs to fourteen thousand.",
    "What's your car payment right now?",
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
