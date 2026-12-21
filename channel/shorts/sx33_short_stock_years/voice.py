"""Short "Stocks Rose in 66 of 98 Years" (Mon Dec 21, 2026). Penny Storybook, night ballpark scoreboard (new look).
Devices: Scoreboard (UP vs DOWN counters ticking to 66-31), Year Wall (98 year tiles lighting green/red), Fly Balls (+20% years fly
over the fence, -20% years drop in the dirt). Narrator: stock ElevenLabs "Brian", v2, Shorts speed. Same data as ep23.
Source: S&P 500 price index calendar-year closes 1927-2025 (channel/data/GSPC_max.csv, Yahoo ^GSPC). See data.json.
Usage: python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
D = json.load(open(os.path.join(HERE, 'data.json')))
assert (D['n'], D['up'], D['down'], D['median'], D['up20']) == (98, 66, 31, 11.6, 28)
assert D['flat'] == [1947] and D['years']['1947'] == 0.0
assert D['down20'] == [1930, 1931, 1937, 1974, 2002, 2008] and D['longest_down'] == 4
assert D['worst'] == [1931, -47.1] and D['y2008'] == -38.5
assert all(D['years'][str(y)] < 0 for y in (1929, 1930, 1931, 1932))
LINES = [
    "!Since 1928, the S&P 500 went up in sixty-six of ninety-eight years.",
    "That's about two years out of every three.",
    "The middle year? Up eleven point six percent.",
    "In twenty-eight of those years, it jumped more than twenty percent.",
    "It fell more than twenty percent in only six. The worst was 1931. Then 2008.",
    "The longest losing streak? Four years in a row, in the Great Depression.",
    "So will 2027 be up or down? Nobody knows. But now you know the score.",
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
