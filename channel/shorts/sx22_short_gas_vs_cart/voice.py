"""Short "Gas Fell $1 a Gallon. Groceries Didn't." (Thu Dec 10, 2026, November CPI day). Penny Storybook, night gas-station look (new).
Devices: Flip-Digit Price Sign ($4.48 -> $3.46), Pump vs Cart split. Voice test: eleven_v3 (alternating; sx21 was v2).
Sources (pulled Dec 10, 2026, BLS CPI release for Nov 2026 via FRED, seasonally adjusted month-over-month):
- EIA regular gas weekly GASREGW: $4.478 (Sep 21, 2026), $3.464 (Dec 7, 2026)
- CPI gasoline CUSR0000SETB01: 380.468 Oct -> 347.809 Nov (-8.6%); YoY +22.2% (284.560 Nov 2025)
- CPI all items CPIAUCSL: 337.476 -> 337.196 (-0.08%); NSA YoY 3.7% (CPIAUCNS 324.122 -> 336.040)
- CPI food at home CUSR0000SAF11: 322.535 -> 324.625 (+0.65%)
Usage: ELEVENLABS_MODEL=eleven_v3 EL_TEMPO=1.06 python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
pc = lambda a, b: (a / b - 1) * 100
assert round(4.478 - 3.464, 2) == 1.01
assert round(pc(347.809, 380.468), 1) == -8.6 and round(pc(324.625, 322.535), 1) == 0.6
assert -0.1 < pc(337.196, 337.476) < 0
LINES = [
    "!Gas just dropped a dollar a gallon.",
    "Four forty-eight in late September. Three forty-six this week.",
    "In November alone, gas prices fell eight and a half percent.",
    "That's why overall prices actually dipped last month, just a hair.",
    "But groceries? Up six-tenths of a percent, in one month.",
    "So the pump got cheaper. The cart didn't.",
    "What got cheaper for you this month?",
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
