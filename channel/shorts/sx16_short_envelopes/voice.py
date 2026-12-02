"""Short "100 Envelopes = $5,050" (for Thu Dec 3, 2026). Penny Storybook. Every number is plain arithmetic on the
100 Envelope Challenge (envelopes numbered 1-100, put in the envelope's number in dollars, one envelope a day).
Devices: the Envelope Wall (10x10 grid that fills), the Pairing Arcs (1+100, 2+99 ... the schoolroom trick),
the Split Bar (small 50 vs big 50), the Finish-Line Calendar. Usage: python3 voice.py"""
import json, os, sys, datetime as dt
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
# the numbers, checked
assert sum(range(1, 101)) == 5050 and 50 * 101 == 5050
assert sum(range(1, 51)) == 1275 and sum(range(51, 101)) == 3775
assert sum(range(91, 101)) == 955 and 5050 / 100 == 50.5
assert dt.date(2026, 12, 3) + dt.timedelta(days=99) == dt.date(2027, 3, 12)
LINES = [
    "!A hundred envelopes. Five thousand and fifty dollars.",
    "Number them one to a hundred. Every day, grab one at random and put in that many dollars.",
    "Envelope seven? Seven bucks. Envelope eighty-two? Eighty-two.",
    "Why exactly five thousand and fifty? Pair them up.",
    "One plus a hundred is a hundred and one. Two plus ninety-nine, a hundred and one again.",
    "Fifty pairs of a hundred and one. That's the whole trick.",
    "But here's the catch. The fifty small envelopes hold just twelve hundred seventy-five dollars.",
    "The big fifty hold three thousand, seven hundred seventy-five. Three times more.",
    "Start tomorrow and envelope one hundred lands on March twelfth.",
    "So which number would you dread pulling out of a hundred envelopes?",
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
