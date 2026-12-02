"""Viral Short "$1 Every Second" (Dec 2, 2026), three opening variants: A (YouTube), B (Instagram/Facebook), C (TikTok).
Usage: python3 voice.py A|B|C. Numbers from numbers.json (fetch.py): U.S. Treasury Debt to the Penny for the debt,
arithmetic at $1/second (365.25-day years) for the rest; Homo sapiens ~300,000 years (common scientific estimate)."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
V = sys.argv[1]
N = json.load(open(os.path.join(HERE, 'numbers.json')))
assert round(N['million_days'], 1) == 11.6 and round(N['billion_years'], 1) == 31.7 and round(N['trillion_years'], -2) == 31700
assert round(N['debt'] / 1e12, 1) == 40.9 and round(N['debt_years'] / 1e6, 1) == 1.3 and round(N['debt_vs_humans']) == 4
HOOK = {
    'A': "!You get one dollar every second. Starting now.",
    'B': "!One dollar a second. How long until you're a billionaire?",
    'C': "!At one dollar a second, this would take one point three million years.",
}[V]
LINES = [HOOK,
    "To make a million dollars: eleven and a half days.",
    "A billion? Not eleven months. Thirty-one years.",
    "A trillion? Thirty-one thousand, seven hundred years. You'd have started in the Ice Age.",
    "The {U.S.|U S} national debt is $40.9 trillion. At a dollar a second, that's one point three million years.",
    "About four times longer than humans have even existed.",
    "So a billion isn't a big million. It's a thousand of them.",
    "How long would you last before spending it? One dollar, every second.",
]
GAP = 0.3
os.makedirs(os.path.join(HERE, 'vo'), exist_ok=True)
os.makedirs(os.path.join(HERE, f'vo_{V}'), exist_ok=True)
t, out, voice = 0.5, [], []
for i, ln in enumerate(LINES):
    drama = ln.startswith('!')
    toks = E.parse_line(ln.lstrip('!'))
    p = os.path.join(HERE, f'vo_{V}' if i == 0 else 'vo', f'{i}.npy')
    a = np.load(p) if os.path.exists(p) else E.speak(toks, exag=0.7 if drama else None)
    np.save(p, a)
    words, cov = E.align(toks, E.word_times(a), len(a) / E.SR)
    out.append(dict(text=' '.join(dd for dd, _ in toks), start=t, dur=len(a) / E.SR,
                    words=[dict(w=x['w'], s=t + x['s'], e=t + x['e']) for x in words]))
    voice.append((t, a)); t += len(a) / E.SR + GAP
total = t + 1.2
v = np.zeros(int(total * E.SR), np.float32)
for st, a in voice:
    E.place(v, a, st)
np.save(os.path.join(HERE, f'voice_{V}.npy'), v)
hop = E.SR // 30
env = np.array([np.sqrt(np.mean(v[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(v) else 0 for i in range(int(total * 30) + 1)])
json.dump(dict(total=total, lines=out, mouth=[round(float(x), 3) for x in np.minimum(1, env / env.max() * 1.8)]),
          open(os.path.join(HERE, f'timeline_{V}.json'), 'w'), indent=1)
print('total', round(total, 2), [round(l['start'], 2) for l in out])
