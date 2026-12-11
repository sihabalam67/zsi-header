"""Short "Stocks Hit the Correction Line. Again." (Fri Dec 11, 2026). Penny Storybook, mountain-trail look (new).
Devices: the Mountain Trail (real daily closes Oct 6 - Dec 10: summit -> -11.6% Nov 20 -> -5.3% -> -9.9%, red rope at -10% "CORRECTION"), Two Hikers (S&P vs Nasdaq).
Voice test: eleven_multilingual_v2 native speed (alternating; sx22 was v3). Links today's long video ep17.
Sources (pulled Dec 11, 2026, FRED daily closes): SP500 record 7818.93 on Oct 6, 2026; 7258.07 Dec 9; 7046.57 Dec 10; low -11.62% on Nov 20 (trail.json holds every close as % from the record).
NASDAQCOM record 27599.89 Oct 6, 2026; 24063.38 Dec 9; 23334.34 Dec 10.
Usage: python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
pc = lambda a, b: (a / b - 1) * 100
assert round(pc(7046.57, 7818.93), 1) == -9.9 and round(pc(7046.57, 7258.07), 1) == -2.9
assert round(pc(23334.34, 27599.89), 1) == -15.5
TR = json.load(open(os.path.join(HERE, 'trail.json')))
assert min(TR['sp']) == -11.62 and TR['dates'][TR['sp'].index(-11.62)] == '2026-11-20'
assert round(max(TR['sp'][TR['sp'].index(-11.62):]), 1) == -5.3
LINES = [
    "!Stocks just slid back to the edge of a correction. Again.",
    "The S and P 500 hit a record on October sixth.",
    "By November twentieth, it was down almost twelve percent.",
    "Ten percent down from a record has a name: a correction.",
    "Then it bounced, to about five percent down.",
    "Now, after Wednesday's drop of almost three percent, it's down nine point nine again.",
    "And the Nasdaq? Already down more than fifteen percent.",
    "Have you checked your 401(k) this week?",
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
