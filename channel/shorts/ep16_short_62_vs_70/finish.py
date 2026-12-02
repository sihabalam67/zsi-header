"""Render + mix the ep16 Short: frames from short.html (rec.js), voice.npy + engine music + a soft pop per line.
Build files go to channel/build/ep16_short_62_vs_70 (on disk); output channel/out/ep16_short_62_vs_70.mp4."""
import json
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E  # noqa: E402

B = os.path.join(CH, 'build', 'ep16_short_62_vs_70')
os.makedirs(B, exist_ok=True)
tl = json.load(open(os.path.join(HERE, 'timeline.json')))
total = tl['total']
subprocess.run(['node', os.path.join(HERE, 'rec.js'), 'pipe', os.path.join(B, 'video.mp4')], check=True)
v = np.load(os.path.join(HERE, 'voice.npy'))
mus = E.music(total, os.path.join(B, 'music.wav'), tempo=104, seed=16)
fx = np.zeros(int(total * E.SR) + E.SR, np.float32)
for ln in tl['lines']:
    E.place(fx, E.sfx('pop'), max(0, ln['start'] - 0.05))
out = E.master(v, mus, fx, total, fade=(0.05, 0.6))
sf.write(os.path.join(B, 'mix.wav'), out, E.SR)
dst = os.path.join(CH, 'out', 'ep16_short_62_vs_70.mp4')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(B, 'video.mp4'), '-i', os.path.join(B, 'mix.wav'),
                '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                '-movflags', '+faststart', dst], check=True)
print('done', dst, round(total, 2), 's')
