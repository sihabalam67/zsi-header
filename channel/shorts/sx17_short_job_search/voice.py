"""Short "27 Weeks to Find a Job" (Fri Dec 4, 2026, the day of the November jobs report). Penny Storybook,
corkboard/job-board look (new vs sx16's kraft desk). Devices: the Week Wall (28 sticky notes crossed off),
the Year-Ago Bars, the Two-Gauge Split, the Savings Jar. Sources (pulled Dec 4, 2026):
- BLS Employment Situation, Nov 2026 (https://www.bls.gov/news.release/empsit.nr0.htm): payrolls -6,000, rate 4.0%
- FRED UEMPMEAN (average weeks unemployed): Nov 2026 27.4, Nov 2025 23.1, Dec 2021 28.0, no month 2022-Oct 2026 >= 27.4
Usage: python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
# the numbers, checked
assert round(27.4 - 23.1, 1) == 4.3 and 4.0 < 4.3 < 4.5          # about one extra month
assert 6.2 < 27.4 / 4.345 < 6.4                                    # 27.4 weeks = about 6.3 months
assert 159209 - 159215 == -6                                       # PAYEMS, thousands
LINES = [
    "!Twenty-seven weeks. Just to find a job.",
    "That's the average job hunt in America, says today's jobs report.",
    "Twenty-seven point four weeks. That's more than six months.",
    "A year ago, twenty-three. About one extra month with no paycheck.",
    "It's the longest average wait since December twenty twenty-one.",
    "Here's the strange part. Unemployment actually dipped, to four percent.",
    "But employers added no new jobs. Six thousand fewer than in October.",
    "So jobs aren't vanishing. They're just harder to land.",
    "So six months of bills in savings? Not overkill. It's the average wait.",
    "So how many months could you last without a paycheck?",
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
