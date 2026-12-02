"""Short "Social Security at 62 vs 70" (for Sat Dec 5, 2026, 3 PM ET; parent: ep16_social_security). Paper look like the
long video. Every number comes from channel/data/ep16_numbers.json (fetch_ep16.py: 20 CFR 404.410 / 404.313 via eCFR,
made-up $2,000 benefit at 67). Devices: Two Doors (62 red vs 70 green), Coin Columns (checks by 75 and 90),
Crossing Lines (cumulative totals cross at the break-even). Usage: python3 voice.py"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E  # noqa: E402

N = json.load(open(os.path.join(CH, 'data', 'ep16_numbers.json')))
EX = N['example']
B = {int(k): v for k, v in EX['monthly'].items()}
T = {int(a): {int(s): v for s, v in d.items()} for a, d in EX['totals_by_age'].items()}
BE = EX['breakeven_age']['62v70']
# the numbers, checked
assert (B[62], B[67], B[70]) == (1400, 2000, 2480) and B[70] - B[62] == 1080
assert N['rules']['reduction_at_62_pct'] == 30 and N['rules']['drc_per_year_pct'] == 8
assert T[75][62] - T[75][70] == 69600 and T[90][70] - T[90][62] == 124800
assert int(BE) == 80 and round((BE - 80) * 12) == 4
LINES = [
    "!Same person. Same work. $1,080 a month apart.",
    "Say your full Social Security check at 67 is $2,000. A made-up number.",
    "Claim at 62, and it's cut 30%. That's $1,400, for life.",
    "Wait until 70, and it grows 8% a year. That's $2,480.",
    "So who collects more? Count the checks.",
    "By 75, the early claimer is ahead by $69,600.",
    "By 90, waiting until 70 is ahead by $124,800.",
    "They cross at about 80 and 4 months.",
    "So the real question is how long you'll collect. And nobody knows that.",
    "Which door would you pick: 62 or 70?",
]
GAP = 0.22
os.makedirs(os.path.join(HERE, 'vo'), exist_ok=True)
t, out, voice = 0.3, [], []
for i, ln in enumerate(LINES):
    drama = ln.startswith('!')
    toks = E.parse_line(ln.lstrip('!'))
    p = os.path.join(HERE, 'vo', f'{i}.npy')
    a = np.load(p) if os.path.exists(p) else E.speak(toks, exag=0.7 if drama else None)
    np.save(p, a)
    a = E.voice_post(a)  # cloned-voice pacing (no-op for other engines)
    words, cov = E.align(toks, E.word_times(a), len(a) / E.SR)
    out.append(dict(text=' '.join(dd for dd, _ in toks), start=t, dur=len(a) / E.SR,
                    words=[dict(w=x['w'], s=t + x['s'], e=t + x['e']) for x in words]))
    voice.append((t, a))
    t += len(a) / E.SR + GAP
total = t + 0.8
v = np.zeros(int(total * E.SR), np.float32)
for st, a in voice:
    E.place(v, a, st)
np.save(os.path.join(HERE, 'voice.npy'), v)
hop = E.SR // 30
env = np.array([np.sqrt(np.mean(v[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(v) else 0
                for i in range(int(total * 30) + 1)])
nums = dict(b62=B[62], b67=B[67], b70=B[70], t75=T[75], t90=T[90], be=BE)
json.dump(dict(total=total, lines=out, nums={k: (v_ if not isinstance(v_, dict) else {str(a): b for a, b in v_.items()})
                                              for k, v_ in nums.items()},
               mouth=[round(float(x), 3) for x in np.minimum(1, env / env.max() * 1.8)]),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
print('total', round(total, 2), [round(l['start'], 2) for l in out])
