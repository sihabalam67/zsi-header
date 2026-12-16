"""Short "$1,000 Rent in 2010 = $1,808 Today" (Wed Dec 16, 2026). Penny Storybook, apartment-lobby elevator look (new: brass panel, two shafts).
Devices: the Rent Envelope ($1,000 -> $1,808), the Twin Elevators (RENT car vs PAY car climb one floor per % since 2010, real November values),
the Floor Dial (year counter on the brass panel).
Voice test: eleven_v3 tempo 1.06 (alternating; sx27 was v2). Today's long video (ep18) is the cost-of-living round-up.
Sources (pulled Dec 16, 2026, FRED, November values):
CUUR0000SEHA CPI-U rent of primary residence (NSA): Nov 2010 250.317, Nov 2019 335.819, Nov 2026 452.596.
CES0500000003 average hourly earnings, all private employees (SA): Nov 2010 $22.73, Nov 2019 $28.34, Nov 2026 $38.10.
Usage: ELEVENLABS_MODEL=eleven_v3 EL_TEMPO=1.06 python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
D = json.load(open(os.path.join(HERE, 'data.json')))
R, W = dict(zip(D['years'], D['rent'])), dict(zip(D['years'], D['wage']))
g = lambda d, a, b: (d[b] / d[a] - 1) * 100
assert round(1000 * R[2026] / R[2010]) == 1808 and round(g(R, 2010, 2026)) == 81
assert (W[2010], W[2026]) == (22.73, 38.1) and round(g(W, 2010, 2026)) == 68
assert round(g(R, 2019, 2026)) == 35 and round(g(W, 2019, 2026)) == 34
assert g(R, 2010, 2019) - g(W, 2010, 2019) > 9
LINES = [
    "!Rent that cost a thousand dollars in 2010 now costs one thousand eight hundred eight.",
    "That's eighty-one percent more, for the same kind of place.",
    "Pay went up too. The average hourly wage went from twenty-two seventy-three to thirty-eight ten.",
    "That's sixty-eight percent. Not eighty-one.",
    "Here's the twist: since 2019, rent and pay rose almost the same, about thirty-five percent each.",
    "So the gap opened in the twenty-tens, and it never closed.",
    "Does your rent eat more of your paycheck than it used to?",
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
