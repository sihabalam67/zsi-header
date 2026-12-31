"""Short "Saver's Match: up to $1,000 a year from 2027" (Thu Dec 31, 2026). NO NARRATION (text + music): ElevenLabs 90.8%.
Look: two glass coin towers side by side, YOU (blue) and MATCH (gold), on a New Year's confetti night (new). Device:
Match Meter (you add $500/$1,000/$2,000/$3,000, the match tower answers 50% up to the $1,000 cap). Facts only from the
IRS newsroom page quoted in raw/source_notes.txt. No advice: it states the rule and who it is for.
Usage: python3 build_timeline.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
notes = open(os.path.join(HERE, 'raw', 'source_notes.txt')).read()
for must in ['up to 50% of the first $2,000', 'maximum matching contribution of $1,000', 'low- and moderate-income',
             'file their 2027 federal tax return in 2028', 'phases out', 'does not apply to contributions made for 2026']:
    assert must in notes, must
match = lambda c: min(c, 2000) * 0.5
steps = [500, 1000, 2000, 3000]
assert [match(c) for c in steps] == [250, 500, 1000, 1000]
D = dict(steps=[dict(you=c, match=match(c)) for c in steps],
         sources=["IRS newsroom: Saver's Match begins in 2027 (irs.gov)"])
beats = [0.0, 3.0, 6.5, 9.5, 12.0, 14.5, 17.0, 20.0, 24.0]
total = 28.0
json.dump(dict(total=total, beats=beats, lines=[], data=D, mouth=[0.0] * int(total * 30 + 2)),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
np.save(os.path.join(HERE, 'voice.npy'), np.zeros(int(total * 44100), np.float32))
print('ok', D['steps'])
