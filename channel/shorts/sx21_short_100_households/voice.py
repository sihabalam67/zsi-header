"""Short "100 Households Share $100. The Top 1 Gets $32.50" (Wed Dec 9, 2026). Penny Storybook, town-hall room look (new).
Format from LEARNINGS rule 0f (one shocking number + "where are you" tiers). Devices: 100-Seat Grid, Cash Piles, 1989 vs Now bars.
Voice test: eleven_multilingual_v2 native speed (alternating with v3 on sx20).
Sources (pulled Dec 9, 2026): Federal Reserve Distributional Financial Accounts via FRED, share of total household net worth,
Q2 2026 (latest) vs Q3 1989 (first): top 1% WFRBST01134 32.5 (22.8); 90-99% WFRBSN09161 36.4 (38.0);
50-90% WFRBSN40188 28.8 (35.7); bottom 50% WFRBSB50215 2.3 (3.5). Groups are households ranked by wealth.
Usage: python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
NOW = dict(top1=32.5, next9=36.4, mid40=28.8, bottom50=2.3)
THEN = dict(top1=22.8, next9=38.0, mid40=35.7, bottom50=3.5)
assert abs(sum(NOW.values()) - 100) < .05 and abs(sum(THEN.values()) - 100) < .05
LINES = [
    "!Picture America as a hundred households sharing a hundred dollars.",
    "The richest single household holds thirty-two dollars and fifty cents.",
    "The next nine households: thirty-six forty.",
    "The forty in the middle: twenty-eight eighty.",
    "And the bottom fifty, half the room, share two dollars and thirty cents.",
    "Back in 1989, the top one held twenty-two eighty. The bottom half, three fifty.",
    "So which seat do you think you're in?",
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
