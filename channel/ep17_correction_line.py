"""Episode 17: Stocks Are 9 Points From a Correction. Again.  (fast market-move long video, Fri Dec 11 2026)

Angle: on Wed Dec 10 (November CPI day) the S&P 500 fell 2.91% and closed 9.53 points above the "correction line"
(10% under its Oct 6 record). It already dipped under that line on Nov 20 and bounced, so this is the same unhealed
fall knocking again. Evergreen core: every 10%+ fall from a record in FRED's ten years of daily closes, how deep each
went and how long each took to close back at the old record, and what that means for an ordinary 401(k). Education
only: no forecast, no reason for the fall that we can't source (we only say it came on CPI day), no personal advice.

What this video does better than the last one (ep16, and the market winners ep09/ep10/ep12; LEARNINGS 0, 0d, 0e, 1b):
1. Back in the lane that earned 12 of 13 new subscribers (rule 0d + Dec 10 lesson): a fresh, specific market number
   from yesterday's close, in a title shape we have never used ("[Statement with N]. [One word].": statement + one-word
   kicker, 0 of 73 titles; our single-statement shape is at the 40% cap), framed for the viewer's 401(k) instead of index jargon.
2. Rule 0e opening: first line under 8 words ("Nine points from a correction."), then the number on screen, a made-up
   person with a time, place and exact dollars (Dana, a nurse in Tulsa, $100,000 -> about $90,100), a pivot ("it
   already crossed once"), and the promise by ~0:40. Every 2-3 s of the hook adds a new element on the same tape.
3. A new look and family: the Crash Quake family as the MAIN family (ep14 only used it as one device; ep15 was Gold
   Desk/newsroom, ep16 Paper/paper) on a seismograph-lab variant of the `bold` stage (graphite green, cream recording
   tape, one red correction line). New devices: Seismo Tape (daily moves as spikes), Receipt printer (the CPI lines),
   Staircase + moving red line, Ten-Year Timeline Slam with shaded falls, Healing Bars, Coins as Data (Dana's 100
   coins), Distance-to-Line HUD as the persistent anchor. Written from a blank outline; originality.py must PASS.

    python3 channel/ep17_correction_line.py [--check] [--plan] [--stills] [--only 3,5]

CREATIVE BRIEF
<inputs>    channel/data/ep17_numbers.json from channel/fetch_ep17.py (FRED CSVs: SP500, NASDAQCOM, VIXCLS, DGS10,
            MORTGAGE30US, CPIAUCSL, CPIAUCNS, CUSR0000SETB01, CUSR0000SAF11; raw copies in data/ep17_raw/).
            S&P 7,258.07 -> 7,046.57 (-2.91%), record 7,818.93 (Oct 6), -9.88%, line 7,037.04 (9.53 pts below the
            close); Nov 20 low 6,910.39 (-11.62%); best bounce Dec 3 7,405.98 (-5.28%). Nasdaq -3.03%, -15.45% (Nov 20
            -18.05%). VIX 20.73 -> 26.23. Nov CPI: -0.08% m/m SA, +3.7% y/y NSA, gasoline -8.6%, food at home +0.65%.
            10-yr 4.92-5.08% in Dec, 30-yr mortgage 7.23%. History since 2016-12-12: 5 healed 10%+ falls (record to
            record 6.9 / 7.1 / 5.9 / 24.5 / 4.2 months; depths -10.2 / -19.8 / -33.9 / -25.4 / -18.9%) + this one.
<direction> Family: Crash Quake (main) on look `bold` re-skinned as a seismograph lab. Hero object: the recording
            tape (cream paper strip, ink trace) with ONE red dashed correction line. Governing rule: red means the
            10% line and nothing else; the trace is ink on cream; healed = mint. Persistent anchor: the
            distance-to-line HUD pill top-right from chapter 1 on (real number: -9.88%). Fonts: Anton (numbers,
            slams), Montserrat (labels). Palette: stage #0C1210/#18221D, tape #F2EDDD, ink #1C1F24, line red #FF4436,
            healed mint #2FE0A0, amber #FFB31F for the one highlighted value per scene, muted #93A39B.
            BANNED: purple/neon tech gradients, rockets, lens flares, particle spam, constant shake, plain
            crossfades, bouncy UI easing, fake HUD numbers, text over text, holds > 1 s without motion, made-up
            numbers (Dana and her $100,000 are made up and said so; every market number is FRED), real people, logos,
            clip-art, any claim about WHY the market fell.
<structure> 0:00 cold open: 9.53 slam -> tape draws Oct-Dec -> record dot + red line -> gap bracket -> Dana's phone
            $100,000 -> $90,1xx -> Nov 20 flag under the line -> promise chips | The day on the tape (spikes, Nasdaq,
            VIX, "why?") | What came out that morning (CPI receipt) | What "correction" means (staircase, 11.1% math) |
            It already crossed once (zoom chart) | Ten years, six falls (timeline slam) | How long to heal (bars) |
            What it means for a 401(k) (100 coins) | Three questions (cards) | Recap (3 numbers) | Outro (comment Q)
<build>     PIL scenes via engine.build (STYLE=bold, per-scene bg), critically damped springs, mask-rise text,
            count-ups that settle hard, pen-boil wobble stepped 8x/s on hand-drawn marks, slow camera push on every
            scene, build dir channel/build/ep17_correction_line.
<gotchas>   caption band starts ~620: keep content above y=600. Index levels in FRED are price-only (no dividends):
            Dana's balance is "if it tracked the index", said out loud. "Record" = highest close in FRED's data (since
            Dec 2016). Never "the market fell because ...". Every number asserted in check_numbers.
<start>     --plan (voice, real timings) -> --stills contact sheet -> harsh critique -> fix 3 worst -> render
"""
import bisect
import csv
import json
import math
import os
import sys

os.environ.setdefault('STYLE', 'bold')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wk2_art import fmt_time  # noqa: E402
from engine import (build, narrate, compose, font, clamp, lerp, mix, penny, WHITE)  # noqa: E402

TITLE = "Stocks Are 9 Points From a Correction. Again."
SLUG = 'ep17_correction_line'
OUT = os.path.join(HERE, 'out')
BUILD = os.environ.get('EP_BUILD', os.path.join(HERE, 'build', SLUG))

# ------------------------------------------------------------------ data --
D = json.load(open(os.path.join(HERE, 'data', 'ep17_numbers.json')))
S, NQ, CPI = D['sp500'], D['nasdaq'], D['cpi']
PREV, CLOSE, DAY = S['prev_close'], S['close'], S['day_pct']
REC, REC_D = S['record_close'], S['record_date']
LINE = round(REC * 0.9, 2)
GAP = round(CLOSE - LINE, 2)
BELOW = S['below_record_pct']
LOW, LOW_PCT = S['low_since_record']['close'], S['low_since_record']['below_record_pct']
WORSE = S['worse_days_2026']
NQ_DAY, NQ_BELOW, NQ_LOW = NQ['day_pct'], NQ['below_record_pct'], NQ['low_since_record']['below_record_pct']
VIX0, VIX1 = D['vix']['prev'], D['vix']['close']
DGS = D['dgs10']
MORT = D['mortgage30']['on_day']
EPS = D['history']['episodes']
DONE = [e for e in EPS if e['recovered']]
OPEN = [e for e in EPS if not e['recovered']]
SERIES_START = D['history']['series_start']


def load_sp():
    rows = []
    for r in list(csv.reader(open(os.path.join(HERE, 'data', 'ep17_raw', 'SP500.csv'))))[1:]:
        if len(r) == 2 and r[1] not in ('', '.'):
            rows.append((r[0], float(r[1])))
    return rows


SP = load_sp()
RECENT = [(d, v) for d, v in SP if '2026-10-01' <= d <= D['day']]
AFTER_LOW = [(d, v) for d, v in SP if '2026-11-20' < d <= D['day']]
BOUNCE_D, BOUNCE = max(AFTER_LOW, key=lambda r: r[1])
BOUNCE_PCT = round((BOUNCE / REC - 1) * 100, 2)
DAILY = [(d, (v / p - 1) * 100) for (_, p), (d, v) in zip(SP, SP[1:]) if REC_D < d <= D['day']]
# Dana (made up): $100,000 at the October record, tracking the price index exactly (no dividends, no new money)
DANA0 = 100000
DANA1 = DANA0 * CLOSE / REC
DANA_SAY = round(DANA1, -2)
MORE_SHARES = (REC / CLOSE - 1) * 100            # extra index bought per dollar vs the record day
NEED10, NEED20 = (1 / 0.9 - 1) * 100, (1 / 0.8 - 1) * 100
MONTHS = [e['months_record_to_record'] for e in DONE]
DEPTHS = [e['depth_pct'] for e in DONE]


def money(v):
    return f'${v:,.0f}'


def p2(v):
    """2-decimal percent text without a trailing zero (3.70 -> 3.7)."""
    s = f'{abs(v):.2f}'.rstrip('0').rstrip('.')
    return s + '%'


def mdate(iso):
    m = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
         'November', 'December'][int(iso[5:7]) - 1]
    return f'{m} {int(iso[8:])}'


SPX = '{S&P 500|S and P 500}'
SPS = '{S&P|S and P}'
K401 = '{401(k)|four-oh-one-k}'
VIX = '{VIX|V I X}'
CPIW = '{CPI|C P I}'

# ------------------------------------------------------------ palette --
STAGE = ((12, 18, 16), (24, 34, 29))
STAGE_W = ((16, 24, 21), (30, 40, 35))
TAPE = (242, 237, 221)
TAPE_D = (214, 206, 184)
INK = (28, 31, 36)
RED = (255, 68, 54)
MINTC = (47, 224, 160)
AMBER = (255, 179, 31)
MUTE = (147, 163, 155)
PAPER = (250, 247, 238)
NUM, LAB = 'Anton', 'Montserrat'


# ------------------------------------------------------------ helpers --
def spring(u, w=16.0):
    if u <= 0:
        return 0.0
    return 1 - (1 + w * u) * math.exp(-w * u)


def at(x, i, f=0.0):
    if i >= len(x.L):
        return 1e9
    return x.L[i] + f * (x.E[i] - x.L[i])


def rise(c, x, y, s, size, col, t, t0, fam=LAB, wt=800, anchor='mm', w=15, out=None, stroke=0):
    """Text rises 20 px through a mask line on a spring; leaves fast (0.25 s) at `out`."""
    k = spring(t - t0, w)
    if out is not None and t > out:
        k *= clamp(1 - (t - out) / 0.25)
    if k <= 0.003:
        return 0
    c.text(x, y + 20 * (1 - min(1, k)), s, size, col, wt, anchor, a=clamp(k), family=fam, shadow=False, stroke=stroke,
           stroke_fill=(8, 10, 9))
    return k


def chip(c, x, y, s, col, k, size=18, fg=(12, 14, 13)):
    if k <= 0.01:
        return
    sc = 0.85 + 0.15 * clamp(k)
    f = font(int(size * sc), 800, LAB, 1)
    w = f.getlength(s) + 28
    c.rrect(x - w / 2, y - size * 0.95 * sc, x + w / 2, y + size * 0.95 * sc, size * sc, col, a=clamp(k))
    c.text(x, y, s, int(size * sc), fg, 800, a=clamp(k), family=LAB, shadow=False)


def wobble(t):
    return int(t * 8) % 4


def dashed(c, x0, x1, y, col, k=1.0, width=3, dash=14, gap=9, a=1.0):
    xe = lerp(x0, x1, clamp(k))
    xx = x0
    while xx < xe:
        c.line([(xx, y), (min(xx + dash, xe), y)], col, width, a)
        xx += dash + gap


def tape(c, x0, y0, x1, y1, t, k=1.0, scroll=True):
    """The recording tape: cream strip, sprocket holes, faint grid that drifts left."""
    if k <= 0:
        return
    w = (x1 - x0) * clamp(k)
    c.rrect(x0 + 5, y0 + 7, x0 + w + 5, y1 + 7, 10, (0, 0, 0, 90))
    c.rrect(x0, y0, x0 + w, y1, 10, TAPE)
    off = (t * 14) % 40 if scroll else 0
    gx = x0 + 40 - off
    while gx < x0 + w - 4:
        c.line([(gx, y0 + 22), (gx, y1 - 22)], TAPE_D, 1)
        gx += 40
    for yy in range(int(y0 + 60), int(y1 - 30), 60):
        c.line([(x0 + 6, yy), (x0 + w - 6, yy)], TAPE_D, 1)
    hx = x0 + 20 - (t * 14) % 30 + 30
    while hx < x0 + w - 10:
        c.circle(hx, y0 + 11, 3.2, (205, 196, 172))
        c.circle(hx, y1 - 11, 3.2, (205, 196, 172))
        hx += 30


def hud(c, t, enter=0.3):
    """Persistent anchor: distance of the S&P from its record, with the red 10% notch."""
    k = spring(t - enter, 12)
    if k <= 0:
        return
    x0, y0, x1, y1 = 1010, 24, 1252, 70
    c.rrect(x0, y0 - 8 * (1 - k), x1, y1 - 8 * (1 - k), 14, (6, 10, 8, 210), (70, 86, 78), 1.5, a=k)
    c.text(x0 + 14, y0 + 14, 'S&P VS RECORD', 11, MUTE, 800, 'lm', a=k, family=LAB, shadow=False)
    c.text(x1 - 12, y0 + 15, f'-{p2(BELOW)}', 18, AMBER, 400, 'rm', a=k, family=NUM, shadow=False)
    bx0, bx1, by = x0 + 14, x1 - 14, y1 - 12
    c.line([(bx0, by), (bx1, by)], (70, 86, 78), 4, a=k)
    fx = lambda p: lerp(bx0, bx1, p / 12)  # noqa: E731
    c.line([(bx0, by), (fx(abs(BELOW)), by)], AMBER, 4, a=k)
    c.line([(fx(10), by - 7), (fx(10), by + 5)], RED, 2.5, a=k)


def trace(c, rows, box, lo, hi, k=1.0, col=INK, width=3.0, t=0.0, a=1.0, dot=True):
    """Pen trace of closes in box, revealed left to right to fraction k."""
    x0, y0, x1, y1 = box
    n = len(rows)
    if n < 2 or k <= 0:
        return None
    m = max(2, int(n * clamp(k)))
    pts = [(lerp(x0, x1, i / (n - 1)), lerp(y1, y0, (v - lo) / (hi - lo))) for i, (_, v) in enumerate(rows[:m])]
    c.line(pts, col, width, a)
    if dot and k < 1:
        c.circle(pts[-1][0], pts[-1][1], 5, RED, a=a)
    return pts


def ypos(v, box, lo, hi):
    return lerp(box[3], box[1], (v - lo) / (hi - lo))


def xpos(i, n, box):
    return lerp(box[0], box[2], i / (n - 1))


def idx(rows, d):
    return [r[0] for r in rows].index(d)


def coin(c, x, y, r, a=1.0, col=AMBER):
    c.ellipse(x, y, r, r, col, mix(col, INK, 0.45), max(1.2, r * 0.14), a)
    c.ellipse(x, y, r * 0.62, r * 0.62, None, mix(col, WHITE, 0.45), max(1, r * 0.08), a)


def source(c, t, s, t0=0.6):
    k = spring(t - t0, 10)
    c.text(28, 600, s, 11, MUTE, 600, 'lm', a=0.85 * k, family=LAB, shadow=False)


# --------------------------------------------------------------- scenes --
HOOK_BOX = (90, 150, 1190, 520)
LO_R, HI_R = 6800, 7900


def s_hook(c, x):
    t = x.t
    L1, L2, L3, LP, L4, L5 = (at(x, i) for i in range(1, 7))
    # 0: the slam
    if t < L1 + 0.3:
        out = clamp((t - L1) / 0.3)
        k = spring(t - 0.08, 22)
        sq = 1 + 0.18 * math.exp(-10 * max(0, t - 0.08)) * (t > 0.08)
        a = 1 - out
        c.text(640, 300 - 60 * (1 - k), f'{GAP:.2f}', int(210 * sq), AMBER, 400, a=k * a, family=NUM, shadow=False)
        rise(c, 640, 452, 'POINTS ABOVE THE LINE', 34, WHITE, t, 0.55, wt=900)
        kl = spring(t - 0.9, 10)
        dashed(c, 260, 1020, 500, RED, kl, 5, a=a)
        rise(c, 640, 540, 'THE LINE = 10% BELOW THE RECORD', 22, RED, t, 1.2)
        # mini needle trace under the slam: draws in on beats, ending in the Dec 10 drop
        kk = clamp((t - 1.8) / 1.6)
        if kk > 0:
            seq = [v for _, v in RECENT]
            m = max(2, int(len(seq) * kk))
            pts = [(lerp(360, 920, i / (len(seq) - 1)), lerp(640, 585, (v - LO_R) / (HI_R - LO_R)))
                   for i, v in enumerate(seq[:m])]
            c.line(pts, (220, 214, 196), 2.5, a=a)
            c.circle(pts[-1][0], pts[-1][1], 5, RED, a=a)
        kq = spring(t - 3.0, 14)
        if kq > 0:
            chip(c, 1060, 300, 'S&P 500', TAPE, kq * a, 22)
            chip(c, 1060, 350, 'DEC 10, 2026', MUTE, spring(t - 3.5, 14) * a, 16)
        kd = spring(t - 2.2, 14)
        if kd > 0:
            chip(c, 220, 300, 'CPI DAY', AMBER, kd * a, 20)
        return
    # 1..: the tape
    kt = spring(t - L1, 9)
    tape(c, 60, 120, 1220, 560, t, kt)
    if kt < 0.6:
        return
    box = HOOK_BOX
    kd = clamp((t - L1 - 0.3) / 3.2)
    pts = trace(c, RECENT, box, LO_R, HI_R, kd, t=t)
    n = len(RECENT)
    if t > L1 + 2.0:
        rise(c, 92, 540, 'S&P 500  ·  DAILY CLOSE  ·  OCT 1 - DEC 10, 2026', 15, (110, 104, 90), t, L1 + 2.0, anchor='lm')
    if kd >= 1:
        lx, ly = xpos(n - 1, n, box), ypos(CLOSE, box, LO_R, HI_R)
        kc = spring(t - (L1 + 3.6), 14)
        c.circle(lx, ly, 7 * kc, RED)
        chip(c, lx - 80, ly - 92, f'{CLOSE:,.2f}', INK, kc, 20, fg=TAPE)
        chip(c, lx - 110, ly - 140, f'-{p2(DAY)} ON DEC 10', RED, spring(t - (L1 + 4.2), 14), 20, fg=WHITE)
    # 2: record dot + red line
    ri = idx(RECENT, REC_D)
    rx, ry = xpos(ri, n, box), ypos(REC, box, LO_R, HI_R)
    kr = spring(t - L2, 14)
    if kr > 0:
        c.circle(rx, ry, 8 * kr, MINTC, INK, 2)
        rise(c, rx + 16, ry - 24, f'RECORD {REC:,.2f}  ·  OCT 6', 20, INK, t, L2, anchor='lm', wt=900)
    yl = ypos(LINE, box, LO_R, HI_R)
    kl = clamp((t - (L2 + 3.0)) / 1.2)
    dashed(c, box[0] - 20, box[2] + 20, yl, RED, kl, 4)
    if kl > 0:
        rise(c, box[0], yl + 28, f'-10% LINE  {LINE:,.2f}', 21, RED, t, L2 + 3.6, anchor='lm', wt=900)
    # 3: gap bracket
    kg = spring(t - L3, 14)
    if kg > 0:
        lx, ly = xpos(n - 1, n, box), ypos(CLOSE, box, LO_R, HI_R)
        bx = lx + 22
        c.line([(bx, ly), (bx + 10, ly), (bx + 10, yl), (bx, yl)], AMBER, 3, a=kg)
        chip(c, bx - 20, yl + 44, f'{GAP:.2f} PTS', AMBER, kg, 20)
    # 4: Dana's phone
    kp = spring(t - L4, 11)
    if kp > 0 and t < L5 + 0.4:
        ko = 1 - clamp((t - L5) / 0.35)
        px = lerp(1400, 1010, kp)
        c.rrect(px - 128, 150, px + 128, 590, 30, (18, 20, 22), (90, 96, 92), 3, a=ko)
        c.rrect(px - 114, 176, px + 114, 574, 20, (246, 244, 236), a=ko)
        c.text(px, 214, "DANA'S " + '401(k)', 18, INK, 900, a=ko, family=LAB, shadow=False)
        c.text(px, 240, 'made-up example', 11, (120, 116, 106), 600, a=ko, family=LAB, shadow=False)
        u = clamp((t - (at(x, 5, 0.55))) / 2.2)
        u = 1 - (1 - u) ** 3
        val = lerp(DANA0, DANA1, u)
        c.text(px, 320, money(val), 40, INK if u < 1 else RED, 400, a=ko, family=NUM, shadow=False)
        rise(c, px, 370, 'IF IT TRACKED THE S&P', 11, (120, 116, 106), t, at(x, 5, 0.55), wt=800)
        # mini bars Oct -> Dec
        for j, (lab, v) in enumerate((('OCT 6', DANA0), ('DEC 10', DANA1))):
            kb = spring(t - (at(x, 5, 0.5) + 0.3 * j), 12) * ko
            hgt = 150 * v / DANA0 * kb
            bxm = px - 50 + 100 * j
            c.rrect(bxm - 30, 540 - hgt, bxm + 30, 540, 6, MINTC if j == 0 else RED, a=kb)
            c.text(bxm, 558, lab, 11, INK, 800, a=kb, family=LAB, shadow=False)
        penny(c, px - 150, 560, 26, t, 'worried', look=(0.8, -0.3), a=ko * kp)
    # 5: Nov 20 flag
    kf = spring(t - (L5 + 0.4), 13)
    if kf > 0:
        li = idx(RECENT, '2026-11-20')
        fx, fy = xpos(li, n, box), ypos(LOW, box, LO_R, HI_R)
        c.circle(fx, fy, 9 * kf, None, RED, 3)
        c.line([(fx, fy + 12), (fx, fy + 52 * kf)], RED, 2.5)
        chip(c, fx, fy + 64, f'NOV 20: -{p2(LOW_PCT)}', RED, kf, 15, fg=WHITE)
        kq = spring(t - at(x, 6, 0.55), 13)
        if kq > 0:
            chip(c, xpos(n - 1, n, box) - 60, ypos(CLOSE, box, LO_R, HI_R) - 192, 'AGAIN?', AMBER, kq, 24)
    # 4: promise chips (stay as a footer)
    if t > LP:
        for j, (s_, col) in enumerate((('WHAT IT IS', AMBER), ('HOW OFTEN', MINTC), ('HOW LONG', TAPE),
                                       ('YOUR 401(k)', RED))):
            kk = spring(t - (LP + 1.0 + 1.3 * j), 14) * (1 - clamp((t - L4) / 0.3))
            chip(c, 230 + 274 * j, 596, s_, col, kk, 17, fg=(10, 12, 11) if col != RED else WHITE)


def s_tape(c, x):
    t = x.t
    hud(c, t)
    rise(c, 640, 62, 'THE DAY, ON THE TAPE', 40, WHITE, t, 0.05, fam=NUM, wt=400)
    tape(c, 50, 110, 1230, 470, t, spring(t - 0.2, 10))
    mid = 290
    n = len(DAILY)
    x0, x1 = 90, 1190
    c.line([(x0, mid), (x1, mid)], (170, 162, 140), 1.5)
    kd = clamp((t - 0.6) / max(1.0, at(x, 1) - 0.6 + 1.5))
    m = int(n * kd)
    ph = wobble(t)
    for i, (d, p) in enumerate(DAILY[:m]):
        xx = lerp(x0, x1, i / (n - 1))
        hgt = p * 30
        col = INK if p > -2.5 else RED
        c.line([(xx, mid), (xx + 0.6 * math.sin(i + ph), mid - hgt)], col, 3.2 if p < -2.5 else 2.4)
    rise(c, 92, 130, 'S&P 500 DAILY MOVES SINCE THE OCT 6 RECORD', 12, (110, 104, 90), t, 0.8,
         anchor='lm')
    # labels for the three worst days, in time order, on line 1
    worst = sorted(DAILY, key=lambda r: r[1])[:3]
    for j, (d, p) in enumerate(sorted(worst)):
        i = [r[0] for r in DAILY].index(d)
        xx = lerp(x0, x1, i / (n - 1))
        kk = spring(t - (at(x, 1, 0.25) + 0.9 * j), 14)
        if kk > 0 and i < m:
            yy = mid - p * 30 + 26
            chip(c, xx, yy, f'{d[5:7]}/{d[8:]}  -{p2(p)}', RED if d == D['day'] else INK, kk, 15,
                 fg=WHITE if d == D['day'] else TAPE)
    if t > at(x, 1, 0.6):
        rise(c, 1080, 160, '3RD-WORST DAY OF 2026', 18, RED, t, at(x, 1, 0.6), wt=900)
    # Nasdaq + VIX cards below the tape
    kn = spring(t - at(x, 2), 12)
    if kn > 0:
        c.rrect(120, 488, 600, 590, 16, (8, 12, 10, 220), (70, 86, 78), 2, a=kn)
        c.text(144, 512, 'NASDAQ, SAME DAY', 13, MUTE, 800, 'lm', a=kn, family=LAB, shadow=False)
        c.text(144, 556, f'-{p2(NQ_DAY)}', 38, RED, 400, 'lm', a=kn, family=NUM, shadow=False)
        rise(c, 330, 556, f'-{p2(NQ_BELOW)} FROM ITS RECORD', 17, WHITE, t, at(x, 2, 0.5), anchor='lm', wt=800)
    kv = spring(t - at(x, 3), 12)
    if kv > 0:
        cx, cy = 900, 590
        c.rrect(680, 488, 1160, 590, 16, (8, 12, 10, 220), (70, 86, 78), 2, a=kv)
        c.text(704, 512, 'FEAR INDEX (VIX)', 13, MUTE, 800, 'lm', a=kv, family=LAB, shadow=False)
        u = clamp((t - (at(x, 3, 0.4))) / 1.6)
        u = 1 - (1 - u) ** 3
        v = lerp(VIX0, VIX1, u)
        c.text(704, 556, f'{VIX0:.2f}', 30, MUTE, 400, 'lm', a=kv, family=NUM, shadow=False)
        c.line([(790, 552), (850, 552)], MUTE, 3, a=kv)
        c.poly([(850, 544), (862, 552), (850, 560)], MUTE, a=kv)
        c.text(880, 556, f'{v:.2f}', 38, AMBER, 400, 'lm', a=kv, family=NUM, shadow=False)
        c.arc(1090, 574, 48, 180, 180 + 180 * clamp(v / 40), AMBER, 8, a=kv)
        c.arc(1090, 574, 48, 180, 360, (60, 70, 64), 2, a=kv)
        _ = cx, cy
    kq = spring(t - at(x, 4), 12)
    if kq > 0:
        out = clamp((t - (at(x, 4) + 0.1)) / 0.3)
        c.rrect(330, 180, 950, 420, 24, (10, 14, 12, 235), RED, 3, a=kq)
        c.text(640, 250, 'WHY?', 70, WHITE, 400, a=kq, family=NUM, shadow=False)
        rise(c, 640, 320, 'NOBODY KNOWS EVERY SELLER\'S REASON', 19, MUTE, t, at(x, 4, 0.1), wt=800)
        rise(c, 640, 372, 'WHAT WE KNOW: DEC 10 = INFLATION REPORT DAY', 19, AMBER, t, at(x, 4, 0.45), wt=900)
        _ = out
    source(c, t, 'Source: FRED (SP500, NASDAQCOM, VIXCLS), Federal Reserve Bank of St. Louis')


def s_receipt(c, x):
    t = x.t
    hud(c, t, 0.0)
    rise(c, 640, 62, 'WHAT CAME OUT THAT MORNING', 40, WHITE, t, 0.05, fam=NUM, wt=400)
    # printer slot
    c.rrect(380, 96, 900, 128, 12, (40, 48, 44), (90, 104, 96), 2)
    c.rrect(400, 108, 880, 116, 4, (8, 10, 9))
    items = [('GASOLINE, ONE MONTH', f'-{p2(CPI["gasoline_mm_sa"])}', MINTC, at(x, 1, 0.05)),
             ('GROCERIES, ONE MONTH', f'+{p2(CPI["food_home_mm_sa"])}', RED, at(x, 1, 0.55)),
             ('ALL PRICES, ONE MONTH', f'-{p2(CPI["all_mm_sa"])}', MINTC, at(x, 2, 0.1)),
             ('ALL PRICES VS A YEAR AGO', f'+{p2(CPI["all_yy_nsa"])}', RED, at(x, 2, 0.6))]
    shown = sum(1 for it in items if t > it[3])
    paper_len = 120 + 76 * shown
    pl = lerp(120, paper_len, 1)
    kp = spring(t - 0.3, 10)
    y0 = 112
    y1 = y0 + pl * kp
    c.poly([(410, y0), (870, y0), (870, y1 - 8), (410, y1 - 8)], PAPER)
    zig = [(410 + 10 * i, y1 - 8 + (6 if i % 2 else 0)) for i in range(47)]
    c.poly([(410, y1 - 8)] + zig + [(870, y1 - 8)], PAPER)
    c.text(640, y0 + 36, 'NOVEMBER 2026 CONSUMER PRICES', 15, INK, 900, a=kp, family=LAB, shadow=False)
    c.text(640, y0 + 58, 'released Dec 10  ·  seasonally adjusted except the yearly line', 10, (120, 116, 106), 600,
           a=kp, family=LAB, shadow=False)
    dashed(c, 430, 850, y0 + 76, (180, 172, 150), kp, 1.5, 6, 5)
    for j, (lab, val, col, t0) in enumerate(items):
        k = spring(t - t0, 14)
        if k <= 0:
            continue
        yy = y0 + 112 + 76 * j
        c.text(440, yy, lab, 16, INK, 800, 'lm', a=k, family=LAB, shadow=False)
        c.text(842, yy, val, 30, mix(col, INK, 0.25), 400, 'rm', a=k, family=NUM, shadow=False)
        if j == 3:
            c.line([(436, yy - 26), (846, yy - 26)], INK, 2, a=k)
    # the other two numbers in the room, left/right cards on line 3
    for j, (lab, val, xx) in enumerate((('30-YEAR MORTGAGE RATE', f'{MORT:.2f}%', 190),
                                        ('10-YEAR TREASURY, DEC', f'{DGS["min"]:.2f}-{DGS["max"]:.2f}%', 1090))):
        k = spring(t - (at(x, 3, 0.45) + 0.8 * j), 12)
        if k <= 0:
            continue
        c.rrect(xx - 150, 330 - 10 * (1 - k), xx + 150, 470 - 10 * (1 - k), 18, (8, 12, 10, 230), (70, 86, 78), 2, a=k)
        c.text(xx, 370, lab, 13, MUTE, 800, a=k, family=LAB, shadow=False)
        c.text(xx, 425, val, 40, AMBER, 400, a=k, family=NUM, shadow=False)
    kc = spring(t - at(x, 3), 12)
    if kc > 0:
        chip(c, 640, 590, "TIMING, NOT A CAUSE: SAME DAY", TAPE, kc, 16)
    source(c, t, 'Source: BLS CPI via FRED (CPIAUCSL, CPIAUCNS, CUSR0000SETB01, CUSR0000SAF11, DGS10, MORTGAGE30US)')


def s_define(c, x):
    t = x.t
    hud(c, t, 0.0)
    rise(c, 640, 62, 'WHAT "CORRECTION" MEANS', 40, WHITE, t, 0.05, fam=NUM, wt=400)
    # staircase of records, line follows the top step
    steps = 6
    grow = clamp((t - at(x, 2)) / max(1.0, at(x, 2, 0.9) - at(x, 2)))
    top = 1 + int(grow * (steps - 1)) if t > at(x, 2) else 3
    base_y, sw, sh = 520, 110, 48
    for i in range(steps):
        if i >= top:
            break
        k = spring(t - (0.4 + 0.25 * i), 14)
        x0 = 120 + i * sw
        c.rrect(x0, base_y - (i + 1) * sh * k, x0 + sw - 8, base_y, 6, (40, 52, 46), (90, 104, 96), 2, a=k)
    rx = 120 + (top - 1) * sw + sw / 2
    ry = base_y - top * sh
    kr = spring(t - 0.9, 12)
    c.circle(rx, ry - 14, 10 * kr, MINTC)
    rise(c, rx, ry - 46, 'RECORD', 20, MINTC, t, 0.9, wt=900)
    ly = ry + 0.1 * (base_y - ry) + 40
    kl = clamp((t - at(x, 0, 0.6)) / 0.8)
    dashed(c, 90, 860, ly, RED, kl, 4)
    if kl > 0:
        rise(c, 92, ly + 24, '10% BELOW THE RECORD = "CORRECTION"', 20, RED, t, at(x, 0, 0.7), anchor='lm', wt=900)
    k2 = spring(t - at(x, 1), 12)
    if k2 > 0:
        y20 = ly + 70
        dashed(c, 90, 860, y20, (150, 40, 34), clamp((t - at(x, 1)) / 0.8), 3, 8, 8)
        rise(c, 92, y20 + 24, '20% BELOW = "BEAR MARKET"', 19, (230, 110, 100), t, at(x, 1, 0.1), anchor='lm', wt=800)
        rise(c, 92, ly - 44, 'UNDER 10% = "PULLBACK"', 19, MUTE, t, at(x, 1, 0.6), anchor='lm', wt=800)
    # the uneven math on the right, lines 3-4
    km = spring(t - at(x, 3), 12)
    if km > 0:
        c.rrect(900, 130, 1220, 560, 20, (8, 12, 10, 230), (70, 86, 78), 2, a=km)
        c.text(1060, 162, 'THE WAY BACK IS LONGER', 15, WHITE, 900, a=km, family=LAB, shadow=False)
        for j, (dn, up, t0) in enumerate(((10, NEED10, at(x, 3, 0.15)), (20, NEED20, at(x, 3, 0.6)))):
            k = spring(t - t0, 12)
            yy = 230 + 160 * j
            hd, hu = 6 * dn * k, 6 * up * k
            c.rrect(950, yy, 1010, yy + hd, 6, RED, a=k)
            c.text(980, yy - 16, f'-{dn}%', 20, RED, 400, a=k, family=NUM, shadow=False)
            c.rrect(1090, yy + 120 - hu, 1150, yy + 120, 6, MINTC, a=k)
            c.text(1120, yy + 120 - hu - 18, f'+{up:.1f}%' if up % 1 else f'+{up:.0f}%', 20, MINTC, 400, a=k,
                   family=NUM, shadow=False)
    source(c, t, 'Common market terms; the math is 1/0.9 and 1/0.8')


ZOOM_BOX = (100, 130, 1060, 530)


def s_crossed(c, x):
    t = x.t
    hud(c, t, 0.0)
    rise(c, 640, 62, 'IT ALREADY CROSSED ONCE', 40, WHITE, t, 0.05, fam=NUM, wt=400)
    tape(c, 60, 100, 1220, 570, t, spring(t - 0.15, 10))
    box = ZOOM_BOX
    lo, hi = 6800, 7900
    n = len(RECENT)
    trace(c, RECENT, box, lo, hi, clamp((t - 0.4) / 2.5), t=t)
    yl = ypos(LINE, box, lo, hi)
    dashed(c, box[0] - 10, box[2] + 10, yl, RED, clamp((t - 0.7) / 0.8), 4)
    c.text(box[2] + 18, yl, f'{LINE:,.0f}', 15, RED, 900, 'lm', a=clamp((t - 1.2) / 0.4), family=LAB, shadow=False)
    yr = ypos(REC, box, lo, hi)
    dashed(c, box[0] - 10, box[2] + 10, yr, MINTC, clamp((t - 0.9) / 0.8), 2, 6, 6)
    c.text(box[2] + 18, yr, f'{REC:,.0f}', 15, (12, 140, 96), 900, 'lm', a=clamp((t - 1.3) / 0.4), family=LAB,
           shadow=False)
    marks = [('2026-11-20', f'NOV 20  {LOW:,.2f}', f'-{p2(LOW_PCT)}', RED, at(x, 0, 0.3), 1),
             (BOUNCE_D, f'DEC {int(BOUNCE_D[8:])}  {BOUNCE:,.2f}', f'-{p2(BOUNCE_PCT)}', (12, 140, 96), at(x, 1, 0.3),
              -1),
             (D['day'], f'DEC 10  {CLOSE:,.2f}', f'-{p2(BELOW)}', AMBER, at(x, 2, 0.2), 1)]
    for d, lab, pct, col, t0, side in marks:
        k = spring(t - t0, 13)
        if k <= 0:
            continue
        i = idx(RECENT, d)
        mx, my = xpos(i, n, box), ypos(dict(RECENT)[d], box, lo, hi)
        c.circle(mx, my, 8 * k, col, INK, 2)
        ty = my + side * 62
        c.line([(mx, my + side * 10), (mx, ty - side * 22)], col, 2, a=k)
        chip(c, mx - 40 if d == D['day'] else mx, ty, lab, col, k, 14, fg=WHITE if col != AMBER else INK)
        c.text(mx - 40 if d == D['day'] else mx, ty + side * 34, pct, 26, mix(col, INK, 0.2), 400, a=k, family=NUM,
               shadow=False)
    kq = spring(t - at(x, 2, 0.6), 12)
    if kq > 0:
        chip(c, 400, 160, 'SAME FALL. NOT HEALED YET.', INK, kq, 17, fg=TAPE)
    kn = spring(t - at(x, 3), 12)
    if kn > 0:
        c.rrect(860, 380, 1200, 540, 16, (10, 14, 12, 240), (70, 86, 78), 2, a=kn)
        c.text(1030, 404, 'NASDAQ VS ITS RECORD', 13, MUTE, 800, a=kn, family=LAB, shadow=False)
        for j, (lab, v) in enumerate((('NOV 20', NQ_LOW), ('DEC 10', NQ_BELOW))):
            w = 250 * abs(v) / 20 * spring(t - (at(x, 3, 0.2) + 0.6 * j), 12)
            yy = 440 + 50 * j
            c.text(880, yy, lab, 12, MUTE, 800, 'lm', a=kn, family=LAB, shadow=False)
            c.rrect(940, yy - 12, 940 + w, yy + 12, 6, RED if j == 0 else AMBER, a=kn)
            c.text(946 + w, yy, f'-{p2(v)}', 18, WHITE, 400, 'lm', a=kn, family=NUM, shadow=False)
    source(c, t, 'Source: FRED SP500, NASDAQCOM daily closes')


TL_BOX = (70, 150, 1210, 470)


def s_decade(c, x):
    t = x.t
    hud(c, t, 0.0)
    rise(c, 640, 62, 'TEN YEARS, EVERY 10% FALL', 40, WHITE, t, 0.05, fam=NUM, wt=400)
    box = TL_BOX
    rows = SP[::3] + [SP[-1]]
    lo, hi = 2000, 8000
    n = len(rows)
    dates = [r[0] for r in rows]

    def xd(d):
        i = bisect.bisect_left(dates, d)
        return xpos(min(i, n - 1), n, box)

    kt = clamp((t - 0.5) / max(1.5, at(x, 1) - 0.5))
    # year ticks
    for y in range(2017, 2027):
        xx = xd(f'{y}-01-01')
        a = clamp((t - 0.3) / 0.6)
        c.line([(xx, box[3] + 6), (xx, box[3] + 14)], MUTE, 1.5, a=a)
        c.text(xx, box[3] + 30, str(y), 13, MUTE, 700, a=a, family=LAB, shadow=False)
    # shaded episodes (appear in order on line 2)
    for j, e in enumerate(EPS):
        t0 = at(x, 2, 0.08 + 0.17 * j) if j < len(DONE) else at(x, 1, 0.5)
        k = spring(t - t0, 12)
        if k <= 0:
            continue
        xa = xd(e['record_date'])
        xb = xd(e['recovered']) if e['recovered'] else box[2]
        col = MINTC if e['recovered'] else RED
        c.rrect(xa, box[1], max(xa + 4, xb), box[3], 4, (*col, 46), a=k)
        c.line([(xa, box[1]), (xa, box[3])], col, 1.5, a=k * 0.7)
        lab = f'{e["depth_pct"]:.1f}%'
        c.text((xa + xb) / 2 if e['recovered'] else xa - 6, box[1] + 22 + 26 * (j % 2),
               lab if e['recovered'] else 'NOW', 19, col, 400, 'mm' if e['recovered'] else 'rm', a=k, family=NUM,
               shadow=False)
    pts = trace(c, rows, box, lo, hi, kt, col=TAPE, width=2.4, t=t)
    _ = pts
    kc = spring(t - at(x, 3), 12)
    if kc > 0:
        chip(c, 400, 540, '2 OF 5 WENT PAST -20%', (230, 110, 100), kc, 17, fg=INK)
        chip(c, 880, 540, '3 OF 5 STOPPED SHORT', MINTC, spring(t - at(x, 3, 0.5), 12), 17)
    kf = spring(t - at(x, 4), 12)
    if kf > 0:
        c.rrect(360, 230, 920, 400, 22, (8, 12, 10, 240), AMBER, 3, a=kf)
        c.text(640, 290, f'{len(EPS)} IN 10 YEARS', 54, AMBER, 400, a=kf, family=NUM, shadow=False)
        rise(c, 640, 355, 'COUNTING THE ONE WE\'RE IN', 18, WHITE, t, at(x, 4, 0.2), wt=800)
    source(c, t, f'Source: FRED SP500 daily closes, {SERIES_START} to {D["day"]}; record = highest close in that data')


def s_heal(c, x):
    t = x.t
    hud(c, t, 0.0)
    rise(c, 640, 62, 'HOW LONG TO HEAL', 40, WHITE, t, 0.05, fam=NUM, wt=400)
    rise(c, 640, 104, 'MONTHS FROM THE OLD RECORD TO CLOSING ABOVE IT AGAIN', 14, MUTE, t, 0.4, wt=800)
    x0, x1 = 300, 1150
    mx = 26
    for j, e in enumerate(DONE):
        yy = 150 + 72 * j
        t0 = at(x, 1, 0.08 + 0.18 * j)
        k = spring(t - t0, 10)
        yr = e['record_date'][:4]
        lab = {'2018-01': 'EARLY 2018', '2018-09': 'LATE 2018', '2020-02': '2020', '2022-01': '2022',
               '2025-02': '2025'}[e['record_date'][:7]]
        _ = yr
        c.text(x0 - 20, yy, lab, 20, WHITE, 400, 'rm', a=clamp((t - 0.5 - 0.15 * j) / 0.4), family=NUM, shadow=False)
        c.text(x0 - 20, yy + 22, f'fell {abs(e["depth_pct"]):.1f}%', 11, MUTE, 700, 'rm',
               a=clamp((t - 0.6 - 0.15 * j) / 0.4), family=LAB, shadow=False)
        c.rrect(x0, yy - 16, x1, yy + 16, 8, (30, 40, 35))
        w = (x1 - x0) * e['months_record_to_record'] / mx * k
        long_ = e['months_record_to_record'] > 12
        hi = long_ and t > at(x, 2, 0.5)
        c.rrect(x0, yy - 16, x0 + w, yy + 16, 8, AMBER if hi else MINTC, a=clamp(k * 3))
        if k > 0.05:
            c.text(x0 + w + 12, yy, f'{e["months_record_to_record"]:.1f} MO', 20, WHITE, 400, 'lm', a=k, family=NUM,
                   shadow=False)
    for m in (6, 12, 24):
        xx = x0 + (x1 - x0) * m / mx
        c.line([(xx, 128), (xx, 500)], (60, 74, 66), 1)
        c.text(xx, 516, f'{m} mo', 11, MUTE, 700, a=0.9, family=LAB, shadow=False)
    kk = spring(t - at(x, 3), 12)
    if kk > 0:
        chip(c, 640, 560, 'EVEN THE DEEPEST (2020) TOOK 5.9 MONTHS', MINTC, kk, 16)
    kw = spring(t - at(x, 4), 12)
    if kw > 0:
        c.rrect(330, 200, 950, 420, 22, (10, 14, 12, 245), RED, 3, a=kw)
        c.text(640, 262, '5 EXAMPLES', 54, WHITE, 400, a=kw, family=NUM, shadow=False)
        rise(c, 640, 330, 'A SMALL SAMPLE. THE PAST IS NOT A PROMISE.', 19, AMBER, t, at(x, 4, 0.3), wt=900)
        rise(c, 640, 372, 'NO SCHEDULE FOR THIS ONE', 16, MUTE, t, at(x, 4, 0.6), wt=800)
    source(c, t, 'Source: FRED SP500 daily closes; price only, dividends not included')


def s_coins(c, x):
    t = x.t
    hud(c, t, 0.0)
    rise(c, 640, 62, "WHAT IT MEANS FOR A 401(k)", 40, WHITE, t, 0.05, fam=NUM, wt=400)
    # 100 coins = Dana's $100,000 (1 coin = $1,000)
    gx0, gy0, step = 110, 150, 42
    lost = int(round(100 - 100 * CLOSE / REC))
    for i in range(100):
        r_, cl = divmod(i, 10)
        k = spring(t - (0.4 + 0.012 * i), 16)
        xx, yy = gx0 + cl * step, gy0 + r_ * step
        dim = i >= 100 - lost and t > at(x, 1, 0.2)
        a = k * (0.25 if dim else 1)
        coin(c, xx, yy - 8 * (1 - k), 16, a=a, col=AMBER)
    rise(c, gx0 + 4.5 * step, gy0 + 10 * step + 4, '1 COIN = $1,000 OF DANA\'S MADE-UP $100,000', 13, MUTE, t, 0.9)
    k1 = spring(t - at(x, 1, 0.3), 12)
    if k1 > 0:
        c.text(860, 200, money(DANA_SAY), 60, WHITE, 400, a=k1, family=NUM, shadow=False)
        rise(c, 860, 250, 'ON PAPER, IF IT TRACKED THE S&P', 15, MUTE, t, at(x, 1, 0.4), wt=800)
    k2 = spring(t - at(x, 2), 12)
    if k2 > 0:
        c.rrect(640, 290, 1220, 400, 18, (8, 12, 10, 235), (70, 86, 78), 2, a=k2)
        c.text(930, 324, 'SAME NUMBER OF SHARES', 22, MINTC, 400, a=k2, family=NUM, shadow=False)
        rise(c, 930, 366, 'EACH ONE IS JUST PRICED LOWER TODAY', 15, WHITE, t, at(x, 2, 0.3), wt=800)
    k3 = spring(t - at(x, 3), 12)
    if k3 > 0:
        c.rrect(640, 420, 1220, 560, 18, (8, 12, 10, 235), AMBER, 2, a=k3)
        c.text(930, 452, 'EACH NEW PAYCHECK DOLLAR BUYS', 15, WHITE, 800, a=k3, family=LAB, shadow=False)
        u = clamp((t - at(x, 3, 0.5)) / 1.2)
        c.text(930, 506, f'{MORE_SHARES * (1 - (1 - u) ** 3):.0f}% MORE OF THE INDEX', 34, AMBER, 400, a=k3, family=NUM,
               shadow=False)
        rise(c, 930, 540, 'VS. THE OCTOBER 6 PEAK DAY', 13, MUTE, t, at(x, 3, 0.6), wt=800)
    k4 = spring(t - at(x, 4), 12)
    if k4 > 0:
        chip(c, 930, 596, 'MOST 401(k)s HOLD MORE THAN THE S&P: CHECK YOUR OWN', TAPE, k4, 14)
    source(c, t, 'Dana is made up. Index math from FRED SP500; real accounts differ (fees, dividends, mix)')


QS = [('1', 'HOW SOON WILL I SPEND IT?', 'next year vs 30 years from now', 'calendar'),
      ('2', 'DOES MY MIX STILL MATCH MY PLAN?', 'stocks vs bonds shift when stocks fall', 'pie'),
      ('3', 'HEADLINE, OR MY OWN LIFE?', 'a scary day is not a new goal', 'news')]


def s_questions(c, x):
    t = x.t
    hud(c, t, 0.0)
    rise(c, 640, 62, 'THREE QUESTIONS, NOT INSTRUCTIONS', 40, WHITE, t, 0.05, fam=NUM, wt=400)
    for j, (n_, q, sub, ic) in enumerate(QS):
        t0 = at(x, 1 + j)
        k = spring(t - t0, 12)
        x0 = 70 + 390 * j
        on = t0 <= t < at(x, 2 + j) or (j == 2 and t >= t0)
        edge = AMBER if on else (70, 86, 78)
        c.rrect(x0, 130 + 30 * (1 - k), x0 + 360, 520 + 30 * (1 - k), 22, (10, 14, 12, 240), edge, 3, a=max(0.25, k)
                if t > 0.4 else 0)
        c.text(x0 + 180, 200, n_, 70, AMBER if on else MUTE, 400, a=max(0.25, k) if t > 0.4 else 0, family=NUM,
               shadow=False)
        if k <= 0:
            continue
        # tiny drawn icons
        cx, cy = x0 + 180, 300
        if ic == 'calendar':
            c.rrect(cx - 40, cy - 34, cx + 40, cy + 36, 8, None, WHITE, 3, a=k)
            c.line([(cx - 40, cy - 14), (cx + 40, cy - 14)], WHITE, 3, a=k)
            for r_ in range(2):
                for cc in range(3):
                    c.rrect(cx - 30 + cc * 22, cy - 4 + r_ * 18, cx - 16 + cc * 22, cy + 8 + r_ * 18, 2, AMBER, a=k)
        elif ic == 'pie':
            c.circle(cx, cy, 38, SKY_C, a=k)
            c.d.pieslice([(cx - 38) * c.k, (cy - 38) * c.k, (cx + 38) * c.k, (cy + 38) * c.k], -90, 140,
                         fill=c._c(AMBER, k))
        else:
            c.rrect(cx - 46, cy - 30, cx + 46, cy + 32, 6, PAPER, a=k)
            c.rrect(cx - 38, cy - 22, cx + 38, cy - 8, 3, INK, a=k)
            for r_ in range(3):
                c.line([(cx - 38, cy + 4 + r_ * 9), (cx + 38, cy + 4 + r_ * 9)], (150, 146, 136), 2, a=k)
        words = q.split()
        mid = (len(words) + 1) // 2
        rise(c, x0 + 180, 396, ' '.join(words[:mid]), 20, WHITE, t, t0 + 0.2, fam=NUM, wt=400)
        rise(c, x0 + 180, 426, ' '.join(words[mid:]), 20, WHITE, t, t0 + 0.3, fam=NUM, wt=400)
        rise(c, x0 + 180, 476, sub, 13, MUTE, t, t0 + 0.5, wt=700)
    kp = spring(t - at(x, 4), 12)
    if kp > 0:
        chip(c, 640, 576, 'YOUR SITUATION: A LICENSED PROFESSIONAL CAN HELP', TAPE, kp, 15)


SKY_C = (88, 160, 255)


def s_recap(c, x):
    t = x.t
    hud(c, t, 0.0)
    rise(c, 640, 62, 'THE THREE NUMBERS', 40, WHITE, t, 0.05, fam=NUM, wt=400)
    cards = [(f'-{p2(BELOW)}', 'S&P BELOW ITS RECORD', f'after -{p2(LOW_PCT)} on Nov 20', AMBER, at(x, 0, 0.05)),
             (f'{min(MONTHS):.1f}-{max(MONTHS):.1f}', 'MONTHS TO HEAL', 'the 5 falls in 10 years', MINTC,
              at(x, 0, 0.55)),
             (f'+{NEED10:.1f}%', 'TO UNDO A 10% DROP', 'the way back is longer', RED, at(x, 0, 0.85))]
    for j, (big, lab, sub, col, t0) in enumerate(cards):
        k = spring(t - t0, 12)
        if k <= 0:
            continue
        x0 = 70 + 390 * j
        k = k * (1 - clamp((t - at(x, 1)) / 0.3))
        c.rrect(x0, 140 + 30 * (1 - k), x0 + 360, 470 + 30 * (1 - k), 22, (10, 14, 12, 240), col, 3, a=k)
        c.text(x0 + 180, 260, big, 66, col, 400, a=k, family=NUM, shadow=False)
        c.text(x0 + 180, 340, lab, 18, WHITE, 800, a=k, family=LAB, shadow=False)
        c.text(x0 + 180, 380, sub, 13, MUTE, 700, a=k, family=LAB, shadow=False)
    kq = spring(t - at(x, 1), 12)
    if kq > 0:
        c.rrect(240, 230, 1040, 420, 24, (10, 14, 12, 248), AMBER, 3, a=kq)
        c.text(640, 290, 'CHECK IT, OR LOOK AWAY?', 46, WHITE, 400, a=kq, family=NUM, shadow=False)
        rise(c, 640, 356, 'TELL ME IN THE COMMENTS', 20, AMBER, t, at(x, 1, 0.5), wt=900)
        penny(c, 1110, 470, 46, t, 'happy', look=(-0.7, -0.4), a=kq, wave=True)
    ks = spring(t - at(x, 2), 12)
    if ks > 0:
        chip(c, 640, 470, 'SUBSCRIBE  ·  MONEY NEWS, EXPLAINED SIMPLY', RED, ks, 18, fg=WHITE)
        rise(c, 640, 520, 'Education only, not financial advice.', 14, MUTE, t, at(x, 2, 0.5), wt=700)


# --------------------------------------------------------------- script --
SCENES = [
    dict(draw=s_hook, bg=STAGE, cam=(1.0, 1.04), lines=[
        "!Nine points from a correction.",
        f"On Wednesday, the {SPX} fell {p2(DAY)} and closed at {CLOSE:,.2f}.",
        f"Its record close was {REC:,.2f}, on October 6th. Ten percent below that is {LINE:,.2f}. That's the line "
        "people call a correction.",
        f"!So Wednesday's close sat just {GAP:.2f} points above it. Here's what that means for your money.",
        "Stick with me, and by the end you'll know what a correction really is, how often it has happened in the last ten "
        f"years, how long each one took to heal, and what it means for an ordinary {K401}. Explained simply.",
        f"Now picture Dana, a made-up nurse in Tulsa, checking her {K401} on her lunch break. If it held "
        f"{money(DANA0)} on the record day and simply tracked the index, the app now says about {money(DANA_SAY)}.",
        "!And here's the part most headlines skip. This isn't the first time. On November 20th the index already "
        "fell through that line, then bounced. Now it's back at the edge.",
    ], punch=lambda L: [0.1, L[3] + 0.3, L[6] + 0.3],
        sfx=lambda L: [(0.08, 'hit'), (0.6, 'pop'), (0.95, 'whoosh'), (L[1] + 0.1, 'whoosh'), (L[1] + 3.6, 'pop'),
                       (L[1] + 4.2, 'down'), (L[2] + 0.1, 'ding'), (L[2] + 3.0, 'whoosh'), (L[3] + 0.1, 'tick'),
                       (L[5] + 0.1, 'whoosh'), (L[5] + 4.0, 'down'), (L[6] + 0.4, 'hit'), (L[6] + 4.0, 'pop')]
        + [(L[4] + 1.0 + 1.3 * i, 'pop') for i in range(4)]),
    dict(draw=s_tape, bg=STAGE_W, chapter='The day, on the tape', lines=[
        f"Here's every trading day since that October record, drawn like a seismograph. Each spike down is a bad day "
        f"for the {SPS}.",
        f"Wednesday's {p2(DAY)} drop was the third-worst day of 2026. Only two were worse: November 5th, down "
        f"{p2(WORSE[0][1])}, and November 20th, down {p2(WORSE[1][1])}.",
        f"The Nasdaq, the index that's heavy in big tech companies, fell {p2(NQ_DAY)} the same day. It's now "
        f"{p2(NQ_BELOW)} below its own October record.",
        f"And the {VIX}, often called the fear index, which tracks how big a swing traders expect, jumped from "
        f"{VIX0:.2f} to {VIX1:.2f}.",
        "So why did it fall? Nobody can know every seller's reason, and I won't pretend to. What we know for sure is "
        "the date. It happened on the morning the November inflation report came out.",
    ], punch=lambda L: [L[1] + 0.4, L[4] + 0.2],
        sfx=lambda L: [(0.3, 'whoosh'), (0.8, 'tick'), (1.6, 'tick'), (L[1] + 0.3, 'pop'), (L[1] + 1.2, 'pop'),
                       (L[1] + 2.1, 'hit'), (L[2] + 0.1, 'whoosh'), (L[3] + 0.1, 'riser'), (L[3] + 1.8, 'ding'),
                       (L[4] + 0.1, 'hit')]),
    dict(draw=s_receipt, bg=STAGE, chapter='What came out that morning', lines=[
        "Here's what that report said, in plain numbers.",
        f"Gasoline prices fell {p2(CPI['gasoline_mm_sa'])} in a single month. Groceries, the food you buy at the "
        f"store, went up {p2(CPI['food_home_mm_sa'])}.",
        f"Put everything together and prices overall slipped {p2(CPI['all_mm_sa'])} from October, after the usual "
        f"seasonal adjustment. But compared with a year ago, prices are still {p2(CPI['all_yy_nsa'])} higher.",
        "To be clear, I can't tell you that report caused the drop. What I can tell you is what else was in the room "
        f"that day: a 30-year mortgage rate of {MORT:.2f}%, and a 10-year Treasury yield, the rate the government pays "
        f"to borrow for ten years, between {DGS['min']:.2f}% and {DGS['max']:.2f}% so far this month.",
    ], punch=lambda L: [L[1] + 0.3],
        sfx=lambda L: [(0.3, 'whoosh'), (L[1] + 0.2, 'tick'), (L[1] + 2.4, 'tick'), (L[2] + 0.3, 'tick'),
                       (L[2] + 3.5, 'tick'), (L[3] + 0.2, 'pop'), (L[3] + 4.0, 'pop'), (L[3] + 4.8, 'pop')]),
    dict(draw=s_define, bg=STAGE_W, chapter='What "correction" really means', lines=[
        "So what is a correction? It's a name, not an event. When an index closes 10% or more below its highest close "
        "ever, people call it a correction.",
        "Twenty percent down gets a scarier name: a bear market. Anything less than ten is usually just a pullback.",
        "Think of the record as the top step of a staircase you're climbing. The red line always hangs ten percent under it, and every "
        "time the market sets a new record, the line moves up with it.",
        f"Here's the sneaky math. After a 10% fall, you need an {NEED10:.1f}% rise just to get back. After a 20% "
        f"fall, you need {NEED20:.0f}%.",
        "So if you own the index, a correction always feels bigger on the way back than on the way down.",
    ], punch=lambda L: [L[3] + 0.5],
        sfx=lambda L: [(0.4, 'pop'), (0.65, 'pop'), (0.9, 'ding'), (L[0] + 2.0, 'whoosh'), (L[1] + 0.2, 'down'),
                       (L[2] + 0.2, 'pop'), (L[2] + 1.5, 'pop'), (L[3] + 0.3, 'riser'), (L[3] + 1.5, 'hit'),
                       (L[3] + 3.5, 'ding')]),
    dict(draw=s_crossed, bg=STAGE, chapter='It already crossed once', lines=[
        f"Now, the twist from the start. On November 20th, the {SPS} closed at {LOW:,.2f}. That was {p2(LOW_PCT)} below "
        "the record. Officially, a correction.",
        f"Then it bounced. By December {int(BOUNCE_D[8:])}th it was only {p2(BOUNCE_PCT)} below the record.",
        f"And on Wednesday it slid back to {p2(BELOW)} below. So this isn't a brand-new correction. It's the same fall, "
        "still not healed. The index hasn't closed above that October record since.",
        f"The Nasdaq is deeper in. On November 20th it closed {p2(NQ_LOW)} below its record. At Wednesday's close, "
        f"it's {p2(NQ_BELOW)} below.",
    ], punch=lambda L: [L[0] + 1.5, L[2] + 0.5],
        sfx=lambda L: [(0.4, 'whoosh'), (L[0] + 0.4, 'down'), (L[0] + 1.2, 'hit'), (L[1] + 0.4, 'ding'),
                       (L[2] + 0.3, 'pop'), (L[2] + 3.0, 'pop'), (L[3] + 0.2, 'whoosh')]),
    dict(draw=s_decade, bg=STAGE_W, chapter='Ten years, every 10% fall', lines=[
        "Now the part I promised. FRED, the St. Louis Fed's free data library, keeps ten years of daily closes for "
        "this index, back to December 2016. I went through every single one.",
        f"In that time, the {SPS} fell ten percent or more from a record {len(DONE)} times, and fully came back every "
        f"time. The one we're in now is number {len(EPS)}, and it's still open.",
        f"Early 2018, it fell {abs(DEPTHS[0]):.1f}%. Late 2018, {abs(DEPTHS[1]):.1f}%, a hair short of a bear market. "
        f"2020, the pandemic: {abs(DEPTHS[2]):.1f}%. 2022: {abs(DEPTHS[3]):.1f}%. And spring 2025: "
        f"{abs(DEPTHS[4]):.1f}%.",
        "Two of those five kept falling past 20% and became bear markets. Three stopped before that.",
        f"So {len(EPS)} in ten years, counting this one. A correction isn't a rare disaster. It's something the "
        "market has done more than once every two years.",
    ], punch=lambda L: [L[4] + 0.3],
        sfx=lambda L: [(0.3, 'whoosh'), (0.6, 'tick'), (L[1] + 0.2, 'pop'), (L[1] + 2.8, 'down')]
        + [(L[2] + 0.2 + i * 1.8, 'hit') for i in range(5)] + [(L[3] + 0.2, 'pop'), (L[3] + 1.6, 'pop'),
                                                                (L[4] + 0.2, 'ding')]),
    dict(draw=s_heal, bg=STAGE, chapter='How long to heal', lines=[
        "But the question you're probably asking is: how long until it comes back?",
        "Measured from the old record to the first close above it again: " + ', '.join(
            f'{m:.1f} months' for m in MONTHS[:-1]) + f", and {MONTHS[-1]:.1f} months.",
        "So four of the five came back in about seven months or less. One, the 2022 fall, took just over two years.",
        f"Even the deepest drop, the 2020 crash, closed back at its old record in {MONTHS[2]:.1f} months.",
        "Here's what that does not mean. It doesn't put this one on any schedule. Five examples is a small sample, and "
        "the past isn't a promise. If you want the next one of these the week the market moves, subscribe.",
    ], punch=lambda L: [L[2] + 0.4],
        sfx=lambda L: [(0.3, 'whoosh')] + [(L[1] + 0.3 + i * 1.6, 'pop') for i in range(5)]
        + [(L[2] + 0.3, 'ding'), (L[2] + 3.5, 'down'), (L[3] + 0.3, 'pop'), (L[4] + 0.2, 'hit')]),
    dict(draw=s_coins, bg=STAGE_W, chapter='What it means for a 401(k)', lines=[
        "So what does all of this mean for an ordinary retirement account, the kind you get through work? Let's go back "
        "to Dana.",
        f"Her made-up {money(DANA0)}, if it followed the index exactly, is worth about {money(DANA_SAY)} on paper. "
        "Ten of her hundred coins have gone dim.",
        "But look at what didn't change. She owns the same number of shares as before. Each one is just priced lower "
        "today. A paper loss only becomes a real one if shares are sold at the lower price. That's not advice, it's "
        "arithmetic.",
        "And if Dana is still working, her next paycheck contribution buys at Wednesday's price. If you're still "
        f"contributing too, every dollar you put in buys about {MORE_SHARES:.0f}% more of the index than it did at the "
        "October record.",
        "One more thing. Most real 401(k) accounts hold more than this one index: bonds, other funds, cash. So your "
        "own drop could be smaller or bigger. Your statement has the real number.",
    ], punch=lambda L: [L[1] + 1.0, L[3] + 2.0],
        sfx=lambda L: [(0.4 + 0.012 * i * 10, 'tick') for i in range(10)]
        + [(L[1] + 0.3, 'pop'), (L[1] + 4.0, 'down'), (L[2] + 0.2, 'ding'), (L[3] + 0.2, 'whoosh'),
           (L[3] + 2.0, 'ding'), (L[4] + 0.3, 'pop')]),
    dict(draw=s_questions, bg=STAGE, chapter='Three questions to think with', lines=[
        "When the line gets crossed, here are three questions people often ask themselves. Not instructions. Just a "
        "checklist to think with.",
        "One. How soon will I actually spend this money? Money for next year and money for thirty years from now are doing "
        "two very different jobs.",
        "Two. Does my mix still match my plan? When stocks fall, the share of your account that's in stocks shrinks, "
        "even if you did nothing.",
        "Three. Am I reacting to a headline, or to a change in my own life? A scary day on the news is not the same "
        "thing as a new goal.",
        "And for your own situation, a licensed financial professional can help you weigh it.",
    ], sfx=lambda L: [(0.3, 'whoosh'), (L[1] + 0.1, 'pop'), (L[2] + 0.1, 'pop'), (L[3] + 0.1, 'pop'),
                      (L[4] + 0.2, 'ding')]),
    dict(draw=s_recap, bg=STAGE_W, chapter='Recap', tail=1.4, lines=[
        f"Quick recap. The {SPS} is {p2(BELOW)} below its record, after touching {p2(LOW_PCT)} on November 20th. In the "
        f"last ten years, five falls like this healed in {min(MONTHS):.1f} to {max(MONTHS):.1f} months. And a 10% drop "
        f"needs an {NEED10:.1f}% gain to undo.",
        f"!Now I want to hear from you. When the market drops like this, do you open your retirement account and "
        "check, or do you look away? Tell me in the comments.",
        "Hit subscribe so the next big market day lands on your home screen. And remember, this video is education "
        "only, not financial advice.",
    ], punch=lambda L: [L[1] + 0.3],
        sfx=lambda L: [(L[0] + 0.1, 'pop'), (L[0] + 3.5, 'pop'), (L[0] + 7.0, 'pop'), (L[1] + 0.2, 'hit'),
                       (L[2] + 0.3, 'ding')]),
]
SHORTS = {}


def check_numbers():
    script = ' '.join(l for sc in SCENES for l in sc['lines'])
    words = len(script.split())
    for sid, s_ in D['sources'].items():
        assert s_['url'].startswith('https://fred.stlouisfed.org/graph/fredgraph.csv?id=' + sid), sid
    assert D['day'] == '2026-12-10' and D['fetched'][:10] >= '2026-12-11'
    assert (PREV, CLOSE, DAY) == (7258.07, 7046.57, -2.91) and abs((CLOSE / PREV - 1) * 100 - DAY) < 0.005
    assert (REC, REC_D, BELOW) == (7818.93, '2026-10-06', -9.88)
    assert LINE == 7037.04 and GAP == 9.53 and S['correction_line'] == LINE
    assert (LOW, LOW_PCT) == (6910.39, -11.62)
    assert (BOUNCE_D, BOUNCE, BOUNCE_PCT) == ('2026-12-03', 7405.98, -5.28)
    assert [d for d, _ in WORSE] == ['2026-11-05', '2026-11-20'] and [p for _, p in WORSE] == [-4.36, -3.70]
    assert sorted(DAILY, key=lambda r: r[1])[2][0] == '2026-12-10'          # third-worst since the record
    assert (NQ_DAY, NQ_BELOW, NQ_LOW) == (-3.03, -15.45, -18.05) and NQ['record_date'] == '2026-10-06'
    assert (VIX0, VIX1) == (20.73, 26.23)
    assert (DGS['min'], DGS['max'], MORT) == (4.92, 5.08, 7.23)
    assert (CPI['all_mm_sa'], CPI['all_yy_nsa'], CPI['gasoline_mm_sa'], CPI['food_home_mm_sa']) == (-0.08, 3.7, -8.6,
                                                                                                    0.65)
    assert round(DANA1) == 90122 and DANA_SAY == 90100 and round(MORE_SHARES) == 11
    assert round(NEED10, 1) == 11.1 and round(NEED20, 6) == 25
    assert SERIES_START == '2016-12-12' and len(DONE) == 5 and len(EPS) == 6
    assert OPEN[0]['record_date'] == REC_D and OPEN[0]['crossed_10'] == '2026-11-20'
    assert MONTHS == [6.9, 7.1, 5.9, 24.5, 4.2] and DEPTHS == [-10.2, -19.8, -33.9, -25.4, -18.9]
    assert sum(e['bear_20'] for e in DONE) == 2 and sum(m <= 7.1 for m in MONTHS) == 4
    assert max(DEPTHS, key=abs) == DEPTHS[2] and min(MONTHS) == 4.2 and max(MONTHS) == 24.5
    assert len(EPS) / 10 > 0.5                                             # "more than once every two years"
    assert 100 - round(100 * CLOSE / REC) == 10                            # ten of a hundred coins dim
    for s_ in ('not financial advice', 'made-up', 'licensed financial', 'by the end you', 'in the comments',
               'subscribe', 'November inflation report', "can't tell you that report caused"):
        assert s_ in script, s_
    assert script.count('not financial advice') == 1
    assert len(SCENES[0]['lines'][0].split()) < 8
    for banned in ('because of the', 'caused by', 'will recover', 'will come back', 'you should', 'guarantee',
                   'crash is coming', 'buy the dip'):
        assert banned not in script.lower(), banned
    you = sum(script.lower().split().count(w) for w in ('you', 'your', "you're", "you'll"))
    print(f'numbers check: OK  ({words} words, {len(script)} chars, you/your {you / words * 100:.1f} per 100)  '
          f'close {CLOSE} line {LINE} gap {GAP}  below {BELOW}%  low {LOW_PCT}%  bounce {BOUNCE_D} {BOUNCE_PCT}%  '
          f'months {MONTHS}')


def plan_report():
    plan, _ = narrate(SCENES, BUILD)
    clock, rows = 0.0, []
    for i, (dur, *_r) in enumerate(plan):
        rows.append((clock, dur, SCENES[i].get('chapter', '')))
        clock += dur - (0.4 if i < len(plan) - 1 else 0)
    for a, dur, ch in rows:
        print(f'  {fmt_time(a):>6}  {dur:6.1f}s  {ch}')
    print(f'TOTAL {clock:.1f}s = {clock / 60:.2f} min')
    json.dump([(p[0], p[1], p[2]) for p in plan], open(os.path.join(BUILD, 'plan.json'), 'w'))
    return plan


def stills():
    """Contact sheet timed to the voiced plan (or ~2.7 words/s before narration)."""
    from PIL import Image, ImageDraw
    pj = os.path.join(BUILD, 'plan.json')
    plan = json.load(open(pj)) if os.path.exists(pj) else None
    folder = os.path.join(BUILD, 'stills')
    os.makedirs(folder, exist_ok=True)
    only = [int(a) for a in sys.argv[sys.argv.index('--only') + 1].split(',')] if '--only' in sys.argv else None
    tiles = []
    for i, sc in enumerate(SCENES):
        if only is not None and i not in only:
            continue
        if plan:
            dur, starts, ends = plan[i]
        else:
            starts, ends, tt = [], [], 0.55
            for ln in sc['lines']:
                d = len(ln.split()) / 2.7
                starts.append(tt)
                ends.append(tt + d)
                tt += d + 0.4
            dur = ends[-1] + 0.6
        ts = [min(dur - 0.05, e - 0.1) for e in ends] + [min(dur - 0.05, (s + e) / 2) for s, e in zip(starts, ends)]
        if i == 0:
            ts += [round(k * 1.0, 1) for k in range(1, int(min(dur, 16)) + 1)]
        for tt in sorted(set(ts)):
            img = compose(dict(sc, captions=False), tt, starts, ends, dur, None, [], 'long')
            tiles.append((i, tt, img.resize((480, 270))))
    cols = 6
    rows_ = (len(tiles) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 484, rows_ * 290), (40, 40, 40))
    d = ImageDraw.Draw(sheet)
    for j, (i, tt, img) in enumerate(tiles):
        x, y = (j % cols) * 484, (j // cols) * 290
        sheet.paste(img, (x + 2, y + 2))
        d.text((x + 6, y + 274), f's{i} t={tt:.1f}', fill=(255, 255, 0))
    path = os.path.join(folder, 'sheet.jpg')
    sheet.save(path, quality=85)
    print('contact sheet', path, len(tiles), 'tiles')


if __name__ == '__main__':
    check_numbers()
    os.makedirs(BUILD, exist_ok=True)
    if '--check' in sys.argv:
        sys.exit()
    if '--plan' in sys.argv:
        plan_report()
        sys.exit()
    if '--stills' in sys.argv:
        stills()
        sys.exit()
    only = [int(a) for a in sys.argv[sys.argv.index('--only') + 1].split(',')] if '--only' in sys.argv else None
    out_mp4 = os.environ.get('EP_OUT', os.path.join(OUT, f'{SLUG}.mp4'))
    total, chapters = build(SCENES, out_mp4, BUILD, only=only, srt_path=os.path.join(OUT, f'{SLUG}.en.srt'))
    with open(os.path.join(OUT, 'ep17_chapters.txt'), 'w') as f:
        for a, name in chapters:
            f.write(f'{fmt_time(a)} {name}\n')
    print(f'total {total / 60:.2f} min')
