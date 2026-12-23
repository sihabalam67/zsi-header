"""Short "US Debt Interest: $2.9 Billion a Day" (Wed Dec 23, 2026). NO NARRATION: on-screen text + music only, because the
ElevenLabs account was above the 80% stop line (90.8%). Look: desert sunset with a giant coin hourglass (new). Devices:
Coin Hourglass (coins pour = interest flowing), Two Bars (FY2021 vs FY2026), Live Counter (dollars of interest since the
Short started). Numbers from channel/out/ep24_short_facts.json (Treasury Interest Expense on the Debt Outstanding FY2026,
Treasury Average Interest Rates). Usage: python3 build_timeline.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
F = {f['fact']: f for f in json.load(open(os.path.join(HERE, '..', '..', 'out', 'ep24_short_facts.json')))['facts']}
fy26 = F['Interest on debt held by the public, FY2026 (Oct 2025-Sep 2026)']['value']
rate = F['Average interest rate, all interest-bearing debt']['value']
per_day, per_hour, per_sec = fy26 / 365, fy26 / 365 / 24, fy26 / 365 / 86400
assert round(per_day / 1e9, 1) == 2.9 and round(per_hour / 1e6) == 122 and round(per_sec) == 33881
N = json.load(open(os.path.join(HERE, '..', '..', 'data', 'ep24_numbers.json')))
fy21 = 389035480753.2  # FY2021 interest on debt held by the public (ep24_numbers.json)
assert '389035480753.2' in open(os.path.join(HERE, '..', '..', 'data', 'ep24_numbers.json')).read()
assert round(fy26 / fy21, 1) == 2.7
assert rate['low'] == ['2022-01-31', 1.556] and rate['latest'] == ['2026-11-30', 3.627]
D = dict(fy26=fy26, fy21=fy21, per_day=per_day, per_hour=per_hour, per_sec=per_sec, rate_low=1.556, rate_now=3.627,
         sources=['U.S. Treasury, Interest Expense on the Debt Outstanding (FY2021, FY2026)',
                  'U.S. Treasury, Average Interest Rates on U.S. Treasury Securities (Jan 2022, Nov 2026)'])
beats = [0.0, 2.6, 5.4, 8.4, 12.0, 17.0, 21.0]
total = 26.0
json.dump(dict(total=total, beats=beats, lines=[], data=D, mouth=[0.0] * int(total * 30 + 2)),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
np.save(os.path.join(HERE, 'voice.npy'), np.zeros(int(total * 44100), np.float32))
print('ok', round(per_day / 1e9, 2), round(per_hour / 1e6, 1), round(per_sec))
