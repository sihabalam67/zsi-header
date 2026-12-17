"""Short "$1,000 in Bitcoin = $358 Today" (Thu Dec 17, 2026). Penny Storybook, snowy night mountain look (new):
the real FRED price line is the ridge of a mountain and a little sled rides it down.
Devices: the Melting Coin Stack ($1,000 -> $358), the Price Mountain (real weekly closes 2021-2026 as a snowy ridge),
the Calendar Ticker (date flips as the sled moves). Voice: v2 native (the Shorts default since the Dec 17 weekly report).
Today's long video (ep19) is the full bitcoin-crash explainer.
Source: FRED CBBTCUSD, Coinbase Bitcoin in USD, daily close, pulled Dec 17, 2026 (channel/data/sx29_raw/CBBTCUSD.csv).
Peak 2025-10-05 $124,720.09; 2026-12-16 $44,591.69; 2026-11-30 $59,340.39; Dec 2026 low 2026-12-04 $43,023.47,
lowest close since 2024-02-05 ($42,654.60). 2021-11-08 $67,510.06 -> 2022-11-21 $15,755.75 (-76.7%), back above on 2024-03-04.
Education only: no prediction, no advice.
Usage: python3 voice.py"""
import json, os, sys, csv
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
D = json.load(open(os.path.join(HERE, 'data.json')))
K = {k: v[1] for k, v in D['keys'].items()}
raw = [(a, float(b)) for a, b in list(csv.reader(open(os.path.join(CH, 'data', 'sx29_raw', 'CBBTCUSD.csv'))))[1:] if b not in ('', '.')]
assert K['peak25'] == max(b for _, b in raw)
assert round(1000 * K['now'] / K['peak25']) == 358 and round((1 - K['now'] / K['peak25']) * 100) == 64
assert round(K['peak25'] / 1000) == 125 and round(K['now'] / 1000) == 45
assert round((1 - K['now'] / K['nov30']) * 100) == 25
assert max(a for a, b in raw if b <= K['declow'] and a < '2026-12-01') == '2024-02-05'
assert round((1 - K['trough22'] / K['peak21']) * 100) == 77
assert min(a for a, b in raw if a > '2022-11-21' and b > K['peak21']) == '2024-03-04'
LINES = [
    "!A thousand dollars of bitcoin, bought at the top, is worth three hundred fifty-eight dollars today.",
    "In October 2025 one bitcoin closed near one hundred twenty-five thousand dollars.",
    "This week it's around forty-five thousand dollars. That's sixty-four percent gone.",
    "About a quarter of that vanished this month alone.",
    "Earlier this month it hit its lowest price since February 2024.",
    "It has fallen like this before. In 2022 it dropped seventy-seven percent, and it didn't get back until March 2024.",
    "Nobody knows what comes next. Have you ever owned any bitcoin?",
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
