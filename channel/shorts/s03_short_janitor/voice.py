"""Daily Short Nov 29 (from story #3 "The Poorest Man in Town Left $2 Million. How?"): the last-decade jump. Walter is
made up; the returns are real: $300/month into the S&P 500 Total Return index (Yahoo ^SP500TR, dividends reinvested,
before fees and taxes) Jan 1988 - Nov 2026 plus $5,000 at three crash lows. Numbers from channel/stories/s03_numbers.py."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
sys.path.insert(0, os.path.join(CH, 'stories'))
import engine as E
from s03_numbers import N
assert (N['v1996'], N['v2006'], N['v2016'], N['now'], N['last10_share'], N['paid']) == (66440, 209040, 479188, 2032554, 76, 155100)
LINES = [
    "!He mopped floors for 39 years. Then he left two million dollars.",
    "In our story, Walter the janitor put $300 a month into an {S&P|S and P} 500 index fund, starting in 1988.",
    "Nine years in, he had $66,440.",
    "Nineteen years in: $209,040. Twenty-nine years: $479,188.",
    "Then the last ten years turned it into $2,032,554.",
    "He put in $155,100 in all. And 76% of the final pile showed up in the last decade.",
    "Could you keep going that long without quitting? Yes or no?",
]
GAP = 0.3
os.makedirs(os.path.join(HERE, 'vo'), exist_ok=True)
t, out, voice = 0.5, [], []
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
total = t + 1.2
v = np.zeros(int(total * E.SR), np.float32)
for st, a in voice:
    E.place(v, a, st)
np.save(os.path.join(HERE, 'voice.npy'), v)
hop = E.SR // 30
env = np.array([np.sqrt(np.mean(v[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(v) else 0 for i in range(int(total * 30) + 1)])
json.dump(dict(total=total, lines=out, mouth=[round(float(x), 3) for x in np.minimum(1, env / env.max() * 1.8)]),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
print('total', round(total, 2), [round(l['start'], 2) for l in out])
