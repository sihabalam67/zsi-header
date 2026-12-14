"""Short "$100 Dinner Out in 2019 = $140 Today" (Mon Dec 14, 2026). Penny Storybook, night-diner look (new: neon sign, booth, checkered floor).
Devices: the Check Folder (opens on the bill, total ticks $100 -> $140), the Plate-vs-Bag Coin Towers (eating out vs groceries,
2010 = 100, one coin row per real November value), the Neon Year Sign.
Voice test: eleven_v3 tempo 1.06 (alternating; sx25 was v2). No long video today (Monday, no fresh news; Fed decision Wed Dec 16).
Car insurance was the first pick but BLS's API refused the pull (daily limit) and FRED doesn't carry it, so it waits for a verified source.
Sources (pulled Dec 14, 2026, FRED, November values, not seasonally adjusted):
CUUR0000SEFV CPI-U food away from home: Nov 2010 227.512, Nov 2019 287.255, Nov 2020 298.253, Nov 2026 402.163.
CUUR0000SAF11 CPI-U food at home: Nov 2010 216.538, Nov 2020 250.407, Nov 2026 323.57.
Usage: ELEVENLABS_MODEL=eleven_v3 EL_TEMPO=1.06 python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
D = json.load(open(os.path.join(HERE, 'data.json')))
o, h = dict(zip(D['years'], D['out'])), dict(zip(D['years'], D['home']))
pct = lambda d, a, b: (d[b] / d[a] - 1) * 100
assert round(o[2026] / o[2019] * 100) == 140
assert round(pct(h, 2020, 2026)) == 29 and round(pct(o, 2020, 2026), 1) == 34.8
assert round(pct(o, 2010, 2026)) == 77 and round(pct(h, 2010, 2026)) == 49
assert all(o[y] > o[y - 1] for y in range(2011, 2027))
LINES = [
    "!A hundred dollar dinner out in 2019 now costs a hundred and forty.",
    "Not a fancier dinner. The exact same one.",
    "Groceries got pricier too. Just slower.",
    "Since 2020, food from the store is up twenty-nine percent. Eating out: almost thirty-five.",
    "And that gap keeps getting wider.",
    "Since 2010, restaurant prices are up seventy-seven percent. Groceries, forty-nine.",
    "Restaurant prices have gone up every single year since then.",
    "When did you last eat out, and what did the check say?",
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
