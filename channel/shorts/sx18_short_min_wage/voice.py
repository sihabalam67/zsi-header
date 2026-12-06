"""Short "1968 Minimum Wage = $15.53 Today" (Sun Dec 6, 2026). Penny Storybook family, retro-1968 diner look (new).
Devices: the Time-Machine Odometer (1968 -> 2026), the Shrinking Bill ($7.25 -> 75 cents), the Two Paychecks.
Voice test: first Short on ElevenLabs eleven_v3 (run with ELEVENLABS_MODEL=eleven_v3).
Sources (pulled Dec 6, 2026):
- FRED FEDMINNFRWG, federal minimum hourly wage: $1.60 in 1968, $7.25 now (since July 24, 2009)
- FRED CPIAUCNS, CPI-U not seasonally adjusted: 1968 average 34.783, Oct 2026 337.511
Usage: ELEVENLABS_MODEL=eleven_v3 python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
CPI68, CPI26 = 34.7833, 337.511
assert round(1.60 * CPI26 / CPI68, 2) == 15.53
assert round(7.25 * CPI68 / CPI26, 2) == 0.75
assert round(15.53 * 40 * 52) == 32302 and 7.25 * 40 * 52 == 15080
assert 2.1 < 15.53 / 7.25 < 2.2
LINES = [
    "!In 1968, minimum wage was a dollar sixty.",
    "Run it through inflation, and that's fifteen fifty-three an hour today.",
    "The federal minimum now? Seven twenty-five. Stuck there since 2009.",
    "Flip it around. Today's seven twenty-five buys what seventy-five cents did in 1968.",
    "Over a full-time year, that's about fifteen thousand dollars instead of thirty-two thousand.",
    "So the lowest-paid worker in 1968 earned twice as much, in real money.",
    "What did your first job pay?",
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
