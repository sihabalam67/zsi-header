"""Short "The ONE Grocery That Got Pricier (in work time)" (Tue Dec 8, 2026). Penny Storybook, butcher-shop look (new vs sx19 aisle).
Sequel twist to sx19 (best Short in 2 weeks: 26 views day 1). Devices: Butcher Scale (needle = minutes of work), Then/Now tags.
Voice test: eleven_v3 (run with ELEVENLABS_MODEL=eleven_v3 EL_TEMPO=1.06), alternating with v2 (sx19).
Sources (pulled Dec 8, 2026); wage = FRED AHETPI, avg hourly earnings, production & nonsupervisory workers:
- Coffee APU0000717311 $3.208/lb Jan 1980 (wage $6.57) -> $9.249 Oct 2026 (wage $32.78)
- Bananas APU0000711211 $0.319/lb Jan 1980 -> $0.655 Oct 2026
- Ground beef 100% APU0000703112 $1.290/lb Jan 1984 (first month; wage $8.38) -> $6.755 Oct 2026
Usage: ELEVENLABS_MODEL=eleven_v3 EL_TEMPO=1.06 python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
m = lambda p, w: p / w * 60
assert round(m(3.208, 6.57)) == 29 and round(m(9.249, 32.78)) == 17
assert round(m(.319, 6.57)) == 3 and round(m(.655, 32.78)) == 1
assert round(m(1.290, 8.38)) == 9 and 12 < m(6.755, 32.78) < 12.5
assert round(m(6.755, 32.78) / m(1.290, 8.38) - 1, 2) == 0.34
LINES = [
    "!Almost every grocery got cheaper in minutes of work. Except one.",
    "Coffee: twenty-nine minutes of work a pound in 1980. Seventeen now.",
    "Bananas: three minutes then. About one now.",
    "But ground beef? Nine minutes a pound in 1984.",
    "Today, over twelve. A third more of your day.",
    "So the burger is the one thing that really did get pricier.",
    "What's the one food you refuse to give up?",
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
