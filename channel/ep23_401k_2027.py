"""Episode 23: Your 401(k) in 2027? What 98 Years Say  (calm year-ahead history explainer, Mon Dec 21 2026)

Angle: nobody knows what 2027 will do, so we don't guess. We drop all 98 calendar years of the S&P 500 (1928-2025) into a
museum Galton board, one ball per year, and read what "normal" looks like: how often a year goes up, how rare the average
year is, how bad a bad year gets, the drop that hides inside almost every year (2025, and 2026 itself), then follow one
made-up saver with a real index path who kept adding $500 a month straight through 2008, and stretch the window from 1 to
20 years. Ends with what history can and cannot say about 2027. Education only: no forecast, no advice.

What this video does better than the last one (ep22 card money, 12:03, 1,914 words):
1. The strongest device opens the video AND chapter 1: the Year Board (a museum Galton board) is already full at frame 0
   (payoff picture), then empties and refills ball by ball, 1928 -> 2025, with a running year counter and tally, so the
   first 90 s are one continuous, physical reveal instead of a diagram that builds slowly.
2. A promised midpoint re-hook that is a real twist from real data: "the drop inside the year" (2025 fell 18.9% and still
   ended +16.4%; 2026 fell 11.6% from its record and is still up) hands off to one real 2008 account whose scariest months
   bought twice the shares ($500 in March 2009 -> $7,171 vs $3,575 for $500 at the start of 2008).
3. First light-background look since ep16 after four dark sets in a row (museum exhibit hall: ivory plaster, ceiling track
   lamps stepping on the 0.5 s beat, walnut floor) with a new type pairing (Fraunces + Manrope), and every chapter on a
   different device (board, die, histogram, plaque wall, tile wall, daily-path line, account line, window slider, placards).

    python3 channel/ep23_401k_2027.py [--check] [--plan] [--pace] [--stills] [--only 3,5]

CREATIVE BRIEF
<inputs>    channel/data/ep23_numbers.json from channel/fetch_ep23.py (Yahoo ^GSPC calendar closes 1927-2025, Yahoo ^SP500TR
            daily total return 1988 -> Nov 23 2026, saved FRED SP500 closes to Dec 10 2026 checked against Yahoo). 66 up /
            31 down / 1 flat (1947, 15.30 -> 15.30); since 1950 56 of 76; median +11.6%, mean +8.1%, only 6 years within 2
            pts of the mean; >+20% 28 years; < -20% 6 years (1930 1931 1937 1974 2002 2008); worst 1931 -47.1%, 2008 -38.5%,
            best 1954 +45.0%; after up 43/65 up, after down 22/31; down streaks 1929-32, 1939-41, 1973-74, 2000-02; median
            in-year dip 13.1%, 62 years with a 10%+ dip, 31 of 66 up years; 2025 -18.9% (Feb 19 -> Apr 8) and +16.4%;
            2026 record Oct 6 7,818.93, -11.6% on Nov 20, +2.9% YTD Dec 10; windows 1y 66/98, 5y 72/94, 10y 77/89, 15y
            81/84, 20y 76/79 (worst 1929-48 -37.6%); total return 30 of 37 up since 1989, +2.3 pts/yr; Maya: $10,000 Jan 2
            2008 + $500/month -> $10,554 vs $15,500 (end 2008), $9,214 vs $17,000 (Mar 9 2009), back above Mar 11 2010,
            $559,226 vs $123,000 (Nov 23 2026); $500 Mar 2009 -> $7,171 vs $500 Jan 2008 -> $3,575 (2.0x shares).
<direction> Family: Coins as Data (main: real data as countable objects, 1 ball = 1 year) on a NEW "museum exhibit hall" look
            (base STYLE=paper, own backgrounds): ivory plaster wall #F4EEE2 -> #E4D9C4, dado rail, ceiling track with 12
            lamp heads that step on the 0.5 s beat and throw soft cones, walnut floor band from y=600. Up teal #16966E,
            down brick #D64838, flat gray, ochre #D6A028 highlights, ink #1E222E, navy panels #24344F. Fonts: Fraunces
            (headings, numbers) + Manrope (labels): new pairing. Governing rule: every year is one ball and keeps its color
            everywhere (board, die, tiles, histogram); exhibit text lives on cream museum placards with brass pins.
            Anchor: Penny as the museum docent (navy cap + lanyard badge + pointer) riding a corner, plus the tally plaque
            (66 UP / 31 DOWN / 1 FLAT) top right from chapter 1 on. Devices: Year Board (Galton board, hook + ch1, strongest),
            Two-in-Three Die (ch2), Average histogram (ch3), Plaque Wall of the six big losses (ch4), Tile Wall 1928-2025
            with streak brackets (ch5), Daily Path 2025 + 2026 with dip ruler (midpoint re-hook), Maya's Account line +
            deposit staircase + share jars (ch8-9), Window Slider bars 1/5/10/15/20 years (ch10), Can / Can't placards (ch11).
            BANNED: purple/neon tech gradients, rockets, lens flares, particle spam, constant shake, plain crossfades,
            bouncy UI easing, fake HUD numbers, text over text, holds > 1 s without motion, made-up numbers (Maya is made up
            and said so; every amount is sourced), real people, logos, fund or brand names, "you should", any forecast.
<structure> 0:00 payoff picture (full board, 66/31/1 tally, promise chips, NO PREDICTIONS placard, 2008 ball glows) |
            98 years, one board (refill 1928->2025, buckets, count, 1947 gray ball, 2 in 3, since 1950) | The die (4 green /
            2 red faces; after up 43/65 vs after down 22/31; subscribe) | The average year (histogram, mean 8.1 vs median
            11.6, 6 near-mean balls, 24 in the busiest bucket, 28 above +20%) | How bad is a bad year (11 / 14 / 6, plaque
            wall, 1931, 2008, 1954, 1 in 16) | Streaks (tile wall, 4 brackets, 2022 -> 2023/24) | MIDPOINT: the drop
            inside the year (2025 path, 13.1% median dip, 62 and 31 of 66; 2026 path) | Maya through 2008 (account line,
            jars, back above 2010, $559k vs $123k) | Stretch the window (bars, dividends, worst 20-year) | What history can
            and can't say about 2027 | Recap + comment question + subscribe + disclaimer
<build>     PIL scenes via engine.build; critically damped springs; balls fall through pegs on deterministic zigzags; count-ups
            that settle hard; motion built into the set (lamp heads step on the beat); slow push on every scene.
<gotchas>   caption band from ~620: content above y=600. Corner Penny hop window >= 0.3 of the 2.5 s cycle (pace sampler).
            "401(k)" only inside long lines (short lines failed Whisper). Whisper writes money as digits: check low-coverage
            money lines by ear, don't re-voice. Promise = hook line 3. No "+" signs in spoken text. sfx kinds only: pop,
            ding, whoosh, down, tick, hit, riser. Budget capped with ELEVENLABS_CHAR_BUDGET.
<start>     --check -> --plan (voice) -> --pace -> --stills contact sheet -> critique -> fix -> full render (RESUME=1 safe)
"""
import csv
import json
import math
import os
import sys

os.environ.setdefault('STYLE', 'paper')
os.environ.setdefault('EL_SPEED', '1.0')
os.environ.setdefault('EL_MAXPAUSE', '0.45')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wk2_art import fmt_time  # noqa: E402
from engine import (build, narrate, compose, font, clamp, lerp, mix, penny, pace_report)  # noqa: E402

TITLE = "Your 401(k) in 2027? What 98 Years Say"
SLUG = 'ep23_401k_2027'
OUT = os.path.join(HERE, 'out')
BUILD = os.environ.get('EP_BUILD', os.path.join(HERE, 'build', SLUG))

# ------------------------------------------------------------------ data --
D = json.load(open(os.path.join(HERE, 'data', 'ep23_numbers.json')))
RET = {int(y): v for y, v in D['years'].items()}
YEARS = sorted(RET)
DIP = {int(y): v for y, v in D['dip'].items()}
K4 = D['k401']
HOLD = {int(n): h for n, h in D['hold'].items()}
UP, DOWN, NY = D['up'], D['down'], D['n_years']
MEAN, MED = D['mean'], D['median']
YTD = D['ytd2026']['latest']          # ['2026-12-10', close, pct]
DCA = D['dca']


def bucket(r):
    return int((r // 10) * 10)


BUCKETS = list(range(-50, 50, 10))
SLOT = {}                              # year -> (bucket, index inside the bucket, in year order)
_cnt = {b: 0 for b in BUCKETS}
for _y in YEARS:
    _b = bucket(RET[_y])
    SLOT[_y] = (_b, _cnt[_b])
    _cnt[_b] += 1
BCOUNT = _cnt
LAST10 = sum(RET[y] > 0 for y in range(2016, 2026))


def daily(path, col, y0, y1):
    rows = []
    for r in csv.DictReader(open(os.path.join(HERE, 'data', *path))):
        v = r[col]
        d = r.get('date') or r.get('observation_date')
        if v not in ('', '.') and y0 <= d <= y1:
            rows.append((d, float(v)))
    return rows


P25 = daily(('GSPC_max.csv',), 'close', '2024-12-31', '2025-12-31')
P26 = daily(('ep17_raw', 'SP500.csv'), 'SP500', '2025-12-31', '2026-12-31')
MPATH = K4['monthly_path']             # [date, balance, put in] on each deposit day + the last day


def year_frac(d):
    return int(d[:4]) + (int(d[5:7]) - 1) / 12 + (int(d[8:10]) - 1) / 365


def usd(v, d=0):
    return f'${v:,.{d}f}'


# ------------------------------------------------------------ palette --
WALL = ((244, 238, 226), (228, 217, 196))
WALL2 = ((240, 233, 219), (222, 210, 186))
UPC, DNC, FLC = (22, 150, 110), (214, 72, 56), (150, 146, 140)
OCHRE = (214, 160, 40)
INK = (30, 34, 46)
NAVY = (36, 52, 79)
CREAM = (252, 248, 238)
MUTE = (118, 108, 94)
WOOD, WOOD_D, WOOD_L = (150, 98, 56), (92, 58, 32), (196, 142, 92)
BRASS = (190, 150, 70)
HEAD, LBL = 'Fraunces', 'Manrope'


def ycol(y):
    r = RET[y]
    return UPC if r > 0 else DNC if r < 0 else FLC


# ------------------------------------------------------------ motion helpers --
def sp(u, w=14.0):
    """Critically damped rise toward 1; larger w means a snappier landing."""
    return 0.0 if u <= 0 else 1 - (1 + w * u) * math.exp(-w * u)


def at(x, i, f=0.0):
    """Start time of line i (f = fraction of the way to its end); far future if the scene has fewer lines."""
    if i >= len(x.L):
        return 1e9
    return x.L[i] + f * (x.E[i] - x.L[i])


def out(t, t1, d=0.22):
    return 1.0 if t < t1 else clamp(1 - (t - t1) / d)


def ramp(t, t0, a, b, d=1.2):
    u = clamp((t - t0) / d)
    return lerp(a, b, 1 - (1 - u) ** 3)


def say_txt(c, x, y, s, size, col, t, t0, fam=LBL, wt=700, anchor='mm', t1=None, w=14):
    """Text rises 14 px through a mask line, leaves fast after t1."""
    k = sp(t - t0, w) * (out(t, t1) if t1 is not None else 1)
    if k > 0.003:
        c.text(x, y + 14 * (1 - min(1, k)), s, size, col, wt, anchor, a=clamp(k), family=fam, shadow=False)
    return k


def title(c, t, s, t0=0.15, y=86, size=40, t1=None, x=640):
    say_txt(c, x, y, s, size, INK, t, t0, fam=HEAD, wt=800, t1=t1)


def chip(c, x, y, s, bg, k, size=16, fg=CREAM):
    if k <= 0.01:
        return
    s_ = 0.88 + 0.12 * clamp(k)
    w = font(int(size * s_), 800, LBL, 1).getlength(s) + 30
    c.rrect(x - w / 2, y - size * s_, x + w / 2, y + size * s_, size * s_, bg, a=clamp(k))
    c.text(x, y + 1, s, int(size * s_), fg, 800, a=clamp(k), family=LBL, shadow=False)


def placard(c, x, y, w, h, k, head=None, body=(), hcol=INK, size=18):
    """Cream museum placard with brass pins; drops 18 px into place."""
    if k <= 0.01:
        return
    yy = y - 18 * (1 - clamp(k))
    c.rrect(x - w / 2 + 4, yy - h / 2 + 6, x + w / 2 + 4, yy + h / 2 + 6, 6, (0, 0, 0, 40), a=k)
    c.rrect(x - w / 2, yy - h / 2, x + w / 2, yy + h / 2, 6, CREAM, (190, 176, 150), 2, a=k)
    for px_ in (x - w / 2 + 12, x + w / 2 - 12):
        c.circle(px_, yy - h / 2 + 12, 3.5, BRASS, (120, 90, 40), 1, a=k)
    ty = yy - h / 2 + 34
    if head:
        c.text(x, ty, head, size + 8, hcol, 800, a=k, family=HEAD, shadow=False)
        ty += size + 18
    for line in body:
        c.text(x, ty, line, size, INK, 600, a=k, family=LBL, shadow=False)
        ty += size + 9


def big(c, x, y, label, val, col, k, size=70, lab=MUTE):
    if k <= 0.01:
        return
    c.text(x, y - size * 0.72, label, 15, lab, 800, a=k, family=LBL, shadow=False)
    c.text(x, y + 6 * (1 - k), val, size, col, 900, a=k, family=HEAD, shadow=False)


def src(c, t, s, t0=0.6):
    c.text(1256, 590, s, 11, MUTE, 600, 'rm', a=0.95 * sp(t - t0, 10), family=LBL, shadow=False)


# ------------------------------------------------------------ the exhibit hall --
def hall(c, t, floor=True):
    """Ivory plaster wall, dado rail, a ceiling track whose 12 lamp heads step on the 0.5 s beat and throw soft cones,
    walnut floor. The set itself changes on every beat."""
    beat = int(t * 2)
    c.rrect(0, 0, 1280, 30, 0, NAVY)
    c.line([(0, 30), (1280, 30)], (20, 30, 48), 3)
    for i in range(12):
        x = 53 + i * 107
        on = (beat + i * 5) % 6 < 2
        if on:
            c.poly([(x - 10, 38), (x + 10, 38), (x + 120, 600), (x - 120, 600)], (255, 236, 190, 34))
        c.rrect(x - 11, 26, x + 11, 42, 5, (60, 66, 84), (20, 24, 34), 1.5)
        c.circle(x, 42, 5, (255, 214, 120) if on else (120, 112, 96))
    c.line([(0, 468), (1280, 468)], (206, 192, 166), 3)       # dado rail
    c.line([(0, 472), (1280, 472)], (255, 255, 255, 90), 1)
    sw = ((t % 8.0) / 8.0) * 1900 - 300                       # slow light sweep across the plaster
    c.poly([(sw - 50, 30), (sw + 40, 30), (sw + 140, 600), (sw + 50, 600)], (255, 255, 255, 30))
    if floor:
        c.rrect(0, 600, 1280, 720, 0, (74, 48, 30))
        for j in range(9):
            c.line([(j * 160 + (40 if j % 2 else 0), 600), (j * 160 + (40 if j % 2 else 0) - 30, 720)],
                   (58, 36, 22), 2)
        c.line([(0, 600), (1280, 600)], (40, 26, 16), 4)


def docent(c, x, y, r, t, mood='happy', look=(0, 0), a=1.0, wave=False, point=None):
    """Penny as the museum docent: navy cap, lanyard badge, a thin pointer."""
    penny(c, x, y, r, t, mood, look=look, a=a, wave=wave)
    by = y - abs(math.sin(t * 3.2)) * r * 0.06
    c.poly([(x - r * 0.72, by - r * 0.62), (x + r * 0.72, by - r * 0.62), (x + r * 0.62, by - r * 1.02),
            (x - r * 0.62, by - r * 1.02)], NAVY, (16, 24, 40), 1.5, a=a)
    c.rrect(x - r * 0.1, by - r * 0.72, x + r * 1.05, by - r * 0.6, 2, (16, 24, 40), a=a)
    c.line([(x - r * 0.45, by + r * 0.45), (x, by + r * 0.95), (x + r * 0.45, by + r * 0.45)], DNC, max(1.5, r * 0.06),
           a=a)
    c.rrect(x - r * 0.2, by + r * 0.88, x + r * 0.2, by + r * 1.16, 2, CREAM, NAVY, 1.2, a=a)
    if point:
        c.line([(x + r * 1.2, by + r * 0.1), point], WOOD_D, max(2, r * 0.08), a=a)
        c.circle(*point, max(2, r * 0.1), OCHRE, a=a)


def rider(c, t, x=78, y=548, mood='happy', look=None, a=1.0, point=None):
    """Corner docent: hops on a 2.5 s cycle, hop window 35% so the pace sampler sees it; gaze changes per hop."""
    ph = (t % 2.5) / 2.5
    hop = 18 * math.sin(math.pi * clamp(ph / 0.35)) if ph < 0.35 else 0
    looks = [(0.7, -0.3), (0.9, 0.1), (0.2, -0.8), (-0.5, -0.3)]
    docent(c, x, y - hop, 28, t, mood, look=look or looks[int(t / 2.5) % 4], a=a, point=point)


def tally(c, t, n_up=UP, n_dn=DOWN, n_fl=1, enter=0.3, a=1.0):
    """Persistent anchor: the tally plaque top right."""
    k = sp(t - enter, 12) * a
    if k <= 0.01:
        return
    x0, y0 = 1040, 54
    yy = -10 * (1 - k)
    c.rrect(x0, y0 + yy, 1262, y0 + 62 + yy, 6, CREAM, (190, 176, 150), 2, a=k)
    c.text(x0 + 12, y0 + 13 + yy, '98 YEARS, 1928-2025', 10, MUTE, 800, 'lm', a=k, family=LBL, shadow=False)
    for i, (n, s, col) in enumerate(((n_up, 'UP', UPC), (n_dn, 'DOWN', DNC), (n_fl, 'FLAT', FLC))):
        x = x0 + 40 + i * 72
        c.text(x, y0 + 36 + yy, f'{n:.0f}', 22, col, 900, a=k, family=HEAD, shadow=False)
        c.text(x, y0 + 53 + yy, s, 9, MUTE, 800, a=k, family=LBL, shadow=False)


def ball(c, x, y, r, col, a=1.0, label=None, glow=0.0):
    if a <= 0.01:
        return
    if glow > 0.01:
        c.circle(x, y, r * 2.4, (255, 214, 120, 90), a=a * glow)
    c.circle(x, y, r, col, mix(col, INK, 0.45), max(1, r * 0.14), a=a)
    c.circle(x - r * 0.35, y - r * 0.35, r * 0.28, (255, 255, 255, 140), a=a)
    if label:
        c.text(x, y + 1, label, max(7, int(r * 0.78)), CREAM, 800, a=a, family=LBL, shadow=False)


# ------------------------------------------------------------ the Year Board (Galton board) --
BX0, BW = 340, 60          # board x of the first bucket, bucket width
BIN_TOP, BIN_BOT = 392, 560
PEG_Y0, PEG_ROWS, PEG_DY = 140, 11, 22
BR = 8.6                   # ball radius


def bin_x(b):
    return BX0 + (BUCKETS.index(b) + 0.5) * BW


def slot_xy(y):
    b, j = SLOT[y]
    return bin_x(b) + (j % 3 - 1) * 18.5, BIN_BOT - 10 - (j // 3) * 17.5


def drop_xy(y, u):
    """Ball position at fraction u of its fall: funnel -> zigzag through the pegs -> its slot."""
    sx, sy = slot_xy(y)
    if u <= 0:
        return 640, 104
    if u >= 1:
        return sx, sy
    pu = clamp(u / 0.72)
    row = pu * PEG_ROWS
    i = int(row)
    seed = (y * 7919) % 97
    zig = 11 if ((seed >> (i % 6)) & 1) else -11
    fr = row - i
    x = lerp(640, bin_x(SLOT[y][0]), pu) + zig * math.sin(math.pi * fr) * (1 - pu)
    yy = lerp(116, PEG_Y0 + PEG_ROWS * PEG_DY, pu) - 6 * math.sin(math.pi * fr)
    if u > 0.72:
        v = (u - 0.72) / 0.28
        x = lerp(x, sx, v)
        yy = lerp(PEG_Y0 + PEG_ROWS * PEG_DY, sy, v * v)
    return x, yy


def board(c, t, a=1.0, shown=None, falling=(), glow=None, dim=None, labels=False, bucket_labels=1.0):
    """The wooden Year Board. shown = years resting in their slots; falling = [(year, u)]; glow = {year: 0..1}."""
    if a <= 0.01:
        return
    c.rrect(BX0 - 34, 96, BX0 + 10 * BW + 34, 586, 14, (0, 0, 0, 34), a=a)
    c.rrect(BX0 - 40, 88, BX0 + 10 * BW + 40, 580, 14, WOOD, WOOD_D, 4, a=a)
    c.rrect(BX0 - 22, 104, BX0 + 10 * BW + 22, 566, 8, (246, 240, 228), WOOD_D, 2, a=a)
    c.poly([(600, 104), (680, 104), (652, 124), (628, 124)], WOOD_L, WOOD_D, 1.5, a=a)   # funnel
    for r in range(PEG_ROWS):
        y = PEG_Y0 + r * PEG_DY
        n = r + 3
        for j in range(n):
            x = 640 + (j - (n - 1) / 2) * 30
            if BX0 - 10 < x < BX0 + 10 * BW + 10:
                c.circle(x, y, 3.2, (150, 140, 122), a=a)
    for i, b in enumerate(BUCKETS):
        x0 = BX0 + i * BW
        tint = DNC if b < 0 else UPC
        c.rrect(x0 + 2, BIN_TOP, x0 + BW - 2, BIN_BOT + 4, 3, (*tint, 22), a=a)
        if i:
            c.line([(x0, BIN_TOP - 8), (x0, BIN_BOT + 4)], WOOD_D, 3, a=a)
        if bucket_labels > 0.01:
            lab = f'{b}' if b < 0 else f'+{b}'
            c.text(x0 + BW / 2, BIN_BOT + 16, f'{lab} to {b + 10:+d}%'.replace('+0%', '0%'), 9, MUTE, 800,
                   a=a * bucket_labels, family=LBL, shadow=False)
    c.line([(BX0 - 22, BIN_BOT + 5), (BX0 + 10 * BW + 22, BIN_BOT + 5)], WOOD_D, 3, a=a)
    yrs = YEARS if shown is None else shown
    for y in yrs:
        x, yy = slot_xy(y)
        aa = a * (0.25 if dim and y not in dim else 1)
        ball(c, x, yy, BR, ycol(y), aa, label=str(y)[2:] if labels else None,
             glow=(glow or {}).get(y, 0.0))
    for y, u in falling:
        x, yy = drop_xy(y, u)
        ball(c, x, yy, BR, ycol(y), a, label=str(y)[2:] if labels else None)


# ------------------------------------------------------------ small charts --
def axes_line(c, pts, box, xr, yr, p, col, w=4, a=1.0):
    """Polyline of (x, y) data in box (x0, y0, x1, y1), drawn on up to fraction p."""
    x0, y0, x1, y1 = box
    q = [(lerp(x0, x1, (u - xr[0]) / (xr[1] - xr[0])), lerp(y1, y0, (v - yr[0]) / (yr[1] - yr[0]))) for u, v in pts]
    n = max(2, int(len(q) * clamp(p)))
    if p > 0:
        c.line(q[:n], col, w, a=a)
    return q, q[n - 1]


def die(c, x, y, s, t, roll_t0=None, a=1.0, face_up=True):
    """The Two-in-Three Die: a cube drawn in 3/4 view; four green faces, two red. Rolling = face colors cycle."""
    if a <= 0.01:
        return
    cols = [UPC, UPC, DNC, UPC, DNC, UPC]
    k = 0
    if roll_t0 is not None and t > roll_t0:
        k = int(((t - roll_t0) * 6) % 6) if t < roll_t0 + 2.2 else (0 if face_up else 2)
    top, front, side = cols[k % 6], cols[(k + 1) % 6], cols[(k + 3) % 6]
    w = 110 * s
    d = 46 * s
    c.poly([(x - w / 2, y - w / 2), (x + w / 2, y - w / 2), (x + w / 2 + d, y - w / 2 - d), (x - w / 2 + d, y - w / 2 - d)],
           mix(top, (255, 255, 255), 0.25), INK, 2.5, a=a)
    c.poly([(x + w / 2, y - w / 2), (x + w / 2 + d, y - w / 2 - d), (x + w / 2 + d, y + w / 2 - d), (x + w / 2, y + w / 2)],
           mix(side, INK, 0.25), INK, 2.5, a=a)
    c.rrect(x - w / 2, y - w / 2, x + w / 2, y + w / 2, 10 * s, front, INK, 2.5, a=a)
    pips = [(0, 0)] if k % 3 == 0 else [(-1, -1), (1, 1)] if k % 3 == 1 else [(-1, -1), (0, 0), (1, 1)]
    for px_, py_ in pips:
        c.circle(x + px_ * w * 0.26, y + py_ * w * 0.26, 8 * s, CREAM, a=a)


# --------------------------------------------------------------- scenes --
def s_hook(c, x):
    t = x.t
    L1, L2, L3, L4 = (at(x, i) for i in range(1, 5))
    hall(c, t)
    # frame 0 is the finished picture: all 98 years on the board. Highlights change every ~2 s for the first 15 s.
    glow = {}
    if 2.2 < t < L2:
        for y in YEARS:
            if RET[y] > 0 and t < L1 + 2.5:
                glow[y] = 0.5 + 0.5 * math.sin(t * 6)
            elif RET[y] < 0 and t >= L1 + 2.5:
                glow[y] = 0.5 + 0.5 * math.sin(t * 6)
    if L4 <= t:
        glow[2008] = 0.6 + 0.4 * math.sin(t * 5)
    board(c, t, 1.0, glow=glow, labels=t > L1 + 4.6)
    tally(c, t, ramp(t, 1.0, 0, UP, 1.4), ramp(t, 1.6, 0, DOWN, 1.2), ramp(t, 2.0, 0, 1, 0.5), enter=0.7)
    say_txt(c, 640, 70, 'EVERY YEAR SINCE 1928', 30, INK, t, 0.2, fam=HEAD, wt=900, t1=L2)
    if L1 <= t < L2 + 0.3:
        k = out(t, L2 + 0.1)
        chip(c, 170, 220, 'GREEN = YEAR WENT UP', UPC, sp(t - L1 - 0.8, 13) * k, 14)
        chip(c, 170, 262, 'RED = YEAR WENT DOWN', DNC, sp(t - L1 - 2.4, 13) * k, 14)
        chip(c, 170, 304, 'ONE BALL = ONE YEAR', NAVY, sp(t - L1 - 4.0, 13) * k, 14)
    if L2 <= t < L3 + 0.2:
        k = out(t, L3)
        for j, s in enumerate(('HOW OFTEN IT GOES UP', 'HOW BAD A BAD YEAR GETS', 'IF YOU KEEP ADDING MONEY')):
            chip(c, 1110, 210 + 46 * j, s, (UPC, DNC, NAVY)[j], sp(t - L2 - 0.6 - 1.6 * j, 13) * k, 14)
    if L3 <= t < L4 + 0.2:
        placard(c, 1110, 250, 270, 120, sp(t - L3 - 0.3, 10) * out(t, L4), 'NO PREDICTIONS', ('just 98 years', 'of real data'),
                hcol=DNC, size=16)
    if t >= L4:
        x8, y8 = slot_xy(2008)
        k = sp(t - L4 - 0.5, 12)
        c.line([(x8, y8 - 12), (x8 - 60, 330), (170, 330)], OCHRE, 3, a=k)
        placard(c, 170, 370, 230, 96, k, '2008', ('one real account', 'followed through it'), hcol=DNC, size=14)
    rider(c, t, x=1180, y=548, mood='happy', a=sp(t - 0.4, 8))
    src(c, t, 'S&P 500 price index, calendar-year close to close, 1928-2025 (Yahoo Finance ^GSPC)', 1.0)


def s_board(c, x):
    t = x.t
    L = [at(x, i) for i in range(8)]
    hall(c, t)
    T0, DT = L[1] + 0.2, 0.2
    if t < T0:   # board empties: balls fade
        board(c, t, 1.0, shown=YEARS, dim=set(), bucket_labels=1.0)
        k = sp(t - 0.6, 6)
        c.rrect(BX0 - 22, BIN_TOP - 10, BX0 + 10 * BW + 22, BIN_BOT + 4, 0, (246, 240, 228), a=k)
        title(c, t, 'HOW THE BOARD IS BUILT', 0.15, y=62, size=30, t1=T0)
        placard(c, 170, 260, 250, 190, sp(t - 1.2, 10) * out(t, T0), 'ONE YEAR =',
                ('last close of the year', 'vs. last close of the', 'year before', '(prices only, for now)'), size=15)
        rider(c, t)
        return
    n = int(clamp((t - T0) / DT, 0, NY))
    shown = YEARS[:max(0, n - 4)]
    falling = []
    for y in YEARS[max(0, n - 4):min(NY, n + 1)]:
        u = (t - T0 - YEARS.index(y) * DT) / 0.85
        if u >= 1:
            shown.append(y)
        elif u > 0:
            falling.append((y, u))
    cnt_up = sum(1 for y in shown if RET[y] > 0)
    cnt_dn = sum(1 for y in shown if RET[y] < 0)
    cnt_fl = sum(1 for y in shown if RET[y] == 0)
    glow = {}
    if t > L[4]:
        glow[1947] = 0.6 + 0.4 * math.sin(t * 5)
    board(c, t, 1.0, shown=shown, falling=falling, glow=glow, labels=True,
          bucket_labels=sp(t - L[2], 8) if t < L[2] + 3 else 1.0)
    tally(c, t, cnt_up, cnt_dn, cnt_fl, enter=T0)
    cur = YEARS[min(NY - 1, max(0, n - 1))]
    kk = sp(t - T0, 10) * out(t, L[3] + 0.5)
    if kk > 0.01:
        c.text(170, 150, 'NOW DROPPING', 13, MUTE, 800, a=kk, family=LBL, shadow=False)
        c.text(170, 200, str(cur), 64, INK, 900, a=kk, family=HEAD, shadow=False)
        r = RET[cur]
        c.text(170, 250, f'{r:+.1f}%', 30, ycol(cur), 900, a=kk, family=HEAD, shadow=False)
    if L[2] <= t < L[3] + 0.4:
        k = out(t, L[3] + 0.2)
        chip(c, 170, 330, 'BUCKETS 10 POINTS WIDE', NAVY, sp(t - L[2] - 0.3, 12) * k, 13)
        c.line([(BX0 + 20, 590), (BX0 + 120, 590)], DNC, 3, a=sp(t - L[2] - 1.5, 10) * k)
        c.line([(BX0 + 10 * BW - 120, 590), (BX0 + 10 * BW - 20, 590)], UPC, 3, a=sp(t - L[2] - 2.6, 10) * k)
    if t >= L[4]:
        x7, y7 = slot_xy(1947)
        k = sp(t - L[4] - 0.4, 12) * out(t, L[5] + 0.1)
        c.line([(x7, y7 - 12), (x7 + 30, 300), (1110, 300)], FLC, 3, a=k)
        placard(c, 1110, 300, 250, 120, k, '1947', ('15.30 at the start', '15.30 at the end'), hcol=FLC, size=15)
    if t >= L[5]:
        k = sp(t - L[5] - 0.2, 12) * out(t, L[6] + 0.1)
        c.rrect(990, 180, 1230, 330, 10, CREAM, (190, 176, 150), 2, a=k)
        c.text(1110, 230, f'{UP} OF {NY}', 46, UPC, 900, a=k, family=HEAD, shadow=False)
        c.text(1110, 285, 'ABOUT 2 IN 3', 22, INK, 800, a=k, family=LBL, shadow=False)
        c.rrect(1010, 300, 1010 + 200 * UP / NY * sp(t - L[5] - 0.8, 6), 312, 4, UPC, a=k)
    if L[6] <= t < L[7] + 0.2:
        k = sp(t - L[6] - 0.3, 12) * out(t, L[7])
        s = D['since1950']
        c.rrect(990, 180, 1230, 330, 10, CREAM, (190, 176, 150), 2, a=k)
        c.text(1110, 214, 'SINCE 1950', 16, MUTE, 800, a=k, family=LBL, shadow=False)
        c.text(1110, 262, f"{s['up']} OF {s['years']}", 46, UPC, 900, a=k, family=HEAD, shadow=False)
        c.text(1110, 304, f"{s['up'] / s['years'] * 100:.0f}% OF YEARS UP", 16, INK, 800, a=k, family=LBL, shadow=False)
    if t >= L[7]:
        k = sp(t - L[7] - 0.3, 12)
        c.rrect(990, 160, 1230, 350, 10, CREAM, (190, 176, 150), 2, a=k)
        c.text(1110, 190, 'YOUR LAST 10 YEARS', 14, MUTE, 800, a=k, family=LBL, shadow=False)
        for i, y in enumerate(range(2016, 2026)):
            ball(c, 1022 + (i % 5) * 44, 236 + (i // 5) * 48, 17, ycol(y), k * sp(t - L[7] - 0.6 - 0.15 * i, 13), str(y)[2:])
        c.text(1110, 330, f'{LAST10} UP  ·  {10 - LAST10} DOWN', 18, INK, 900, a=k, family=HEAD, shadow=False)
    rider(c, t, mood='shocked' if L[4] < t < L[4] + 2 else 'happy')
    src(c, t, 'Source: S&P 500 price index (Yahoo Finance ^GSPC), year-end closes 1927-2025; no dividends', T0)


def s_die(c, x):
    t = x.t
    L = [at(x, i) for i in range(5)]
    hall(c, t)
    tally(c, t)
    title(c, t, 'A DIE WITH FOUR GREEN SIDES', 0.15, y=86, t1=L[1] - 0.1)
    if t < L[1] + 0.2:
        k = out(t, L[1])
        roll = 0.9 + 3.0 * int(max(0, t - 0.9) / 3.0)
        die(c, 640 + 30 * math.sin(clamp((t - roll) / 0.6) * math.pi), 330 - 50 * math.sin(clamp((t - roll) / 0.8) * math.pi),
            1.6, t, roll_t0=roll, a=sp(t - 0.3, 10) * k, face_up=int(t / 3) % 3 != 2)
        for j in range(6):
            col = [UPC, UPC, UPC, UPC, DNC, DNC][j]
            kj = sp(t - 1.6 - 0.35 * j, 13) * k
            c.rrect(330 + j * 110, 478, 410 + j * 110, 538, 8, col, INK, 2, a=kj)
            c.text(370 + j * 110, 508, 'UP' if j < 4 else 'DOWN', 15, CREAM, 800, a=kj, family=LBL, shadow=False)
        chip(c, 640, 570, f'4 OF 6 = 67%    |    {UP} OF {NY} = {UP / NY * 100:.0f}%', NAVY, sp(t - 4.0, 12) * k, 15)
        rider(c, t)
        return
    if t < L[3] + 0.2:   # the die has no memory
        k = out(t, L[3])
        title(c, t, 'DOES LAST YEAR TELL YOU ANYTHING?', L[1], y=86, size=34, t1=L[3])
        for j, (lab, d_, col, t0) in enumerate((('AFTER AN UP YEAR', D['after_up'], UPC, L[1] + 0.8),
                                                ('AFTER A DOWN YEAR', D['after_down'], DNC, L[1] + 4.0))):
            cx = 430 + 420 * j
            kj = sp(t - t0, 11) * k
            c.rrect(cx - 170, 150, cx + 170, 470, 12, CREAM, (190, 176, 150), 2, a=kj)
            c.text(cx, 184, lab, 17, col, 800, a=kj, family=LBL, shadow=False)
            v = ramp(t, t0 + 0.4, 0, d_['up'], 1.0)
            c.text(cx, 256, f"{v:.0f} OF {d_['n']}", 52, INK, 900, a=kj, family=HEAD, shadow=False)
            c.text(cx, 304, 'NEXT YEAR WENT UP', 14, MUTE, 800, a=kj, family=LBL, shadow=False)
            pct = d_['up'] / d_['n']
            c.arc(cx, 390, 52, 180, 360, (220, 210, 190), 16, a=kj)
            c.arc(cx, 390, 52, 180, 180 + 180 * pct * sp(t - t0 - 0.8, 6), UPC, 16, a=kj)
            c.text(cx, 392, f'{pct * 100:.0f}%', 24, UPC, 900, a=kj * sp(t - t0 - 1.2, 10), family=HEAD, shadow=False)
        if t > L[2]:
            chip(c, 640, 530, 'BOTH CLOSE TO 2 IN 3', NAVY, sp(t - L[2] - 0.6, 12) * k, 16)
        rider(c, t, x=1200)
        src(c, t, 'Calendar years 1929-2025 that followed an up year (65) or a down year (31); S&P 500 price index')
        return
    # subscribe beat
    die(c, 640, 300 - 30 * abs(math.sin(t * 2.4)), 1.3, t, roll_t0=L[3] + 0.2, a=sp(t - L[3] - 0.2, 10))
    k = sp(t - L[3] - 0.6, 12)
    c.rrect(420, 440, 860, 500, 30, DNC, a=k)
    c.text(640, 471, 'SUBSCRIBE  ·  CALM MONEY MATH', 20, CREAM, 800, a=k, family=LBL, shadow=False)
    rider(c, t, x=930, y=470, mood='happy', look=(-0.8, 0.2))


def s_average(c, x):
    t = x.t
    L = [at(x, i) for i in range(7)]
    hall(c, t)
    tally(c, t)
    title(c, t, 'THE AVERAGE YEAR ALMOST NEVER HAPPENS', 0.15, y=70, size=32)
    # histogram from the same buckets, bar = stack of balls
    x0, y1, bw = 250, 520, 78
    kh = sp(t - 0.4, 6)
    for i, b in enumerate(BUCKETS):
        n = BCOUNT[b]
        col = DNC if b < 0 else UPC
        h = n * 13 * kh
        hi = L[3] <= t < L[4] + 0.3 and b == 10
        c.rrect(x0 + i * bw + 6, y1 - h, x0 + (i + 1) * bw - 6, y1, 4, mix(col, (255, 255, 255), 0.0 if hi or t < L[3] else 0.15),
                INK if hi else None, 3 if hi else 0)
        c.text(x0 + i * bw + bw / 2, y1 - h - 14, str(n), 15, INK, 800, a=kh, family=LBL, shadow=False)
        c.text(x0 + i * bw + bw / 2, y1 + 16, (f'{b}' if b < 0 else f'+{b}') + '%', 11, MUTE, 800, family=LBL, shadow=False)
    c.line([(x0, y1), (x0 + 10 * bw, y1)], INK, 2)

    def xr(v):
        return x0 + (v + 50) / 100 * 10 * bw
    if t > L[0] + 2.0:
        k = sp(t - L[0] - 2.0, 10)
        xm = xr(MEAN)
        c.line([(xm, 120), (xm, y1)], OCHRE, 4, a=k)
        chip(c, xm - 70, 128, f'AVERAGE {MEAN:.1f}%', OCHRE, k, 14, INK)
    if t > L[1]:   # only 6 years near the average
        k = sp(t - L[1] - 0.2, 10) * out(t, L[3])
        c.rrect(xr(MEAN - 2), 130, xr(MEAN + 2), y1, 0, (214, 160, 40, 60), a=k)
        for j, y in enumerate(D['near_mean']):
            kj = sp(t - L[1] - 1.4 - 0.5 * j, 13) * k
            ball(c, 1150, 160 + j * 48, 17, UPC, kj, str(y), glow=0.3)
        chip(c, 1150, 455, f"ONLY {len(D['near_mean'])} OF 98", NAVY, sp(t - L[1] - 1.0, 12) * k, 15)
        c.text(1150, 488, 'within 2 points', 13, MUTE, 700, a=k, family=LBL, shadow=False)
    if t > L[2]:
        k = sp(t - L[2] - 0.3, 10)
        xm = xr(MED)
        c.line([(xm, 160), (xm, y1)], NAVY, 4, a=k)
        chip(c, xm + 82, 168, f'MIDDLE YEAR {MED:.1f}%', NAVY, k, 14)
    if L[3] <= t < L[4] + 0.3:
        chip(c, 1130, 250, f"BUSIEST BUCKET: {BCOUNT[10]} YEARS", UPC, sp(t - L[3] - 1.0, 12) * out(t, L[4]), 14)
    if t > L[4]:
        k = sp(t - L[4] - 0.2, 10)
        c.rrect(x0 + 7 * bw, 110, x0 + 10 * bw, y1, 6, (22, 150, 110, 36), UPC, 2, a=k * out(t, L[5]))
        c.text(1150, 330, str(len(D['over20'])), 60, UPC, 900, a=k * out(t, L[5]), family=HEAD, shadow=False)
        c.text(1150, 378, 'YEARS UP 20%+', 15, INK, 800, a=k * out(t, L[5]), family=LBL, shadow=False)
    if t > L[5]:
        placard(c, 1120, 300, 270, 150, sp(t - L[5] - 0.3, 10) * out(t, L[6]), 'A NORMAL YEAR', ('is rarely a quiet one', '8% is the mix,', 'not the usual'),
                size=15)
    if t > L[6]:
        placard(c, 1120, 300, 270, 150, sp(t - L[6] - 0.3, 10), 'EXPECT 8%?', ('then almost every year', 'is a surprise,', 'up or down'),
                hcol=OCHRE, size=15)
    rider(c, t, x=120, y=548)
    src(c, t, 'S&P 500 price index, calendar years 1928-2025: average 8.1%, median 11.6%')


BIG_LOSSES = [(1930, 'Great Depression'), (1931, 'Great Depression'), (1937, 'Depression relapse'),
              (1974, 'oil shock, inflation'), (2002, 'dot-com bust'), (2008, 'financial crisis')]


def s_bad(c, x):
    t = x.t
    L = [at(x, i) for i in range(6)]
    hall(c, t)
    tally(c, t)
    if t < L[2] + 0.2:   # three piles of red balls
        k = out(t, L[2])
        title(c, t, 'THE 31 DOWN YEARS, BY SIZE', 0.15, y=80, t1=L[2])
        groups = [('LOST UNDER 10%', [y for y in YEARS if -10 <= RET[y] < 0], L[1] + 0.3),
                  ('LOST 10-20%', [y for y in YEARS if -20 <= RET[y] < -10], L[1] + 3.4),
                  ('LOST OVER 20%', [y for y in YEARS if RET[y] < -20], L[1] + 6.6)]
        for j, (lab, ys, t0) in enumerate(groups):
            cx = 330 + 310 * j
            kj = sp(t - (0.6 if j == 0 else t0), 11) * k
            c.text(cx, 160, lab, 17, DNC, 800, a=kj, family=LBL, shadow=False)
            for i, y in enumerate(ys):
                bx = cx + (i % 4 - 1.5) * 44
                by = 470 - (i // 4) * 44 - 60 * (1 - sp(t - (0.6 if j == 0 else t0) - 0.06 * i, 13))
                ball(c, bx, by, 19, DNC, kj, str(y))
            c.text(cx, 535, str(len(ys)), 40, INK, 900, a=kj, family=HEAD, shadow=False)
        rider(c, t)
        src(c, t, 'Down calendar years 1928-2025 (31), S&P 500 price index; 1947 ended flat')
        return
    if t < L[4] + 0.2:   # the plaque wall of the six
        k = out(t, L[4])
        title(c, t, 'ONLY SIX YEARS LOST MORE THAN 20%', L[2], y=74, size=34, t1=L[4])
        for j, (y, why) in enumerate(BIG_LOSSES):
            cx, cy = 300 + (j % 3) * 340, 200 + (j // 3) * 170
            kj = sp(t - L[2] - 0.6 - 0.9 * j, 11) * k
            hot = (y in (1931, 2008)) and t > L[3]
            placard(c, cx, cy, 290, 140, kj, str(y), (why, f'{RET[y]:.1f}%'), hcol=DNC if hot else INK, size=16)
            if hot:
                c.rrect(cx - 145, cy - 70, cx + 145, cy + 70, 6, None, DNC, 4, a=kj * sp(t - L[3] - 0.4, 10))
        if t > L[3] + 4.0:
            chip(c, 640, 560, f"BEST YEAR: 1954, UP {D['best'][1]:.1f}%", UPC, sp(t - L[3] - 4.0, 12) * k, 16)
        rider(c, t, x=1210, y=548)
        src(c, t, 'S&P 500 price index, calendar years; labels are the usual history-book names for those years')
        return
    # 1 in 16 + a 40-year career
    title(c, t, '6 OUT OF 98 = ABOUT 1 YEAR IN 16', L[4], y=86, size=34)
    for i in range(98):
        cx, cy = 240 + (i % 14) * 58, 150 + (i // 14) * 50
        y = YEARS[i]
        big_loss = RET[y] < -20
        kk = sp(t - L[4] - 0.3 - 0.012 * i, 13)
        ball(c, cx, cy, 15 if big_loss else 11, DNC if big_loss else (205, 196, 180), kk, str(y)[2:] if big_loss else None,
             glow=0.6 if big_loss else 0)
    if t > L[5]:
        k = sp(t - L[5] - 0.4, 10)
        c.rrect(280, 520, 1000, 560, 20, NAVY, a=k)
        c.rrect(280, 520, 280 + 720 * sp(t - L[5] - 0.8, 2), 560, 20, (60, 86, 126), a=k)
        for j in (1, 2):
            kx = 280 + 720 * (16 * j) / 40
            ball(c, kx, 540, 14, DNC, k * sp(t - L[5] - 1.2 - 0.6 * j, 12))
        c.text(640, 590, 'A 40-YEAR CAREER AT THAT RATE: ABOUT 2 OR 3', 15, INK, 800, a=k, family=LBL, shadow=False)
    rider(c, t, x=1180, y=548)


def s_streak(c, x):
    t = x.t
    L = [at(x, i) for i in range(6)]
    hall(c, t)
    tally(c, t)
    title(c, t, 'ALL 98 YEARS IN A ROW', 0.15, y=80, size=36)
    cols_ = 14
    tw, th = 66, 52

    def tile_xy(y):
        i = YEARS.index(y)
        return 180 + (i % cols_) * tw, 130 + (i // cols_) * th
    for i, y in enumerate(YEARS):
        tx, ty = tile_xy(y)
        kk = sp(t - 0.4 - 0.015 * i, 14)
        c.rrect(tx, ty + 10 * (1 - kk), tx + tw - 6, ty + th - 6, 6, ycol(y), a=kk)
        c.text(tx + (tw - 6) / 2, ty + (th - 6) / 2 + 1, str(y), 13, CREAM, 800, a=kk, family=LBL, shadow=False)
    if t > L[1]:
        for j, (a_, b_) in enumerate(D['down_streaks']):
            kj = sp(t - L[1] - 0.6 - 1.6 * j, 12) * out(t, L[3])
            for y in range(a_, b_ + 1):
                tx, ty = tile_xy(y)
                c.rrect(tx - 3, ty - 3, tx + tw - 3, ty + th - 3, 8, None, INK, 4, a=kj)
        chip(c, 1100, 560, 'LONGEST: 4 IN A ROW (1929-32)', INK, sp(t - L[1] - 1.0, 12) * out(t, L[3]), 14)
    if t > L[2]:
        k = sp(t - L[2] - 0.3, 10) * out(t, L[3])
        for y in YEARS:
            if y < 1950:
                tx, ty = tile_xy(y)
                c.rrect(tx - 1, ty - 1, tx + tw - 5, ty + th - 5, 6, (244, 238, 226, 200), a=k)
        chip(c, 640, 560, 'SINCE 1950: TWO STREAKS', NAVY, k, 14)
    if t > L[3]:
        k = sp(t - L[3] - 0.2, 12)
        for y in (2022, 2023, 2024):
            tx, ty = tile_xy(y)
            c.rrect(tx - 4, ty - 4, tx + tw - 2, ty + th - 2, 8, None, OCHRE, 5, a=k)
            c.text(tx + (tw - 6) / 2, ty - 16, f'{RET[y]:+.1f}%', 14, ycol(y), 900, a=k * sp(t - L[3] - 0.6 - 0.8 * (y - 2022), 12),
                   family=HEAD, shadow=False)
    if t > L[4]:
        chip(c, 640, 560, 'USUAL LENGTH OF A RED RUN: ONE YEAR', NAVY, sp(t - L[4] - 0.3, 12), 14)
    rider(c, t, x=90, y=548)
    src(c, t, 'S&P 500 price index, calendar-year returns 1928-2025')


def path_chart(c, t, pts, box, yr, p, col, base, a=1.0):
    xr = (year_frac(pts[0][0]), year_frac(pts[-1][0]) + 0.01)
    q, end = axes_line(c, [(year_frac(d), v) for d, v in pts], box, xr, yr, p, col, 4, a)
    x0, y0, x1, y1 = box
    by = lerp(y1, y0, (base - yr[0]) / (yr[1] - yr[0]))
    c.line([(x0, by), (x1, by)], (160, 150, 132), 2, a=a)
    return q, end, by


def s_dip(c, x):
    t = x.t
    L = [at(x, i) for i in range(7)]
    hall(c, t)
    box = (170, 150, 900, 470)
    if t < L[4] + 0.2:
        k = out(t, L[4])
        title(c, t, 'WHAT THE YEARLY BOARD HIDES', 0.15, y=72, size=34, t1=L[1])
        if t < L[1]:   # one ball unfolds into a line
            kb = sp(t - 0.5, 10)
            ball(c, 640, 320 - 40 * math.sin(clamp(t / 1.2) * math.pi), 40 * (1 - 0.6 * sp(t - L[0] - 3, 6)), UPC, kb, '2025')
            chip(c, 640, 430, 'ONE BALL = ONE FINAL NUMBER', NAVY, sp(t - 1.4, 12), 15)
            chip(c, 640, 480, 'BUT YOU LIVE IT DAY BY DAY', OCHRE, sp(t - L[0] - 3.5, 12), 15, INK)
            rider(c, t)
            return
        title(c, t, '2025, EVERY DAILY CLOSE', L[1], y=72, size=34, t1=L[4])
        base = P25[0][1]
        p = ramp(t, L[1] + 0.3, 0, 1, 5.5)
        q, end, by = path_chart(c, t, P25, box, (4800, 7100), p, NAVY, base, k)
        c.text(box[0] - 8, by, 'START', 11, MUTE, 800, 'rm', a=k, family=LBL, shadow=False)
        hi_i = max(range(len(P25)), key=lambda i: P25[i][1] if P25[i][0] < '2025-03-01' else 0)
        lo_i = min(range(len(P25)), key=lambda i: P25[i][1] if P25[i][0] < '2025-06-01' else 1e9)
        if t > L[2]:
            kk = sp(t - L[2] - 0.3, 10) * k
            hx, hy = q[hi_i]
            lx, ly = q[lo_i]
            c.line([(hx, hy), (hx + 40, hy)], DNC, 2, a=kk)
            c.line([(lx, ly), (hx + 40, ly)], DNC, 2, a=kk)
            c.line([(hx + 34, hy), (hx + 34, hy + (ly - hy) * sp(t - L[2] - 0.6, 5))], DNC, 4, a=kk)
            c.text(hx - 10, hy - 62, f"{DIP[2025]:.1f}%", 34, DNC, 900, 'lm', a=kk, family=HEAD, shadow=False)
            c.text(hx - 10, hy - 34, 'FEB 19 HIGH TO APR 8 LOW', 12, MUTE, 800, 'lm', a=kk, family=LBL, shadow=False)
        if t > L[3]:
            kk = sp(t - L[3] - 0.3, 10) * k
            ex, ey = q[-1]
            ball(c, ex, ey, 22, UPC, kk, glow=0.5)
            c.text(ex + 32, ey, f"{RET[2025]:+.1f}%", 34, UPC, 900, 'lm', a=kk, family=HEAD, shadow=False)
            c.text(ex + 32, ey + 28, 'FOR THE YEAR', 12, MUTE, 800, 'lm', a=kk, family=LBL, shadow=False)
        rider(c, t, x=1180, y=548, mood='shocked' if L[2] + 0.5 < t < L[3] else 'happy')
        src(c, t, 'S&P 500 daily closes, Dec 31 2024 - Dec 31 2025 (Yahoo Finance ^GSPC)')
        return
    # every year's dip: 98 short drop bars + counters
    title(c, t, 'THE DIP INSIDE EVERY YEAR', L[4], y=72, size=34)
    for i, y in enumerate(YEARS):
        bx = 160 + i * 8.7
        h = -DIP[y] * 6.2 * sp(t - L[4] - 0.3 - 0.01 * i, 12)
        hot = DIP[y] <= -10 and t > L[5]
        col = (ycol(y) if hot else (190, 180, 162))
        c.rrect(bx, 130, bx + 6, 130 + h, 2, col)
    c.line([(156, 130), (1020, 130)], INK, 2)
    c.line([(156, 130 + 62), (1020, 130 + 62)], OCHRE, 2, a=sp(t - L[4] - 1.5, 8))
    c.text(1026, 192, '-10%', 12, OCHRE, 800, 'lm', a=sp(t - L[4] - 1.5, 8), family=LBL, shadow=False)
    c.text(160, 118, '1928', 11, MUTE, 800, 'lm', family=LBL, shadow=False)
    c.text(1010, 118, '2025', 11, MUTE, 800, 'rm', family=LBL, shadow=False)
    k = sp(t - L[4] - 1.0, 10)
    c.rrect(1060, 140, 1250, 300, 10, CREAM, (190, 176, 150), 2, a=k)
    c.text(1155, 168, 'MIDDLE YEAR', 13, MUTE, 800, a=k, family=LBL, shadow=False)
    c.text(1155, 222, f"{D['dip_median']:.1f}%", 46, DNC, 900, a=k, family=HEAD, shadow=False)
    c.text(1155, 270, 'drop from its high', 13, INK, 700, a=k, family=LBL, shadow=False)
    if t > L[5]:
        k2 = sp(t - L[5] - 0.3, 10)
        c.rrect(1060, 320, 1250, 520, 10, CREAM, (190, 176, 150), 2, a=k2)
        c.text(1155, 360, f"{D['years_dip10']} OF 98", 34, INK, 900, a=k2, family=HEAD, shadow=False)
        c.text(1155, 390, 'years with a 10%+ dip', 12, MUTE, 800, a=k2, family=LBL, shadow=False)
        v = ramp(t, L[5] + 3.2, 0, len(D['up_with_dip10']), 1.0)
        k3 = sp(t - L[5] - 3.0, 10)
        c.text(1155, 444, f'{v:.0f} OF {UP}', 34, UPC, 900, a=k3, family=HEAD, shadow=False)
        c.text(1155, 474, 'UP years had one too', 12, MUTE, 800, a=k3, family=LBL, shadow=False)
    if t > L[6]:
        chip(c, 590, 520, 'A 10% DROP IN 2027 = ORDINARY COMPANY', NAVY, sp(t - L[6] - 0.3, 12), 15)
    rider(c, t, x=90, y=548)
    src(c, t, 'Lowest close vs. the highest close so far that year (from the prior year-end), daily ^GSPC 1928-2025')


def s_2026(c, x):
    t = x.t
    L = [at(x, i) for i in range(5)]
    hall(c, t)
    box = (170, 150, 900, 470)
    title(c, t, '2026 SO FAR', 0.15, y=72, size=36, t1=L[3])
    if t < L[3] + 0.2:
        k = out(t, L[3])
        base = P26[0][1]
        p = ramp(t, 0.4, 0, 1, 5.0)
        q, end, by = path_chart(c, t, P26, box, (6100, 8000), p, NAVY, base, k)
        c.text(box[0] - 8, by, 'START', 11, MUTE, 800, 'rm', a=k, family=LBL, shadow=False)
        rec = [i for i, (d, v) in enumerate(P26) if d == D['hi2026'][0]][0]
        n20 = [i for i, (d, v) in enumerate(P26) if d == '2026-11-20'][0]
        if t > L[0] + 1.0:
            kk = sp(t - L[0] - 1.0, 10) * k
            rx, ry = q[rec]
            ball(c, rx, ry, 10, OCHRE, kk, glow=0.6)
            chip(c, rx - 10, ry - 34, 'RECORD, OCT 6', OCHRE, kk, 13, INK)
        if t > L[1]:
            kk = sp(t - L[1] - 0.3, 10) * k
            rx, ry = q[rec]
            nx, ny = q[n20]
            c.line([(rx, ry), (nx + 60, ry)], DNC, 2, a=kk)
            c.line([(nx, ny), (nx + 60, ny)], DNC, 2, a=kk)
            c.line([(nx + 54, ry), (nx + 54, ry + (ny - ry) * sp(t - L[1] - 0.6, 5))], DNC, 4, a=kk)
            c.text(nx - 30, ny + 44, f"{D['dip2026']:.1f}%", 30, DNC, 900, 'mm', a=kk, family=HEAD, shadow=False)
            c.text(nx - 30, ny + 70, 'BY NOV 20', 12, MUTE, 800, 'mm', a=kk, family=LBL, shadow=False)
        if t > L[2]:
            kk = sp(t - L[2] - 0.3, 10) * k
            ex, ey = q[-1]
            ball(c, ex, ey, 18, UPC, kk, glow=0.5)
            c.rrect(960, 150, 1240, 320, 10, CREAM, (190, 176, 150), 2, a=kk)
            c.text(1100, 184, 'FOR THE YEAR, THROUGH DEC 10', 12, MUTE, 800, a=kk, family=LBL, shadow=False)
            c.text(1100, 240, f'{YTD[2]:+.1f}%', 56, UPC, 900, a=kk, family=HEAD, shadow=False)
            c.text(1100, 290, 'latest close in our data', 13, INK, 700, a=kk, family=LBL, shadow=False)
        rider(c, t, x=1180, y=548)
        src(c, t, 'S&P 500 daily closes 2026 to Dec 10 (S&P Dow Jones Indices via FRED SP500, saved Dec 11; matches Yahoo)')
        return
    # the real question + the re-hook
    k = sp(t - L[3] - 0.2, 10)
    placard(c, 640, 230, 620, 150, k * out(t, L[4]), 'A DROP INSIDE THE YEAR IS NORMAL', ('the real question: what happens', 'to someone who keeps going?'),
            size=18)
    if t > L[4]:
        k2 = sp(t - L[4] - 0.3, 10)
        x8 = 640
        ball(c, x8, 260 - 20 * abs(math.sin(t * 2.4)), 46, DNC, k2, '2008', glow=0.5)
        chip(c, 640, 360, 'ONE REAL ACCOUNT, STRAIGHT THROUGH', NAVY, sp(t - L[4] - 1.0, 12), 16)
    rider(c, t, x=1180, y=548)


def s_maya(c, x):
    t = x.t
    L = [at(x, i) for i in range(7)]
    hall(c, t)
    title(c, t, "MAYA'S 401(K)", 0.15, y=70, size=34)
    k = sp(t - 0.4, 10)
    placard(c, 1110, 250, 270, 230, k * out(t, L[2]), 'MAYA (MADE UP)', ('Jan 2, 2008: $10,000', '+ $500 every month', 'S&P 500 index fund,',
                                                                          'dividends reinvested', 'no fees, taxes, match'), size=14)
    # the account line over Jan 2008 -> mid 2010
    pts3 = [(d, b, p_) for d, b, p_ in MPATH if d <= '2010-06-30']
    pts = [(d, b) for d, b, _ in pts3]
    box = (130, 140, 860, 470)
    xr = (2008.0, 2010.5)
    yr = (6000, 28000)
    p = ramp(t, L[2] + 0.2, 0, 1, (at(x, 4) - L[2]) * 0.9) if t > L[2] else 0
    kc = sp(t - L[1] - 0.2, 8)
    c.line([(box[0], box[3]), (box[2], box[3])], (160, 150, 132), 2, a=kc)
    for yy in (2008, 2009, 2010):
        xx = lerp(box[0], box[2], (yy - xr[0]) / (xr[1] - xr[0]))
        c.text(xx, box[3] + 16, str(yy), 12, MUTE, 800, a=kc, family=LBL, shadow=False)
    stair = []
    for d, b, p_ in pts3:
        stair.append((year_frac(d), p_))
    n = max(2, int(len(stair) * clamp(p if t > L[2] else sp(t - L[1] - 0.3, 3))))
    sq = []
    for u, v in stair[:n]:
        X = lerp(box[0], box[2], (u - xr[0]) / (xr[1] - xr[0]))
        Y = lerp(box[3], box[1], (v - yr[0]) / (yr[1] - yr[0]))
        if sq:
            sq.append((X, sq[-1][1]))
        sq.append((X, Y))
    c.line(sq, OCHRE, 4, a=kc)
    if kc > 0.1:
        c.text(sq[-1][0] + 8, sq[-1][1] - 12, 'PUT IN', 12, OCHRE, 800, 'lm', a=kc, family=LBL, shadow=False)
    if t > L[2]:
        q, end = axes_line(c, [(year_frac(d), b) for d, b in pts], box, xr, yr, p, NAVY, 4)
        c.text(end[0] + 8, end[1] + 14, 'WORTH', 12, NAVY, 800, 'lm', family=LBL, shadow=False)
    ev = K4['eoy2008']
    if L[2] <= t < L[3] + 0.2:
        kk = sp(t - L[2] - 2.0, 10) * out(t, L[3])
        c.rrect(930, 150, 1250, 330, 10, CREAM, (190, 176, 150), 2, a=kk)
        c.text(1090, 180, 'DEC 31, 2008', 15, MUTE, 800, a=kk, family=LBL, shadow=False)
        c.text(1090, 228, usd(ev[2]), 38, OCHRE, 900, a=kk, family=HEAD, shadow=False)
        c.text(1090, 256, 'put in', 12, MUTE, 800, a=kk, family=LBL, shadow=False)
        c.text(1090, 296, usd(ev[1]), 38, NAVY, 900, a=kk, family=HEAD, shadow=False)
        c.text(1090, 322, 'worth', 12, MUTE, 800, a=kk, family=LBL, shadow=False)
    w = K4['worst']
    if t > L[3]:
        kk = sp(t - L[3] - 0.3, 10)
        c.rrect(930, 150, 1250, 360, 10, CREAM, DNC, 3, a=kk)
        c.text(1090, 180, 'MARCH 9, 2009 (THE BOTTOM)', 13, DNC, 800, a=kk, family=LBL, shadow=False)
        c.text(1090, 228, usd(w[2]), 38, OCHRE, 900, a=kk, family=HEAD, shadow=False)
        c.text(1090, 256, 'put in', 12, MUTE, 800, a=kk, family=LBL, shadow=False)
        c.text(1090, 300, usd(w[1]), 38, DNC, 900, a=kk, family=HEAD, shadow=False)
        c.text(1090, 326, 'worth', 12, MUTE, 800, a=kk, family=LBL, shadow=False)
        wx = lerp(box[0], box[2], (year_frac(w[0]) - xr[0]) / (xr[1] - xr[0]))
        wy = lerp(box[3], box[1], (w[1] - yr[0]) / (yr[1] - yr[0]))
        ball(c, wx, wy, 9, DNC, kk, glow=0.7)
        if t > L[4]:
            chip(c, 1090, 400, 'BELOW HER FIRST $10,000', DNC, sp(t - L[4] - 0.3, 12), 14)
        if t > L[6]:
            kk = sp(t - L[6] - 0.2, 10)
            c.text(1090, 448, 'SAME $500, SAME DAY, EVERY MONTH', 12, MUTE, 800, a=kk, family=LBL, shadow=False)
            for i in range(14):
                on = i <= int((t - L[6]) * 3) % 15
                c.rrect(950 + i * 20, 466, 966 + i * 20, 482, 3, OCHRE if on else (220, 210, 190), a=kk)
    rider(c, t, x=1200, y=548, mood='shocked' if L[3] + 0.6 < t < L[5] else 'happy')
    src(c, t, 'S&P 500 Total Return index (Yahoo ^SP500TR); deposits on the first trading day of each month; example only')


def jar(c, x, y, s, fill, col, k, label):
    if k <= 0.01:
        return
    w, h = 120 * s, 170 * s
    c.rrect(x - w / 2, y - h, x + w / 2, y, 18 * s, (255, 255, 255, 120), INK, 3, a=k)
    fh = (h - 16) * clamp(fill)
    if fh > 1:
        c.rrect(x - w / 2 + 8, y - 8 - fh, x + w / 2 - 8, y - 8, 12 * s, col, a=k)
    c.rrect(x - w / 2 - 6, y - h - 14, x + w / 2 + 6, y - h + 4, 6, WOOD, WOOD_D, 2, a=k)
    c.text(x, y + 22, label, 14, INK, 800, a=k, family=LBL, shadow=False)


def s_twist(c, x):
    t = x.t
    L = [at(x, i) for i in range(7)]
    hall(c, t)
    if t < L[3] + 0.2:
        k = out(t, L[3])
        title(c, t, 'WHAT $500 BOUGHT', 0.15, y=72, size=36, t1=L[3])
        r = DCA['shares_ratio']
        f1 = 0.36 * sp(t - L[1] - 0.4, 4)
        f2 = 0.36 * r * sp(t - L[1] - 2.0, 4)
        jar(c, 420, 470, 1.4, f1, NAVY, sp(t - 0.6, 10) * k, '$500 AT THE START OF 2008')
        jar(c, 860, 470, 1.4, f2, UPC, sp(t - 1.4, 10) * k, '$500 IN MARCH 2009')
        if t > L[1] + 2.6:
            chip(c, 640, 200, f'ABOUT {r:.0f}x THE SHARES', OCHRE, sp(t - L[1] - 2.6, 12) * k, 16, INK)
        if t > L[2]:
            kk = sp(t - L[2] - 0.6, 10) * k
            c.text(420, 556, f"-> {usd(DCA['jan2008_500'])}", 26, NAVY, 900, a=kk, family=HEAD, shadow=False)
            kk2 = sp(t - L[2] - 2.4, 10) * k
            c.text(860, 556, f"-> {usd(DCA['mar2009_500'])}", 26, UPC, 900, a=kk2, family=HEAD, shadow=False)
            chip(c, 640, 250, 'BY NOV 23, 2026', NAVY, kk, 13)
        rider(c, t, x=1180, y=548)
        src(c, t, 'S&P 500 Total Return index (Yahoo ^SP500TR), first trading day of Jan 2008 and Mar 2009 to Nov 23, 2026')
        return
    # the whole path to 2026
    title(c, t, "MAYA'S ACCOUNT, 2008-2026", L[3], y=72, size=34)
    box = (130, 130, 900, 480)
    xr = (2008.0, 2027.0)
    yr = (0, 600000)
    p = ramp(t, L[3] + 0.4, 0, 1, max(3.0, (at(x, 5) - L[3]) * 0.9))
    q, end = axes_line(c, [(year_frac(d), b) for d, b, _ in MPATH], box, xr, yr, p, NAVY, 4)
    stair = [(year_frac(d), pp) for d, _, pp in MPATH]
    n = max(2, int(len(stair) * clamp(p)))
    sq = []
    for u, v in stair[:n]:
        X = lerp(box[0], box[2], (u - xr[0]) / (xr[1] - xr[0]))
        Y = lerp(box[3], box[1], (v - yr[0]) / (yr[1] - yr[0]))
        sq.append((X, Y))
    c.line(sq, OCHRE, 4)
    c.line([(box[0], box[3]), (box[2], box[3])], (160, 150, 132), 2)
    for yy in (2008, 2012, 2016, 2020, 2024):
        xx = lerp(box[0], box[2], (yy - xr[0]) / (xr[1] - xr[0]))
        c.text(xx, box[3] + 16, str(yy), 12, MUTE, 800, family=LBL, shadow=False)
    ba = K4['back_above']
    if L[4] <= t:
        kk = sp(t - L[4] - 0.3, 10) * out(t, L[5])
        bx = lerp(box[0], box[2], (year_frac(ba[0]) - xr[0]) / (xr[1] - xr[0]))
        by = lerp(box[3], box[1], (ba[1] - yr[0]) / (yr[1] - yr[0]))
        ball(c, bx, by, 9, UPC, kk, glow=0.8)
        c.line([(bx, by - 12), (bx + 40, 250), (330, 250)], UPC, 2, a=kk)
        placard(c, 330, 260, 290, 110, kk, 'MARCH 11, 2010', ('back above everything', 'she had put in'), hcol=UPC, size=14)
    e = K4['end']
    if t > L[5]:
        kk = sp(t - L[5] - 0.3, 10)
        v = ramp(t, L[5] + 0.5, 0, e[1], 1.6)
        c.rrect(930, 140, 1250, 380, 10, CREAM, (190, 176, 150), 2, a=kk)
        c.text(1090, 170, 'NOV 23, 2026', 15, MUTE, 800, a=kk, family=LBL, shadow=False)
        c.text(1090, 226, usd(v), 44, NAVY, 900, a=kk, family=HEAD, shadow=False)
        c.text(1090, 256, 'worth', 12, MUTE, 800, a=kk, family=LBL, shadow=False)
        c.text(1090, 310, usd(e[2]), 38, OCHRE, 900, a=kk * sp(t - L[5] - 2.4, 10), family=HEAD, shadow=False)
        c.text(1090, 338, 'put in', 12, MUTE, 800, a=kk * sp(t - L[5] - 2.4, 10), family=LBL, shadow=False)
    if t > L[6]:
        chip(c, 640, 555, 'ONE PATH, ONE START DATE. NOT A FORECAST.', NAVY, sp(t - L[6] - 0.3, 12), 15)
    rider(c, t, x=1200, y=548)
    src(c, t, 'S&P 500 Total Return index (Yahoo ^SP500TR), Jan 2, 2008 - Nov 23, 2026; no fees, taxes or employer match')


WINDOWS = [1, 5, 10, 15, 20]


def s_window(c, x):
    t = x.t
    L = [at(x, i) for i in range(7)]
    hall(c, t)
    tally(c, t)
    if t < L[4] + 0.2:
        k = out(t, L[4])
        title(c, t, 'STRETCH THE WINDOW', 0.15, y=76, size=36, t1=L[4])
        # mini tile strip with a sliding window lens
        for i, y in enumerate(YEARS):
            c.rrect(150 + i * 10, 120, 157 + i * 10, 150, 2, ycol(y), a=k)
        ws = [1, 1, 5, 10, 15, 20]
        stage = 0 if t < L[1] else 1 if t < L[2] else 3 if t < L[3] else 5
        wn = ws[stage] if stage < 3 else (10 if t < L[2] + 0.5 * (L[3] - L[2]) else 10) if stage == 3 else 20
        pos = (t * 9) % (NY - wn + 1)
        c.rrect(146 + int(pos) * 10, 114, 151 + (int(pos) + wn) * 10, 156, 6, None, INK, 3, a=k)
        t0s = [L[1] + 0.3, L[2] + 0.4, L[2] + 3.6, L[3] + 0.4, L[3] + 3.0]
        for j, n in enumerate(WINDOWS):
            h = HOLD[n]
            pct = h['positive'] / h['windows']
            bx = 270 + j * 160
            kj = sp(t - t0s[j], 11) * k
            hh = 300 * pct * sp(t - t0s[j] - 0.2, 6)
            c.rrect(bx - 50, 520 - 300, bx + 50, 520, 6, (226, 216, 196), a=kj)
            c.rrect(bx - 50, 520 - hh, bx + 50, 520, 6, UPC, a=kj)
            c.text(bx, 520 - hh - 20, f'{pct * 100:.0f}%', 26, UPC, 900, a=kj, family=HEAD, shadow=False)
            c.text(bx, 540, f"{n} YEAR{'S' if n > 1 else ''}", 15, INK, 800, a=kj, family=LBL, shadow=False)
            c.text(bx, 562, f"{h['positive']} of {h['windows']}", 12, MUTE, 800, a=kj, family=LBL, shadow=False)
        if t > L[3] + 4.5:
            chip(c, 1120, 250, 'PRICES ONLY', DNC, sp(t - L[3] - 4.5, 12) * k, 14)
        rider(c, t, x=1180, y=548)
        src(c, t, 'Every n-year calendar stretch ending 1928..2025 (overlapping), S&P 500 price index, no dividends')
        return
    if t < L[6] + 0.2 and t < L[5]:
        k = out(t, L[5])
        title(c, t, 'WITH DIVIDENDS, SINCE 1989', L[4], y=76, size=34, t1=L[5])
        trs = {int(y): v for y, v in D['tr_years'].items()}
        for i, y in enumerate(sorted(trs)):
            bx = 170 + i * 24
            r = trs[y]
            h = r * 4.2 * sp(t - L[4] - 0.4 - 0.03 * i, 12)
            col = UPC if r > 0 else DNC
            if h >= 0:
                c.rrect(bx, 380 - h, bx + 18, 380, 3, col, a=k)
            else:
                c.rrect(bx, 380, bx + 18, 380 - h, 3, col, a=k)
        c.line([(165, 380), (1065, 380)], INK, 2, a=k)
        c.text(170, 395, '1989', 11, MUTE, 800, 'lm', a=k, family=LBL, shadow=False)
        c.text(1060, 395, '2025', 11, MUTE, 800, 'rm', a=k, family=LBL, shadow=False)
        kk = sp(t - L[4] - 2.5, 10) * k
        chip(c, 400, 560, f"{D['tr_up']} OF {D['tr_n']} YEARS UP", UPC, kk, 15)
        chip(c, 860, 560, f"DIVIDENDS: ~{D['tr_minus_price_avg']:.1f} POINTS A YEAR", NAVY, sp(t - L[4] - 4.5, 10) * k, 15)
        rider(c, t, x=1190, y=548)
        src(c, t, 'S&P 500 Total Return index (Yahoo ^SP500TR) vs price index, calendar years 1989-2025')
        return
    # honest warning
    w = HOLD[20]['worst']
    k = sp(t - L[5] - 0.2, 10)
    title(c, t, 'ONE HONEST WARNING', L[5], y=76, size=36)
    placard(c, 640, 290, 560, 230, k, 'WORST 20 YEARS: 1929-1948', (f'{w[1] * 100:.1f}% (price only, before dividends)', '',
                                                                 'long is better odds,', 'not a guarantee'), hcol=DNC, size=17)
    rider(c, t, x=1180, y=548)
    src(c, t, 'S&P 500 price index, year-end 1928 to year-end 1948')


def s_2027(c, x):
    t = x.t
    L = [at(x, i) for i in range(7)]
    hall(c, t)
    tally(c, t)
    title(c, t, 'SO, WHAT ABOUT 2027?', 0.15, y=76, size=38)
    kc = sp(t - 0.8, 10)
    c.rrect(150, 130, 620, 560, 10, CREAM, UPC, 3, a=kc)
    if t < L[1]:
        ball(c, 385, 340 - 30 * abs(math.sin(t * 2.4)), 40, FLC, kc, '2027')
    c.text(385, 162, 'HISTORY CAN SAY', 20, UPC, 900, a=kc, family=HEAD, shadow=False)
    rows = [(f'about 2 in 3 years went up ({UP} of {NY})', L[1] + 0.8),
            (f'the middle year rose {MED:.1f}%', L[1] + 3.6),
            (f"a 10%+ dip came in {D['years_dip10']} of 98 years", L[1] + 6.0),
            ('a loss over 20%: about 1 year in 16', L[1] + 9.0)]
    for j, (s, t0) in enumerate(rows):
        kj = sp(t - t0, 12) * kc
        ball(c, 182, 220 + j * 78, 10, UPC, kj)
        c.text(202, 220 + j * 78, s, 18, INK, 700, 'lm', a=kj, family=LBL, shadow=False)
    if t > L[2]:
        kn = sp(t - L[2] - 0.2, 10)
        c.rrect(660, 130, 1130, 340, 10, CREAM, DNC, 3, a=kn)
        c.text(895, 162, "HISTORY CAN'T SAY", 20, DNC, 900, a=kn, family=HEAD, shadow=False)
        c.text(895, 240, 'which kind of year', 18, INK, 700, a=kn, family=LBL, shadow=False)
        c.text(895, 270, '2027 will be', 18, INK, 700, a=kn, family=LBL, shadow=False)
        ball(c, 895, 310 - 10 * abs(math.sin(t * 3)), 16, FLC, kn, '?')
    if t > L[3]:
        kq = sp(t - L[3] - 0.2, 10)
        c.rrect(660, 360, 1130, 560, 10, NAVY, a=kq)
        c.text(895, 400, 'FOR SOMEONE STILL ADDING', 16, OCHRE, 900, a=kq, family=LBL, shadow=False)
        c.text(895, 450, 'a down year is also the year', 18, CREAM, 700, a=kq, family=LBL, shadow=False)
        c.text(895, 480, 'each deposit buys more', 18, CREAM, 700, a=kq, family=LBL, shadow=False)
    if L[4] <= t < L[5] + 0.2:
        kr = sp(t - L[4] - 0.3, 12) * out(t, L[5])
        chip(c, 385, 590, f"31 RED YEARS, {D['after_down']['up']} FOLLOWED BY GREEN", NAVY, kr, 13)
    if t > L[5]:
        chip(c, 640, 590, 'EDUCATION, NOT ADVICE', DNC, sp(t - L[5] - 0.3, 12), 13)
    rider(c, t, x=1200, y=548)


def s_recap(c, x):
    t = x.t
    L = [at(x, i) for i in range(3)]
    hall(c, t)
    board(c, t, sp(t - 0.2, 6) * (1 - 0.65 * sp(t - L[1], 6)))
    tally(c, t)
    items = [(f'{UP} UP · {DOWN} DOWN · 1 FLAT', UPC, 0.8), (f'AVERAGE {MEAN:.1f}%, RARELY AVERAGE', OCHRE, 5.0),
             ('6 LOSSES OVER 20%', DNC, 9.0), (f"{len(D['up_with_dip10'])} OF {UP} UP YEARS HAD A 10% DIP", NAVY, 11.5),
             ('MAYA: BACK ABOVE IN ~1 YEAR', UPC, 15.0)]
    for j, (s, col, t0) in enumerate(items):
        chip(c, 170 if j % 2 == 0 else 1110, 180 + j * 62, s, col, sp(t - t0, 12) * out(t, L[1]), 13,
             INK if col == OCHRE else CREAM)
    if t > L[1]:
        k = sp(t - L[1] - 0.2, 10)
        placard(c, 640, 260, 620, 170, k, 'WHICH YEAR DID YOU START?', ('find your ball on the board,', 'then leave the year below'),
                hcol=NAVY, size=18)
    if t > L[2]:
        k = sp(t - L[2] - 0.3, 12)
        c.rrect(440, 420, 840, 480, 30, DNC, a=k)
        c.text(640, 451, 'SUBSCRIBE', 24, CREAM, 900, a=k, family=HEAD, shadow=False)
    rider(c, t, x=640 if t > L[2] else 1200, y=548, mood='happy', look=(0, -0.4) if t > L[2] else None)


SCENES = [
    dict(gap=0.45, draw=s_hook, bg=WALL, lines=[
        "Here's every stock market year since 1928.",
        "Each ball is one calendar year of the {S&P 500|S and P 500}, the index behind most 401(k) index funds. Green "
        "years went up. Red years went down.",
        "By the end of this video, you'll know what 98 years say about a year like 2027: how often the market goes up, "
        "how bad a bad year really gets, and what it means for someone who keeps adding money every month.",
        "No predictions. Nobody knows what 2027 will do. But history can show you what a normal year looks like.",
        "And there's one real account, followed straight through 2008, where the scariest months bought the most.",
    ], punch=lambda L: [L[1] + 0.2, L[4] + 0.6],
        sfx=lambda L: [(0.2, 'riser'), (1.0, 'tick'), (2.2, 'pop'), (L[1] + 0.8, 'pop'), (L[1] + 2.4, 'pop'),
                       (L[1] + 4.0, 'pop'), (L[2] + 0.6, 'pop'), (L[2] + 2.2, 'pop'), (L[2] + 3.8, 'pop'),
                       (L[3] + 0.3, 'whoosh'), (L[4] + 0.5, 'hit')]),
    dict(gap=0.5, draw=s_board, bg=WALL2, chapter='98 years, one board', lines=[
        "Here's how the board works. For every year, we take the last closing price of the {S&P 500|S and P 500} and "
        "compare it with the last close of the year before. Prices only for now, without dividends, the cash that "
        "companies pay out to their owners. Then we drop that year onto the board.",
        "1928 goes first. Then the crash years of the early 1930s. The war years. The boom of the 1950s. The 1970s, the "
        "1990s, the financial crisis, the pandemic, all the way to 2025.",
        "Every ball lands in a bucket ten points wide. Losses of 40 to 50% on the far left. Gains of 40 to 50% on the "
        "far right.",
        "By the time 2025 lands, the shape is easy to see. Most of the weight sits on the right side of the board.",
        "Now count them. 66 green. 31 red. And one gray ball, 1947, the year the index closed at "
        "{15.30|fifteen thirty}, exactly where it started.",
        "66 up years out of 98. That's about two in three.",
        "And since 1950, it's a little higher: 56 up years out of 76.",
        "And if you started investing ten years ago, your account has lived through 8 green years and only 2 red "
        "ones, 2018 and 2022.",
    ], punch=lambda L: [L[4] + 0.4, L[5] + 0.3],
        sfx=lambda L: [(0.3, 'whoosh'), (L[1] + 0.2, 'riser')] + [(L[1] + 0.2 + 0.2 * i, 'tick') for i in range(0, 98, 6)]
        + [(L[2] + 1.5, 'pop'), (L[2] + 2.6, 'pop'), (L[4] + 0.4, 'ding'), (L[4] + 3.5, 'pop'), (L[5] + 0.3, 'hit'),
           (L[6] + 0.4, 'pop')]),
    dict(gap=0.5, draw=s_die, bg=WALL, chapter='A die with four green sides', lines=[
        "Here's an easy way to picture two in three. Take a die, paint four sides green and two sides red, and roll it "
        "once a year. That's roughly the die history has been rolling. Most rolls come up green, some come up red, "
        "and you never know which one is next.",
        "And that die doesn't seem to remember the last roll. After an up year, the next year went up 43 times out of "
        "65. After a down year, the next year went up 22 times out of 31.",
        "Both are close to two in three. So if you're trying to read 2027 from the way 2026 ends, history says those "
        "last few trading days tell you very little.",
        "If you like calm, data-first looks at your money, subscribe. It's free, and it tells the algorithm this kind "
        "of video is worth making.",
    ], punch=lambda L: [L[1] + 4.0],
        sfx=lambda L: [(0.3, 'whoosh'), (0.9, 'tick'), (1.6, 'pop'), (2.0, 'pop'), (2.4, 'pop'), (2.7, 'pop'),
                       (3.1, 'pop'), (3.4, 'pop'), (3.9, 'tick'), (L[1] + 0.8, 'pop'), (L[1] + 4.0, 'pop'),
                       (L[2] + 0.6, 'ding'), (L[3] + 0.4, 'whoosh'), (L[3] + 0.8, 'pop')]),
    dict(gap=0.5, draw=s_average, bg=WALL2, chapter='The average year almost never happens', lines=[
        "Now here's something the averages hide. You'll often hear that stocks go up about 8% in a typical year. In "
        "this data, the average year really was up 8.1%.",
        "But look where the years actually landed. Only 6 of the 98 ended within two points of that average: 1959, "
        "1965, 1968, 1993, 2004 and 2016.",
        "The middle year, the median, was up 11.6%.",
        "And the busiest bucket on the whole board is up 10 to 20%, with 24 years in it.",
        "Big years are common too. The index rose more than 20% in 28 different years. That's more than one year in "
        "every four.",
        "So a normal year isn't a quiet 8%. It's usually a clearly good year or a clearly bad one, and the average only "
        "shows up when you mix them all together.",
        "Think about what that means for you. If you expect 8% every year, almost every real year will feel like a "
        "surprise, in one direction or the other.",
    ], punch=lambda L: [L[1] + 0.8, L[4] + 1.2],
        sfx=lambda L: [(0.4, 'whoosh'), (L[0] + 2.0, 'pop'), (L[1] + 0.3, 'whoosh')]
        + [(L[1] + 1.4 + 0.5 * j, 'tick') for j in range(6)]
        + [(L[2] + 0.3, 'pop'), (L[3] + 1.0, 'ding'), (L[4] + 0.3, 'riser'), (L[4] + 1.2, 'hit'), (L[5] + 0.4, 'pop')]),
    dict(gap=0.5, draw=s_bad, bg=WALL, chapter='How bad does a bad year get?', lines=[
        "Now the left side of the board. 31 down years. How bad were they?",
        "11 of them lost less than 10%. Unpleasant, but not a disaster. 14 lost between 10 and 20%. And only 6 lost "
        "more than 20%.",
        "Here they are. 1930 and 1931, in the Great Depression. 1937. 1974, with an oil shock and high inflation. "
        "2002, after the dot com bust. And 2008, the financial crisis.",
        "The worst year of all was 1931, down 47.1%. 2008 was down 38.5%. And on the other side of the board, the best "
        "year was 1954, up 45%.",
        "Six years out of 98 is about one year in 16. Rare, but not rare enough to ignore.",
        "At that rate, if you save for 40 years, history would put two or three of them inside your working life. "
        "They're part of the deal, not a sign that something is broken.",
    ], punch=lambda L: [L[3] + 0.5, L[5] + 1.2],
        sfx=lambda L: [(0.3, 'whoosh'), (0.6, 'pop'), (L[1] + 0.3, 'pop'), (L[1] + 3.4, 'pop'), (L[1] + 6.6, 'down'),
                       (L[2] + 0.6, 'tick'), (L[2] + 1.5, 'tick'), (L[2] + 2.4, 'tick'), (L[2] + 3.3, 'tick'),
                       (L[2] + 4.2, 'tick'), (L[2] + 5.1, 'tick'), (L[3] + 0.5, 'hit'), (L[3] + 4.0, 'ding'),
                       (L[4] + 0.3, 'whoosh'), (L[5] + 1.2, 'pop'), (L[5] + 1.8, 'pop')]),
    dict(gap=0.5, draw=s_streak, bg=WALL2, chapter='Do bad years come in bunches?', lines=[
        "Do bad years come in bunches? Here are all 98 years in a row, like a wall of tiles.",
        "Down years in a row happened four times. 1929 to 1932, four years straight, the longest streak on record. "
        "1939 to 1941. 1973 and 1974. And 2000 to 2002.",
        "Since 1950, only two of those streaks. Most of the time, a red tile is followed by a green one.",
        "Look at 2022, down 19.4%. Then 2023 and 2024, both up more than 20%.",
        "So if you're staring at a red year and wondering how long it lasts, history's usual answer has been one "
        "year. But not always, as 2000 to 2002 showed.",
    ], punch=lambda L: [L[3] + 0.6],
        sfx=lambda L: [(0.4, 'riser'), (L[1] + 0.6, 'pop'), (L[1] + 2.2, 'pop'), (L[1] + 3.8, 'pop'), (L[1] + 5.4, 'pop'),
                       (L[2] + 0.3, 'whoosh'), (L[3] + 0.6, 'down'), (L[3] + 1.4, 'pop'), (L[3] + 2.2, 'ding')]),
    dict(gap=0.5, draw=s_dip, bg=WALL, chapter='The drop inside every year', lines=[
        "So far, we've only looked at where each year ended. But nobody lives through a year in one jump. You live "
        "through it day by day, and that's what the yearly board hides.",
        "Here's 2025, every single daily close.",
        "From its high on February 19 to its low on April 8, the index fell 18.9%. That's the kind of drop that "
        "leads the news every night.",
        "And 2025 still finished the year up 16.4%.",
        "That's not unusual at all. In the middle year of the last 98, the index fell 13.1% from its high at some "
        "point along the way.",
        "62 of the 98 years had a drop of 10% or more inside them. And so did 31 of the 66 up years. Almost half of "
        "all good years had a scary stretch in the middle.",
        "So if your statement shows a 10% drop at some point in 2027, that alone would put 2027 in very ordinary "
        "company.",
    ], punch=lambda L: [L[2] + 1.2, L[3] + 0.4, L[5] + 3.4],
        sfx=lambda L: [(0.5, 'pop'), (L[1] + 0.3, 'whoosh'), (L[2] + 0.6, 'down'), (L[3] + 0.4, 'ding'),
                       (L[4] + 0.3, 'whoosh'), (L[4] + 1.0, 'pop'), (L[5] + 0.4, 'pop'), (L[5] + 3.2, 'riser'),
                       (L[5] + 4.2, 'hit')]),
    dict(gap=0.5, draw=s_2026, bg=WALL2, lines=[
        "This year is a live example. On October 6, the {S&P 500|S and P 500} closed at a record high.",
        "By November 20, it was 11.6% below that record.",
        "And yet, through December 10, the latest close in our data, it was still up 2.9% for 2026. If you "
        "opened your statement in late November, it didn't feel like an up year. It was one.",
        "So the real question for 2027 isn't whether there will be a drop. A drop inside the year is normal. The "
        "question is what happens to someone who keeps going right through it.",
        "And for that, we need a real account, through the worst year since the 1930s.",
    ], punch=lambda L: [L[1] + 1.0, L[4] + 0.5],
        sfx=lambda L: [(0.4, 'whoosh'), (L[0] + 1.0, 'ding'), (L[1] + 0.5, 'down'), (L[2] + 0.4, 'pop'),
                       (L[3] + 0.3, 'whoosh'), (L[4] + 0.4, 'hit')]),
    dict(gap=0.5, draw=s_maya, bg=WALL, chapter='One real account through 2008', lines=[
        "Meet Maya. She's made up, but every number on her account is real.",
        "On the first trading day of 2008, Maya has $10,000 in a 401(k) index fund that tracks the {S&P 500|S and P "
        "500}, with dividends reinvested. And on the first trading day of every month, she adds $500. No fees, no "
        "taxes, no employer match. Just the index and her deposits.",
        "Then 2008 happens. By the last day of that year, she has put in $15,500, and her account says $10,554.",
        "It gets worse. On March 9, 2009, the bottom, she has put in $17,000, and her account is worth $9,214.",
        "That's less than the $10,000 she started with, after 14 months of adding money.",
        "If you only looked at the balance, this is the moment it would feel like the whole thing was a mistake.",
        "And notice what Maya didn't do. She didn't pick the bottom. She had no idea it was the bottom. The same $500 "
        "simply went in on the same day, every month.",
    ], punch=lambda L: [L[3] + 2.0, L[4] + 0.6],
        sfx=lambda L: [(0.4, 'pop'), (L[1] + 0.6, 'pop'), (L[2] + 0.4, 'whoosh'), (L[2] + 2.0, 'down'),
                       (L[3] + 0.4, 'down'), (L[3] + 2.0, 'hit'), (L[4] + 0.4, 'pop')]),
    dict(gap=0.5, draw=s_twist, bg=WALL2, lines=[
        "But here's what was happening underneath. Every $500 buys shares of the fund, and when prices are low, the "
        "same $500 buys more of them.",
        "Her $500 in March 2009 bought about twice as many shares as $500 did at the start of 2008.",
        "By November 23, 2026, the last day in our total return data, $500 invested at the start of 2008 had grown to "
        "about $3,575. The $500 from March 2009 had grown to about $7,171.",
        "For someone who keeps adding, the scariest months bought the most.",
        "Maya's account got back above everything she had put in on March 11, 2010, about a year after the bottom.",
        "And by November 23, 2026, after almost 19 years of the same $500 a month, her account was worth about "
        "$559,000. She had put in $123,000 of it.",
        "That's one path, with one start date, and it says nothing about what comes next. But it shows why a down "
        "year looks very different to someone who is still buying than to someone who is about to sell.",
    ], punch=lambda L: [L[1] + 2.6, L[3] + 0.5, L[5] + 2.0],
        sfx=lambda L: [(0.4, 'whoosh'), (0.6, 'pop'), (1.4, 'pop'), (L[1] + 0.4, 'tick'), (L[1] + 2.6, 'ding'),
                       (L[2] + 0.6, 'pop'), (L[2] + 2.4, 'pop'), (L[3] + 0.5, 'hit'), (L[4] + 0.3, 'ding'),
                       (L[5] + 0.5, 'riser'), (L[5] + 2.0, 'hit'), (L[6] + 0.3, 'pop')]),
    dict(gap=0.5, draw=s_window, bg=WALL, chapter='Stretch the window', lines=[
        "One more way to read the board. If you have a 401(k), you're not making a one-year bet, so let's stretch the "
        "window from one year to many.",
        "Every single year on its own: up in 66 of 98. About 67%.",
        "Every five-year stretch: up in 72 of 94. Every ten-year stretch: up in 77 of 89, about 87%.",
        "Every 15-year stretch: up in 81 of 84. And every 20-year stretch: up in 76 of 79. And that's prices only, "
        "with no dividends. If you have decades until retirement, your money lives in the long columns on the "
        "right, not the short one on the left.",
        "Dividends make it better. Since 1989, when our total return data begins, dividends added about 2.3 points a "
        "year on average, and 30 of those 37 years ended up.",
        "One honest warning, though. The worst 20-year stretch, from the end of 1928 to the end of 1948, still ended "
        "37.6% lower before dividends. A longer window gives better odds, not a guarantee.",
    ], punch=lambda L: [L[3] + 1.0, L[5] + 0.6],
        sfx=lambda L: [(0.4, 'whoosh'), (L[1] + 0.3, 'pop'), (L[2] + 0.4, 'pop'), (L[2] + 3.6, 'pop'), (L[3] + 0.4, 'pop'),
                       (L[3] + 3.0, 'ding'), (L[4] + 0.4, 'whoosh'), (L[4] + 2.5, 'pop'), (L[4] + 4.5, 'pop'),
                       (L[5] + 0.4, 'down')]),
    dict(gap=0.5, draw=s_2027, bg=WALL2, chapter='So, what about 2027?', lines=[
        "So, what does all of this say about 2027? Here's what history can say, and what it can't.",
        "It can say that about two years in three have gone up. That the middle year rose 11.6%. That a drop of 10% or "
        "more inside the year showed up in 62 years out of 98. And that a loss bigger than 20% came about once every "
        "16 years.",
        "What it can't say is which kind of year 2027 will be. Nobody can. Not the charts, not the experts, and not "
        "this channel.",
        "For someone who is still contributing, history shows one quiet pattern: a down year is also the year when "
        "every deposit buys more.",
        "And if 2027 does turn out red, you'll know where it sits on the board: in a crowd of 31 other red years, "
        "and 22 of them were followed by a green one.",
        "That's history, not advice. Your own timeline, your job, and how you sleep at night matter more than any "
        "chart.",
    ], punch=lambda L: [L[2] + 0.5],
        sfx=lambda L: [(0.4, 'whoosh'), (L[1] + 0.8, 'pop'), (L[1] + 3.6, 'pop'), (L[1] + 6.0, 'pop'), (L[1] + 9.0, 'pop'),
                       (L[2] + 0.5, 'hit'), (L[3] + 0.4, 'ding'), (L[4] + 0.4, 'pop')]),
    dict(gap=0.5, draw=s_recap, bg=WALL, chapter='Recap', tail=1.4, lines=[
        "Quick recap. In 98 years: 66 up, 31 down, one flat. The average year was up 8.1%, but almost no year is "
        "average. Losses bigger than 20% happened six times. Almost half of the good years had a 10% drop inside them. "
        "And one real account that kept buying through 2008 was back above its deposits about a year after the bottom.",
        "!Your turn. Which year on the board did you start investing? Find your ball, and tell me in the comments.",
        "If this made 2027 feel a little less scary, subscribe for more calm money math. This is education only, not "
        "financial advice.",
    ], punch=lambda L: [L[1] + 0.3],
        sfx=lambda L: [(0.8, 'pop'), (5.0, 'pop'), (9.0, 'pop'), (11.5, 'pop'), (15.0, 'ding'), (L[1] + 0.2, 'hit'),
                       (L[2] + 0.3, 'ding')]),
]


def check_numbers():
    script = ' '.join(l for sc in SCENES for l in sc['lines'])
    words = len(script.split())
    assert D['fetched'] == '2026-12-21'
    assert (UP, DOWN, NY, D['flat']) == (66, 31, 98, [1947]) and D['closes']['1947'][1] == D['closes']['1946'][1] == 15.3
    assert D['since1950'] == {'years': 76, 'up': 56}
    assert f'{MEAN:.1f}' == '8.1' and f'{MED:.1f}' == '11.6'
    assert D['near_mean'] == [1959, 1965, 1968, 1993, 2004, 2016]
    assert BCOUNT[10] == 24 and max(BCOUNT.values()) == 24 and len(D['over20']) == 28 and 28 / 98 > 0.25
    assert D['after_up'] == {'n': 65, 'up': 43} and D['after_down'] == {'n': 31, 'up': 22}
    assert [len([y for y in YEARS if lo <= RET[y] < hi]) for lo, hi in ((-10, 0), (-20, -10), (-99, -20))] == [11, 14, 6]
    assert [y for y, _ in BIG_LOSSES] == D['under_minus20']
    assert (f'{RET[1931]:.1f}', f'{RET[2008]:.1f}', f'{RET[1954]:.1f}') == ('-47.1', '-38.5', '45.0')
    assert min(RET, key=RET.get) == 1931 and max(RET, key=RET.get) == 1954
    assert 15.5 < 98 / 6 < 16.8 and 2 <= 40 * 6 / 98 <= 3
    assert D['down_streaks'] == [[1929, 1932], [1939, 1941], [1973, 1974], [2000, 2002]]
    assert sum(1 for a, b in D['down_streaks'] if a >= 1950) == 2
    assert f'{RET[2022]:.1f}' == '-19.4' and RET[2023] > 20 and RET[2024] > 20
    assert (f'{DIP[2025]:.1f}', f'{RET[2025]:.1f}') == ('-18.9', '16.4')
    hi25 = max((v, d) for d, v in P25 if d < '2025-03-01')
    lo25 = min((v, d) for d, v in P25 if d < '2025-06-01')
    assert hi25[1] == '2025-02-19' and lo25[1] == '2025-04-08' and f'{(lo25[0] / hi25[0] - 1) * 100:.1f}' == '-18.9'
    assert f"{D['dip_median']:.1f}" == '-13.1' and D['years_dip10'] == 62 and len(D['up_with_dip10']) == 31
    assert D['hi2026'][0] == '2026-10-06' and f"{D['dip2026']:.1f}" == '-11.6' and P26[-1][0] == '2026-12-10'
    n20 = [v for d, v in P26 if d == '2026-11-20'][0]
    assert f'{(n20 / D["hi2026"][1] - 1) * 100:.1f}' == '-11.6'
    assert YTD[0] == '2026-12-10' and f'{YTD[2]:.1f}' == '2.9'
    assert (K4['start'], K4['init'], K4['monthly']) == ('2008-01-02', 10000, 500)
    assert K4['eoy2008'][2] == 15500 and usd(K4['eoy2008'][1]) == '$10,554'
    assert K4['worst'][0] == '2009-03-09' and K4['worst'][2] == 17000 and usd(K4['worst'][1]) == '$9,214'
    assert (K4['worst'][2] - 10000) / 500 == 14 and K4['worst'][1] < 10000
    assert K4['back_above'][0] == '2010-03-11' and K4['end'][0] == '2026-11-23' and K4['end'][2] == 123000
    assert round(K4['end'][1], -3) == 559000
    assert (usd(DCA['jan2008_500']), usd(DCA['mar2009_500'])) == ('$3,575', '$7,171') and round(DCA['shares_ratio']) == 2
    assert [(HOLD[n]['positive'], HOLD[n]['windows']) for n in WINDOWS] == [(66, 98), (72, 94), (77, 89), (81, 84), (76, 79)]
    assert round(77 / 89 * 100) == 87 and round(66 / 98 * 100) == 67
    assert HOLD[20]['worst'][0] == 1948 and f"{HOLD[20]['worst'][1] * 100:.1f}" == '-37.6'
    assert (D['tr_up'], D['tr_n'], f"{D['tr_minus_price_avg']:.1f}") == (30, 37, '2.3') and min(D['tr_years']) == '1989'
    assert 18.5 < 2026 + 10.7 / 12 - 2008 < 19  # "almost 19 years"
    assert LAST10 == 8 and [y for y in range(2016, 2026) if RET[y] < 0] == [2018, 2022]
    assert len(TITLE) < 50 and '98' in TITLE
    for s_ in ('not financial advice', 'made up', 'By the end', 'in the comments', 'subscribe', 'No predictions',
               'dividends'):
        assert s_.lower() in script.lower(), s_
    assert script.count('not financial advice') == 1
    assert len(SCENES[0]['lines'][0].lstrip('!').split()) < 8 and 'By the end' in SCENES[0]['lines'][2]
    for banned in ('you should', 'should you', 'guarantee you', 'will rise', 'will fall', 'predict that', 'you need to',
                   'make sure', '+', 'best fund'):
        assert banned not in script.lower(), banned
    for sc in SCENES:   # "401(k)" only inside long lines (short lines failed Whisper on ep17)
        for l_ in sc['lines']:
            assert '401(k)' not in l_ or len(l_.split()) >= 14, l_
    kinds = {k for sc in SCENES for _, k in sc['sfx']([0.0] * 10)}
    assert kinds <= {'pop', 'ding', 'whoosh', 'down', 'tick', 'hit', 'riser'}, kinds
    toks = [w.strip('.,?!:;').lower() for w in script.split()]
    you = sum(toks.count(w) for w in ('you', 'your', "you're", "you'll", "you'd", "you've", 'yours'))
    print(f'98-year math verified: {words} words / {len(script)} chars / {you / words * 100:.1f} you-words per 100 | '
          f'{UP}/{NY} up, median {MED:.1f}%, Maya {usd(K4["worst"][1])} -> {usd(K4["end"][1])}')


def plan_report():
    plan, _ = narrate(SCENES, BUILD)
    clock, rows = 0.0, []
    for i, (dur, *_r) in enumerate(plan):
        rows.append((clock, dur, SCENES[i].get('chapter', '')))
        clock += dur - (0.4 if i < len(plan) - 1 else 0)
    for a, dur, ch in rows:
        print(f'  {fmt_time(a):>6}  {dur:6.1f}s  {ch}')
    print(f'TOTAL {clock:.1f}s = {clock / 60:.2f} min')
    for i, (s_, e_) in enumerate(zip(plan[0][1], plan[0][2])):
        print(f'  hook line {i + 1}: {s_:5.1f}-{e_:5.1f}s')
    json.dump([(p[0], p[1], p[2]) for p in plan], open(os.path.join(BUILD, 'plan.json'), 'w'))
    return plan


def stills():
    """One still per line middle and line end, plus one per second of the hook, tiled 6 across."""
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
            for l_ in sc['lines']:
                d = len(l_.split()) / 2.6
                starts.append(tt)
                ends.append(tt + d)
                tt += d + 0.5
            dur = ends[-1] + 0.6
        ts = [min(dur - 0.05, e - 0.1) for e in ends] + [min(dur - 0.05, (s + e) / 2) for s, e in zip(starts, ends)]
        if i == 0:
            ts += [float(k) for k in range(0, int(min(dur, 16)) + 1)]
        for tt in sorted(set(round(v, 2) for v in ts)):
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
    if '--pace' in sys.argv:
        plan, _ = narrate(SCENES, BUILD)
        issues = pace_report(SCENES, plan, 'long')
        print(f'pace: {len(issues)} warning(s)')
        sys.exit()
    if '--stills' in sys.argv:
        stills()
        sys.exit()
    only = [int(a) for a in sys.argv[sys.argv.index('--only') + 1].split(',')] if '--only' in sys.argv else None
    out_mp4 = os.environ.get('EP_OUT', os.path.join(OUT, f'{SLUG}.mp4'))
    total, chapters = build(SCENES, out_mp4, BUILD, only=only, srt_path=os.path.join(OUT, f'{SLUG}.en.srt'))
    with open(os.path.join(OUT, 'ep23_chapters.txt'), 'w') as f:
        for a, name in chapters:
            f.write(f'{fmt_time(a)} {name}\n')
    print(f'total {total / 60:.2f} min')
