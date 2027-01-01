"""Render + mix the sx44 new year numbers (no narration) Short: frames from short.html (rec.js), voice.npy + engine music + a pop per line, E.master."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, CH)
import engine as E
B = '/home/user/sx44_build'
os.makedirs(B, exist_ok=True)
tl = json.load(open(os.path.join(HERE, 'timeline.json')))
total = tl['total']
subprocess.run(['node', os.path.join(HERE, 'rec.js'), 'pipe', os.path.join(B, 'video.mp4')], check=True)
v = np.load(os.path.join(HERE, 'voice.npy'))
mus = E.music(total, os.path.join(B, 'music.wav'), tempo=116, seed=44)
fx = np.zeros(int(total * E.SR) + E.SR, np.float32)
for b in tl['beats']:
    E.place(fx, E.sfx('pop'), max(0, b + 0.05))
out = E.master(v, mus, fx, total, fade=(0.05, 0.6))
sf.write(os.path.join(B, 'mix.wav'), out, E.SR)
dst = os.path.join(CH, 'out', 'sx44_short_new_year_numbers.mp4')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(B, 'video.mp4'), '-i', os.path.join(B, 'mix.wav'),
                '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                '-movflags', '+faststart', dst], check=True)
print('done', dst, round(total, 2), 's')
