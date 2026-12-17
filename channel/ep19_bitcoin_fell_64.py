"""Episode 19: Bitcoin Fell 64%. What Happened?  (market-move long video, Thu Dec 17 2026)

Angle: the bitcoin crash told through one ordinary $1,000 (a made-up delivery driver, Dev, who bought on the record
day): the whole ride down drawn from real daily closes, the one Friday that took almost a fifth, what a 64% fall
does to 100 coins in a jar, the comeback math (+180% to get back), the two earlier crashes in the same price record
and how long each took to heal, why the day you bought matters, the one sourced piece of news (the Fed's Dec 9
raise, as context only), and what history can't tell us. Education only: no forecast, no buy/sell, no advice.
The press blamed several things (incl. quantum-encryption fears); none of that is verified here, so it's left out.

What this video does better than the last one (ep18 bills: 0 views after 19 h; ep17 correction: 8 views day 1;
LEARNINGS rules 0d, 0e, 1b, Dec 16 pace note):
1. Topic + title: back to the one shape that ever got a burst, our gold video ("Gold Fell 23% From Its Record. What
   Happened?", 1,545 views): a famous asset, a fresh, big fall (-64.2% from the record; the Dec 4 -18.7% day is
   two weeks old and the price is still near the low), framed around the viewer's own $1,000. Title 32 characters,
   one number; the thumbnail carries "$1,000 -> $358" instead of repeating the title's words.
2. Hook rebuilt from the Dec 16 lesson: the promise is line 3 (written there from the start, ~0:10), the first line
   is 5 words and opens ON the payoff picture (a fairground marquee already showing $358 over a jar of 36 coins),
   a micro-scene with a made-up person, place, date and exact money (Dev, Tampa, Oct 5 2025, $124,720), and two
   open loops (the one-day drop, paid off in chapter 2; "a number from 2018", paid off in chapter 5).
3. Pace built in, not patched: the pace check runs BEFORE the full render (engine.pace_report via --pace with
   cached voice); string-light bulbs step on the 0.5 s beat grid, the Ferris wheel turns, Penny rides the cart,
   and every chapter swaps device (coaster -> stopwatch ticket -> coin jar -> ladder -> three rides -> ticket booth
   -> notice board -> fog ride), so nothing sits still for 60 s. New main family (Coins as Data) on a new look
   (night fairground) with fonts never used before on a long video (Bebas Neue + Montserrat).

    python3 channel/ep19_bitcoin_fell_64.py [--check] [--plan] [--pace] [--stills] [--only 3,5]

CREATIVE BRIEF
<inputs>    channel/data/ep19_numbers.json from channel/fetch_ep19.py (FRED CBBTCUSD = Coinbase daily close, raw CSV in
            data/ep19_raw/; Fed DFEDTARU/DFEDTARL + the Dec 9 2026 FOMC statement, read on federalreserve.gov):
            record close $124,720.09 (2025-10-05); Dec 16 2026 $44,591.69 = -64.2%; $1,000 at the top = $357.53;
            Dec 4 low $43,023.47 (lowest since 2024-02-05, $42,654.60), Dec 4 one-day -18.7% from $52,950.06 (worst
            day since 2020-03-12, -37.4%); Dec 1 $59,737.36 -> -25.4% this month; Jan 1 2026 $88,642.88 -> -49.7%;
            summer low $58,585.96 (Jun 30) -> $86,423.68 (Oct 4) = +47.5% before the slide; comeback needs +179.7%.
            2017: $19,650.01 (Dec 16 2017) -> $3,183.00 (Dec 15 2018) -83.8%, $1,000 -> $162, back above 2020-11-30.
            2021: $67,510.06 (Nov 8 2021) -> $15,755.75 (Nov 21 2022) -76.7%, $1,000 -> $233, back above 2024-03-04.
            $1,000 bought Jan 1 2021/22/23/24/25 -> $1,517 / $934 / $2,684 / $1,008 / $460 today.
            Fed: raised 1/4 point to 4-4.25% on Dec 9 2026 (12-0), second raise since Sep 2026, after 3 cuts in late 2025.
<direction> Family: Coins as Data (main) on a new "night fairground" look (STYLE=bold base, own backgrounds). Hero
            object: Dev's $1,000 as a jar of 100 orange $10 coins; governing rule: the jar HUD (top right) always shows
            what Dev's $1,000 is worth at the moment the scene is talking about. Devices: Real-Data Coaster (chapter 1,
            the strongest: the track IS the daily close, Penny rides the cart down), Coin Jar, Comeback Ladder, Three
            Rides (Timeline Slam: each crash normalized to record day = 100), Ticket Booth (buy-date tickets). Anchor:
            Penny (cart rider / corner) + jar HUD. Palette: sky #0A1426 -> #18263E, bulbs #FFC857, rail cream
            #EDE6D6, bitcoin orange #F7931A (hero), drop red #EF4444, up mint #22C55E, mute #8FA3BF. Fonts: Bebas Neue
            (numbers, signs), Montserrat (labels).
            BANNED: purple/neon tech gradients, rockets, lens flares, particle spam, constant shake, plain crossfades,
            bouncy UI easing, fake HUD numbers, text over text, holds > 1 s without motion, made-up numbers (Dev is
            made up and said so; every price is FRED), real people, logos (no bitcoin logo: a plain orange coin with
            "$10"), clip-art, price predictions, buy/sell, "should", any claim about WHY the price moved.
<structure> 0:00 marquee $1,000 -> $358 over a jar of 36 coins, tickets OCT 5 2025 / DEC 16 2026, promise chips, Dev's
            ticket, 2 mystery stamps | The ride down (real coaster, cart rides, false-comeback hill, lowest since 2024)
            | Friday, December 4th (one-day ticket -18.7%, Dev -$80, worst since 2020, month -25%, subscribe) | 100
            coins (64 fly out, 36 left; New Year's buyer $503) | Comeback math (ladder +180%, 3 holes 50/64/67%) | Two
            old crashes (2 rides, record = 100) | Three rides side by side (depth bars + days since peak) | The day you
            bought (ticket booth) | What happened? (notice board + Fed step line, CONTEXT stamp) | What history can't
            tell us (2-ticket scale, fog ride) | Recap (4 tickets) + comment question
<build>     PIL scenes via engine.build; critically damped springs; mask-rise text; count-ups that settle hard; bulbs
            stepped on the 0.5 s grid; slow push on every scene; build dir channel/build/ep19_bitcoin_fell_64.
<gotchas>   caption band starts ~620: keep content above y=600. Short lines with "401(k)" fail Whisper (avoid). Say
            "close" (daily close), not "price at any moment". Pace check (--pace) BEFORE the full render.
<start>     --plan (voice, real timings) -> --pace -> --stills contact sheet -> harsh critique -> fix 3 worst -> render
"""
import csv
import json
import math
import os
import sys

os.environ.setdefault('STYLE', 'bold')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wk2_art import fmt_time  # noqa: E402
from engine import (build, narrate, compose, font, clamp, lerp, mix, penny, pace_report)  # noqa: E402

TITLE = "Bitcoin Fell 64%. What Happened?"
SLUG = 'ep19_bitcoin_fell_64'
OUT = os.path.join(HERE, 'out')
BUILD = os.environ.get('EP_BUILD', os.path.join(HERE, 'build', SLUG))

# ------------------------------------------------------------------ data --
D = json.load(open(os.path.join(HERE, 'data', 'ep19_numbers.json')))
C = D['current']
K17, K21 = D['crashes']['c2017'], D['crashes']['c2021']
ROWS = [(r[0], float(r[1])) for r in list(csv.reader(open(os.path.join(HERE, 'data', 'ep19_raw', 'CBBTCUSD.csv'))))[1:]
        if len(r) == 2 and r[1] not in ('', '.') and r[0] <= C['now_date']]
PX = dict(ROWS)
PEAK, NOWP, LOW = C['peak'], C['now'], C['low']
DROP = -C['drop_pct']                      # 64.2
DEV = C['k1000_now']                       # 357.53
DEV_DEC3 = 1000 * PX['2026-12-03'] / PEAK
DEV_DEC4 = 1000 * PX['2026-12-04'] / PEAK
DAY_LOSS = DEV_DEC3 - DEV_DEC4             # about $80
REB_PCT = (C['rebound_peak'] / C['mid_low'] - 1) * 100
COINS_LEFT = DEV / 10                      # 35.75 coins of $10
BUY = C['buy_1000']
FED_U = D['fed']['DFEDTARU']
DAYS = C['days_since_peak']


def norm_ride(peak_date, n_days=1150):
    """One crash as a ride: daily closes from the record day, record = 100."""
    i0 = next(i for i, (d, _) in enumerate(ROWS) if d == peak_date)
    p0 = ROWS[i0][1]
    return [100 * v / p0 for _, v in ROWS[i0:i0 + n_days]]


R17, R21, R25 = norm_ride(K17['peak_date']), norm_ride(K21['peak_date']), norm_ride(C['peak_date'])
RIDE = [(d, v) for d, v in ROWS if d >= '2025-09-01']


def deep_falls(th):
    """Dates where the close first sinks more than `th` below its running record (records set from 2016 on)."""
    hi, out, inside = 0, [], False
    for d, v in ROWS:
        if v >= hi:
            hi, inside = v, False
        if d >= '2016-01-01' and not inside and v <= hi * (1 - th):
            out.append(d)
            inside = True
    return out


def usd(v, cents=False):
    return f'${v:,.2f}' if cents else f'${v:,.0f}'


def pc(v):
    return f'{abs(v):.1f}%'


# ------------------------------------------------------------ palette --
SKY = ((10, 20, 38), (24, 38, 62))
SKY2 = ((12, 24, 44), (30, 34, 58))
BULB = (255, 200, 87)
RAIL = (237, 230, 214)
BTC, BTC_D = (247, 147, 26), (176, 96, 10)
RED = (239, 68, 68)
UP = (34, 197, 94)
MUTE = (143, 163, 191)
NIGHT = (8, 14, 26)
CREAMY = (250, 244, 232)
INKY = (24, 26, 34)
SIGN, LBL = 'BebasNeue', 'Montserrat'


# ------------------------------------------------------------ motion helpers --
def sp(u, w=15.0):
    """Spring for every entrance: rises fast, lands with no bounce."""
    return 0.0 if u <= 0 else 1 - (1 + w * u) * math.exp(-w * u)


def ln(x, i, f=0.0):
    if i >= len(x.L):
        return 1e9
    return x.L[i] + f * (x.E[i] - x.L[i])


def say_in(c, x, y, s, size, col, t, t0, fam=LBL, wt=800, anchor='mm', leave=None, w=14):
    """Text rising through a mask line; leaves in 0.2 s after `leave`."""
    k = sp(t - t0, w)
    if leave is not None and t > leave:
        k *= clamp(1 - (t - leave) / 0.2)
    if k <= 0.003:
        return 0
    c.text(x, y + 22 * (1 - min(1, k)), s, size, col, wt, anchor, a=clamp(k), family=fam, shadow=False)
    return k


def chip(c, x, y, s, bg, k, size=18, fg=INKY):
    if k <= 0.01:
        return
    s_ = 0.88 + 0.12 * clamp(k)
    f = font(int(size * s_), 800, LBL, 1)
    w = f.getlength(s) + 34
    c.rrect(x - w / 2, y - size * s_, x + w / 2, y + size * s_, 8, bg, a=clamp(k))
    c.text(x, y, s, int(size * s_), fg, 800, a=clamp(k), family=LBL, shadow=False)


def slam(c, x, y, s, col, k, size=40):
    """Fairground stamp: slams from 1.5x with a hard stop, slight tilt by offset lines."""
    if k <= 0.01:
        return
    s_ = 1 + 0.5 * (1 - clamp(k * 1.5))
    f = font(int(size * s_), 400, SIGN, 1)
    w = f.getlength(s) + 36 * s_
    h = size * 1.35 * s_
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 6, (0, 0, 0, 90), col, 4 * s_, a=clamp(k * 2))
    c.text(x, y + 2, s, int(size * s_), col, 400, a=clamp(k * 2), family=SIGN, shadow=False)


def count(t, t0, a, b, d=1.3):
    u = clamp((t - t0) / d)
    return lerp(a, b, 1 - (1 - u) ** 3)


# ------------------------------------------------------------ the fairground --
STARS = [((i * 197) % 1280, (i * 113) % 300, 1 + (i % 3) * 0.6) for i in range(46)]


def fair(c, t, ground=585, wheel=True):
    """Night fairground: stars, a slowly turning Ferris wheel, string lights stepped on the 0.5 s beat, the fence."""
    for i, (sx, sy, r) in enumerate(STARS):
        tw = 0.35 + 0.35 * math.sin(t * 1.7 + i)
        c.circle(sx, sy + 70, r, (255, 255, 255, int(120 * tw)))
    if wheel:
        wx, wy, wr = 1160, 300, 190
        c.circle(wx, wy, wr, None, (60, 78, 110), 3)
        c.circle(wx, wy, wr * 0.2, None, (60, 78, 110), 3)
        for j in range(10):
            a = t * 0.18 + j * math.pi / 5
            ex, ey = wx + wr * math.cos(a), wy + wr * math.sin(a)
            c.line([(wx, wy), (ex, ey)], (52, 68, 98), 2)
            c.rrect(ex - 11, ey - 4, ex + 11, ey + 14, 4, (70, 90, 126))
            c.circle(ex, ey, 4, BULB, a=0.5 + 0.5 * ((int(t * 2) + j) % 2))
        c.line([(wx - 70, ground), (wx, wy), (wx + 70, ground)], (52, 68, 98), 5)
    beat = int(t * 2)
    for i in range(33):  # scalloped string lights across the top
        x0 = -20 + i * 41
        y0 = 26 + 16 * math.sin(math.pi * ((i % 4) / 4)) ** 2
        if i < 32:
            c.line([(x0, y0), (x0 + 41, 26 + 16 * math.sin(math.pi * (((i + 1) % 4) / 4)) ** 2)], (40, 48, 64), 2)
        on = (i + beat) % 3 != 0
        c.circle(x0, y0 + 7, 9 if on else 6, (BULB[0], BULB[1], BULB[2], 50 if on else 0))
        c.circle(x0, y0 + 7, 4.5, BULB if on else (120, 96, 50))
    c.rrect(-10, ground, 1290, 740, 0, NIGHT)
    for xx in range(-10, 1300, 34):
        c.line([(xx, ground - 26), (xx, ground)], (34, 46, 68), 3)
    c.line([(-10, ground - 20), (1290, ground - 20)], (34, 46, 68), 3)
    c.line([(-10, ground - 6), (1290, ground - 6)], (34, 46, 68), 3)


def coin(c, x, y, r, a=1.0, label=True):
    c.circle(x, y + r * 0.18, r, BTC_D, a=a)
    c.circle(x, y, r, BTC, BTC_D, max(1.5, r * 0.12), a=a)
    if label and r >= 9:
        c.text(x, y + 1, '$10', int(r * 0.85), CREAMY, 400, a=a, family=SIGN, shadow=False)


def hud(c, t, val, enter=0.3, col=None, label="DEV'S $1,000 NOW"):
    """Persistent anchor: what Dev's $1,000 is worth at the moment the scene talks about."""
    k = sp(t - enter, 12)
    if k <= 0.01:
        return
    x0, y0, x1, y1 = 1010, 58, 1262, 112
    yy = -10 * (1 - k)
    c.rrect(x0, y0 + yy, x1, y1 + yy, 12, (6, 12, 24, 225), (70, 88, 120), 1.5, a=k)
    coin(c, x0 + 28, (y0 + y1) / 2 + yy, 14, a=k, label=False)
    c.text(x0 + 52, y0 + 17 + yy, label, 11, MUTE, 800, 'lm', a=k, family=LBL, shadow=False)
    v = val if isinstance(val, str) else usd(val)
    c.text(x0 + 52, y0 + 39 + yy, v, 26, col or (RED if not isinstance(val, str) and val < 1000 else UP), 400, 'lm',
           a=k, family=SIGN, shadow=False)


def rider(c, t, x=78, y=540, mood='happy', look=None, a=1.0):
    """Penny in the corner: hops every 2.5 s and changes where she looks, so no frame ever freezes."""
    ph = (t % 2.5) / 2.5
    hop = 16 * math.sin(math.pi * clamp(ph / 0.2)) if ph < 0.2 else 0
    looks = [(0.6, -0.4), (0.9, 0.0), (0.1, -0.8), (-0.5, -0.4)]
    penny(c, x, y - hop, 32, t, mood, look=look or looks[int(t / 2.5) % 4], a=a)


def src(c, t, s, t0=0.6):
    c.text(1252, 600, s, 11, (176, 190, 210), 600, 'rm', a=0.85 * sp(t - t0, 10), family=LBL, shadow=False)


def head(c, t, s, t0=0.15, y=96, size=46, col=CREAMY):
    say_in(c, 640, y, s, size, col, t, t0, fam=SIGN, wt=400)


def marquee(c, x, y, w, h, t, k, top, big, big_col, sub=None):
    """Fairground sign with chasing bulbs around the edge."""
    if k <= 0.01:
        return
    yy = y + 60 * (1 - k)
    c.rrect(x - w / 2 + 6, yy - h / 2 + 10, x + w / 2 + 6, yy + h / 2 + 10, 18, (0, 0, 0, 90), a=k)
    c.rrect(x - w / 2, yy - h / 2, x + w / 2, yy + h / 2, 18, (122, 24, 34), (255, 214, 120), 4, a=k)
    c.rrect(x - w / 2 + 22, yy - h / 2 + 22, x + w / 2 - 22, yy + h / 2 - 22, 10, (18, 12, 20), a=k)
    n = int((w + h) * 2 / 34)
    for i in range(n):
        u = i / n
        per = 2 * (w + h)
        d = u * per
        if d < w:
            px, py = x - w / 2 + d, yy - h / 2 + 11
        elif d < w + h:
            px, py = x + w / 2 - 11, yy - h / 2 + (d - w)
        elif d < 2 * w + h:
            px, py = x + w / 2 - (d - w - h), yy + h / 2 - 11
        else:
            px, py = x - w / 2 + 11, yy + h / 2 - (d - 2 * w - h)
        on = (i + int(t * 6)) % 4 != 0
        c.circle(px, py, 5, BULB if on else (110, 80, 40), a=k)
    c.text(x, yy - h / 2 + 58, top, 26, BULB, 400, a=k, family=SIGN, shadow=False)
    c.text(x, yy + 18, big, int(h * 0.42), big_col, 400, a=k, family=SIGN, shadow=False)
    if sub:
        c.text(x, yy + h / 2 - 46, sub, 16, MUTE, 800, a=k, family=LBL, shadow=False)


def jar(c, cx, cy, s, n_in, k=1.0, fly=None, t=0.0):
    """Glass jar with up to 100 coins in 10 rows; coins above n_in are drawn by `fly` (index -> (x, y, a)) or hidden."""
    if k <= 0.01:
        return
    w, h = 250 * s, 300 * s
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    c.rrect(x0 + 18 * s, y0 - 26 * s, x1 - 18 * s, y0 + 4 * s, 8 * s, (170, 186, 206), a=k)
    r = 10.5 * s
    for i in range(100):
        row, col = divmod(i, 10)
        px = x0 + 22 * s + col * 22.6 * s + (6 * s if row % 2 else 0)
        py = y1 - 20 * s - row * 26 * s
        if i < int(n_in):
            coin(c, px, py, r, a=k, label=s >= 1.0)
        elif i < n_in:  # the part-coin (35.75 coins = $357.50)
            coin(c, px, py, r, a=k * (n_in - int(n_in)), label=False)
        elif fly is not None:
            fx, fy, fa = fly(i, px, py)
            if fa > 0.01:
                coin(c, fx, fy, r, a=k * fa, label=False)
    c.rrect(x0, y0, x1, y1, 26 * s, (200, 220, 240, 26), (200, 220, 240), 3, a=k)
    c.line([(x0 + 16 * s, y0 + 30 * s), (x0 + 16 * s, y1 - 40 * s)], (255, 255, 255, 70), 5 * s)


def ticket(c, x, y, w, h, top, big, col, k, sub=None, big_size=None):
    """Fairground ticket stub with a perforation and notches."""
    if k <= 0.01:
        return
    yy = y + 40 * (1 - k)
    c.rrect(x - w / 2 + 5, yy - h / 2 + 7, x + w / 2 + 5, yy + h / 2 + 7, 8, (0, 0, 0, 80), a=k)
    c.rrect(x - w / 2, yy - h / 2, x + w / 2, yy + h / 2, 8, CREAMY, a=k)
    c.rrect(x - w / 2, yy - h / 2, x + w / 2, yy - h / 2 + 34, 8, col, a=k)
    for sx in (-1, 1):
        c.circle(x + sx * w / 2, yy + 6, 9, NIGHT, a=k)
    for i in range(int(w / 14)):
        c.circle(x - w / 2 + 10 + i * 14, yy + h / 2 - 34, 2, (190, 180, 160), a=k)
    c.text(x, yy - h / 2 + 18, top, 15, CREAMY, 800, a=k, family=LBL, shadow=False)
    c.text(x, yy + 6, big, big_size or int(h * 0.36), INKY, 400, a=k, family=SIGN, shadow=False)
    if sub:
        c.text(x, yy + h / 2 - 16, sub, 12, (110, 104, 92), 800, a=k, family=LBL, shadow=False)


def track_pts(series, box, lo, hi, step=1):
    x0, y0, x1, y1 = box
    n = len(series)
    pts = []
    for i in range(0, n, step):
        v = series[i]
        pts.append((x0 + (x1 - x0) * i / (n - 1), y1 - (y1 - y0) * (v - lo) / (hi - lo)))
    if (n - 1) % step:
        pts.append((x1, y1 - (y1 - y0) * (series[-1] - lo) / (hi - lo)))
    return pts


def coaster(c, pts, k, col=RAIL, ground=585, supports=True, width=5):
    """Rails along the real closes, drawn left to right as k goes 0 -> 1, with wooden supports to the ground."""
    m = max(2, int(len(pts) * clamp(k)))
    seg = pts[:m]
    if supports:
        for i in range(0, m, max(1, len(pts) // 34)):
            x, y = pts[i]
            c.line([(x, y + 6), (x, ground - 4)], (58, 72, 98), 3)
            if i % 2 == 0:
                c.line([(x, y + 40), (x + 16, ground - 4)], (46, 58, 82), 2)
    c.line([(x, y + 9) for x, y in seg], (150, 140, 120), width - 1)
    c.line(seg, col, width)


def cart(c, pts, u, t, mood='happy'):
    """The coaster cart with Penny in it, tilted to the slope at fraction u of the track."""
    u = clamp(u)
    i = min(len(pts) - 2, int(u * (len(pts) - 1)))
    f = u * (len(pts) - 1) - i
    (xa, ya), (xb, yb) = pts[i], pts[i + 1]
    x, y = lerp(xa, xb, f), lerp(ya, yb, f)
    j0, j1 = max(0, i - 3), min(len(pts) - 1, i + 3)
    ang = math.atan2(pts[j1][1] - pts[j0][1], pts[j1][0] - pts[j0][0])
    ca, sa = math.cos(ang), math.sin(ang)

    def rot(dx, dy):
        return (x + dx * ca - dy * sa, y + dx * sa + dy * ca)
    penny(c, x - 4 * sa, y - 34 - 4 * ca, 17, t, mood, look=(0.8, 0.3 if ang > 0.2 else -0.3))
    body = [rot(-30, -24), rot(30, -24), rot(26, -4), rot(-26, -4)]
    c.poly(body, RED, (120, 20, 20), 2)
    for dx in (-18, 18):
        wx, wy = rot(dx, -2)
        c.circle(wx, wy, 6, (40, 40, 48), (200, 200, 210), 2)


# --------------------------------------------------------------- scenes --
def s_hook(c, x):
    t = x.t
    fair(c, t)
    L1, LP, L3, L4 = (ln(x, i) for i in range(1, 5))  # 1 = "that's bitcoin", P = promise, 3 = Dev, 4 = pivot
    gone = sp(t - L3, 10)
    # frame 0: the payoff picture: marquee rolling $1,000 -> $358 over a jar that loses 64 coins
    a = 1 - gone
    if a > 0.01:
        v = count(t, 0.25, 1000, DEV, 1.6)
        marquee(c, 430, 210, 560, 250, t, a, "DEV'S $1,000 OF BITCOIN", usd(v), RED if t > 0.6 else CREAMY,
                'BOUGHT AT THE RECORD  ·  PRICED LAST NIGHT')

        def fly(i, px, py):
            u = clamp((t - 0.2 - 0.012 * (99 - i)) / 0.7)
            return (px - 380 * u ** 0.8, py - 260 * math.sin(math.pi * u * 0.8), 1 - u)
        jar(c, 940, 330, 0.95, COINS_LEFT, a, fly, t)
        for j, (xx, s, col) in enumerate(((330, 'OCT 5, 2025', BTC), (560, 'DEC 16, 2026', RED))):
            ticket(c, xx, 438, 190, 96, 'BOUGHT' if j == 0 else 'TODAY', s, col, sp(t - L1 - 0.3 - 1.0 * j, 13) * a,
                   big_size=30)
        slam(c, 940, 128, f'-{pc(DROP)}', RED, sp(t - L1 - 2.4, 18) * a, 44)
        for j, s in enumerate(('WHAT HAPPENED', 'WHAT IT DOES TO $1,000', 'WHAT HISTORY SHOWS')):
            chip(c, 230 + 410 * j, 545, s, (BULB, CREAMY, UP)[j], sp(t - LP - 0.4 - 1.3 * j, 14) * a, 17)
        return
    # Dev's ticket + the two open loops
    head(c, t, "DEV  ·  MADE-UP DELIVERY DRIVER  ·  TAMPA", L3 + 0.1, y=92, size=36)
    ticket(c, 640, 250, 400, 170, 'ADMIT ONE  ·  OCT 5, 2025', usd(1000), BTC, sp(t - L3 - 0.5, 13),
           sub=f'RECORD CLOSE {usd(PEAK)}')
    penny(c, 330, 300, 46, t, 'happy', look=(0.8, -0.2), a=sp(t - L3 - 0.9, 12), wave=True)
    slam(c, 400, 470, f'ONE DAY: -{pc(C["big_day_pct"])}', RED, sp(t - L4 - 0.5, 18), 40)
    slam(c, 880, 470, '2018: ?', BULB, sp(t - L4 - 3.0, 18), 40)


def s_ride(c, x):
    t = x.t
    fair(c, t, wheel=False)
    L1, L2, L3 = ln(x, 1), ln(x, 2), ln(x, 3)
    head(c, t, 'THE RIDE DOWN  ·  EVERY DAILY CLOSE', 0.2, y=92, size=38)
    box = (90, 150, 1190, 520)
    pts = track_pts([v for _, v in RIDE], box, 30000, 130000, 2)
    kd = sp(t - 0.6, 2.2)
    coaster(c, pts, kd)
    idx = {d: i for i, (d, _) in enumerate(RIDE)}

    def u_of(d):
        return idx[d] / (len(RIDE) - 1)
    # the cart rides the line as each line names a date
    u = 0.0
    keys = [(L1 + 0.2, u_of(C['peak_date'])), (L1 + 3.0, u_of('2026-01-01')), (L2 + 0.4, u_of(C['mid_low_date'])),
            (L2 + 3.2, u_of(C['rebound_date'])), (L3 + 0.6, u_of(C['low_date'])), (L3 + 4.6, 1.0)]
    prev_t, prev_u = 0.0, u_of('2025-09-01')
    u = prev_u
    for kt, ku in keys:
        if t >= kt:
            u = lerp(prev_u, ku, sp(t - kt, 5))
            prev_u = u if t > kt + 1.2 else prev_u
        prev_t = kt
    # recompute cleanly: sum of springs between keyframes
    u = u_of('2025-09-01')
    last = u
    for kt, ku in keys:
        u += (ku - last) * sp(t - kt, 5)
        last = ku
    cart(c, pts, u, t, 'shocked' if u > u_of(C['rebound_date']) + 0.02 else 'happy')

    def flag(d, s, col, t0, dy=-46):
        k = sp(t - t0, 13)
        if k <= 0.01:
            return
        px, py = pts[min(len(pts) - 1, idx[d] // 2)]
        c.line([(px, py - 8), (px, py + dy * k)], col, 2, a=k)
        chip(c, px, py + dy * k - 14 * (1 if dy < 0 else -1), s, col, k, 15)
    flag(C['peak_date'], f"OCT 5, 2025  {usd(PEAK)}", BTC, L1 + 0.6)
    flag('2026-01-01', f"JAN 1  {usd(C['jan1'])}", CREAMY, L1 + 3.3)
    flag(C['mid_low_date'], f"JUNE 30  {usd(C['mid_low'])}", MUTE, L2 + 0.7, 50)
    flag(C['rebound_date'], f"+{REB_PCT:.1f}%", UP, L2 + 3.5)
    flag(C['low_date'], f"DEC 4  {usd(LOW)}", RED, L3 + 0.9, 48)
    kl = sp(t - L3 - 2.4, 12)
    if kl > 0.01:
        y_prev = box[3] - (box[3] - box[1]) * (C['prev_lower'] - 30000) / 100000
        c.line([(box[0], y_prev), (box[0] + (box[2] - box[0]) * kl, y_prev)], (239, 68, 68, 150), 2)
        chip(c, 300, y_prev + 22, 'LOWEST CLOSE SINCE FEB 2024', RED, kl, 14, fg=CREAMY)
    hud(c, t, 1000 * NOWP / PEAK if t > L3 + 4.6 else 1000 * (PX[RIDE[min(len(RIDE) - 1, int(u * (len(RIDE) - 1)))][0]]) / PEAK
        if u >= u_of(C['peak_date']) else 1000, 0.5)
    src(c, t, 'Data: FRED, Coinbase Bitcoin (CBBTCUSD), daily close', 0.8)


def s_day(c, x):
    t = x.t
    fair(c, t)
    L1, L2, L3, L4 = (ln(x, i) for i in range(1, 5))
    head(c, t, 'FRIDAY, DECEMBER 4TH', 0.2)
    # a giant one-day ticket that tears
    k = sp(t - 0.5, 12) * (1 - sp(t - L3 - 0.2, 10))
    if k > 0.01:
        ticket(c, 420, 300, 380, 230, 'DEC 3 CLOSE', usd(count(t, L1 + 0.4, C['big_day_from'], C['big_day_from'], 0.1)),
               CREAMY if t < L1 else MUTE, k, sub='THURSDAY', big_size=70)
        k2 = sp(t - L1 - 1.6, 13) * (1 - sp(t - L3 - 0.2, 10))
        ticket(c, 860, 300, 380, 230, 'DEC 4 CLOSE', usd(count(t, L1 + 1.6, C['big_day_from'], C['big_day_to'], 1.2)),
               RED, k2, sub='FRIDAY', big_size=70)
        if k2 > 0.5:
            c.poly([(632, 290), (652, 300), (632, 310)], CREAMY, a=k2)
        slam(c, 640, 480, f'-{pc(C["big_day_pct"])} IN ONE DAY', RED, sp(t - L1 + 0.3 - 3.2, 18) if t > L1 + 2.9 else 0, 46)
    if t > L2 and t < L3 + 0.4:
        kk = sp(t - L2 - 0.2, 12)
        say_in(c, 640, 560, f"DEV'S $1,000: {usd(DEV_DEC3)} -> {usd(DEV_DEC4)}  (-{usd(DAY_LOSS)})", 22, BULB, t,
               L2 + 0.4, leave=L3 + 0.1)
    # worst day since 2020 + the month
    if t >= L3:
        kq = sp(t - L3 - 0.3, 12)
        for j, (yr, pct, col) in enumerate((('MAR 12, 2020', C['worse_day_before_pct'], MUTE),
                                             ('DEC 4, 2026', C['big_day_pct'], RED))):
            kb = sp(t - L3 - 0.5 - 0.9 * j, 12)
            y = 210 + 90 * j
            wb = 9 * abs(pct) * kb
            c.rrect(260, y - 26, 260 + wb, y + 26, 8, col, a=kb)
            c.text(250, y, yr, 20, CREAMY, 800, 'rm', a=kb, family=LBL, shadow=False)
            c.text(272 + wb, y, f'-{pc(pct)}', 36, col, 400, 'lm', a=kb, family=SIGN, shadow=False)
        chip(c, 640, 400, 'WORST SINGLE DAY SINCE MARCH 2020', BULB, kq * sp(t - L3 - 2.2, 12), 18)
        km = sp(t - L3 - 4.0, 12) * (1 - sp(t - L4 - 0.2, 10))
        ticket(c, 960, 300, 300, 120, 'DEC 1 -> DEC 16', f'-{pc(C["month_pct"])}', RED, km, big_size=48)
    if t >= L4:
        ks = sp(t - L4 - 0.2, 12)
        chip(c, 640, 520, 'SUBSCRIBE  ·  ONE BIG MONEY MOVE, EXPLAINED, EVERY WEEK', RED, ks, 18, fg=CREAMY)
        penny(c, 1110, 470, 40, t, 'happy', look=(-0.7, -0.3), a=ks, wave=True)
    hud(c, t, DEV_DEC4 if t < L4 else DEV, 0.4)
    rider(c, t, mood='shocked' if L1 + 3 < t < L3 + 3 else 'happy')
    src(c, t, 'Data: FRED CBBTCUSD (Coinbase), close to close', 0.8)


def s_jar(c, x):
    t = x.t
    fair(c, t)
    L1, L2, L3 = ln(x, 1), ln(x, 2), ln(x, 3)
    head(c, t, '100 COINS, $10 EACH', 0.2)
    L0 = ln(x, 0)
    n = 100 if t < L1 + 0.6 else lerp(100, COINS_LEFT, clamp((t - L1 - 0.6) / 2.6))

    def fly(i, px, py):
        t_out = L1 + 0.6 + 2.6 * (99 - i) / 64
        u = clamp((t - t_out) / 0.8)
        return (px + 420 * u, py - 240 * math.sin(math.pi * u * 0.7), 1 - u)
    kj = sp(t - 0.4, 11)
    jar(c, 470, 330, 1.05, n if t > L0 + 2.0 else 100 * sp(t - 0.4, 3), kj, fly, t)
    kc = sp(t - L0 - 3.0, 12)
    if kc > 0.01:
        v = 10 * n
        c.text(860, 250, usd(v), 92, RED if v < 999 else CREAMY, 400, a=kc, family=SIGN, shadow=False)
        c.text(860, 310, f'{int(round(n)) if n > 99.5 else n:.2f}'.rstrip('0').rstrip('.') + ' COINS LEFT' if n < 99.5
               else '100 COINS IN THE JAR', 18, MUTE, 800, a=kc, family=LBL, shadow=False)
    slam(c, 860, 390, '64 COINS GONE', RED, sp(t - L1 - 3.4, 18), 40)
    if t >= L2:
        kn = sp(t - L2 - 0.3, 12)
        ticket(c, 860, 500, 330, 110, "BOUGHT NEW YEAR'S DAY 2026", f'$1,000 -> {usd(BUY["2026-01-01"])}', RED, kn,
               big_size=40)
    hud(c, t, 10 * n, 0.4)
    rider(c, t, mood='shocked' if L1 + 1 < t < L2 else 'happy')


def s_ladder(c, x):
    t = x.t
    fair(c, t, wheel=False)
    L1, L2, L3 = ln(x, 1), ln(x, 2), ln(x, 3)
    head(c, t, 'THE COMEBACK MATH', 0.2)
    if t < L2 + 0.2:
        a = 1 - clamp((t - L2) / 0.2)
        base, top = 520, 160
        y358 = base - (base - top) * 358 / 1000
        kb = sp(t - 0.5, 10) * a
        c.rrect(560, y358, 720, base, 8, BTC, a=kb)
        c.text(640, y358 - 26, '$358', 40, BTC, 400, a=kb, family=SIGN, shadow=False)
        kl = sp(t - L1 - 0.5, 6) * a
        if kl > 0.01:
            yt = base - (base - y358) - (y358 - top) * kl
            for xx in (520, 760):
                c.line([(xx, y358), (xx, yt)], RAIL, 5, a=a)
            for r in range(int((y358 - yt) / 26)):
                c.line([(520, y358 - 26 * (r + 1)), (760, y358 - 26 * (r + 1))], RAIL, 3, a=a)
            c.line([(500, top), (780, top)], UP, 3, a=kl)
            c.text(800, top, '$1,000', 34, UP, 400, 'lm', a=kl, family=SIGN, shadow=False)
        slam(c, 980, 330, f'+{C["comeback_pct"]:.0f}% TO GET BACK', UP, sp(t - L1 - 1.6, 18) * a, 40)
        say_in(c, 300, 330, 'DOWN 64%', 44, RED, t, 0.6, fam=SIGN, wt=400, leave=L2)
        return
    # three holes: lose 50% / 64% / two-thirds -> gain needed
    for j, (lose, need) in enumerate(((50, 100), (DROP, C['comeback_pct']), (66.7, 200))):
        kk = sp(t - L2 - 0.3 - 1.1 * j, 12)
        if kk <= 0.01:
            continue
        cx = 300 + 340 * j
        depth = 3.6 * lose * kk
        c.rrect(cx - 90, 230, cx + 90, 230 + depth, 6, (4, 8, 16), (60, 76, 104), 2, a=kk)
        for xx in (cx - 30, cx + 30):
            c.line([(xx, 230 + depth - 4), (xx, 200)], RAIL, 4, a=kk)
        for r in range(int(depth / 24)):
            c.line([(cx - 30, 230 + depth - 24 * (r + 1)), (cx + 30, 230 + depth - 24 * (r + 1))], RAIL, 3, a=kk)
        c.text(cx, 180, f'LOSE {lose:.0f}%' if j != 2 else 'LOSE 2/3', 30, RED, 400, a=kk, family=SIGN, shadow=False)
        chip(c, cx, 230 + depth + 30, f'NEED +{need:.0f}%', UP, sp(t - L2 - 0.9 - 1.1 * j, 14), 18)
    hud(c, t, DEV, 0.4)
    rider(c, t)


def ride_panel(c, series, box, k, col, t, lo=0, hi=110, label=None):
    pts = track_pts(series, box, lo, hi, 4)
    coaster(c, pts, k, col, ground=box[3] + 8, supports=False, width=4)
    return pts


def s_old(c, x):
    t = x.t
    fair(c, t, wheel=False)
    L = [ln(x, i) for i in range(6)]
    head(c, t, 'TWO OLD CRASHES  ·  RECORD DAY = 100', 0.2, size=40)
    for j, (K, R, col, t0) in enumerate(((K17, R17, BTC, L[0]), (K21, R21, BULB, L[3]))):
        box = (110, 160 + 210 * j, 1120, 330 + 210 * j)
        ka = sp(t - t0 - 0.2, 10)
        if ka <= 0.01:
            continue
        c.line([(box[0], box[1] + (box[3] - box[1]) * 10 / 110), (box[2], box[1] + (box[3] - box[1]) * 10 / 110)],
               (90, 110, 140), 1, a=ka)
        c.text(box[0] - 8, box[1] + (box[3] - box[1]) * 10 / 110, '100', 13, MUTE, 800, 'rm', a=ka, family=LBL,
               shadow=False)
        kd = sp(t - t0 - 0.6, 1.6)
        n_back = K['days_peak_to_back'] + 2
        pts = ride_panel(c, R[:n_back], box, kd, col, t)
        il = K['days_peak_to_low']
        lx = box[0] + (box[2] - box[0]) * il / (n_back - 1)
        ly = box[3] - (box[3] - box[1]) * (100 * K['low'] / K['peak']) / 110
        kl = sp(t - (L[1] if j == 0 else L[4]) - 0.5, 13)
        c.text(box[0] + 4, box[1] - 4, f"{K['peak_date'][:4]}  RECORD {usd(K['peak'])}", 22, col, 400, 'lm', a=ka,
               family=SIGN, shadow=False)
        chip(c, lx, ly + 24, f"-{pc(K['drop_pct'])}  ·  $1,000 -> {usd(K['k1000_low'])}", RED, kl, 15, fg=CREAMY)
        kb = sp(t - (L[2] if j == 0 else L[5]) - 0.4, 13)
        back = {'c2017': 'BACK ABOVE: NOV 2020', 'c2021': 'BACK ABOVE: MAR 2024'}['c2017' if j == 0 else 'c2021']
        chip(c, box[2] - 80, box[1] + 18, back, UP, kb, 15)
    hud(c, t, usd(K17['k1000_low']) if t < L[3] else usd(K21['k1000_low']), 0.4, RED, label='$1,000 AT THE BOTTOM')
    src(c, t, 'Data: FRED CBBTCUSD (Coinbase), daily close', 0.8)


def s_three(c, x):
    t = x.t
    fair(c, t, wheel=False)
    L1, L2, L3 = ln(x, 1), ln(x, 2), ln(x, 3)
    head(c, t, 'THREE RIDES, SIDE BY SIDE', 0.2)
    L0 = ln(x, 0)
    rows = (('2017-18', K17['drop_pct'], K17['days_peak_to_low'], BTC), ('2021-22', K21['drop_pct'],
            K21['days_peak_to_low'], BULB), ('NOW', C['drop_pct'], DAYS, RED))
    for j, (name, pct, d, col) in enumerate(rows):
        kk = sp(t - L0 - 2.6 - 0.8 * j, 12)
        if kk <= 0.01:
            continue
        y = 200 + 100 * j
        c.text(200, y, name, 34, col, 400, 'rm', a=kk, family=SIGN, shadow=False)
        wb = 6.4 * abs(pct) * kk
        c.rrect(220, y - 28, 220 + wb, y + 28, 8, col, a=kk)
        c.text(232 + wb, y, f'-{pc(pct)}' + ('  SO FAR' if name == 'NOW' else ''), 34, col, 400, 'lm', a=kk,
               family=SIGN, shadow=False)
        kd = sp(t - L1 - 0.6 - 0.8 * j, 12)
        if kd > 0.01:
            s = f'{d} DAYS TO THE BOTTOM' if name != 'NOW' else f'{d} DAYS SINCE THE TOP'
            chip(c, 1010, y, s, CREAMY if name != 'NOW' else BULB, kd, 15)
    kq = sp(t - L2 - 0.3, 12)
    slam(c, 640, 530, 'IS THE BOTTOM IN?  NOBODY KNOWS', BULB, kq, 34)
    hud(c, t, DEV, 0.4)
    rider(c, t, mood='happy')


def s_booth(c, x):
    t = x.t
    fair(c, t, wheel=False)
    L1, L2, L3 = ln(x, 1), ln(x, 2), ln(x, 3)
    head(c, t, '$1,000 OF BITCOIN, BY THE DAY YOU BOUGHT', 0.2, size=40)
    # booth window frame
    c.rrect(80, 140, 1200, 570, 16, None, (122, 24, 34), 10)
    L0 = ln(x, 0)
    order = [('2023-01-01', 'JAN 1, 2023', L0 + 3.2), ('2021-01-01', 'JAN 1, 2021', L0 + 6.6),
             ('2024-01-01', 'JAN 1, 2024', L1 + 0.2), ('2022-01-01', 'JAN 1, 2022', L1 + 3.2),
             ('2025-01-01', 'JAN 1, 2025', L2 + 0.2), (C['peak_date'], 'OCT 5, 2025', L2 + 1.8)]
    for j, (d, s, t0) in enumerate(order):
        v = BUY[d]
        col = UP if v > 1010 else (BULB if v >= 990 else RED)
        cx = 230 + 165 * j
        ticket(c, cx, 330 + (j % 2) * 70, 150, 150, s, usd(count(t, t0 + 0.3, 1000, v, 1.0)), col, sp(t - t0, 13),
               sub='TODAY', big_size=40)
    kq = sp(t - L2 - 4.6, 12)
    chip(c, 640, 545, 'SAME COIN, VERY DIFFERENT STORIES', BULB, kq, 18)
    hud(c, t, DEV, 0.4)
    src(c, t, 'Data: FRED CBBTCUSD (Coinbase), close on each date vs Dec 16, 2026', 0.8)


def s_why(c, x):
    t = x.t
    fair(c, t, wheel=False)
    L1, L2, L3 = ln(x, 1), ln(x, 2), ln(x, 3)
    head(c, t, 'SO, WHAT HAPPENED?', 0.2)
    if t < L1 + 0.2:
        a = 1 - clamp((t - L1) / 0.2)
        for j, s in enumerate(('RATES?', 'FEAR?', 'SELLING?', 'NEWS?', 'HYPE?')):
            kk = sp(t - 0.6 - 0.45 * j, 14) * a
            chip(c, 230 + 205 * j, 260 + 60 * (j % 2), s, (60, 72, 96), kk, 22, fg=CREAMY)
        say_in(c, 640, 440, 'MANY REASONS AT ONCE  ·  NONE PROVABLE', 26, BULB, t, 2.4, leave=L1)
        return
    # the notice board + the Fed step line (upper limit of the target range, from FRED)
    kb = sp(t - L1 - 0.3, 12)
    c.rrect(110, 160, 600, 470, 12, CREAMY, (122, 24, 34), 6, a=kb)
    c.text(355, 200, 'NOTICE  ·  DEC 9, 2026', 26, (122, 24, 34), 400, a=kb, family=SIGN, shadow=False)
    say_in(c, 355, 270, 'THE FED RAISED ITS', 24, INKY, t, L1 + 1.2)
    say_in(c, 355, 305, 'KEY RATE BY 0.25', 24, INKY, t, L1 + 1.4)
    say_in(c, 355, 375, '4.00 - 4.25%', 56, RED, t, L1 + 3.0, fam=SIGN, wt=400)
    say_in(c, 355, 435, 'federalreserve.gov, FOMC statement', 13, (110, 104, 92), t, L1 + 3.2, wt=700)
    ks = sp(t - L2 - 0.2, 8)
    if ks > 0.01:
        ch = FED_U['changes']
        steps = [('2025-01-01', ch[0][2])] + [(d, b) for d, a_, b in ch[1:]] + [('2026-12-17', ch[-1][2])]
        x0, x1, y0, y1 = 660, 1190, 200, 430
        d0, d1 = 2025.0, 2027.0

        def fx(d):
            yy, mm, dd = (int(p) for p in d.split('-'))
            return x0 + (x1 - x0) * ((yy + (mm - 1) / 12 + dd / 365) - d0) / (d1 - d0)

        def fy(v):
            return y1 - (y1 - y0) * (v - 3.5) / 1.25
        pts = []
        for i, (d, v) in enumerate(steps):
            if i:
                pts.append((fx(d), fy(steps[i - 1][1])))
            pts.append((fx(d), fy(v)))
        m = max(2, int(len(pts) * ks))
        c.line(pts[:m], BULB, 4)
        c.text(x0, y1 + 24, '2025', 18, MUTE, 400, 'lm', family=SIGN, shadow=False)
        c.text(fx('2026-01-01'), y1 + 24, '2026', 18, MUTE, 400, 'mm', family=SIGN, shadow=False)
        c.text(x1, y0 - 24, 'FED RATE (TOP OF RANGE)', 14, MUTE, 800, 'rm', family=LBL, shadow=False)
        for j, (d, a_, b) in enumerate(ch[1:]):
            kk = sp(t - L2 - 0.6 - 0.3 * j, 14)
            chip(c, fx(d), fy(b) + (26 if b < a_ else -26), 'CUT' if b < a_ else 'RAISE', UP if b < a_ else RED, kk,
                 12, fg=INKY if b < a_ else CREAMY)
    slam(c, 640, 530, 'CONTEXT, NOT THE CAUSE', BULB, sp(t - L3 - 2.8, 18), 34)
    hud(c, t, DEV, 0.4)
    src(c, t, 'Data: FRED DFEDTARU; FOMC statement, Dec 9, 2026', 0.8)


def s_cant(c, x):
    t = x.t
    fair(c, t, wheel=False)
    L1, L2, L3 = ln(x, 1), ln(x, 2), ln(x, 3)
    head(c, t, "WHAT HISTORY CAN'T TELL US", 0.2)
    slam(c, 640, 300, 'THE PART MOST VIDEOS SKIP', BULB, sp(t - 1.2, 16) * (1 - clamp((t - L1) / 0.25)), 44)
    if t < L2 + 0.2:
        a = 1 - clamp((t - L2) / 0.2)
        kc = sp(t - L1 - 0.2, 12) * a
        ticket(c, 330, 300, 330, 160, 'PRICE RECORD STARTS', 'DEC 2014', MUTE, kc, sub=f'{usd(C["series_start_price"])} A COIN', big_size=56)
        for j, (s, col) in enumerate((('2017-18', BTC), ('2021-22', BULB))):
            kk = sp(t - L1 - 1.8 - 0.8 * j, 13) * a
            ticket(c, 760 + 230 * j, 300, 200, 160, 'CRASH + COMEBACK', s, col, kk, big_size=46)
        chip(c, 875, 450, 'TWO IS A TINY SAMPLE', BULB, sp(t - L1 - 4.0, 13) * a, 18)
        return
    # the fog ride: the track runs into fog and splits three ways
    kf = sp(t - L2 - 0.2, 8)
    pts = track_pts([v for v in R25], (90, 200, 640, 500), 0, 110, 4)
    coaster(c, pts, kf, RED, ground=585, supports=False)
    ex, ey = pts[-1]
    for j, (dy, s) in enumerate(((-180, 'FASTER?'), (0, 'SLOWER?'), (120, 'NEVER?'))):
        kk = sp(t - L2 - 1.4 - 0.6 * j, 10)
        if kk <= 0.01:
            continue
        c.line([(ex, ey), (ex + 220 * kk, ey + dy * kk * 0.5), (ex + 380 * kk, ey + dy * kk)], (237, 230, 214, 110), 4)
        chip(c, ex + 440, ey + dy, s, (60, 72, 96), kk, 18, fg=CREAMY)
    for i in range(6):  # drifting fog bands
        fx = 650 + ((t * 30 + i * 140) % 700) - 100
        c.rrect(fx, 180 + i * 62, fx + 320, 220 + i * 62, 20, (200, 210, 230, 26))
    if t >= L3:
        kq = sp(t - L3 - 0.4, 12)
        ticket(c, 330, 520, 320, 130, '$1,000 AT THE TOP, TWICE', f'-> {usd(K17["k1000_low"])} / {usd(K21["k1000_low"])}',
               RED, kq, sub='THEN 2 TO 3 YEARS BACK', big_size=40)
    hud(c, t, DEV, 0.4)
    rider(c, t, mood='happy')


def s_recap(c, x):
    t = x.t
    fair(c, t, wheel=False)
    L1, L2 = ln(x, 1), ln(x, 2)
    if t < L1 + 0.2:
        a = 1 - clamp((t - L1) / 0.2)
        head(c, t, 'RECAP', 0.2)
        items = ((f'-{pc(DROP)}', 'FROM THE RECORD', RED), (usd(DEV), "DEV'S $1,000", RED),
                 (f'-{pc(C["big_day_pct"])}', 'ONE DAY, DEC 4', RED), (f'+{C["comeback_pct"]:.0f}%', 'TO GET BACK', UP),
                 ('2-3 YRS', 'PAST COMEBACKS', BULB))
        for j, (big, s, col) in enumerate(items):
            kk = sp(t - 0.5 - 1.6 * j, 13) * a
            ticket(c, 160 + 240 * j, 320 + (j % 2) * 40, 210, 150, s, big, col, kk, big_size=50)
        return
    kq = sp(t - L1 - 0.2, 12)
    c.text(640, 230, 'RIDING IT OUT, OR', 52, CREAMY, 400, a=kq, family=SIGN, shadow=False)
    c.text(640, 300, 'WATCHING FROM THE GROUND?', 52, BULB, 400, a=kq, family=SIGN, shadow=False)
    say_in(c, 640, 360, 'TELL ME IN THE COMMENTS', 20, MUTE, t, ln(x, 1, 0.5), wt=800)
    penny(c, 1100, 470, 44, t, 'happy', look=(-0.7, -0.4), a=kq, wave=True)
    chip(c, 640, 460, 'SUBSCRIBE FOR THE NEXT BIG MONEY MOVE, EXPLAINED', RED, sp(t - L2, 12), 18, fg=CREAMY)
    say_in(c, 640, 520, 'Education only, not financial advice.', 15, MUTE, t, ln(x, 2, 0.5), wt=700)


# --------------------------------------------------------------- script --
SCENES = [
    dict(draw=s_hook, bg=SKY, cam=(1.0, 1.05), lines=[
        f"!Your {{$1,000|thousand dollars}} is now {usd(DEV)}.",
        "That's a thousand dollars of bitcoin, bought on its record day in October 2025, and priced last night.",
        "By the end, you'll know what happened, what a fall like this does to an ordinary thousand dollars, and what "
        "the last two crashes show. And what they don't. Explained simply.",
        f"Picture Dev, a made-up delivery driver in Tampa. On October 5th, 2025, bitcoin closed at a record "
        f"{usd(PEAK)}, and Dev put in a thousand dollars.",
        "!Since then, one single day took almost a fifth of it. And there's a number from 2018 that's even scarier. "
        "We'll get there.",
    ], punch=lambda L: [0.9, L[4] + 0.5],
        sfx=lambda L: [(0.25, 'down'), (0.6, 'tick'), (1.2, 'tick'), (1.9, 'hit'), (L[1] + 0.3, 'pop'),
                       (L[1] + 1.3, 'pop')] + [(L[2] + 0.4 + 1.3 * j, 'pop') for j in range(3)]
        + [(L[3] + 0.1, 'whoosh'), (L[3] + 0.5, 'ding'), (L[4] + 0.5, 'hit'), (L[4] + 3.0, 'hit')]),
    dict(draw=s_ride, bg=SKY2, chapter='The ride down', cam=(1.0, 1.04), lines=[
        "Here's the whole ride, drawn from Coinbase's real closing price, one day at a time. Hold on to your seat.",
        f"The top: {usd(PEAK)}, on October 5th, 2025. By New Year's Day, it had already slid to {usd(C['jan1'])}.",
        f"Then came a false comeback. From a summer low of {usd(C['mid_low'])} at the end of June, it climbed "
        f"{pc(REB_PCT)} by early October.",
        f"And then it gave all of that back, and more. On December 4th, it closed at {usd(LOW)}, the lowest since "
        f"February 2024. Last night's close: {usd(NOWP)}.",
    ], punch=lambda L: [L[3] + 0.9],
        sfx=lambda L: [(0.2, 'whoosh'), (0.6, 'riser'), (L[1] + 0.6, 'ding'), (L[1] + 3.3, 'down'), (L[2] + 0.7, 'pop'),
                       (L[2] + 3.5, 'ding'), (L[3] + 0.6, 'whoosh'), (L[3] + 0.9, 'hit'), (L[3] + 2.4, 'pop')]),
    dict(draw=s_day, bg=SKY, chapter='Friday, December 4th', lines=[
        "Now, the scariest day on that ride: Friday, December 4th.",
        f"From one day's close to the next, the price went from {usd(C['big_day_from'])} to {usd(C['big_day_to'])}. "
        f"That's {pc(C['big_day_pct'])}, gone in a single day.",
        f"For Dev's thousand dollars, that one day alone took about {usd(round(DAY_LOSS, -1))}.",
        f"It was bitcoin's worst day since March 2020. And it capped a rough month: since December 1st, the price is "
        f"down {pc(C['month_pct'])}. About a quarter, in just over two weeks.",
        "If plain-number breakdowns like this help, subscribe. Every week, we explain one big money move.",
    ], punch=lambda L: [L[1] + 3.0],
        sfx=lambda L: [(0.2, 'whoosh'), (0.5, 'pop'), (L[1] + 1.6, 'pop'), (L[1] + 2.9, 'down'), (L[1] + 3.0, 'hit'),
                       (L[2] + 0.4, 'tick'), (L[3] + 0.5, 'pop'), (L[3] + 1.4, 'pop'), (L[3] + 4.0, 'hit'),
                       (L[4] + 0.2, 'ding')]),
    dict(draw=s_jar, bg=SKY2, chapter='What 64% does to $1,000', lines=[
        f"So what does a {pc(DROP)} fall actually do to an ordinary thousand dollars? Let's make it coins: a jar of "
        "a hundred coins, ten dollars each. That's Dev's money on the record day.",
        f"A fall this size takes sixty-four coins out of the jar. Dev has just under thirty-six left. {usd(DEV)}.",
        f"And you didn't have to buy at the very top to feel it. A thousand dollars put in on New Year's Day this year "
        f"is now about {usd(BUY['2026-01-01'])}. Cut in half in under a year.",
    ], sfx=lambda L: [(0.4, 'whoosh')] + [(0.5 + 0.06 * i, 'tick') for i in range(0, 20, 2)]
        + [(L[1] + 0.6 + 0.35 * i, 'pop') for i in range(8)] + [(L[1] + 3.4, 'hit'), (L[2] + 0.3, 'ding')]),
    dict(draw=s_ladder, bg=SKY, chapter='The comeback math', lines=[
        "Here's the part that surprises most people. To get back to even, you don't need a 64% rise.",
        f"From {usd(DEV)}, you need about {C['comeback_pct']:.0f}% just to get back to a thousand dollars. The price "
        "would have to nearly triple.",
        "That's how falls work. Lose half, and you need a 100% gain to undo it. Lose two-thirds, and you need 200%. "
        "The deeper the hole, the longer the ladder out.",
        "None of that means it can't happen. Bitcoin has climbed out of deeper holes before. Which brings us to that "
        "number from 2018.",
    ], punch=lambda L: [L[1] + 1.6],
        sfx=lambda L: [(0.2, 'whoosh'), (0.5, 'pop'), (L[1] + 0.5, 'riser'), (L[1] + 1.6, 'hit'), (L[2] + 0.3, 'pop'),
                       (L[2] + 1.4, 'pop'), (L[2] + 2.5, 'pop'), (L[3] + 0.3, 'whoosh')]),
    dict(draw=s_old, bg=SKY2, chapter='Two old crashes', lines=[
        f"December 2017. Bitcoin closes at a record {usd(K17['peak'])}.",
        f"One year later, it's {usd(K17['low'])}. Down {pc(K17['drop_pct'])}. A thousand dollars at the top became "
        f"{usd(K17['k1000_low'])}.",
        "Getting back above that old record took until November 2020. Almost three years from the peak, for anyone "
        "who held on the whole way.",
        f"Then, November 2021: a new record close of {usd(K21['peak'])}.",
        f"About a year later, {usd(K21['low'])}. Down {pc(K21['drop_pct'])}. That thousand dollars became "
        f"{usd(K21['k1000_low'])}.",
        "This time, the climb back took until March 2024. About two years and four months.",
    ], sfx=lambda L: [(0.2, 'whoosh'), (0.8, 'riser'), (L[1] + 0.5, 'hit'), (L[2] + 0.4, 'ding'), (L[3] + 0.2, 'whoosh'),
                      (L[3] + 0.8, 'riser'), (L[4] + 0.5, 'hit'), (L[5] + 0.4, 'ding')]),
    dict(draw=s_three, bg=SKY, chapter='Three crashes, side by side', lines=[
        f"Now put all three side by side. The last two went deeper than this one has, so far: "
        f"{K17['drop_pct'] * -1:.0f}% and {K21['drop_pct'] * -1:.0f}%, against {DROP:.0f}% today.",
        f"Both of those hit bottom about a year after the record. This one is now {DAYS} days, a little over fourteen "
        "months, past its top.",
        "So does history say a comeback is coming? Not exactly. We'll get to why. First, one more way to see this "
        "drop.",
    ], sfx=lambda L: [(0.2, 'whoosh')] + [(L[0] + 3.0 + 0.8 * j, 'pop') for j in range(3)]
        + [(L[1] + 0.6 + 0.8 * j, 'tick') for j in range(3)] + [(L[2] + 0.3, 'hit')]),
    dict(draw=s_booth, bg=SKY2, chapter='The day you bought', lines=[
        f"It depends a lot on the day you bought. If you put a thousand dollars into bitcoin on New Year's Day 2023, "
        f"it's worth about {usd(BUY['2023-01-01'])} today. At the start of 2021: {usd(BUY['2021-01-01'])}.",
        f"Bought at the start of 2024: about {usd(BUY['2024-01-01'])}, almost exactly even. The start of 2022: "
        f"{usd(BUY['2022-01-01'])}.",
        f"The start of 2025: {usd(BUY['2025-01-01'])}. And on the record day in October 2025: {usd(DEV)}. Same coin, "
        "very different stories.",
    ], sfx=lambda L: [(0.2, 'whoosh'), (L[0] + 0.2, 'pop'), (L[0] + 3.4, 'pop'), (L[1] + 0.2, 'pop'),
                      (L[1] + 3.2, 'pop'), (L[2] + 0.2, 'pop'), (L[2] + 1.8, 'down'), (L[2] + 4.6, 'ding')]),
    dict(draw=s_why, bg=SKY, chapter='So, what happened?', lines=[
        "So, what happened? The honest answer: prices like this move for many reasons at once, and nobody can prove "
        "which one mattered most.",
        "Here's one fact we can check. On December 9th, the Federal Reserve raised its key interest rate by a quarter "
        "point, to between 4 and 4.25%.",
        "That was its second raise since September, after three cuts in late 2025.",
        "Higher rates make your savings account pay a little more. But we can't measure how much of bitcoin's drop came from "
        "that, so treat it as context, not the cause.",
    ], sfx=lambda L: [(0.2, 'whoosh')] + [(0.6 + 0.45 * j, 'pop') for j in range(5)]
        + [(L[1] + 0.3, 'whoosh'), (L[1] + 3.0, 'hit'), (L[2] + 0.6, 'tick'), (L[2] + 1.5, 'tick'), (L[3] + 2.8, 'pop')]),
    dict(draw=s_cant, bg=SKY2, chapter="What history can't tell us", lines=[
        "And now, the part most crash videos skip: what the history can't tell us.",
        "This price record only starts in December 2014. In twelve years, it holds just two earlier crashes from a "
        "record high, and both came back. Two is a tiny sample.",
        "The next comeback could be faster, slower, or not happen at all. If anyone tells you the date, they're guessing.",
        f"What history does show is how rough the ride is. Twice, a thousand dollars at the top shrank to under "
        f"{{$250|two hundred fifty dollars}} before it recovered, and the trip back took two to three years.",
    ], sfx=lambda L: [(0.2, 'whoosh'), (L[1] + 0.2, 'pop'), (L[1] + 1.8, 'pop'), (L[1] + 2.6, 'pop'),
                      (L[2] + 0.2, 'riser'), (L[2] + 1.4, 'tick'), (L[2] + 2.0, 'tick'), (L[2] + 2.6, 'tick'),
                      (L[3] + 0.4, 'ding')]),
    dict(draw=s_recap, bg=SKY, chapter='Recap', tail=1.4, lines=[
        f"Quick recap. Bitcoin is down {pc(DROP)} from its record, so a thousand dollars at the top is now "
        f"{usd(DEV)}. One day in December took {pc(C['big_day_pct'])}. To get back, the price has to nearly triple. "
        "And the last two crashes went deeper, and took years to heal.",
        "!Your turn. Are you riding this one out, or watching from the ground? Tell me in the comments.",
        "If this made the drop easier to understand, subscribe for the next one. This video is education only, not "
        "financial advice.",
    ], punch=lambda L: [L[1] + 0.3],
        sfx=lambda L: [(0.5 + 1.6 * i, 'pop') for i in range(5)] + [(L[1] + 0.2, 'hit'), (L[2] + 0.3, 'ding')]),
]


def check_numbers():
    script = ' '.join(l for sc in SCENES for l in sc['lines'])
    words = len(script.split())
    assert D['url'] == 'https://fred.stlouisfed.org/graph/fredgraph.csv?id=CBBTCUSD&cosd=2014-01-01'
    assert D['last'] == '2026-12-16' and D['fetched'][:10] == '2026-12-17'
    assert ROWS[-1] == ('2026-12-16', 44591.69) and ROWS[0][0] == C['series_start'] == '2014-12-01'
    # the record and today
    assert max(v for _, v in ROWS) == PEAK == 124720.09 and C['peak_date'] == '2025-10-05' and PX['2025-10-05'] == PEAK
    assert NOWP == 44591.69 and DROP == 64.2 and abs((1 - NOWP / PEAK) * 100 - 64.25) < 0.01
    assert round(DEV, 2) == 357.53 and usd(DEV) == '$358' and round(1000 * NOWP / PEAK) == 358
    assert usd(PEAK) == '$124,720' and usd(NOWP) == '$44,592'
    assert LOW == 43023.47 == min(v for d, v in ROWS if d >= '2025-10-05') and C['low_date'] == '2026-12-04'
    assert usd(LOW) == '$43,023' and C['low_drop_pct'] == -65.5
    assert C['prev_lower_date'] == '2024-02-05' and C['prev_lower'] == 42654.6                   # "lowest since Feb 2024"
    assert all(v > LOW for d, v in ROWS if '2024-02-05' < d < '2026-12-04')
    assert PX['2026-12-01'] == 59737.36 and C['month_pct'] == -25.4 and round((NOWP / 59737.36 - 1) * 100, 1) == -25.4
    assert PX['2026-01-01'] == 88642.88 and usd(C['jan1']) == '$88,643'
    assert (C['mid_low'], C['mid_low_date'], C['rebound_peak'], C['rebound_date']) == (58585.96, '2026-06-30', 86423.68, '2026-10-04')
    assert usd(C['mid_low']) == '$58,586' and pc(REB_PCT) == '47.5%'
    # Dec 4: one day
    assert (C['big_day_from'], C['big_day_to']) == (PX['2026-12-03'], PX['2026-12-04']) == (52950.06, 43023.47)
    assert C['big_day_pct'] == -18.7 and round((43023.47 / 52950.06 - 1) * 100, 1) == -18.7
    assert usd(C['big_day_from']) == '$52,950' and usd(C['big_day_to']) == '$43,023'
    chg = [(ROWS[i][1] / ROWS[i - 1][1] - 1, ROWS[i][0]) for i in range(1, len(ROWS))]
    assert min(c_ for c_ in chg if c_[1] > '2020-03-12') == (43023.47 / 52950.06 - 1, '2026-12-04')  # worst since Mar 2020
    assert C['worse_day_before'] == '2020-03-12' and C['worse_day_before_pct'] == -37.4
    assert usd(round(DAY_LOSS, -1)) == '$80' and abs(DAY_LOSS - 79.59) < 0.01
    import datetime as _dt
    assert _dt.date(2026, 12, 4).strftime('%A') == 'Friday'
    assert 0.18 < 1 - 43023.47 / 52950.06 < 0.2                                                  # "almost a fifth"
    # jar + comeback
    assert abs(COINS_LEFT - 35.75) < 0.01 and 35 < COINS_LEFT < 36                                # "just under 36"
    assert round(DROP) == 64 and BUY['2026-01-01'] == 503 and C['ytd_pct'] == -49.7               # "cut in half"
    assert C['comeback_pct'] == 179.7 and round(PEAK / NOWP - 1, 3) == 1.797 and 2.7 < PEAK / NOWP < 3
    assert 1 / 0.5 - 1 == 1.0 and abs(1 / (1 / 3) - 1 - 2.0) < 1e-9
    # old crashes
    assert (K17['peak'], K17['peak_date'], K17['low'], K17['low_date']) == (19650.01, '2017-12-16', 3183.0, '2018-12-15')
    assert K17['drop_pct'] == -83.8 and K17['k1000_low'] == 162 and K17['back_date'] == '2020-11-30'
    assert K17['days_peak_to_back'] == 1080 and 2.9 < 1080 / 365.25 < 3                          # "almost three years"
    assert (K21['peak'], K21['peak_date'], K21['low'], K21['low_date']) == (67510.06, '2021-11-08', 15755.75, '2022-11-21')
    assert K21['drop_pct'] == -76.7 and K21['k1000_low'] == 233 and K21['back_date'] == '2024-03-04'
    assert K21['days_peak_to_back'] == 847 and 2.3 < 847 / 365.25 < 2.4                          # "2 years 4 months"
    assert max(v for d, v in ROWS if d < '2017-12-16') < K17['peak'] and max(v for d, v in ROWS if d < '2021-11-08') < K21['peak']
    assert all(v <= K17['peak'] for d, v in ROWS if '2017-12-16' < d < '2020-11-30')
    assert all(v <= K21['peak'] for d, v in ROWS if '2021-11-08' < d < '2024-03-04')
    assert K21['days_peak_to_low'] == 378 and K17['days_peak_to_low'] == 364                       # "about a year"
    assert DAYS == 437 and 14 < DAYS / 30.44 < 14.5                                               # "a little over 14 months"
    assert round(-K17['drop_pct']) == 84 and round(-K21['drop_pct']) == 77 and -K21['drop_pct'] > DROP
    assert deep_falls(DROP / 100) == ['2018-02-05', '2022-06-13', '2026-12-04']  # since 2016: 2 earlier falls this deep from a record
    assert max(K17['k1000_low'], K21['k1000_low']) < 250
    assert ROWS[0][0][:7] == '2014-12' and 2026 - 2014 == 12 and C['series_start_price'] == 370.0
    # buy dates
    for d, v in BUY.items():
        assert v == round(1000 * NOWP / PX[d]), d
    assert BUY == {'2021-01-01': 1517, '2022-01-01': 934, '2023-01-01': 2684, '2024-01-01': 1008, '2025-01-01': 460,
                   '2026-01-01': 503, '2025-10-05': 358}
    # Fed (FRED target range + the FOMC statement read on federalreserve.gov)
    assert FED_U['dec8'] == 4.0 and FED_U['dec10'] == 4.25 and D['fed']['DFEDTARL']['dec10'] == 4.0
    ch = [(d, a_, b) for d, a_, b in FED_U['changes']]
    assert ch[-1] == ('2026-12-10', 4.0, 4.25) and ch[-2] == ('2026-09-17', 3.75, 4.0)          # 2nd raise since Sep
    assert [b < a_ for _, a_, b in ch[1:4]] == [True, True, True] and all(d[:4] == '2025' for d, _, _ in ch[1:4])
    assert 'raise the target range' in D['fomc_statement']['quote'] and '4 to 4-1/4 percent' in D['fomc_statement']['quote']
    # script hygiene
    for s_ in ('not financial advice', 'made-up', 'By the end', 'in the comments', 'subscribe', 'Explained simply',
               'nobody can prove', 'context, not the cause'):
        assert s_.lower() in script.lower(), s_
    assert script.count('not financial advice') == 1
    assert len(SCENES[0]['lines'][0].lstrip('!').split()) < 8 and 'By the end' in SCENES[0]['lines'][2]
    for banned in ('because of', 'caused by', 'will rise', 'will fall', 'you should', 'guarantee', 'buy now', 'sell now',
                   'quantum', '401', 'should you', 'predict'):
        assert banned not in script.lower(), banned
    assert len(TITLE) < 50 and len([w for w in TITLE.split() if any(ch_.isdigit() for ch_ in w)]) == 1
    you = sum(script.lower().split().count(w) for w in ('you', 'your', "you're", "you'll", "you'd"))
    print(f'numbers check: OK  ({words} words, {len(script)} chars, you/your {you / words * 100:.1f} per 100)  '
          f'peak {PEAK}  now {NOWP}  -{DROP}%  $1,000 -> {usd(DEV)}')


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
    """Contact sheet: every scene at each line end and mid-line (voiced timings when present), + 1/s for the hook."""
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
                d = len(l_.split()) / 2.7
                starts.append(tt)
                ends.append(tt + d)
                tt += d + 0.4
            dur = ends[-1] + 0.6
        ts = [min(dur - 0.05, e - 0.1) for e in ends] + [min(dur - 0.05, (s + e) / 2) for s, e in zip(starts, ends)]
        if i == 0:
            ts += [round(k * 1.0, 1) for k in range(0, int(min(dur, 16)) + 1)]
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
    if '--pace' in sys.argv:  # Dec 16 rule: run before the full render (cached voice, ~1-2 min)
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
    with open(os.path.join(OUT, 'ep19_chapters.txt'), 'w') as f:
        for a, name in chapters:
            f.write(f'{fmt_time(a)} {name}\n')
    print(f'total {total / 60:.2f} min')
