"""Daily Short Nov 30 (from ep15): three quarters of the S&P 500's comeback came on ONE Monday. Data: channel/data/ep15.json
(Yahoo Finance closes: 7,340.53 on 2026-11-17 -> 6,910.39 on 11-20 -> 7,237.17 on 11-23 -> 7,344.73 on 11-30)."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
d = json.load(open(os.path.join(CH, 'data', 'ep15.json')))
c = {k: dict(v) for k, v in d['closes'].items()}
sp = c['sp500']
pre, low, mon, now = sp['2026-11-17'], sp['2026-11-20'], sp['2026-11-23'], sp['2026-11-30']
days = ['2026-11-23', '2026-11-24', '2026-11-25', '2026-11-27', '2026-11-30']
prev = ['2026-11-20'] + days[:-1]
share = [(sp[a] - sp[b]) / (now - low) * 100 for a, b in zip(days, prev)]
assert (pre, low, mon, now) == (7340.53, 6910.39, 7237.17, 7344.73)
assert round((1 - low / pre) * 100, 1) == 5.9 and now > pre and round(now) == 7345 and round(low) == 6910
assert [round(s) for s in share] == [75, -8, -4, 26, 11] and abs(sum(share) - 100) < 1e-9
json.dump(dict(share=share), open(os.path.join(HERE, 'data.json'), 'w'))
LINES = [
    "!Three quarters of the stock market's comeback happened in one day.",
    "On Friday, November 20th, the {S&P|S and P} 500 closed at 6,910, after falling almost 6% in three days.",
    "Today it closed at 7,345. Higher than before the fall even started.",
    "Now pour that whole comeback into a jar, one trading day at a time.",
    "Monday the 23rd pours in 75% by itself. Then two small spills, and two smaller pours, finish the job.",
    "So anyone who sold on Friday missed most of the rebound before they could blink.",
    "Have you ever sold right before a bounce? Tell me below.",
]
GAP = 0.3
os.makedirs(os.path.join(HERE, 'vo'), exist_ok=True)
t, out, voice = 0.4, [], []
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
total = t + 1.0
v = np.zeros(int(total * E.SR), np.float32)
for st, a in voice:
    E.place(v, a, st)
np.save(os.path.join(HERE, 'voice.npy'), v)
hop = E.SR // 30
env = np.array([np.sqrt(np.mean(v[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(v) else 0 for i in range(int(total * 30) + 1)])
json.dump(dict(total=total, share=share, lines=out, mouth=[round(float(x), 3) for x in np.minimum(1, env / env.max() * 1.8)]),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
print('total', round(total, 2), [round(l['start'], 2) for l in out])
