"""Short "China Holds Just 1.4% of US Debt" (Tue Dec 22, 2026). Penny Storybook, late-night pizzeria (new look).
Devices: Debt Pizza (one $40.9T pie sliced by who holds the IOUs), Tiny Slice zoom (China's 1.4% sliver), Order Ticket
(running tally of shares). Narrator: stock ElevenLabs "Brian", v2. Numbers from U.S. Treasury Debt to the Penny (2026-12-18)
and Treasury TIC Major Foreign Holders (Oct 2026); see data.json. Usage: python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
D = json.load(open(os.path.join(HERE, 'data.json')))
assert round(D['total'] / 1e12, 1) == 40.9 and D['date'] == '2026-12-18'
assert round(D['china'] / 1e9) == 559 and round(D['pct_china'], 1) == 1.4
assert round(D['pct_foreign']) == 23 and round(D['pct_intragov']) == 19 and round(D['pct_domestic']) == 58
assert abs(D['pct_china'] + 0) < D['pct_foreign'] and abs(D['pct_foreign'] + D['pct_intragov'] + D['pct_domestic'] - 100) < 0.2
LINES = [
    "!America owes about forty point nine trillion dollars.",
    "Most people think China holds a huge chunk. Not even close.",
    "China holds about five hundred fifty-nine billion. Just one point four percent.",
    "Every foreign country put together? About twenty-three percent.",
    "About nineteen percent, the government owes to itself, in trust funds like Social Security's.",
    "The rest, about fifty-eight percent, is owned right here. American banks, funds, the Fed, even retirement accounts.",
    "So who does America owe? Mostly, America.",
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
