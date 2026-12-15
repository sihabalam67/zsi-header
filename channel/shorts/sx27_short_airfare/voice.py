"""Short "$400 Flight Home Last Year = $519 Now" (Tue Dec 15, 2026). Penny Storybook, sunset-sky cabin look (new: airplane window, clouds).
Devices: the Boarding Pass (fare prints $400 -> $519), the Climbing Plane (flies over 2026's monthly fare bars, Jan -> Nov),
the Record Stamp (highest November on record).
Voice test: eleven_multilingual_v2 native speed (alternating; sx26 was v3). No long video today; Fed decision Wed Dec 16 is the next long video.
Car insurance still blocked (BLS API daily limit on this network; FRED has no series), so airfares instead.
Source (pulled Dec 15, 2026): FRED CUUR0000SETG01, CPI-U airline fares, not seasonally adjusted (BLS).
Nov 2025 254.924 -> Nov 2026 330.73 (+29.7%); last bigger 12-month rise: Nov 2022 (+36.0%). Jan 2026 271.19 (+2.2% y/y), rising every
month through May (329.824). Nov 2026 is the highest November value in the series (first November value: 1969).
Usage: python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
D = json.load(open(os.path.join(HERE, 'data.json')))
nov = {int(k): v for k, v in D['nov'].items()}
yoy = (nov[2026] / nov[2025] - 1) * 100
assert round(yoy, 1) == 29.7 and round(400 * nov[2026] / nov[2025]) == 519
assert D['nov22_yoy'] > yoy and min(nov) == 1969 and max(nov, key=nov.get) == 2026
jan, jan_prev = D['idx'][0], D['prev'][0]
assert round((jan / jan_prev - 1) * 100) == 2 and all(D['idx'][i] > D['idx'][i - 1] for i in range(1, 5))
LINES = [
    "!Flying home for the holidays costs thirty percent more than last year.",
    "A four hundred dollar ticket last November? Now about five hundred nineteen.",
    "That's the biggest yearly jump in airfares since 2022.",
    "Back in January, fares were up just two percent.",
    "Then they climbed every single month until May.",
    "And this November's fares are the highest for any November on record.",
    "Are you flying home this Christmas, or driving?",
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
