"""Cyber Monday Short (Nov 30, 2026): what a $1,000 holiday cart costs on a credit card. Rate: Federal Reserve G.19,
interest rate on credit card plans, accounts assessed interest (FRED TERMCBCCINTNS), Aug 2026 = 22.36% APR
(channel/data/fred_cc_apr.csv). Payoff math: monthly interest = APR/12 on the balance, fixed payment, no new purchases."""
import csv, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
rows = [r for r in csv.DictReader(open(os.path.join(CH, 'data', 'fred_cc_apr.csv'))) if r['TERMCBCCINTNS']]
APR = float(rows[-1]['TERMCBCCINTNS'])
def payoff(bal, p):
    r, m, paid = APR / 1200, 0, 0.0
    while bal > 0.005:
        i = bal * r; paid += i; bal = bal + i - min(p, bal + i); m += 1
    return m, round(paid)
assert rows[-1]['observation_date'] == '2026-08-01' and APR == 22.36
assert payoff(1000, 30) == (53, 577) and payoff(1000, 100) == (12, 117)
LINES = [
    "!A $1,000 Cyber Monday cart. On a credit card, it can cost a lot more.",
    "Cards that charge interest average 22.36% a year, says the Federal Reserve.",
    "Pay $30 a month, and that cart takes 53 months to pay off. Almost four and a half years.",
    "That's $577 in interest. Your $1,000 cart really cost $1,577.",
    "Pay $100 a month instead, and it's gone in 12 months, with $117 of interest.",
    "Pay the whole bill by the due date, and you usually pay no interest at all.",
    "How long would your holiday shopping take to pay off? Tell me below.",
]
GAP = 0.3
os.makedirs(os.path.join(HERE, 'vo'), exist_ok=True)
t, out, voice = 0.5, [], []
for i, ln in enumerate(LINES):
    drama = ln.startswith('!')
    toks = E.parse_line(ln.lstrip('!'))
    p = os.path.join(HERE, 'vo', f'{i}.npy')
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
np.save(os.path.join(HERE, 'voice.npy'), v)
hop = E.SR // 30
env = np.array([np.sqrt(np.mean(v[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(v) else 0 for i in range(int(total * 30) + 1)])
json.dump(dict(total=total, lines=out, mouth=[round(float(x), 3) for x in np.minimum(1, env / env.max() * 1.8)]),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
print('total', round(total, 2), [round(l['start'], 2) for l in out])
