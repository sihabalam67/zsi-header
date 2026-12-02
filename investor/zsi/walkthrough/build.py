"""Build the calculator walkthrough.

  python3 build.py voice            # narrate every line in the owner's ElevenLabs voice (cached, budget-guarded)
  python3 build.py plan             # line timings + actions + captions -> build/timeline.json, chapters.txt
  python3 build.py audio            # voice + music bed + mix to -14 LUFS -> build/mix.wav
  (node record.js ...)              # frames from the live page -> build/ch_N.mp4
  python3 build.py stills           # contact sheet of every chapter (after record.js stills)
  python3 build.py final            # concat chapters + mix -> out/zsi_calculator_walkthrough.mp4 (+ preview)
"""
import hashlib
import json
import os
import re
import subprocess
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'channel'))
import engine  # noqa: E402
import script  # noqa: E402

VOICE_DIR = os.path.join(HERE, 'voice')          # committed: survives container restarts, so no voice is bought twice
BUILD = os.path.join(HERE, 'build')              # git-ignored scratch (on disk)
OUT = os.path.join(HERE, 'out')
LEDGER = os.path.join(VOICE_DIR, 'ledger.json')
BUDGET = 30000
SAFETY = 1500   # stop before the budget, leaving room
GAP = 0.55      # silence between lines
CH_GAP = 0.9    # extra silence at a chapter change
SR = engine.SR
FPS = 30
for d in (VOICE_DIR, BUILD, OUT):
    os.makedirs(d, exist_ok=True)


# ---------------------------------------------------------------- voice ---
def ledger():
    return json.load(open(LEDGER)) if os.path.exists(LEDGER) else {'characters': 0, 'calls': 0, 'lines': {}}


SPEED = 1.08   # the cloned voice reads at ~11 characters a second; a touch quicker keeps the video near 15 minutes


def _el_tts(text, seed=0, exag=None):
    """engine.tts_elevenlabs plus ElevenLabs' speed setting. Never prints the key or voice ID."""
    import urllib.request as _u
    vid = os.environ['ELEVENLABS_VOICE_ID']
    body = {'text': text, 'model_id': os.environ.get('ELEVENLABS_MODEL', 'eleven_multilingual_v2'), 'seed': seed,
            'voice_settings': {'stability': 0.5, 'similarity_boost': 0.85, 'style': 0.15, 'use_speaker_boost': True,
                               'speed': SPEED}}
    req = _u.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=pcm_44100',
                     data=json.dumps(body).encode(), method='POST',
                     headers={'Content-Type': 'application/json',
                              'xi-api-key': os.environ.get('ELEVENLABS_API_KEY', 'proxy-fills-this')})
    try:
        with _u.urlopen(req, timeout=180) as r:
            pcm = r.read()
    except _u.HTTPError as e:
        print(f'  ElevenLabs error {e.code}: {e.read().decode(errors="replace")[:200]}', flush=True)
        return None
    return np.frombuffer(pcm, dtype='<i2').astype(np.float32) / 32768.0


def _counted_tts(text, seed=0, exag=None):
    lg = ledger()
    if lg['characters'] + len(text) > BUDGET - SAFETY:
        sys.exit(f'ElevenLabs budget guard: {lg["characters"]} used, next line {len(text)}; stopping')
    a = _el_tts(text, seed=seed, exag=exag)
    lg['characters'] += len(text)
    lg['calls'] += 1
    json.dump(lg, open(LEDGER, 'w'), indent=1)
    return a


engine.tts_elevenlabs = _counted_tts


def line_key(ln):
    toks = engine.parse_line(ln['text'])
    spoken = ' '.join(sp for _, sp in toks)
    return hashlib.sha1((f'el2-{SPEED}|' + spoken).encode()).hexdigest()[:16], toks, spoken


def load_voice(key):
    a, sr = sf.read(os.path.join(VOICE_DIR, key + '.flac'), dtype='float32')
    assert sr == SR
    return a


def voice(only=None):
    assert engine.VOICE_ENGINE == 'elevenlabs', 'ELEVENLABS_VOICE_ID not set: refusing to use another voice'
    script.check()
    for i, ln in enumerate(script.LINES):
        if only is not None and i not in only:
            continue
        key, toks, spoken = line_key(ln)
        meta = os.path.join(VOICE_DIR, key + '.json')
        if os.path.exists(meta):
            continue
        if ln.get('nocheck'):   # e.g. the Arabic greeting: Whisper can't score it, so one take, no retries
            a = engine.tts_elevenlabs(spoken)
            assert a is not None
        else:
            a = engine.speak(toks, min_coverage=0.85)
        a = trim(a)
        words, cov = engine.align(toks, engine.word_times(a), len(a) / SR)
        sf.write(os.path.join(VOICE_DIR, key + '.flac'), a, SR, subtype='PCM_16')
        json.dump({'text': ln['text'], 'spoken': spoken, 'dur': len(a) / SR, 'coverage': cov, 'words': words},
                  open(meta, 'w'), indent=0)
        lg = ledger()
        lg['lines'][key] = len(spoken)
        json.dump(lg, open(LEDGER, 'w'), indent=1)
        print(f'  line {i:3d}  {len(a) / SR:5.1f}s  cov {cov:.2f}  chars so far {lg["characters"]}', flush=True)


def trim(a, thr=0.01, pad=0.06):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx):
        return a
    i0 = max(0, idx[0] - int(pad * SR))
    i1 = min(len(a), idx[-1] + int(pad * 2 * SR))
    return a[i0:i1]


# ----------------------------------------------------------------- plan ---
def norm(w):
    return re.sub(r'[^a-z0-9]', '', w.lower())


def resolve_at(at, words, dur):
    if isinstance(at, (int, float)):
        return float(at)
    if at.startswith('p:'):
        return float(at[2:]) * dur
    if at.startswith('w:'):
        w, _, n = at[2:].partition('#')
        n = int(n or 1)
        hits = [x for x in words if norm(x['w']) == norm(w)]
        if len(hits) < n:
            hits = [x for x in words if norm(x['w']).startswith(norm(w))]
        if len(hits) < n:
            raise SystemExit(f'word anchor {at!r} not found in: {" ".join(x["w"] for x in words)}')
        return hits[n - 1]['s']
    raise ValueError(at)


def plan():
    """Absolute timing of every line, action and caption, chapter by chapter (each chapter starts at 0)."""
    chapters = []
    t = 0.0
    for ch, title in script.CHAPTERS.items():
        lines = [ln for ln in script.LINES if ln['ch'] == ch]
        c = {'ch': ch, 'title': title, 'setup': script.SETUP[ch], 'start': t, 'lines': [], 'events': [], 'captions': []}
        lt = 0.0
        for ln in lines:
            key, toks, spoken = line_key(ln)
            meta = json.load(open(os.path.join(VOICE_DIR, key + '.json')))
            dur, words = meta['dur'], meta['words']
            v0 = lt + ln['pre']
            c['lines'].append({'key': key, 'at': v0, 'dur': dur, 'text': script.display_text(ln['text'])})
            for a in ln['act']:
                e = dict(a)
                e['t'] = round(v0 + resolve_at(a['at'], words, dur), 3)
                del e['at']
                c['events'].append(e)
            for chunk in caption_chunks(words):
                c['captions'].append({'s': round(v0 + chunk[0]['s'], 3), 'e': round(v0 + chunk[-1]['e'], 3),
                                      'text': ' '.join(w['w'] for w in chunk)})
            lt = v0 + dur + GAP + ln['post']
        c['dur'] = round(np.ceil((lt + CH_GAP) * FPS) / FPS, 4)  # whole frames, so video and audio never drift
        c['events'].sort(key=lambda e: e['t'])
        # captions: hold each until the next one starts (if close), never past it
        caps = c['captions']
        for i, cp in enumerate(caps):
            nxt = caps[i + 1]['s'] if i + 1 < len(caps) else c['dur']
            cp['e'] = round(min(nxt - 0.05, cp['e'] + 0.6) if nxt - cp['e'] < 0.9 else cp['e'] + 0.35, 3)
        chapters.append(c)
        t += c['dur']
    total = t
    tl = {'fps': FPS, 'total': total, 'chapters': chapters, 'numbers_captured_at': script.N['captured_at'],
          'check': check_values()}
    json.dump(tl, open(os.path.join(BUILD, 'timeline.json'), 'w'), indent=1)
    with open(os.path.join(HERE, 'chapters.txt'), 'w') as f:
        for c in chapters:
            s = int(round(c['start']))
            f.write(f'{s // 60}:{s % 60:02d} {c["title"]}\n')
    print(f'total {total / 60:.1f} min; ' + ', '.join(f'{c["ch"]}:{c["dur"]:.0f}s' for c in chapters))
    return tl


def caption_chunks(words, max_words=9, max_chars=58):
    chunks, cur = [], []
    for w in words:
        if cur and (len(cur) >= max_words or len(' '.join(x['w'] for x in cur + [w])) > max_chars):
            chunks.append(cur)
            cur = []
        cur.append(w)
        if w['w'].rstrip('"\'').endswith(('.', '?', '!', ':', ';')) or (w['w'].endswith(',') and len(cur) >= 5):
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    return chunks


def check_values():
    """Values record.js re-reads from the live page before recording; any drift stops the recording."""
    N = script.N
    return {
        'top': {'#kpis .kpi>>0 .v': N['ov']['kpi']['Combined five-year revenue']['v'],
                '#kpis .kpi>>1 .v': N['ov']['kpi']['Combined Year 5 revenue']['v'],
                '#kpis .kpi>>2 .v': N['ov']['kpi']['Combined bottom line, five years']['v']},
        'saas': {'#kpis .kpi>>0 .v': N['saas']['kpi']['Five-year revenue']['v'],
                 '#kpis .kpi>>1 .v': N['saas']['kpi']['Five-year profit before tax']['v']},
        'goldenmark': {'#kpis .kpi>>0 .v': N['goldenmark']['kpi']['Five-year check revenue']['v']},
        'zsipay': {'#kpis .kpi>>0 .v': N['zsipay']['kpi']['Five-year ZSI PAY fee revenue']['v']},
        'misc': {'#kpis .kpi>>0 .v': N['misc']['kpi']['Five-year project income']['v']},
    }


# ---------------------------------------------------------------- audio ---
def audio():
    tl = json.load(open(os.path.join(BUILD, 'timeline.json')))
    total = tl['total']
    v = np.zeros(int(total * SR) + SR, dtype=np.float32)
    for c in tl['chapters']:
        for ln in c['lines']:
            a = load_voice(ln['key'])
            i0 = int((c['start'] + ln['at']) * SR)
            v[i0:i0 + len(a)] += a[:len(v) - i0]
    mpath = os.path.join(BUILD, 'music.wav')
    mus = engine.music(total + 4, mpath, tempo=72, seed=11)
    fx = np.zeros_like(v)
    mix = engine.master(v, mus, fx, total)
    sf.write(os.path.join(BUILD, 'mix.wav'), mix, SR, subtype='PCM_16')
    print('mix', round(total, 1), 's')


# ---------------------------------------------------------------- final ---
def final():
    tl = json.load(open(os.path.join(BUILD, 'timeline.json')))
    parts = [os.path.join(BUILD, f'ch_{c["ch"]}.mp4') for c in tl['chapters']]
    for p, c in zip(parts, tl['chapters']):
        n = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
        assert abs(n - c['dur']) < 0.1, (p, n, c['dur'])
    lst = os.path.join(BUILD, 'concat.txt')
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    out = os.path.join(OUT, 'zsi_calculator_walkthrough.mp4')
    # ffmpeg's AAC overshot the mix's -1.9 dBFS peaks by up to 7 dB on loud sibilants: encode without PNS/IS/MS/TNS and
    # limit at 4x oversampling, so the file stays near -14 LUFS with true peak under -1 dBTP
    m4a = os.path.join(BUILD, 'mix.m4a')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(BUILD, 'mix.wav'), '-af',
                    'volume=0.6dB,aresample=176400,alimiter=limit=0.72:level=false:attack=1:release=60,aresample=44100',
                    '-c:a', 'aac', '-aac_pns', '0', '-aac_is', '0', '-aac_ms', '0', '-aac_tns', '0', '-b:a', '192k', m4a], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', m4a,
                    '-map', '0:v', '-map', '1:a', '-c', 'copy', '-shortest', '-movflags', '+faststart', out], check=True)
    print('wrote', out)


def preview():
    """One-minute preview: cold open + a SaaS what-if + the close."""
    tl = json.load(open(os.path.join(BUILD, 'timeline.json')))
    src = os.path.join(OUT, 'zsi_calculator_walkthrough.mp4')
    ch = {c['ch']: c for c in tl['chapters']}
    demo = [ln for ln in ch[4]['lines'] if 'Let\'s try it live' in ln['text']][0]
    segs = [(0, ch[1]['dur']),
            (ch[4]['start'] + demo['at'] - 0.3, ch[4]['start'] + demo['at'] + 22),
            (ch[8]['start'] + ch[8]['dur'] - 18, ch[8]['start'] + ch[8]['dur'])]
    ins, fl = [], []
    for i, (a, b) in enumerate(segs):
        ins += ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', src]
        fl.append(f'[{i}:v]setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.3,fade=t=out:st={b - a - 0.3:.3f}:d=0.3[v{i}];'
                  f'[{i}:a]asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.3,afade=t=out:st={b - a - 0.3:.3f}:d=0.3[a{i}];')
    n = len(segs)
    fl.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[v][a]')
    out = os.path.join(OUT, 'zsi_calculator_walkthrough_preview.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ''.join(fl), '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-aac_pns', '0', '-aac_is', '0', '-aac_ms', '0', '-aac_tns', '0', '-b:a', '192k',
                    '-movflags', '+faststart', out], check=True)
    print('wrote', out)


if __name__ == '__main__':
    step = sys.argv[1]
    if step == 'voice':
        only = set(int(x) for x in sys.argv[2].split(',')) if len(sys.argv) > 2 else None
        voice(only)
        print('characters used:', ledger()['characters'])
    elif step == 'plan':
        plan()
    elif step == 'audio':
        audio()
    elif step == 'final':
        final()
    elif step == 'preview':
        preview()
