"""Short "5 Money Numbers That Changed Jan 1, 2027" (Fri Jan 1, 2027). NO NARRATION (text + music): ElevenLabs 90.8%
until its reset on Jan 2. Look: a giant tear-off wall calendar (JAN 1) whose pages fly off to reveal old -> new number
cards (new). Device: Calendar Flip + Number Odometer. Facts only from IRS newsroom pages quoted in raw/source_notes.txt.
Usage: python3 build_timeline.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
notes = open(os.path.join(HERE, 'raw', 'source_notes.txt')).read()
for must in ['standard deduction rises to $16,600', '12% for incomes over $12,800', 'child tax credit for 2027 is $2,300, an increase of $100',
             'increased to $25,500, up from $24,500', 'remains $7,500', '$16,100', '$12,400']:
    assert must in notes, must
cards = [dict(name='STANDARD DEDUCTION', sub='SINGLE FILER', old=16100, new=16600),
         dict(name='10% TAX BRACKET', sub='SINGLE, TOP OF BRACKET', old=12400, new=12800),
         dict(name='401(k) LIMIT', sub='MOST YOU CAN PUT IN', old=24500, new=25500),
         dict(name='IRA LIMIT', sub='MOST YOU CAN PUT IN', old=7500, new=7500),
         dict(name='CHILD TAX CREDIT', sub='MAXIMUM PER CHILD', old=2200, new=2300)]
D = dict(cards=cards, sources=['IRS newsroom: tax inflation adjustments for tax year 2027; 401(k) and IRA limits for 2027'])
beats = [0.0, 3.0, 6.5, 10.0, 13.5, 17.0, 20.5, 23.5]
total = 27.0
json.dump(dict(total=total, beats=beats, lines=[], data=D, mouth=[0.0] * int(total * 30 + 2)),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
np.save(os.path.join(HERE, 'voice.npy'), np.zeros(int(total * 44100), np.float32))
print('ok')
