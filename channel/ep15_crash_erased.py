"""Episode 15: Who Lost Money When the 6% Crash Vanished?  (long market-news explainer, Mon Nov 30 2026)

Angle: the S&P 500 fall of Nov 17-20 (the drop we covered on Nov 20-21) is fully erased as of today's close. Two
made-up savers with the same $10,000 in the same index fund: Alex sold at Friday's bottom, Sam did nothing. Who lost
money anyway, honestly (record buyers, Nvidia holders, anyone who needed the cash), what 34 fast drops since 1950 say
about comebacks, and the September 2008 warning. For everyday 401(k) / index-fund owners. No forecasts, no advice.

What this video does better than the last one (ep14 Nvidia, 5 views day 1; LEARNINGS 0, 0b, 0c, 1b):
1. A FRESH, same-week market move (our only long videos with views were same-week news on a big move: gold 1,657,
   Nasdaq week 309, stocks 223), told as a sequel to the crash we covered, so it can sit next to the crash videos
   our browse audience already watched. Title is a single question (shape not used by any of our long titles).
2. The opening is the picture of the answer (two wallets, one locked), first line 4 words ("The crash is gone."),
   a new visual every 2-3 s for the first 15 s, the answer stated by ~0:15 and the promise by ~0:22, an open loop
   (the 2008 warning) paid off in chapter 8.
3. New look and devices vs ep14 (bold / Poster Slam / Coins as Data, Crash Quake, Follow the Dollar, Timeline
   Slam): `newsroom` look on a Gold Desk family, with Money Machine (rolling odometer wallets), Receipt & Recipe
   (Alex's sell receipt), a Stopwatch dot strip (34 fast drops on a log time axis) and a One-Shape Money Morph
   recap. Written from a blank outline; originality.py must PASS.

    python3 channel/ep15_crash_erased.py [--check] [--plan] [--stills] [--only 3,5]

CREATIVE BRIEF
<inputs>    Yahoo Finance daily closes via yfinance (^GSPC, ^IXIC, ^VIX, NVDA; channel/fetch_ep15.py ->
            data/ep15.json) through Mon Nov 30 2026's close; S&P 500 daily closes since 1950 (data/GSPC_ep15.csv) for
            the 34 fast drops (5%+ within 3 trading days) and how long each took to get back. ~9 min long video.
<direction> Family: Gold Desk on the `newsroom` look (navy desk, warm gold hero). Hero object: two wallets with
            rolling odometer digits (Alex = coral, sold; Sam = mint, held). Governing rule: the two balances never
            leave - after chapter 1 a two-pill HUD (ALEX / SAM) sits top-left in every scene. Fonts: DM Serif
            (headlines, big numbers), Poppins (labels). Palette: navy #0E1628/#1E2A4E, gold #FFC43D (hero only),
            mint #34D399 (held), coral #F87171 (sold / losses), slate for everything else.
            BANNED: purple/neon tech gradients, rockets, lens flares, particle spam, constant shake, plain
            crossfades, bouncy UI easing, fake HUD numbers, text over text, holds > 1 s without motion, made-up
            numbers, real people, logos (no brand marks for Nvidia or any fund), clip-art.
<structure> 0:00 hook: slam THE CRASH IS GONE -> V chart -> two wallets fall -> one locks -> one climbs ->
            promise | Two wallets, one button (odometers) | The three scary days (chart, Nasdaq, VIX) | The
            comeback, day by day (bars + 75% on one Monday) | Alex's receipt | Who lost money anyway (3 cards) |
            The fear gauge drained | 34 fast drops (stopwatch strip) | The 2008 warning | Sam's paycheck |
            3 questions before you sell | Recap morph + one-word comment question
<build>     PIL scenes via engine.build (newsroom STYLE); critically damped springs; odometer digits roll only
            while moving; per-scene camera push from the engine plus punch-ins on reveals; build dir in /dev/shm.
<gotchas>   caption band starts ~620: keep everything above y=600. Every number asserted in check_numbers.
            "Back to even" is only true from the Nov 17 close: the S&P 500 is still below its Oct 6 record, and the
            video says so. VIX Nov 20 close = 35.89 (Yahoo's settled value; an early snapshot said 37.37).
            History is price only, before dividends. Alex and Sam are made up; fees/taxes/dividends left out.
<start>     --plan (narration, real timings) -> --stills contact sheet -> harsh critique -> fix 3 worst -> render
"""
import csv
import datetime as dt
import json
import math
import os
import statistics
import sys

os.environ.setdefault('STYLE', 'newsroom')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wk2_art import *  # noqa: E402,F401,F403
from engine import build, narrate, compose  # noqa: E402

TITLE = "Who Lost Money When the 6% Crash Vanished?"
SLUG = 'ep15_crash_erased'
OUT = os.path.join(HERE, 'out')
BUILD = os.environ.get('EP_BUILD', os.path.join('/dev/shm', SLUG))

# ------------------------------------------------------------------ data --
D = json.load(open(os.path.join(HERE, 'data', 'ep15.json')))
CL = {k: dict(v) for k, v in D['closes'].items()}
SP = D['closes']['sp500']
PRE_D, LOW_D, MON_D, NOW_D, REC_D = '2026-11-17', '2026-11-20', '2026-11-23', '2026-11-30', '2026-10-06'
SP_PRE, SP_LOW, SP_MON, SP_NOW, SP_REC = (CL['sp500'][d] for d in (PRE_D, LOW_D, MON_D, NOW_D, REC_D))
SP_DROP = (1 - SP_LOW / SP_PRE) * 100              # the three-day fall
SP_UP = (SP_NOW / SP_LOW - 1) * 100                # the comeback from the low close
MON_UP = (SP_MON / SP_LOW - 1) * 100
MON_SHARE = (SP_MON - SP_LOW) / (SP_NOW - SP_LOW) * 100
SP_BELOW_REC = (1 - SP_NOW / SP_REC) * 100
NQ_PRE, NQ_LOW, NQ_NOW = CL['nasdaq']['2026-11-18'], CL['nasdaq'][LOW_D], CL['nasdaq'][NOW_D]
NQ_DROP = (1 - NQ_LOW / NQ_PRE) * 100
VIX_HI, VIX_NOW = CL['vix'][LOW_D], CL['vix'][NOW_D]
VIX_DROP = (1 - VIX_NOW / VIX_HI) * 100
NV_LOW, NV_MON, NV_NOW = CL['nvda'][LOW_D], CL['nvda'][MON_D], CL['nvda'][NOW_D]
NV_PEAK_D, NV_PEAK = max(D['closes']['nvda'], key=lambda p: p[1])
NV_JUMP = (NV_MON / NV_LOW - 1) * 100
NV_BELOW = (1 - NV_NOW / NV_PEAK) * 100
DAYS = [d for d, _ in SP if PRE_D <= d <= NOW_D]                 # trading days, Nov 17 .. Nov 30
PREV = {d: SP[i - 1][1] for i, (d, _) in enumerate(SP) if i}
CHG = {d: (CL['sp500'][d] / PREV[d] - 1) * 100 for d in DAYS[1:]}

# the two made-up savers: $10,000 each in an S&P 500 index fund at the Nov 17 close (price only)
START = 10000
UNITS = START / SP_PRE
SOLD = UNITS * SP_LOW                       # Alex sold at Friday's close
LOSS = START - SOLD
SAM_NOW = UNITS * SP_NOW
BUYBACK_GAP = SAM_NOW - SOLD                # extra cash Alex needs to own the same piece today
FEWER_MON = (1 - SP_LOW / SP_MON) * 100     # bought back at Monday's close: fewer shares
ALEX_MON_NOW = SOLD / SP_MON * SP_NOW
GAP_MON = SAM_NOW - ALEX_MON_NOW
PAY = 500                                   # one $500 paycheck deposit at the Nov 20 close
PAY_MORE = (SP_PRE / SP_LOW - 1) * 100
PAY_NOW = PAY * SP_NOW / SP_LOW
NOV_MIN_D = min(((d, v) for d, v in SP if d.startswith('2026-11')), key=lambda p: p[1])[0]


def sam_value(day_f):
    """Sam's balance at a fractional index into DAYS (smoothly interpolated between closes)."""
    i = int(clamp(day_f, 0, len(DAYS) - 1))
    j = min(i + 1, len(DAYS) - 1)
    k = ease(day_f - i) if day_f < len(DAYS) - 1 else 1
    return UNITS * lerp(CL['sp500'][DAYS[i]], CL['sp500'][DAYS[j]], k)


# ------------------------------------------------- history: fast drops (1950+) --
def fast_drops(path=os.path.join(HERE, 'data', 'GSPC_ep15.csv'), since='1950-01-01', pct=0.05, win=3):
    """Every time the S&P 500 closed 5%+ below its highest close of the previous 3 trading days. One event lasts
    until a close gets back to that pre-drop close (later triggers inside it belong to it). Price only."""
    rows = [(r['date'], float(r['close'])) for r in csv.DictReader(open(path)) if r['date'] >= since]
    ev, i, n = [], win, len(rows)
    while i < n:
        ri = max(range(i - win, i), key=lambda j: rows[j][1])
        ref = rows[ri][1]
        if rows[i][1] / ref - 1 <= -pct:
            lo, j = i, i
            while j < n and rows[j][1] < ref:
                lo = j if rows[j][1] < rows[lo][1] else lo
                j += 1
            rec = rows[j][0] if j < n else None
            ev.append(dict(ref=rows[ri][0], low=rows[lo][0], depth=rows[lo][1] / ref - 1, rec=rec,
                           days=(dt.date.fromisoformat(rec) - dt.date.fromisoformat(rows[ri][0])).days if rec else None))
            i = j + 1
            continue
        i += 1
    return ev, rows


EVENTS, SPX_ROWS = fast_drops()
THIS = EVENTS[-1]
PAST = EVENTS[:-1]
MED_DAYS = statistics.median(e['days'] for e in PAST)
FASTER = [e for e in PAST if e['days'] < THIS['days']]
IN_MONTH = [e for e in PAST if e['days'] <= 31]
OVER_YEAR = [e for e in PAST if e['days'] > 365]
EV = {e['ref']: e for e in EVENTS}
E08A, E08B = EV['2008-09-12'], EV['2008-09-19']
E01 = EV['2001-02-15']
SPXD = dict(SPX_ROWS)
SEP17_08 = (1 - SPXD['2008-09-17'] / SPXD['2008-09-12']) * 100

# ------------------------------------------------------------ palette --
HELD = MINT
SOLDC = CORAL
SLATE = (70, 84, 118)
SLATE_L = (148, 163, 184)
PANEL = (255, 255, 255, 16)
SRC_Y = 'Yahoo Finance daily closes'
SERIF = 'DMSerif'


# ------------------------------------------------------------ helpers --
def spring(u, w=16.0):
    """0 -> 1 ease with no overshoot (critical damping, stiffness w)."""
    if u <= 0:
        return 0.0
    return 1 - (1 + w * u) * math.exp(-w * u)


def beat(L, i, off=0.3):
    return L[i] + off if i < len(L) else 1e9


def rise(c, x, y, text, size, col, t, at, weight=400, family=SERIF, anchor='mm', dur=0.35):
    """Text rises through a mask line: slides up 24 px and fades in on a spring."""
    k = spring(t - at, 14)
    if k <= 0:
        return
    c.text(x, y + 24 * (1 - k), text, size, col, weight, anchor, a=k, family=family)


def tag(c, x, y, text, col, k, size=22, fg=INK):
    if k <= 0:
        return
    s = 0.75 + 0.25 * clamp(k)
    w = len(text) * size * 0.56 * s + 34
    c.rrect(x - w / 2, y - size * s, x + w / 2, y + size * s, 10, col, a=clamp(k))
    c.text(x, y, text, int(size * s), fg, 800, a=clamp(k), shadow=False)


def headline(c, t, text, y=58):
    c.text(660, y, text, 32, WHITE, 400, a=fade(t, 0.05), family=SERIF)
    c.rrect(660 - 40, y + 26, 660 + 40, y + 30, 2, GOLD, a=fade(t, 0.2))


def odometer(c, x, y, value, size, col, a=1.0, prefix='$', slot=True):
    """Dollar amount with rolling digit wheels (anchor = centre). Digits roll only while the value moves."""
    v = float(round(max(0.0, value)))  # whole dollars: cents would leave a half-rolled ones digit
    s = f'{int(v):,}'
    cw = size * 0.62
    total = (len(s) + len(prefix)) * cw
    x0 = x - total / 2
    for i, ch in enumerate(prefix):
        c.text(x0 + cw * (i + 0.5), y, ch, size, col, 400, a=a, family=SERIF)
    digits = [ch for ch in s if ch.isdigit()]
    nd = len(digits)
    di = 0
    for i, ch in enumerate(s):
        cx = x0 + cw * (len(prefix) + i + 0.5)
        if ch == ',':
            c.text(cx, y + size * 0.05, ',', size, col, 400, a=a, family=SERIF)
            continue
        p = nd - 1 - di
        di += 1
        unit = 10 ** p
        d = int(v // unit) % 10
        rem = v % unit
        frac = clamp((rem - (unit - 1)) / 1.0) if unit > 1 else v - int(v)
        if slot:
            c.rrect(cx - cw * 0.46, y - size * 0.62, cx + cw * 0.46, y + size * 0.62, 6, (0, 0, 0, 70), a=a)
        if frac < 0.02:
            c.text(cx, y, str(d), size, col, 400, a=a, family=SERIF)
        else:
            c.text(cx, y - frac * size * 0.9, str(d), size, col, 400, a=a * (1 - frac), family=SERIF)
            c.text(cx, y + (1 - frac) * size * 0.9, str((d + 1) % 10), size, col, 400, a=a * frac, family=SERIF)


def padlock(c, x, y, s, col, k):
    if k <= 0:
        return
    sh = 18 * s * (1 - clamp(k))   # the shackle snaps down
    c.arc(x, y - 22 * s - sh, 18 * s, 180, 360, col, 6 * s, a=clamp(k))
    c.line([(x - 18 * s, y - 22 * s - sh), (x - 18 * s, y - 8 * s - sh)], col, 6 * s, a=clamp(k))
    c.line([(x + 18 * s, y - 22 * s - sh), (x + 18 * s, y - 8 * s)], col, 6 * s, a=clamp(k))
    c.rrect(x - 28 * s, y - 10 * s, x + 28 * s, y + 30 * s, 8 * s, col, a=clamp(k))
    c.circle(x, y + 8 * s, 6 * s, INK, a=clamp(k))


def wallet(c, t, x, y, name, col, value, status, sk, lock=0.0, glow=0.0, scale=1.0):
    """A saver's wallet card: avatar, name, odometer balance, status chip."""
    if sk <= 0:
        return
    s = scale
    yy = y + 40 * (1 - sk)
    w, h = 250 * s, 190 * s
    base = mix((20, 30, 56), col, 0.10 + 0.25 * glow)
    c.rrect(x - w, yy - h, x + w, yy + h, 26 * s, base, mix(col, WHITE, 0.2 * glow), 3 + 3 * glow, a=sk)
    person(c, x - w + 70 * s, yy - h + 128 * s, 0.85 * s, col, t, phase=1 if name == 'SAM' else 0,
           mood='shocked' if (lock > 0.5 and name == 'ALEX') else 'happy', a=sk)
    c.text(x - w + 135 * s, yy - h + 50 * s, name, int(34 * s), col, 900, anchor='lm', a=sk)
    c.text(x - w + 135 * s, yy - h + 88 * s, 'S&P 500 index fund', int(18 * s), SLATE_L, 600, anchor='lm', a=sk)
    odometer(c, x + 20 * s, yy + 40 * s, value, int(60 * s), WHITE if lock < 0.5 else mix(WHITE, SLATE_L, 0.5), a=sk)
    tag(c, x, yy + 135 * s, status, col if lock < 0.5 else SLATE_L, sk, int(20 * s))
    if lock > 0:
        c.rrect(x - w, yy - h, x + w, yy + h, 26 * s, (10, 14, 26, int(110 * clamp(lock))))
        padlock(c, x + w - 60 * s, yy - h + 60 * s, 1.1 * s, SOLDC, lock)


def hud(c, t):
    """Persistent anchor: Alex's locked balance and Sam's live balance, top-left (pulses every 3 s)."""
    a = fade(t, 0.1)
    u = t % 3.0
    hb = (1 - u / 0.7) ** 2 if (u < 0.7 and t > 1.0) else 0.0
    c.rrect(18, 16, 168, 52, 12, (30, 18, 26), SOLDC, 2, a=a)
    c.text(32, 34, 'ALEX', 14, SOLDC, 900, anchor='lm', a=a, shadow=False)
    c.text(156, 34, f'${SOLD:,.0f}', 17, WHITE, 800, anchor='rm', a=a, shadow=False)
    c.rrect(18, 58, 168, 94, 12, mix((14, 34, 30), HELD, 0.35 * hb), mix(HELD, WHITE, 0.5 * hb), 2 + 2 * hb, a=a)
    c.text(32, 76, 'SAM', 14, HELD, 900, anchor='lm', a=a, shadow=False)
    c.text(156, 76, f'${SAM_NOW:,.0f}', 17, WHITE, 800, anchor='rm', a=a, shadow=False)


def sp_chart(c, box, t, k, d0, d1, ylo, yhi, col=GOLD, ticks=(), width=5, dates=()):
    x0, y0, x1, y1 = box
    ser = [(d, v) for d, v in SP if d0 <= d <= d1]
    n = len(ser)

    def P(i, v):
        return x0 + (x1 - x0) * i / (n - 1), y1 - (v - ylo) / (yhi - ylo) * (y1 - y0)
    for v in ticks:
        yy = P(0, v)[1]
        c.line([(x0, yy), (x1, yy)], (255, 255, 255, 26), 1.5)
        c.text(x0 - 12, yy, f'{v:,}', 16, SLATE_L, 600, anchor='rm', shadow=False)
    m = (n - 1) * clamp(k)
    pts = [P(i, v) for i, (d, v) in enumerate(ser) if i <= m]
    if int(m) < n - 1 and m > 0:
        i = int(m)
        f = m - i
        a_, b_ = P(i, ser[i][1]), P(i + 1, ser[i + 1][1])
        pts.append((lerp(a_[0], b_[0], f), lerp(a_[1], b_[1], f)))
    if len(pts) > 1:
        c.line(pts, col, width)
        c.circle(*pts[-1], width * 1.5, col, WHITE, 2)
    for d in dates:
        if d in [s[0] for s in ser]:
            i = [s[0] for s in ser].index(d)
            c.text(P(i, 0)[0], y1 + 22, dt.date.fromisoformat(d).strftime('%b %-d'), 15, SLATE_L, 600, shadow=False,
                   a=clamp((m - i + 1)))
    return {d: P(i, v) for i, (d, v) in enumerate(ser)}


# ------------------------------------------------------------------ scenes --
def s_hook(c, x):
    t, L = x.t, x.L
    # beat 1 (0.2 s): the slam
    k0 = spring(t - 0.15, 18)
    if t < beat(L, 2, 0.0) - 0.3:
        sz = int(84 * (1 + 0.25 * math.exp(-(t - 0.15) * 10)))
        c.text(640, 120, 'THE CRASH IS GONE', sz, WHITE, 400, a=k0, family=SERIF)
        c.rrect(640 - 260 * k0, 172, 640 + 260 * k0, 178, 3, GOLD, a=k0)
        tag(c, 640, 215, 'S&P 500, DAILY CLOSES', SLATE_L, pop(t, 0.9), 16)
    # beat 2 (L1): the V chart draws: fall, then all the way back
    if len(L) > 1 and t < beat(L, 2, 0.0) - 0.3:
        k = clamp((t - L[1] - 0.1) / 3.0)
        pts = sp_chart(c, (170, 250, 1110, 540), t, k, '2026-11-10', NOW_D, 6850, 7650, GOLD,
                       ticks=(7000, 7200, 7400, 7600), dates=('2026-11-10', PRE_D, LOW_D, NOW_D))
        lx, ly = pts[LOW_D]
        px_, py_ = pts[PRE_D]
        nx, ny = pts[NOW_D]
        tag(c, lx, ly + 40, f'-{SP_DROP:.1f}% in 3 days', SOLDC, pop(t, L[1] + 1.9), 20)
        if t > L[1] + 3.2:
            c.line([(px_, py_), (nx + 20, py_)], (255, 255, 255, 120), 2)
            tag(c, nx - 40, ny - 40, 'BACK ABOVE NOV 17', HELD, pop(t, L[1] + 3.3), 20)
        if t > L[1] + 4.6:
            tag(c, (lx + nx) / 2 + 20, ly - 10, f'+{SP_UP:.1f}% from the low', GOLD, pop(t, L[1] + 4.6), 20)
        if t > L[1] + 6.0:
            c.circle(lx, ly, 10 + 30 * ((t * 1.3) % 1), None, SOLDC, 3, a=1 - (t * 1.3) % 1)
    # beat 3 (L2): two wallets drop together
    if len(L) > 2 and t >= beat(L, 2, 0.0) - 0.3:
        sk = spring(t - L[2] + 0.2, 14)
        fall = clamp((t - L[2] - 1.0) / 1.8)
        lock = clamp((t - beat(L, 3, 1.2)) / 0.45)
        up = clamp((t - beat(L, 3, 3.4)) / 2.2)
        a_val = lerp(START, SOLD, ease(fall))
        s_val = lerp(START, SOLD, ease(fall)) if up <= 0 else lerp(SOLD, SAM_NOW, ease(up))
        wallet(c, t, 340, 300, 'ALEX', SOLDC, a_val, 'SOLD FRI, NOV 20' if lock > 0 else 'NOV 17', sk, lock)
        wallet(c, t, 940, 300, 'SAM', HELD, s_val, 'DID NOTHING' if up > 0 else 'NOV 17', sk, 0, glow=up)
        if up >= 1:
            tag(c, 940, 560, 'BACK TO EVEN TODAY', GOLD, pop(t, beat(L, 3, 5.7)), 20)
        if t > L[2] + 2.9 and lock <= 0:
            tag(c, 640, 300, 'FRI NOV 20', SOLDC, pop(t, L[2] + 2.9), 22)
            c.circle(640, 300, 40 + 40 * ((t * 1.5) % 1), None, SOLDC, 3, a=1 - (t * 1.5) % 1)
        if lock >= 1:
            tag(c, 340, 560, f'LOSS LOCKED: -${LOSS:,.0f}', SOLDC, pop(t, beat(L, 3, 1.8)), 20)
    # beat 5 (L4): the promise
    if len(L) > 4 and t > L[4]:
        c.rrect(0, 0, W, H, 0, (10, 16, 32, int(250 * fade(t, L[4], 0.3))))
        rise(c, 640, 110, 'EXPLAINED SIMPLY', 58, GOLD, t, L[4] + 0.15)
        items = [('trending-up', 'how it came back so fast'), ('user-x', 'who still lost money anyway'),
                 ('alarm-clock', 'the September 2008 warning')]
        for i, (ic, it) in enumerate(items):
            k = spring(t - L[4] - 1.0 - 1.6 * i, 14)
            if k > 0:
                y = 240 + i * 100
                c.rrect(270, y - 38 + 20 * (1 - k), 1010, y + 38 + 20 * (1 - k), 18, PANEL,
                        GOLD if i == 2 else SLATE_L, 3, a=k)
                c.icon(ic, 320, y + 20 * (1 - k), 38, GOLD if i == 2 else WHITE, a=k)
                c.text(365, y + 20 * (1 - k), it, 32, WHITE, 800, anchor='lm', a=k)


def s_wallets(c, x):
    t, L = x.t, x.L
    headline(c, t, 'TWO WALLETS, ONE BUTTON')
    days_lab = [('TUE', PRE_D), ('WED', DAYS[1]), ('THU', DAYS[2]), ('FRI', LOW_D)]
    # the day clock: L1 runs Wed -> Fri
    prog = clamp((t - L[1] - 0.3) / 6.0) * 3 if len(L) > 1 else 0
    if len(L) > 4 and t > L[4]:
        prog = 3 + clamp((t - L[4] - 0.4) / 3.5) * (len(DAYS) - 4)
    sell = beat(L, 3, 0.8)
    alex = sam_value(min(prog, 3))
    sam = sam_value(prog)
    lock = clamp((t - sell - 0.3) / 0.45)
    sk = spring(t - 0.3, 12)
    wallet(c, t, 330, 330, 'ALEX', SOLDC, alex, 'SOLD AT THE CLOSE' if lock > 0 else 'HOLDING', sk, lock, scale=0.9)
    wallet(c, t, 950, 330, 'SAM', HELD, sam, 'DID NOTHING' if prog > 3 else 'HOLDING', spring(t - 0.6, 12),
           glow=clamp(prog - 3) if prog > 3 else 0, scale=0.9)
    # day chips in the middle column
    for i, (lab, d) in enumerate(days_lab):
        k = spring(t - L[0] - 1.0 - 0.5 * i, 16) if i == 0 else clamp((prog - i + 1) * 2)
        if k <= 0:
            continue
        y = 190 + i * 70
        col = SLATE_L if i == 0 else SOLDC
        c.rrect(590, y - 26, 690, y + 26, 12, mix((20, 30, 56), col, 0.25), col, 2, a=k)
        c.text(612, y, lab, 18, WHITE, 900, anchor='lm', a=k, shadow=False)
        c.text(680, y, '' if i == 0 else f'{CHG[d]:+.1f}%', 16, col, 800, anchor='rm', a=k, shadow=False)
    if len(L) > 2 and t > L[2]:
        tag(c, 640, 480, f'-${LOSS:,.0f} in 3 days', SOLDC, pop(t, L[2] + 0.4), 22)
    # the sell button: Alex's thumb presses it
    if len(L) > 3 and t > L[3]:
        k = pop(t, L[3] + 0.2)
        press = clamp((t - sell) / 0.12) * (1 - clamp((t - sell - 0.15) / 0.2))
        bx, by = 330, 560
        c.rrect(bx - 90, by - 26 + 6 * press, bx + 90, by + 26, 14, SOLDC if lock < 1 else SLATE, a=clamp(k))
        c.text(bx, by + 3 * press, 'SELL' if lock < 1 else 'SOLD', 26, WHITE, 900, a=clamp(k))
        burst(c, bx, by, clamp((t - sell) / 0.6), SOLDC, 14, 70, 3)
        c.icon('smartphone', 950, 560, 40, SLATE_L, a=fade(t, L[3] + 2.0))
        c.text(990, 560, 'app never opened', 20, SLATE_L, 700, anchor='lm', a=fade(t, L[3] + 2.0))
    if len(L) > 4 and t > L[4]:
        k = spring(t - L[4], 14)
        c.rrect(560, 470, 720, 520, 12, GOLD, a=k)
        c.text(640, 495, 'MON NOV 30', 22, INK, 900, a=k, shadow=False)
    if len(L) > 5 and t > L[5]:
        k = pop(t, L[5] + 0.3)
        c.rrect(420, 130, 860, 210, 18, (10, 16, 32, 240), GOLD, 3, a=clamp(k))
        c.text(640, 170, f'SAME FUND. DIFFERENCE: ${SAM_NOW - SOLD:,.0f}', 26, GOLD, 900, a=clamp(k))
    if len(L) > 1 and t < L[1]:
        tag(c, 640, 560, 'MADE-UP PEOPLE. REAL PRICES.', GOLD, pop(t, L[0] + 3.0), 18)
        tag(c, 640, 125, '$10,000 EACH', SLATE_L, pop(t, L[0] + 5.5), 18)
    if len(L) > 5 and t > L[5] + 3.8:
        g = 0.5 + 0.5 * math.sin(t * 5)
        k = pop(t, L[5] + 3.8)
        c.rrect(1000, 110, 1220, 160, 25, SOLDC, mix(SOLDC, WHITE, g), 2 + 3 * g, a=clamp(k))
        c.icon('bell', 1030, 135, 24, WHITE, a=clamp(k))
        c.text(1125, 135, 'SUBSCRIBE', 20, WHITE, 900, a=clamp(k))
    source(c, t, SRC_Y + ' (S&P 500); Alex and Sam are a made-up example')


def s_scary(c, x):
    t, L = x.t, x.L
    hud(c, t)
    headline(c, t, 'THE THREE DAYS THAT SCARED EVERYONE')
    k = clamp((t - L[0] - 0.3) / 4.0)
    pts = sp_chart(c, (190, 140, 760, 500), t, k, '2026-11-03', LOW_D, 6850, 7700, SOLDC if t > L[0] + 3 else GOLD,
                   ticks=(7000, 7200, 7400, 7600), dates=('2026-11-03', PRE_D, LOW_D))
    if t > L[0] + 2.0:
        px_, py_ = pts[PRE_D]
        tag(c, px_ - 30, py_ - 36, f'{SP_PRE:,.2f}', SLATE_L, pop(t, L[0] + 2.0), 18)
    if t > L[0] + 4.2:
        lx, ly = pts[LOW_D]
        tag(c, lx - 50, ly + 36, f'{SP_LOW:,.2f}', SOLDC, pop(t, L[0] + 4.2), 18)
        c.circle(lx, ly, 10 + 16 * ((t * 1.3) % 1), None, SOLDC, 3, a=1 - (t * 1.3) % 1)
    # right column: three stacked readouts
    cards = [(beat(L, 0, 5.6), 'S&P 500, 3 days', f'-{SP_DROP:.1f}%', SOLDC),
             (beat(L, 1, 0.3), 'NASDAQ, 2 days', f'-{NQ_DROP:.1f}%', SOLDC),
             (beat(L, 2, 0.3), 'FEAR GAUGE (VIX), NOV 20', f'{VIX_HI:.2f}', GOLD)]
    for i, (at, lab, val, col) in enumerate(cards):
        kk = spring(t - at, 14)
        if kk <= 0:
            continue
        y = 175 + i * 135
        c.rrect(830 + 40 * (1 - kk), y - 52, 1200, y + 52, 18, PANEL, col, 2, a=kk)
        c.text(860 + 40 * (1 - kk), y - 22, lab, 18, SLATE_L, 800, anchor='lm', a=kk)
        c.text(860 + 40 * (1 - kk), y + 18, val, 50, col, 400, anchor='lm', a=kk, family=SERIF)
    if len(L) > 3 and t > L[3]:
        c.rrect(0, 0, W, H, 0, (10, 16, 32, int(225 * fade(t, L[3], 0.4))))
        rise(c, 640, 290, 'FRIDAY, NOVEMBER 20', 64, WHITE, t, L[3] + 0.2)
        rise(c, 640, 380, 'it felt like the start of something bigger', 30, SOLDC, t, L[3] + 1.3, 700, 'Poppins')
    source(c, t, SRC_Y + ' (^GSPC, ^IXIC, ^VIX)')


def s_comeback(c, x):
    t, L = x.t, x.L
    hud(c, t)
    headline(c, t, 'THE COMEBACK, DAY BY DAY')
    x0, x1, y0 = 170, 1110, 330
    days = DAYS[1:]
    step = (x1 - x0) / len(days)
    c.line([(x0, y0), (x1, y0)], (255, 255, 255, 90), 2)
    scale = 36  # px per 1%
    for i, d in enumerate(days):
        at = L[0] + 0.4 + 0.45 * i if i < 3 else beat(L, 1, 0.3) if d == MON_D else beat(L, 2, 0.3 + 0.9 * (i - 4))
        k = spring(t - at, 16)
        if k <= 0:
            continue
        v = CHG[d]
        cx = x0 + step * (i + 0.5)
        h = v * scale * k
        col = HELD if v >= 0 else SOLDC
        top, bot = (y0 - h, y0) if v >= 0 else (y0, y0 - h)
        c.rrect(cx - step * 0.3, top, cx + step * 0.3, max(bot, top + 3), 8, col, a=min(1, k * 2))
        c.text(cx, (top - 20) if v >= 0 else (bot + 22), f'{v:+.1f}%', 20 if d != MON_D else 26, col, 900, a=k)
        c.text(cx, 520, dt.date.fromisoformat(d).strftime('%a %b %-d'), 15, SLATE_L, 700, a=k, shadow=False)
        if d == MON_D and len(L) > 1 and t > L[1] + 2.5:
            tag(c, cx + 150, top + 20, f'Nvidia that day: +{NV_JUMP:.1f}%', GOLD, pop(t, L[1] + 2.6), 18)
    # the comeback meter: how much of the rebound each day delivered
    if len(L) > 3 and t > L[3]:
        k = spring(t - L[3] - 0.2, 12)
        c.rrect(260, 548, 1020, 588, 14, (255, 255, 255, 20), SLATE_L, 2, a=k)
        f = clamp((t - L[3] - 0.5) / 1.6) * MON_SHARE / 100
        c.rrect(262, 550, 262 + (756) * f, 586, 12, HELD, a=k)
        c.rrect(262 + 756 * MON_SHARE / 100, 550, 262 + 756 * MON_SHARE / 100 + 756 * (1 - MON_SHARE / 100) *
                clamp((t - L[3] - 2.3) / 0.8), 586, 12, SLATE, a=k)
        c.text(262 + 756 * f / 2 + 1, 568, f'{MON_SHARE * f / (MON_SHARE / 100) :.0f}% OF THE COMEBACK: ONE MONDAY'
               if f > 0.3 else '', 18, INK, 900, a=k, shadow=False)
    if len(L) > 4 and t > L[4]:
        k = pop(t, L[4] + 0.3)
        c.rrect(690, 395, 1170, 485, 18, (10, 16, 32, 245), SOLDC, 3, a=clamp(k))
        c.text(930, 425, 'Sold Friday at 4 PM?', 26, WHITE, 800, a=clamp(k))
        c.text(930, 461, 'Most of the rebound came by Monday\'s close.', 20, SOLDC, 800, a=clamp(k))
    source(c, t, SRC_Y + ' (^GSPC, NVDA)')


RECEIPT = [
    ('FUND VALUE  TUE NOV 17', f'${START:,.2f}', WHITE),
    ('SOLD  FRI NOV 20 CLOSE', f'${SOLD:,.2f}', WHITE),
    ('LOSS, NOW LOCKED', f'-${LOSS:,.2f}', SOLDC),
    ('SAME PIECE AT TODAY\'S CLOSE', f'${SAM_NOW:,.2f}', WHITE),
    ('EXTRA CASH TO BUY BACK', f'+${BUYBACK_GAP:,.2f}', SOLDC),
    ('BOUGHT BACK MON NOV 23?', f'-{FEWER_MON:.1f}% shares', GOLD),
]


def s_receipt(c, x):
    t, L = x.t, x.L
    hud(c, t)
    headline(c, t, "ALEX'S RECEIPT")
    # the printer slot, and the paper feeding out of it line by line
    when = [beat(L, 1, 0.3), beat(L, 1, 2.6), beat(L, 1, 5.0), beat(L, 2, 0.4), beat(L, 2, 3.0), beat(L, 3, 0.5)]
    shown = sum(1 for w in when if t > w)
    feed = sum(spring(t - w, 12) for w in when)
    c.rrect(330, 100, 950, 130, 12, (40, 50, 80), (90, 104, 140), 2)
    top = 120
    bottom = 170 + 62 * feed
    c.rrect(370, top, 910, min(600, bottom), 6, (250, 247, 238), a=spring(t - L[0], 12))
    c.text(640, 150, 'COIN THEORY BROKERAGE  *  SALE RECEIPT', 16, (90, 90, 100), 700, a=spring(t - L[0], 12),
           shadow=False)
    for i, (lab, val, col) in enumerate(RECEIPT):
        if t <= when[i]:
            continue
        k = spring(t - when[i], 14)
        y = 190 + 62 * i
        ink = (34, 36, 48) if col == WHITE else (mix(col, INK, 0.3))
        c.text(395, y, lab, 19, ink, 800, anchor='lm', a=k, shadow=False)
        c.text(885, y, val, 24, ink, 900, anchor='rm', a=k, shadow=False)
        c.line([(395, y + 28), (885, y + 28)], (200, 196, 186), 1, a=k)
    if shown >= 3:   # the stamp
        k = clamp((t - when[2] - 0.6) / 0.18)
        if k > 0:
            sz = int(46 * (1 + 0.6 * (1 - k)))
            c.rrect(930, 300 - 34, 1150, 300 + 34, 8, None, SOLDC, 5, a=0.9 * k)
            c.text(1040, 300, 'LOCKED', sz, SOLDC, 900, a=0.9 * k, shadow=False)
    if len(L) > 4 and t > L[4]:
        k = pop(t, L[4] + 0.2)
        tag(c, 640, 568, 'Left out: fees, taxes, dividends', SLATE_L, k, 18)
    source(c, t, SRC_Y + ' (S&P 500); made-up example, price only')


def s_feel(c, x):
    t, L = x.t, x.L
    hud(c, t)
    headline(c, t, 'WHY SELLING FELT RIGHT')
    # left: a phone on Friday night, alerts stacking up, the red number, a glowing SELL button
    px, py = 330, 345
    c.rrect(px - 140, py - 240, px + 140, py + 240, 34, (26, 30, 44), (90, 100, 130), 3, a=fade(t, 0.2))
    c.rrect(px - 126, py - 222, px + 126, py + 222, 24, (10, 14, 24), a=fade(t, 0.2))
    c.text(px, py - 190, 'FRI 9:41 PM', 16, SLATE_L, 700, a=fade(t, 0.3), shadow=False)
    odometer(c, px, py - 130, lerp(START, SOLD, ease(clamp((t - 0.6) / 1.4))), 34, SOLDC, a=fade(t, 0.4))
    alerts = ['Stocks plunge again', 'Your account: -5.9%', 'Fear gauge spikes', 'Worst day in months']
    for i, al in enumerate(alerts):
        at = beat(L, 1, 0.2 + 1.3 * i)
        k = spring(t - at, 16)
        if k <= 0:
            continue
        y = py - 60 + i * 52
        c.rrect(px - 118 + 30 * (1 - k), y - 21, px + 118, y + 21, 10, (40, 46, 66), a=k)
        c.circle(px - 98 + 30 * (1 - k), y, 7, SOLDC, a=k)
        c.text(px - 82 + 30 * (1 - k), y, al, 15, WHITE, 700, anchor='lm', a=k, shadow=False)
    g = 0.5 + 0.5 * math.sin(t * 4)
    c.rrect(px - 100, py + 160, px + 100, py + 206, 16, SOLDC, mix(SOLDC, WHITE, g), 2 + 3 * g, a=fade(t, 1.0))
    c.text(px, py + 183, 'SELL', 24, WHITE, 900, a=fade(t, 1.0))
    # right: two meters over time - relief arrives now, the cost arrives later
    x0, x1 = 600, 1150
    c.text(x0, 150, 'how it feels', 20, SLATE_L, 800, anchor='lm', a=fade(t, 0.5))
    for j, (lab, col, at, when) in enumerate((('RELIEF', HELD, beat(L, 2, 0.3), 'right away'),
                                                ('COST', SOLDC, beat(L, 3, 0.3), 'later, quietly'))):
        y = 230 + j * 130
        k = spring(t - at, 6)
        c.text(x0, y - 34, lab, 24, col, 900, anchor='lm', a=fade(t, at - 0.3))
        c.text(x1, y - 34, when, 18, SLATE_L, 700, anchor='rm', a=fade(t, at))
        c.rrect(x0, y - 14, x1, y + 14, 14, (255, 255, 255, 18), (255, 255, 255, 60), 1, a=fade(t, at - 0.3))
        if k > 0:
            c.rrect(x0 + 2, y - 12, x0 + 2 + (x1 - x0 - 4) * k, y + 12, 12, col)
    if len(L) > 3 and t > L[3] + 1.0:
        tag(c, 875, 460, f'Mon Nov 23: +{MON_UP:.1f}%', SOLDC, pop(t, L[3] + 1.0), 20)
    if len(L) > 4 and t > L[4]:
        k = spring(t - L[4] - 0.2, 12)
        c.rrect(600, 510, 1150, 580, 16, PANEL, GOLD, 2, a=k)
        c.icon('notebook-pen', 640, 545, 34, GOLD, a=k)
        c.text(670, 545, 'rules written on a calm day', 24, WHITE, 800, anchor='lm', a=k)


def s_anyway(c, x):
    t, L = x.t, x.L
    hud(c, t)
    headline(c, t, 'WHO LOST MONEY ANYWAY')
    cards = [
        (beat(L, 1, 0.3), 'calendar-x', 'BOUGHT AT THE RECORD', 'Oct 6 close', f'{SP_REC:,.2f}',
         f'-{SP_BELOW_REC:.1f}%', 'S&P 500 today'),
        (beat(L, 2, 0.3), 'cpu', 'HELD NVIDIA', f'peak ${NV_PEAK:.2f}', f'${NV_NOW:.2f}', f'-{NV_BELOW:.1f}%',
         'even after +31.5%'),
        (beat(L, 3, 0.3), 'house', 'NEEDED THE CASH', 'rent, a house, a bill', 'sold Nov 20', 'no time',
         'to wait it out'),
    ]
    if t < beat(L, 1, 0.3):
        k = spring(t - 0.3, 12)
        rise(c, 640, 250, 'DID NOTHING = BACK TO EVEN?', 54, WHITE, t, 0.3)
        kq = pop(t, beat(L, 0, 3.0))
        if kq > 0:
            c.rrect(470, 330, 810, 430, 20, None, GOLD, 6, a=clamp(kq))
            c.text(640, 380, 'NOT ALWAYS', int(44 * (0.8 + 0.2 * clamp(kq))), GOLD, 900, a=clamp(kq))
    for i, (at, ic, head, sub, mid, big, foot) in enumerate(cards):
        k = spring(t - at, 13)
        if k <= 0:
            continue
        cx = 250 + i * 390
        yy = 330 + 50 * (1 - k)
        c.rrect(cx - 170, yy - 200, cx + 170, yy + 200, 22, (24, 32, 60), SOLDC if i < 2 else GOLD, 3, a=k)
        c.circle(cx, yy - 135, 38, (255, 255, 255, 18), SOLDC if i < 2 else GOLD, 3, a=k)
        c.icon(ic, cx, yy - 135, 40, WHITE, a=k)
        c.text(cx, yy - 70, head, 22, WHITE, 900, a=k)
        c.text(cx, yy - 38, sub, 17, SLATE_L, 700, a=k)
        c.text(cx, yy + 2, mid, 22, WHITE, 800, a=k)
        c.text(cx, yy + 70, big, 54, SOLDC if i < 2 else GOLD, 400, a=k, family=SERIF)
        c.text(cx, yy + 132, foot, 18, SLATE_L, 700, a=k)
    if len(L) > 4 and t > L[4]:
        c.rrect(0, 0, W, H, 0, (10, 16, 32, int(235 * fade(t, L[4], 0.4))))
        rise(c, 640, 270, 'NOT THE BRAVEST.', 58, WHITE, t, L[4] + 0.3)
        rise(c, 640, 360, "THE ONES WHO DIDN'T NEED TO MOVE.", 46, HELD, t, L[4] + 2.0)
        hud(c, t)
    source(c, t, SRC_Y + ' (^GSPC, NVDA)')


def s_fear(c, x):
    t, L = x.t, x.L
    hud(c, t)
    headline(c, t, 'THE FEAR GAUGE DRAINED')
    gx, gy, r = 400, 420, 210
    # gauge 10 .. 40
    for i in range(30):
        v0 = 10 + i
        a0 = 180 + (v0 - 10) / 30 * 180
        col = HELD if v0 < 20 else GOLD if v0 < 30 else SOLDC
        c.arc(gx, gy, r, a0 + 0.6, a0 + 5.4, mix(col, (20, 30, 56), 0.35), 26)
    k = clamp((t - L[0] - 2.2) / 3.0)
    v = lerp(VIX_HI, VIX_NOW, ease(k)) if t > L[0] + 2.2 else VIX_HI * spring(t - L[0] - 0.3, 6)
    v = max(10.0, v)
    ang = math.radians(180 + (v - 10) / 30 * 180)
    c.line([(gx, gy), (gx + math.cos(ang) * (r - 30), gy + math.sin(ang) * (r - 30))], WHITE, 7)
    c.circle(gx, gy, 16, GOLD)
    c.text(gx, gy + 70, f'{v:.2f}', 64, GOLD if v > 30 else HELD if v < 23 else WHITE, 400, family=SERIF)
    c.text(gx, gy + 130, 'VIX at the close', 20, SLATE_L, 700)
    # right: the VIX daily line, Nov 13 .. Nov 30
    ser = [(d, vv) for d, vv in D['closes']['vix'] if '2026-11-12' <= d <= NOW_D and d in CL['sp500']]
    x0, x1, y0, y1 = 700, 1190, 160, 440
    kk = clamp((t - L[0] - 0.8) / 4.0)
    pts = [(x0 + (x1 - x0) * i / (len(ser) - 1), y1 - (vv - 15) / 25 * (y1 - y0)) for i, (d, vv) in enumerate(ser)]
    m = int((len(pts) - 1) * kk) + 1
    c.line([(x0, y1), (x1, y1)], (255, 255, 255, 60), 2)
    if m > 1:
        c.line(pts[:m], GOLD, 4)
    for i, (d, vv) in enumerate(ser[:m]):
        if d in (LOW_D, NOW_D):
            c.circle(*pts[i], 7, SOLDC if d == LOW_D else HELD)
            c.text(pts[i][0], pts[i][1] - 24, f'{vv:.2f}', 17, SOLDC if d == LOW_D else HELD, 800)
            c.text(pts[i][0], y1 + 22, dt.date.fromisoformat(d).strftime('%b %-d'), 15, SLATE_L, 700, shadow=False)
    if t > L[0] + 5.4:
        tag(c, 945, 500, f'down {VIX_DROP:.0f}% in 10 days', HELD, pop(t, L[0] + 5.4), 20)
    if len(L) > 1 and t > L[1]:
        k2 = spring(t - L[1] - 0.2, 14)
        c.rrect(700, 535, 1190, 590, 14, PANEL, SLATE_L, 2, a=k2)
        c.text(945, 562, 'measures expected swings, not direction', 19, WHITE, 800, a=k2)
    if len(L) > 2 and t > L[2]:
        c.rrect(0, 0, W, H, 0, (10, 16, 32, int(235 * fade(t, L[2] + 1.0, 0.4))))
        rise(c, 640, 320, 'CALM CAN CHANGE IN A DAY.', 54, WHITE, t, L[2] + 1.2)
    source(c, t, SRC_Y + ' (^VIX)')


def s_stopwatch(c, x):
    t, L = x.t, x.L
    hud(c, t)
    headline(c, t, f'{len(EVENTS)} FAST DROPS SINCE 1950: HOW LONG TO GET BACK?')
    x0, x1, yb = 150, 1150, 430

    def X(days):
        return x0 + (x1 - x0) * math.log10(days / 5) / math.log10(2500 / 5)
    for d_, lab in ((7, '1 week'), (30, '1 month'), (91, '3 months'), (365, '1 year'), (1826, '5 years')):
        c.line([(X(d_), 150), (X(d_), yb + 10)], (255, 255, 255, 26), 1.5)
        c.text(X(d_), yb + 34, lab, 17, SLATE_L, 700, shadow=False)
    c.line([(x0, yb), (x1, yb)], (255, 255, 255, 90), 2)
    # over-a-year zone
    if len(L) > 3 and t > L[3]:
        k = fade(t, L[3] + 2.0, 0.6)
        c.rrect(X(365), 140, x1 + 10, yb, 10, (248, 113, 113, 34), a=k)
        c.text((X(365) + x1) / 2, 160, f'{len(OVER_YEAR)} took over a year', 18, SOLDC, 900, a=k)
    # dots land in date order, stacked in their column
    stack = {}
    land0 = L[0] + 1.5
    for i, e in enumerate(PAST):
        at = land0 + 0.16 * i
        k = spring(t - at, 20)
        if k <= 0:
            continue
        col_i = round((X(e['days']) - x0) / 22)
        hgt = stack.get(col_i, 0)
        stack[col_i] = hgt + 1
        px_ = x0 + col_i * 22
        py_ = yb - 16 - hgt * 24
        dep = -e['depth'] * 100
        col = SOLDC if e['days'] > 365 else (HELD if e['days'] <= 31 else SLATE_L)
        if t < (L[2] if len(L) > 2 else 1e9):
            col = SLATE_L
        c.circle(px_, py_ - 60 * (1 - k), 9 + min(dep, 40) * 0.08, col, a=k)
        if e['days'] > 365 and len(L) > 3 and t > L[3] + 2.6:
            c.text(px_, py_ - 26, e['ref'][:4], 15, SOLDC, 800, a=fade(t, L[3] + 2.6))
    # this one
    if len(L) > 1 and t > L[1] + 0.8:
        k = pop(t, L[1] + 0.8)
        col_i = round((X(THIS['days']) - x0) / 22)
        px_ = x0 + col_i * 22
        py_ = yb - 16 - stack.get(col_i, 0) * 24
        c.circle(px_, py_, 13 * clamp(k), GOLD, WHITE, 3)
        c.circle(px_, py_, 14 + 20 * ((t * 1.2) % 1), None, GOLD, 3, a=1 - (t * 1.2) % 1)
        tag(c, px_ + 40, py_ - 50, f'NOV 2026: {THIS["days"]} days', GOLD, k, 18)
    if len(L) > 2 and t > L[2]:
        k = pop(t, L[2] + 1.5)
        c.line([(X(MED_DAYS), 150), (X(MED_DAYS), yb)], GOLD, 3, a=clamp(k))
        tag(c, X(MED_DAYS), 200, f'middle case: {MED_DAYS:.0f} days', GOLD, k, 18)
        tag(c, 360, 520, f'{len(IN_MONTH)} back within a month', HELD, pop(t, beat(L, 3, 0.2)), 18)
    source(c, t, 'Our count from S&P 500 daily closes since 1950 (Yahoo Finance ^GSPC), price only')


def s_2008(c, x):
    t, L = x.t, x.L
    hud(c, t)
    headline(c, t, 'THE SEPTEMBER 2008 WARNING')
    rows = [(d, v) for d, v in SPX_ROWS if '2008-08-01' <= d <= '2011-01-31']
    x0, x1, y0, y1 = 170, 1140, 140, 500
    lo_v, hi_v = 650, 1350

    def P(i, v):
        return x0 + (x1 - x0) * i / (len(rows) - 1), y1 - (v - lo_v) / (hi_v - lo_v) * (y1 - y0)
    for v in (700, 900, 1100, 1300):
        c.line([(x0, P(0, v)[1]), (x1, P(0, v)[1])], (255, 255, 255, 24), 1.5)
        c.text(x0 - 12, P(0, v)[1], f'{v:,}', 16, SLATE_L, 600, anchor='rm', shadow=False)
    for yr in ('2009', '2010', '2011'):
        i = next(j for j, (d, _) in enumerate(rows) if d >= yr)
        c.text(P(i, 0)[0], y1 + 22, yr, 16, SLATE_L, 700, shadow=False)
    idx = {d: i for i, (d, _) in enumerate(rows)}
    i19 = idx['2008-09-19']
    # phase 1 (L1): draw to Sep 19 slowly and zoomed (the mini-V); phase 2 (L2): the long fall; phase 3: the way back
    if len(L) > 2 and t > L[2]:
        m = i19 + (len(rows) - 1 - i19) * ease(clamp((t - L[2] - 0.3) / 5.5))
    else:
        m = i19 * clamp((t - L[0] - 0.5) / max(1.0, (beat(L, 1, 3.0) - L[0] - 0.5)))
    pts = [P(i, v) for i, (d, v) in enumerate(rows) if i <= m]
    if len(pts) > 1:
        c.line(pts[:i19 + 1], GOLD, 4)
        if len(pts) > i19 + 1:
            c.line(pts[i19:], SOLDC, 4)
    if len(L) > 1 and t > L[1] + 1.0:
        k = pop(t, L[1] + 1.0)
        px_, py_ = P(i19, rows[i19][1])
        c.circle(px_, py_ + 10, 34, None, HELD, 3, a=clamp(k))
        tag(c, px_ + 150, py_ - 30, f'-{SEP17_08:.1f}%, back in 2 days', HELD, k, 18)
    if len(L) > 2 and t > L[2] + 4.0:
        il = idx[E08B['low']]
        px_, py_ = P(il, rows[il][1])
        tag(c, px_, py_ + 40, f'March 2009: -{-E08B["depth"] * 100:.0f}%', SOLDC, pop(t, L[2] + 4.0), 20)
    if len(L) > 3 and t > L[3]:
        ir = idx[E08B['rec']]
        px_, py_ = P(ir, rows[ir][1])
        tag(c, px_ - 80, py_ - 40, 'back: Dec 2010', SLATE_L, pop(t, L[3] + 0.4), 18)
    if len(L) > 4 and t > L[4]:
        c.rrect(0, 0, W, H, 0, (10, 16, 32, int(235 * fade(t, L[4], 0.4))))
        rise(c, 640, 270, 'A FAST COMEBACK IS GOOD NEWS.', 50, HELD, t, L[4] + 0.3)
        rise(c, 640, 360, 'IT IS NOT A PROMISE.', 58, WHITE, t, L[4] + 2.0)
        hud(c, t)
    source(c, t, 'Yahoo Finance S&P 500 daily closes (^GSPC)')


def s_paycheck(c, x):
    t, L = x.t, x.L
    hud(c, t)
    headline(c, t, "SAM'S QUIET ADVANTAGE")
    pts = sp_chart(c, (520, 150, 1150, 470), t, clamp((t - L[0] - 0.4) / 3.0), '2026-11-02', NOW_D, 6850, 7700,
                   GOLD, ticks=(7000, 7400), dates=('2026-11-02', LOW_D, NOW_D))
    # the paycheck: a $500 bill drops into the chart at the Nov 20 close
    if len(L) > 1 and t > L[1]:
        lx, ly = pts[LOW_D]
        k = spring(t - L[1] - 0.5, 9)
        bx, by = lerp(300, lx, k), lerp(200, ly, k)
        if k < 0.98:
            bill(c, bx, by, 150 * (1 - 0.6 * k), '500')
        else:
            c.circle(lx, ly, 12, HELD, WHITE, 3)
            c.circle(lx, ly, 14 + 22 * ((t * 1.2) % 1), None, HELD, 3, a=1 - (t * 1.2) % 1)
        c.icon('briefcase', 300, 300, 56, SLATE_L, a=fade(t, L[1]))
        c.text(300, 350, 'every paycheck', 20, SLATE_L, 700, a=fade(t, L[1]))
    if len(L) > 2 and t > L[2]:
        k = pop(t, L[2] + 0.4)
        tag(c, 300, 430, f'+{PAY_MORE:.1f}% more fund per $500', GOLD, k, 20)
    if len(L) > 3 and t > L[3]:
        k = spring(t - L[3] - 0.2, 12)
        val = lerp(PAY, PAY_NOW, ease(clamp((t - L[3] - 0.5) / 1.5)))
        c.rrect(170, 470, 450, 580, 18, PANEL, HELD, 3, a=k)
        c.text(310, 495, 'that $500 today', 18, SLATE_L, 800, a=k)
        odometer(c, 310, 545, val, 40, HELD, a=k, slot=False)
        nx, ny = pts[NOW_D]
        tag(c, nx - 30, ny - 40, 'best price of the month', HELD, pop(t, L[3] + 2.4), 17)
    source(c, t, SRC_Y + ' (^GSPC); $500 deposit is a made-up example')


def s_questions(c, x):
    t, L = x.t, x.L
    hud(c, t)
    headline(c, t, '3 QUESTIONS BEFORE YOU EVER HIT SELL')
    qs = [('calendar-clock', 'When will I actually spend this money?'),
          ('clipboard-list', 'Am I following a plan, or a feeling?'),
          ('rotate-ccw', 'If I sell, when exactly would I buy back?')]
    if t < beat(L, 1, 0.2):
        k = spring(t - 0.3, 12) * (1 - fade(t, beat(L, 1, -0.2), 0.3))
        g = 0.5 + 0.5 * math.sin(t * 5)
        c.rrect(490, 250, 790, 350, 26, SOLDC, mix(SOLDC, WHITE, g), 3 + 4 * g, a=k)
        c.text(640, 300, 'SELL', 56, WHITE, 900, a=k)
        kp = pop(t, 2.5)
        if kp > 0:
            c.rrect(560, 390, 720, 450, 16, GOLD, a=clamp(kp) * k)
            c.text(640, 420, 'PAUSE', 30, INK, 900, a=clamp(kp) * k, shadow=False)
            c.text(640, 500, 'three questions first', 26, SLATE_L, 800, a=fade(t, 3.2) * k)
    for i, (ic, q) in enumerate(qs):
        at = beat(L, i + 1, 0.2)
        k = spring(t - at, 14)
        if k <= 0:
            continue
        y = 190 + i * 125
        on = len(L) > i + 2 and t > L[i + 2]
        c.rrect(170 + 30 * (1 - k), y - 48, 1110, y + 48, 20, PANEL, GOLD if not on else SLATE, 3, a=k)
        c.circle(240, y, 30, GOLD if not on else SLATE, a=k)
        c.text(240, y, str(i + 1), 30, INK, 900, a=k, shadow=False)
        c.icon(ic, 310, y, 40, WHITE, a=k)
        c.text(350, y, q, 32, WHITE if not on else SLATE_L, 800, anchor='lm', a=k)
    if len(L) > 3 and t > L[3] + 3.0:
        tag(c, 640, 570, 'Not advice: questions. For your own case, ask a licensed pro.', SLATE_L,
            pop(t, L[3] + 3.0), 17)


def s_recap(c, x):
    t, L = x.t, x.L
    # One-Shape Money Morph: one rounded pill walks through the numbers, then splits into 3 answer buttons
    beats = [(L[0] + 0.3, f'-{SP_DROP:.1f}%', 'in 3 days', SOLDC), (L[0] + 3.4, f'{THIS["days"]} days', 'all the way back', HELD),
             (L[0] + 7.0, f'{MON_SHARE:.0f}%', 'of it on one Monday', HELD),
             (L[0] + 10.4, f'-${LOSS:,.0f}', 'locked by selling', SOLDC),
             (L[0] + 14.0, f'-{SP_BELOW_REC:.1f}%', 'still below the record', GOLD)]
    cur = 0
    for i, (at, *_r) in enumerate(beats):
        if t >= at:
            cur = i
    at, big, small, col = beats[cur]
    k = spring(t - at, 18)
    prev_col = beats[cur - 1][3] if cur else col
    colk = mix(prev_col, col, k)
    split = len(L) > 1 and t > L[1]
    if not split:
        w = 300 + 60 * math.sin(k * math.pi) * (1 if cur else 0)
        c.rrect(640 - w, 220, 640 + w, 420, 100, mix((20, 30, 56), colk, 0.25), colk, 4)
        c.text(640, 300 + 20 * (1 - k), big, 96, WHITE, 400, a=k, family=SERIF)
        c.text(640, 380, small, 28, colk, 800, a=k)
        for i in range(len(beats)):
            c.circle(640 - 40 * (len(beats) - 1) / 2 + 40 * i, 470, 7, GOLD if i <= cur else SLATE)
    else:
        ks = spring(t - L[1] - 0.1, 12)
        rise(c, 640, 150, 'ONE WORD IN THE COMMENTS:', 44, WHITE, t, L[1] + 0.1)
        for i, (lab, col_) in enumerate((('SELL', SOLDC), ('BUY', GOLD), ('NOTHING', HELD))):
            cx = lerp(640, 300 + i * 340, ks)
            kk = spring(t - L[1] - 0.6 - 0.5 * i, 14)
            c.rrect(cx - 140, 270, cx + 140, 390, 60, mix((20, 30, 56), col_, 0.3), col_, 4, a=max(ks, kk))
            c.text(cx, 330, lab, 44, WHITE, 400, a=kk, family=SERIF)
        rise(c, 640, 470, 'what did YOU do in that scary week?', 30, SLATE_L, t, L[1] + 2.0, 700, 'Poppins')
        if len(L) > 2 and t > L[2]:
            penny(c, 1120, 520, 50, t, 'happy', wave=True, a=fade(t, L[2]))
            tag(c, 640, 560, 'SUBSCRIBE  *  for learning only, never advice', GOLD, pop(t, L[2] + 0.3), 18)


# ------------------------------------------------------------------ script --
SP_ = '{S&P|S and P}'
SCENES = [
    dict(draw=s_hook, cam=(1.0, 1.03), lines=[
        "!The crash is gone.",
        f"Ten days ago, the stock market fell almost 6% in three days. Today it closed higher than before the fall "
        "started.",
        "Two people had the same ten thousand dollars in the same index fund. Both watched it fall.",
        "!One sold on the worst day and locked in the loss. The other did nothing, and is back to even.",
        "Explained simply: how it came back so fast, who still lost money anyway, and a warning from September 2008 "
        "that keeps all of this honest.",
    ], punch=lambda L: [L[0] + 0.15, L[3] + 1.5],
        sfx=lambda L: [(0.15, 'hit'), (L[1] + 0.2, 'whoosh'), (L[1] + 2.4, 'down'), (L[1] + 4.5, 'ding'),
                       (L[2] + 0.1, 'whoosh'), (L[2] + 1.0, 'down'), (L[3] + 1.2, 'hit'), (L[3] + 3.4, 'riser'),
                       (L[3] + 5.7, 'ding'), (L[4] + 0.2, 'whoosh')] + [(L[4] + 1.0 + 1.6 * i, 'pop') for i in range(3)]),
    dict(draw=s_wallets, chapter='Two wallets, one button', lines=[
        f"Meet Alex and Sam. They're made up, but every number is real. On Tuesday, November 17th, each had ten "
        f"thousand dollars in an {SP_} 500 index fund.",
        "Wednesday, a tiny dip. Thursday, down 2%. Then Friday, November 20th, the worst day of the fall.",
        f"!By Friday's close, both wallets showed ${SOLD:,.0f}. That's ${LOSS:,.0f} gone in three trading days.",
        "Alex couldn't take it anymore and hit sell. Sam didn't even open the app.",
        f"Now jump to today, Monday, November 30th. Sam's fund is worth ${SAM_NOW:,.0f}. Back to even, plus a few "
        "dollars.",
        f"!Alex still has ${SOLD:,.0f}. Same fund, same week, one button. If this is useful, subscribe. Every week we "
        "turn the market news into your money.",
    ], punch=lambda L: [L[2] + 0.3, L[5] + 0.3],
        sfx=lambda L: [(0.3, 'whoosh'), (L[1] + 0.3, 'tick'), (L[1] + 2.3, 'down'), (L[1] + 4.3, 'down'),
                       (L[2] + 0.4, 'pop'), (L[3] + 1.0, 'hit'), (L[4] + 0.2, 'pop'), (L[4] + 2.5, 'ding'),
                       (L[5] + 0.3, 'pop')]),
    dict(draw=s_scary, chapter='The three scary days', lines=[
        f"Here's what those three days looked like. The {SP_} 500 closed at {SP_PRE:,.0f} on November 17th, and "
        f"{SP_LOW:,.0f} on the 20th. Down {SP_DROP:.1f}%.",
        f"The Nasdaq, full of tech companies, fell harder: {NQ_DROP:.1f}% in just two days.",
        f"And Wall Street's fear gauge, the {{VIX|V I X}}, closed at {VIX_HI:.2f} that Friday. It measures how wild "
        "investors expect prices to swing over the next month. On calm days it often sits in the teens.",
        "If you checked your account that Friday night, it felt like the start of something much bigger.",
    ], sfx=lambda L: [(L[0] + 0.3, 'whoosh'), (L[0] + 2.0, 'pop'), (L[0] + 4.2, 'down'), (L[0] + 5.6, 'pop'),
                      (L[1] + 0.3, 'pop'), (L[2] + 0.3, 'pop'), (L[3] + 0.2, 'hit')]),
    dict(draw=s_comeback, chapter='The comeback, day by day', lines=[
        "Then came the comeback. Here's every trading day since.",
        f"Monday, November 23rd: up {MON_UP:.1f}% in a single day. Nvidia alone jumped {NV_JUMP:.1f}% that day.",
        "Then two small down days, a short trading day after Thanksgiving that still added "
        f"{CHG['2026-11-27']:.1f}%, and today, another {CHG[NOW_D]:.2f}%.",
        f"!Here's the part that stings. About {MON_SHARE:.0f}% of the whole comeback came on that one Monday, the very "
        "first trading day after the bottom.",
        "So anyone who sold on Friday afternoon missed most of the rebound before they had a chance to change their "
        f"mind. The Nasdaq told the same story: today it closed at {NQ_NOW:,.0f}, above where its two-day fall began.",
    ], punch=lambda L: [L[1] + 0.3, L[3] + 0.4],
        sfx=lambda L: [(L[0] + 0.4 + 0.45 * i, 'down') for i in range(3)] + [
            (L[1] + 0.3, 'hit'), (L[1] + 2.6, 'pop'), (L[2] + 0.3, 'tick'), (L[2] + 1.2, 'tick'), (L[2] + 2.1, 'pop'),
            (L[2] + 3.0, 'pop'), (L[3] + 0.4, 'riser'), (L[3] + 1.6, 'ding'), (L[4] + 0.3, 'pop')]),
    dict(draw=s_receipt, chapter="Alex's receipt", lines=[
        "Let's print Alex's receipt.",
        f"Fund value on November 17th: ten thousand dollars. Sold on the 20th for ${SOLD:,.0f}. Loss: ${LOSS:,.0f}. "
        "Before the sale, that loss was only on paper. Selling made it real.",
        f"To buy back the same piece of the fund at today's close, Alex would need ${SAM_NOW:,.0f}. That's "
        f"${BUYBACK_GAP:,.0f} more than Alex has.",
        f"!And what if Alex panicked, then bought back at the very next close, on Monday? Even then, the same money "
        f"buys {FEWER_MON:.1f}% fewer shares. Today, Alex would be about ${GAP_MON:,.0f} behind Sam.",
        "These numbers leave out fees, taxes and dividends. Inside a {401(k)|four-oh-one-k}, selling doesn't trigger a "
        "tax bill, but it still locks in the price.",
    ], sfx=lambda L: [(L[0] + 0.3, 'whoosh'), (L[1] + 0.3, 'tick'), (L[1] + 2.6, 'tick'), (L[1] + 5.0, 'tick'),
                      (L[1] + 5.6, 'hit'), (L[2] + 0.4, 'tick'), (L[2] + 3.0, 'tick'), (L[3] + 0.5, 'tick'),
                      (L[4] + 0.2, 'pop')]),
    dict(draw=s_feel, chapter='Why selling felt right', lines=[
        "Before we judge Alex, let's be fair. On that Friday night, selling felt like the smart move.",
        "The app showed a red number. The headlines said plunge. Every refresh looked worse. Hitting sell makes that "
        "feeling stop, instantly.",
        "People who study money and behavior have found that a loss hurts more than a gain of the same size feels "
        "good. So the relief of selling shows up right away.",
        "!The cost shows up later, quietly, on a day you're not watching. Like that one Monday.",
        "That's why a lot of long-term investors write their rules on a calm day, before the scary week ever comes.",
    ], sfx=lambda L: [(0.6, 'down')] + [(L[1] + 0.2 + 1.3 * i, 'pop') for i in range(4)] + [
        (L[2] + 0.3, 'ding'), (L[3] + 0.3, 'down'), (L[3] + 1.0, 'hit'), (L[4] + 0.2, 'pop')]),
    dict(draw=s_anyway, chapter='Who lost money anyway', lines=[
        "Now the honest part. 'Did nothing, back to even' isn't the whole story. Some people who sat still are still "
        "down.",
        f"One: anyone who bought at the record. On October 6th, the {SP_} 500 closed at {SP_REC:,.0f}. Even after this "
        f"comeback, it's still {SP_BELOW_REC:.1f}% below that.",
        f"Two: Nvidia owners. Even after that {NV_JUMP:.1f}% jump, it closed today at ${NV_NOW:.2f}. That's still "
        f"{NV_BELOW:.0f}% below its October high.",
        "Three: anyone who needed the cash that week, for rent, a down payment, or a bill. They didn't get to wait. "
        "That's not a mistake. It's why the timeline matters more than the headline.",
        "!So the winners of this round weren't the bravest people. They were the people who didn't need to do "
        "anything.",
    ], punch=lambda L: [L[4] + 0.4],
        sfx=lambda L: [(L[1] + 0.3, 'pop'), (L[2] + 0.3, 'pop'), (L[3] + 0.3, 'pop'), (L[4] + 0.3, 'hit'),
                       (L[4] + 2.0, 'ding')]),
    dict(draw=s_fear, chapter='The fear gauge drained', lines=[
        f"Here's how fast the fear left. The {{VIX|V I X}} went from {VIX_HI:.2f} on November 20th to {VIX_NOW:.2f} "
        f"at today's close. Down about {VIX_DROP:.0f}% in ten days.",
        "Remember, it doesn't say which way stocks go next. It only measures how bumpy investors expect the ride to "
        "be. Right now, they expect a calmer one.",
        "But calm can change in a day. Which raises the real question: are comebacks this fast normal?",
    ], sfx=lambda L: [(L[0] + 0.3, 'riser'), (L[0] + 2.2, 'whoosh'), (L[0] + 5.4, 'ding'), (L[1] + 0.2, 'pop'),
                      (L[2] + 1.2, 'hit')]),
    dict(draw=s_stopwatch, chapter=f'{len(EVENTS)} fast drops since 1950', lines=[
        f"I checked every time since 1950 that the {SP_} 500 fell 5% or more within three trading days. Including "
        f"this one, that's {len(EVENTS)} fast drops. Watch them land.",
        f"Then I timed how long each one took to get back to where it started. This one took {THIS['days']} days.",
        f"!Only {len(FASTER)} of the {len(PAST)} earlier drops came back faster. The middle case took about "
        f"{MED_DAYS:.0f} days, roughly three months.",
        f"{len(IN_MONTH)} were back within a month. But {len(OVER_YEAR)} took more than a year: after 1973, 1987, 2001 "
        "and 2008. The one that started in 2001 took more than 5 years.",
        f"And the fastest comeback of all, just {E08A['days']} days, happened in September 2008. Keep that one in mind.",
        "These are prices only, before dividends, and the past doesn't predict the next drop.",
    ], punch=lambda L: [L[1] + 0.8, L[2] + 0.4],
        sfx=lambda L: [(L[0] + 1.5 + 0.16 * i, 'tick') for i in range(len(PAST))] + [
            (L[1] + 0.8, 'ding'), (L[2] + 0.4, 'hit'), (L[2] + 1.5, 'pop'), (L[3] + 0.2, 'pop'), (L[3] + 2.0, 'down')]),
    dict(draw=s_2008, chapter='The September 2008 warning', lines=[
        "Which brings me to the warning I promised. September 2008.",
        f"On September 17th, 2008, the {SP_} 500 closed {SEP17_08:.1f}% below where it was three trading days "
        "before. Two days later, it was all the way back. A super-fast comeback, just like this one.",
        f"!Then it started falling again, and kept falling, on and off, for almost six months. From that "
        f"September 19th close to March 2009, it lost {-E08B['depth'] * 100:.0f}%.",
        "It didn't get back to that level until December 2010.",
        "So a fast comeback is good news. It is not a promise. Nobody knows which kind this one is, including me.",
    ], punch=lambda L: [L[2] + 0.4],
        sfx=lambda L: [(L[0] + 0.2, 'whoosh'), (L[1] + 1.0, 'pop'), (L[2] + 0.3, 'down'), (L[2] + 4.0, 'hit'),
                       (L[3] + 0.4, 'pop'), (L[4] + 0.3, 'pop'), (L[4] + 2.0, 'hit')]),
    dict(draw=s_paycheck, chapter="Sam's quiet advantage", lines=[
        "One more thing about doing nothing. For a lot of people, nothing isn't really nothing.",
        "If you have a {401(k)|four-oh-one-k}, money goes in from every paycheck, automatically. For some people, a "
        "deposit landed right on the worst day.",
        f"Say 500 dollars went in at Friday's close, November 20th. It bought about {PAY_MORE:.1f}% more of the fund "
        "than the same 500 dollars three days earlier.",
        f"!Today, that one deposit is worth ${PAY_NOW:,.0f}. The scariest day of the month was also its lowest price.",
        "Not because anyone timed it. Because the plan kept running while the news was loud. And to be fair, it cuts "
        "both ways: if prices had kept falling, that deposit would be down too.",
    ], punch=lambda L: [L[3] + 0.4],
        sfx=lambda L: [(L[0] + 0.4, 'whoosh'), (L[1] + 0.5, 'whoosh'), (L[1] + 1.6, 'pop'), (L[2] + 0.4, 'pop'),
                       (L[3] + 0.5, 'tick'), (L[3] + 2.0, 'ding'), (L[3] + 2.4, 'pop')]),
    dict(draw=s_questions, chapter='3 questions before you sell', lines=[
        "So before you ever hit sell in a scary week, here are three questions worth asking. Not advice. Just "
        "questions.",
        "One: when will I actually spend this money? If that's years away, this week's price may matter less than it "
        "feels.",
        "Two: am I following a plan I made when I was calm, or a feeling I have right now?",
        "Three: if I sell, when exactly would I buy back? Alex had no answer to that one, and that's how a loss on "
        "paper became a real one. For your own situation, a licensed financial professional can help.",
    ], sfx=lambda L: [(L[1] + 0.2, 'pop'), (L[2] + 0.2, 'pop'), (L[3] + 0.2, 'pop'), (L[3] + 3.0, 'tick')]),
    dict(draw=s_recap, chapter='Recap', tail=1.4, lines=[
        f"Quick recap. The {SP_} 500 fell {SP_DROP:.1f}% in three days, then came all the way back in "
        f"{THIS['days']} days, with about three quarters of the comeback on one Monday. Selling at the bottom "
        f"locked in a ${LOSS:,.0f} loss on ten thousand dollars. Doing nothing got back to even. But the index is still "
        f"{SP_BELOW_REC:.1f}% below its October record.",
        "!So, one word in the comments: in that scary week, did you sell, buy, or do nothing?",
        "Subscribe for next week's market news, turned into your money. Everything here is education only, not "
        "financial advice.",
    ], punch=lambda L: [L[1] + 0.3],
        sfx=lambda L: [(L[0] + 0.3, 'pop'), (L[0] + 3.4, 'pop'), (L[0] + 7.0, 'pop'), (L[0] + 10.4, 'down'),
                       (L[0] + 14.0, 'pop'), (L[1] + 0.3, 'hit'), (L[1] + 0.6, 'pop'), (L[1] + 1.1, 'pop'),
                       (L[1] + 1.6, 'pop'), (L[2] + 0.3, 'ding')]),
]
SHORTS = {}


def check_numbers():
    script = ' '.join(l for sc in SCENES for l in sc['lines'])
    words = len(script.split())
    assert SP[-1][0] == NOW_D and D['closes']['nasdaq'][-1][0] == NOW_D and D['closes']['nvda'][-1][0] == NOW_D
    assert [d for d in DAYS] == ['2026-11-17', '2026-11-18', '2026-11-19', '2026-11-20', '2026-11-23', '2026-11-24',
                                 '2026-11-25', '2026-11-27', '2026-11-30']
    assert dt.date.fromisoformat(PRE_D).strftime('%a') == 'Tue' and dt.date.fromisoformat(LOW_D).strftime('%a') == 'Fri'
    assert dt.date.fromisoformat(NOW_D).strftime('%a') == 'Mon' and dt.date.fromisoformat(MON_D).strftime('%a') == 'Mon'
    assert (SP_PRE, SP_LOW, SP_MON, SP_NOW) == (7340.53, 6910.39, 7237.17, 7344.73)
    assert round(SP_DROP, 1) == 5.9 and round(SP_UP, 1) == 6.3 and SP_NOW > SP_PRE
    assert max(v for d, v in SP if d.startswith('2026-11')) > SP_NOW  # not a new high for the month
    assert round(MON_UP, 1) == 4.7 and round(MON_SHARE) == 75
    assert -0.5 < CHG['2026-11-18'] < 0 and round(CHG['2026-11-19']) == -2 and round(CHG[LOW_D], 1) == -3.7
    assert CHG['2026-11-24'] < 0 and CHG['2026-11-25'] < 0 and round(CHG['2026-11-27'], 1) == 1.6
    assert round(CHG[NOW_D], 2) == 0.65
    assert (SP_REC, round(SP_BELOW_REC, 1)) == (7818.93, 6.1)
    assert round(max(v for _, v in SPX_ROWS), 2) == SP_REC and max(SPX_ROWS, key=lambda p: p[1])[0] == REC_D  # all-time record
    assert (NQ_PRE, NQ_LOW, round(NQ_DROP, 1), NQ_NOW) == (24429.88, 22617.73, 7.4, 24479.21) and NQ_NOW > NQ_PRE
    assert (VIX_HI, VIX_NOW, round(VIX_DROP)) == (35.89, 21.96, 39)
    assert (NV_LOW, NV_MON, NV_NOW, round(NV_JUMP, 1)) == (125.53, 165.05, 152.55, 31.5)
    assert (NV_PEAK_D, NV_PEAK, round(NV_BELOW)) == ('2026-10-06', 239.24, 36)
    assert round(SOLD) == 9414 and round(LOSS) == 586 and round(SAM_NOW) == 10006 and round(BUYBACK_GAP) == 592
    assert round(FEWER_MON, 1) == 4.5 and round(GAP_MON) == 452
    assert round(PAY_MORE, 1) == 6.2 and round(PAY_NOW) == 531 and NOV_MIN_D == LOW_D
    # history: fast drops (5%+ within 3 trading days) since 1950, time back to the pre-drop close (price only)
    assert SPX_ROWS[-1][0] == NOW_D and len(EVENTS) == 34 and all(e['rec'] for e in EVENTS)
    assert THIS['ref'] == PRE_D and THIS['low'] == LOW_D and THIS['rec'] == NOW_D and THIS['days'] == 13
    assert len(PAST) == 33 and len(FASTER) == 2 and round(MED_DAYS) == 93 and len(IN_MONTH) == 8
    assert [e['ref'][:4] for e in OVER_YEAR] == ['1973', '1987', '2001', '2008'] and E01['days'] > 5 * 365
    assert sorted(e['ref'][:4] for e in FASTER) == ['1980', '2008'] and E08A['days'] == min(e['days'] for e in EVENTS) == 7
    assert E08A['rec'] == '2008-09-19' and E08A['low'] == '2008-09-17' and round(SEP17_08, 1) == 7.6
    assert E08B['low'][:7] == '2009-03' and round(-E08B['depth'] * 100) == 46 and E08B['rec'][:7] == '2010-12'
    for s in ('not financial advice', 'prices only, before dividends', "They're made up", 'licensed financial'):
        assert s in script, s
    assert script.count('not financial advice') == 1
    for banned in ('bear market', 'guarantee', 'billion', 'you should buy', 'you should sell'):
        assert banned not in script, banned
    print(f'numbers check: OK  ({words} words)  S&P {SP_PRE}->{SP_LOW}->{SP_NOW}  -{SP_DROP:.2f}% +{SP_UP:.2f}%  '
          f'Mon share {MON_SHARE:.1f}%  rec gap -{SP_BELOW_REC:.2f}%  NQ -{NQ_DROP:.2f}%  VIX {VIX_HI}->{VIX_NOW} '
          f'NVDA +{NV_JUMP:.2f}% / -{NV_BELOW:.1f}% from peak  Alex {SOLD:.2f} Sam {SAM_NOW:.2f}  '
          f'fast drops {len(EVENTS)}, median {MED_DAYS} d, faster {len(FASTER)}, >1y {len(OVER_YEAR)}')


def plan_report():
    plan, _ = narrate(SCENES, BUILD)
    clock, rows = 0.0, []
    for i, (dur, *_r) in enumerate(plan):
        rows.append((clock, dur, SCENES[i].get('chapter', '')))
        clock += dur - (0.4 if i < len(plan) - 1 else 0)
    for at, dur, ch in rows:
        print(f'  {fmt_time(at):>6}  {dur:6.1f}s  {ch}')
    print(f'TOTAL {clock:.1f}s = {clock / 60:.2f} min')
    json.dump([(p[0], p[1], p[2]) for p in plan], open(os.path.join(BUILD, 'plan.json'), 'w'))
    return plan


def stills():
    """One sheet of stills timed to the voiced plan: each line's last frame per scene, the hook once a second."""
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
            starts = [0.5 + 4 * j for j in range(len(sc['lines']))]
            ends = [s + 3.6 for s in starts]
            dur = ends[-1] + 1
        ts = [min(dur - 0.05, e - 0.1) for e in ends]
        if i == 0:
            ts = sorted(set([round(k * 1.0, 1) for k in range(1, int(min(dur, 26)) + 1)] + ts))
        for tt in ts:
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
    with open(os.path.join(OUT, 'ep15_chapters.txt'), 'w') as f:
        for at, name in chapters:
            f.write(f'{fmt_time(at)} {name}\n')
    print(f'total {total / 60:.2f} min')
