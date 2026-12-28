"""Short "Can You Spot the 6 Secrets on a $20?" (Mon Dec 28, 2026). NO NARRATION (text + music): ElevenLabs at 90.8%.
Look: a cartoon $20 (no portrait, no real design) floating over a dark workbench with a lamp, a UV torch and a magnifier
(new). Device: Security-Feature Reveal (tilt, back-light, UV light, magnifier zoom, finger feel, fabric close-up).
Idea from Itera Explains' hidden money details outlier (Dec 28 research), our own build and facts.
Facts: U.S. Currency Education Program, uscurrency.gov/denominations/20, current $20 design (series 2004+); quotes in
raw/source_notes.txt. Usage: python3 build_timeline.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
notes = open(os.path.join(HERE, 'raw', 'source_notes.txt')).read()
for must in ['shift from copper to green', 'glows green when illuminated by ultraviolet', 'faint image',
             'USA20', 'raised printing', 'one-fourth linen and three-fourths cotton', 'red and blue security fibers']:
    assert must in notes, must
D = dict(secrets=['TILT IT', 'HOLD TO LIGHT', 'UV LIGHT', 'HIDDEN FACE', 'TINY WORDS', 'FEEL IT', 'NOT PAPER'],
         sources=['U.S. Currency Education Program (Federal Reserve Board), uscurrency.gov, current $20 design'])
beats = [0.0, 3.0, 7.0, 11.0, 14.0, 17.5, 21.0, 24.0, 28.0]
total = 31.5
json.dump(dict(total=total, beats=beats, lines=[], data=D, mouth=[0.0] * int(total * 30 + 2)),
          open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
np.save(os.path.join(HERE, 'voice.npy'), np.zeros(int(total * 44100), np.float32))
print('ok')
