"""Short "$1 in Card Rewards = $3.37 in Interest" (Sun Dec 20, 2026). Penny Storybook, neon arcade prize counter at night (new look).
Devices: Prize Scale (one reward ticket vs a 3.37x pile of interest coins), Fee Receipt (receipt printing interest, fees, late fees),
Rate Thermometer (16.45% -> 22.36%). Narrator: stock ElevenLabs "Brian", v2, Shorts speed. Same numbers as ep22 (channel/out/ep22_short_facts.json).
Sources: CFPB Consumer Credit Card Market report (Dec 2025): 2024 rewards $47.5B (points 23.9, cash back 16.6, miles 6.6), interest $160B,
fees $31.3B, late fees $17.0B. Federal Reserve G.19 (Dec 7, 2026): rate on accounts assessed interest 16.45% (2021) -> 22.36% (2026 Q3).
Fed Profitability of Credit Card Operations (Nov 2025): ~20% of accounts revolved in each of the past 12 months, holding about two-thirds of revolving balances.
Usage: python3 voice.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
D = json.load(open(os.path.join(HERE, 'data.json')))
assert (D['rewards_bn'], D['interest_bn'], D['fees_bn'], D['late_fees_bn']) == (47.5, 160, 31.3, 17.0)
assert round(D['interest_bn'] / D['rewards_bn'], 2) == 3.37
assert (D['rate_2021'], D['rate_now'], D['revolve_share_accounts']) == (16.45, 22.36, 0.20)
LINES = [
    "!For every dollar in card rewards, Americans paid three dollars and thirty-seven cents in interest.",
    "In 2024, cardholders earned forty-seven and a half billion dollars in rewards. Points, cash back and miles.",
    "But they were charged one hundred sixty billion dollars in credit card interest.",
    "Plus thirty-one billion in fees. Seventeen billion of that was late fees.",
    "And the average rate on cards charging interest is now twenty-two point three six percent. In 2021 it was sixteen point four five.",
    "About one in five card accounts carries a balance every single month. Those accounts hold two-thirds of all the debt.",
    "So who do you think really pays for the rewards?",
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
