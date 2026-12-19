"""Episode 21: Rent or Buy a Home? The $2,360 Rent Line  (evergreen "X vs Y, the real math" explainer, Sat Dec 19 2026)

Angle: one median-priced American house, drawn twice on an architect's blueprint. On the left sheet you rent it, on
the right you buy it. Two made-up neighbours (Jordan rents, Sam buys the twin house) start with the same cash; we
work out what owning really costs a month, why a new mortgage got so much heavier than rent since 2021, the money
each side never gets back, and then race the two wallets month by month for seven years. The race ends in a tie at
one rent ("the rent line"), and that line moves with how long you stay, the rate and home prices. Education only:
the math and its assumptions, said out loud; the viewer decides.

What this video does better than the last one (ep20 car loan ladder, 8:06, 1.7 you-words per 100):
1. Format from the animated competitors that look like ours: "Renting Vs Buying a Home - The Real Math" (Mark Invests,
   498K on 20.1K subs, 19 min) wins with X-vs-Y + real math, so this is our own X-vs-Y with a side-by-side device of
   our own (the Twin Sheets: one house drawn twice, rent sheet teal on the left, buy sheet amber on the right), and
   runs 10+ minutes (ours ran 8; winners 14-26) with clear chapters.
2. The strongest device sits in chapter 1 (the Payment Splitter + Cost Bricks: the first $2,125 payment splits into
   $1,875 interest / $250 house, then tax, insurance and upkeep stack the bill to $2,944), and the re-hook payoff is
   the Two-Wallet Race (real crossing year) at the midpoint, closed by the Rent Line ladder.
3. Talks to the viewer: target ~3.5 "you/your" per 100 words (ep20: 1.7; top explainers 3.8), the renter in the
   race is "you". Brian at EL_SPEED 1.0 / EL_MAXPAUSE 0.45 from the first line (no re-voicing), budget capped.

    python3 channel/ep21_rent_vs_buy.py [--check] [--plan] [--pace] [--stills] [--only 3,5]

CREATIVE BRIEF
<inputs>    channel/data/ep21_numbers.json from channel/fetch_ep21.py (FRED 403 on Dec 19 -> FRED CSVs already in the repo
            + Freddie Mac PMMS, the source of FRED MORTGAGE30US): MSPUS Q3 2026 $393,300 (Q1 2021 $355,000); PMMS
            30-yr 7.15% (12/17/2026), record low 2.65% (1/7/2021); DGS10 4.92% (12/9/2026); Case-Shiller national
            +3.06%/yr Aug 2006-Aug 2026; CPI rent +3.47%/yr Nov 2006-Nov 2026, +31% Jan 2021-Nov 2026; avg hourly pay
            +27% (Jan 2021 $29.93 -> Nov 2026 $38.10). Mortgage: 20% down $78,660, loan $314,640, $2,125.10/mo (2021:
            $1,144.42), first payment $1,874.73 interest / $250.37 principal, year-1 interest $22,396; tax 1% + ins 0.5%
            + upkeep 1% = $819.38/mo -> owning $2,944.47/mo; year-1 money gone $36,099 = $3,008/mo. Tie rent: 2 yrs
            $3,511, 5 $2,563, 7 $2,362, 10 $2,191, 15 $2,026; 7 yrs at 6.15% $2,131, flat prices $3,073, +4.5%/yr $1,970.
<direction> Family: Follow the Dollar (main) on a new "architect's blueprint" look (base STYLE=paper, own backgrounds): deep
            blueprint blue #163D73 -> #0F2E5A with a white grid (minor 32 px, major 160 px), registration crosses that
            blink on the 0.5 s beat, a light-table sweep every 6 s, a ruler along the top whose tick lights walk on the
            beat. Line art draws on in white, then fills: RENT teal #2DD4BF (left), BUY amber #F5A524 (right), money gone
            red #FB7185, kept/equity mint #86EFAC, paper #FFF6E5. Fonts: DMSerif (headings, numbers) + Poppins (labels):
            new pairing. Governing rule: the split line down the middle = the two paths; renting is always LEFT and teal,
            buying always RIGHT and amber. Anchor: Penny as the site architect (white hard hat with a blue band + rolled
            plan; never like the "PENNY" channel's character) + a blueprint title block top right (SHEET n/8 + chapter).
            Devices: Twin Sheets (hook, ours), Payment Splitter + Cost Bricks (ch1, strongest), Then/Now Doors + growth
            bars (ch2), Money-Gone Chute with the kept-equity safe (ch3), Two-Wallet Race chart (ch4), Rent Line ladder
            (ch5), Balance Scale with a tie-rent readout (ch6), Fine-Print Notes (ch7), recap cards.
            BANNED: purple/neon tech gradients, rockets, lens flares, particle spam, constant shake, plain crossfades,
            bouncy UI easing, fake HUD numbers, text over text, holds > 1 s without motion, made-up numbers (Jordan and
            Sam are made up and said so; every price/rate/index is real data; tax/insurance/upkeep/closing % are stated
            assumptions), real people, logos, lender/bank names, "you should", predictions of prices or rates.
<structure> 0:00 twin houses draw on (rent L / buy R), $393,300 + 7.15% tags, promise chips, Jordan + Sam, "7 YEARS LATER?"
            | The real cost of owning (assumption chips, splitter $1,875/$250, bricks to $2,944, subscribe) | 2021 vs
            today (two doors $1,144 -> $2,125, growth bars +11% / +86% / +31% / +27%) | The money you never get back
            (chute, safe, $36,099 -> $3,008/mo "hidden rent") | The seven-year race (chart, $2,700: Sam passes in year 5;
            $2,100: you stay ahead) | The rent line (tie $2,360, stay ladder 2/5/7/10/15) | What tips the scale (scale:
            rate, flat prices, hot prices) | What the math leaves out (notes) | Recap + comment question
<build>     PIL scenes via engine.build; critically damped springs; strokes that draw on (pencil reveal); mask-rise text;
            count-ups that settle hard; background motion on the beat; slow push on every scene.
<gotchas>   caption band from ~620: content above y=600. Whisper writes money as digits: low coverage on money-heavy
            lines is checked by ear, not re-voiced. Promise = hook line 3. No "401(k)". Assumptions said out loud.
<start>     --plan (voice) -> --pace -> --stills contact sheet -> critique -> fix -> full render
"""
import json
import math
import os
import sys

os.environ.setdefault('STYLE', 'paper')
os.environ.setdefault('EL_SPEED', '1.0')        # Brian pace for long videos (ep20 note)
os.environ.setdefault('EL_MAXPAUSE', '0.45')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wk2_art import fmt_time  # noqa: E402
from engine import (build, narrate, compose, font, clamp, lerp, mix, penny, person, pace_report)  # noqa: E402

TITLE = "Rent or Buy a Home? The $2,360 Rent Line"
SLUG = 'ep21_rent_vs_buy'
OUT = os.path.join(HERE, 'out')
BUILD = os.environ.get('EP_BUILD', os.path.join(HERE, 'build', SLUG))

# ------------------------------------------------------------------ data --
D = json.load(open(os.path.join(HERE, 'data', 'ep21_numbers.json')))
A = D['assume']
PRICE, PRICE21 = D['price']['v'], D['price']['q1_2021']
RATE, LOW21 = D['rate']['v'], D['rate']['low21']
TSY = D['tsy'][1]
DOWN = PRICE * A['down']
LOAN = PRICE - DOWN
BUYC = PRICE * A['buy_cost']
M_NOW, M_21 = D['m_now'], D['m_21']
FIRST_I = D['first_int']
FIRST_P = M_NOW - FIRST_I
YR1_I = D['yr1_int']
TAX_M, INS_M, UPK_M = PRICE * A['tax'] / 12, PRICE * A['ins'] / 12, PRICE * A['upkeep'] / 12
EXTRA = D['monthly_extra']
OWN = D['own_cost']
TAX_Y, INS_Y, UPK_Y = PRICE * A['tax'], PRICE * A['ins'], PRICE * A['upkeep']
LOST_Y = DOWN * TSY / 100
GONE = D['sunk1']
GONE_M = GONE / 12
BE = {int(k): v for k, v in D['breakeven'].items()}
BE7 = BE[7]
G_H, G_R = D['g_home'], D['g_rent']
RI = D['rent_idx']
RENT_UP = (RI['2026-11-01'] / RI['2021-01-01'] - 1) * 100
WAGE_UP = (D['wage']['2026-11-01'] / D['wage']['2021-01-01'] - 1) * 100
PRICE_UP = (PRICE / PRICE21 - 1) * 100
PAY_UP = (M_NOW / M_21 - 1) * 100
PEAK = D['price']['peak'][1]
PEAK_DN = (1 - PRICE / PEAK) * 100
RATE_HI = D['rate']['hi_since22']
RACE_HI = D['race']['2700.0']
RACE_LO = D['race']['2100.0']
RACE_BE = D['race'][str(BE7)]
DET = D['det7']


def usd(v, cents=False):
    return f'${v:,.2f}' if cents else f'${v:,.0f}'


def r10(v):
    return usd(round(v, -1))


def r100(v):
    return usd(round(v, -2))


# ------------------------------------------------------------ palette --
BP = ((22, 61, 115), (15, 46, 90))
BP2 = ((18, 54, 104), (12, 40, 80))
GRID, GRID2 = (255, 255, 255, 22), (255, 255, 255, 46)
LINE = (236, 244, 255)
TEAL = (45, 212, 191)
AMBER = (245, 165, 36)
RED = (251, 113, 133)
MINT = (134, 239, 172)
PAPER = (255, 246, 229)
INK = (16, 28, 52)
MUTE = (168, 190, 222)
HEAD, LBL = 'DMSerif', 'Poppins'


# ------------------------------------------------------------ motion helpers --
def sp(u, w=15.0):
    """Critically damped spring, used on every entrance."""
    return 0.0 if u <= 0 else 1 - (1 + w * u) * math.exp(-w * u)


def ln(x, i, f=0.0):
    if i >= len(x.L):
        return 1e9
    return x.L[i] + f * (x.E[i] - x.L[i])


def count(t, t0, a, b, d=1.3):
    u = clamp((t - t0) / d)
    return lerp(a, b, 1 - (1 - u) ** 3)


def out_k(t, t_out, d=0.25):
    return 1.0 if t < t_out else clamp(1 - (t - t_out) / d)


def say_in(c, x, y, s, size, col, t, t0, fam=LBL, wt=700, anchor='mm', leave=None, w=14):
    """Words rise through a mask line and leave quickly once `leave` passes."""
    k = sp(t - t0, w)
    if leave is not None:
        k *= out_k(t, leave, 0.2)
    if k <= 0.003:
        return 0
    c.text(x, y + 18 * (1 - min(1, k)), s, size, col, wt, anchor, a=clamp(k), family=fam, shadow=False)
    return k


def chip(c, x, y, s, bg, k, size=17, fg=INK):
    if k <= 0.01:
        return
    s_ = 0.88 + 0.12 * clamp(k)
    f = font(int(size * s_), 700, LBL, 1)
    w = f.getlength(s) + 34
    c.rrect(x - w / 2, y - size * s_, x + w / 2, y + size * s_, 8, bg, a=clamp(k))
    c.text(x, y + 1, s, int(size * s_), fg, 700, a=clamp(k), family=LBL, shadow=False)


def stamp(c, x, y, s, col, k, size=34):
    """Approval stamp: slams from 1.4x with a hard stop, double outline."""
    if k <= 0.01:
        return
    s_ = 1 + 0.4 * (1 - clamp(k * 1.6))
    f = font(int(size * s_), 400, HEAD, 1)
    w = f.getlength(s) + 44 * s_
    h = size * 1.6 * s_
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 6, (10, 24, 48, 150), col, 3.5 * s_, a=clamp(k * 2))
    c.rrect(x - w / 2 + 6, y - h / 2 + 6, x + w / 2 - 6, y + h / 2 - 6, 4, None, col, 1.5, a=clamp(k * 2))
    c.text(x, y + 1, s, int(size * s_), col, 400, a=clamp(k * 2), family=HEAD, shadow=False)


def head(c, t, s, t0=0.15, y=92, size=40, col=PAPER, x=560):
    say_in(c, x, y, s, size, col, t, t0, fam=HEAD, wt=400)


def src(c, t, s, t0=0.6):
    c.text(1252, 604, s, 11, MUTE, 600, 'rm', a=0.9 * sp(t - t0, 10), family=LBL, shadow=False)


def big_num(c, x, y, label, val, col, k, size=60, lab_col=MUTE):
    if k <= 0.01:
        return
    c.text(x, y - size * 0.78, label, 14, lab_col, 700, a=k, family=LBL, shadow=False)
    c.text(x, y + 6 * (1 - k), val, size, col, 400, a=k, family=HEAD, shadow=False)


def seg_line(c, pts, col, width, p, a=1.0):
    """Polyline drawn on up to fraction p of its length (pencil reveal)."""
    if p <= 0:
        return
    L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    tot, goal, out = sum(L), sum(L) * clamp(p), [pts[0]]
    acc = 0.0
    for i, l_ in enumerate(L):
        if acc + l_ <= goal:
            out.append(pts[i + 1])
            acc += l_
        else:
            u = (goal - acc) / l_ if l_ else 0
            out.append((lerp(pts[i][0], pts[i + 1][0], u), lerp(pts[i][1], pts[i + 1][1], u)))
            break
    c.line(out, col, width, a=a)


# ------------------------------------------------------------ the blueprint --
def blueprint(c, t, split=None):
    """Blueprint table: grid, registration crosses blinking on the beat, a light-table sweep every 6 s, and a ruler
    along the top whose lit tick walks on the 0.5 s beat. `split` draws the dashed centre line between the two paths."""
    beat = int(t * 2)
    for x in range(0, 1281, 32):
        c.line([(x, 0), (x, 720)], GRID2 if x % 160 == 0 else GRID, 1)
    for y in range(0, 721, 32):
        c.line([(0, y), (1280, y)], GRID2 if y % 160 == 0 else GRID, 1)
    for i, (rx, ry) in enumerate(((40, 70), (1240, 70), (40, 590), (1240, 590))):
        a = 0.85 if (beat + i) % 4 == 0 else 0.3
        c.line([(rx - 10, ry), (rx + 10, ry)], LINE, 2, a=a)
        c.line([(rx, ry - 10), (rx, ry + 10)], LINE, 2, a=a)
        c.circle(rx, ry, 6, None, LINE, 1.5, a=a)
    sw = ((t % 6.0) / 6.0) * 1700 - 200
    c.poly([(sw - 90, 0), (sw + 60, 0), (sw + 220, 720), (sw + 70, 720)], (255, 255, 255, 10))
    c.rrect(0, 0, 1280, 26, 0, (10, 30, 62, 200))
    lit = beat % 40
    for i in range(41):
        x = 12 + i * 31.4
        hgt = 12 if i % 5 == 0 else 6
        c.line([(x, 26), (x, 26 - hgt)], AMBER if i == lit else LINE, 2 if i == lit else 1, a=1 if i == lit else 0.5)
    if split is not None:
        k = split
        for y in range(40, 600, 24):
            if (y - 40) / 560 < k:
                c.line([(640, y), (640, y + 12)], LINE, 2, a=0.55)


def title_block(c, t, n, label, enter=0.25):
    """Persistent anchor: the blueprint title block (top right): sheet number and the chapter's name."""
    k = sp(t - enter, 12)
    if k <= 0.01:
        return
    x0, y0, x1, y1 = 950, 40, 1266, 108
    yy = -10 * (1 - k)
    c.rrect(x0, y0 + yy, x1, y1 + yy, 4, (10, 28, 58, 225), LINE, 1.5, a=k)
    c.line([(x0 + 62, y0 + yy), (x0 + 62, y1 + yy)], LINE, 1, a=k * 0.7)
    c.text(x0 + 31, y0 + 22 + yy, 'SHEET', 10, MUTE, 700, a=k, family=LBL, shadow=False)
    c.text(x0 + 31, y0 + 46 + yy, f'{n}/8', 20, AMBER, 400, a=k, family=HEAD, shadow=False)
    c.text(x0 + 74, y0 + 20 + yy, 'RENT vs BUY · THE REAL MATH', 10, MUTE, 700, 'lm', a=k, family=LBL, shadow=False)
    c.text(x0 + 74, y0 + 46 + yy, label, 14, PAPER, 700, 'lm', a=k, family=LBL, shadow=False)


def architect(c, x, y, r, t, mood='happy', look=(0, 0), a=1.0, wave=False):
    """Penny as the site architect: white hard hat with a blue band + a rolled plan under one arm."""
    penny(c, x, y, r, t, mood, look=look, a=a, wave=wave)
    by = y - abs(math.sin(t * 3.2)) * r * 0.06
    c.ellipse(x, by - r * 0.72, r * 0.78, r * 0.5, (250, 250, 252), (170, 180, 196), 1.5, a=a)
    c.rrect(x - r * 0.95, by - r * 0.78, x + r * 0.95, by - r * 0.6, r * 0.08, (250, 250, 252), (170, 180, 196), 1.5, a=a)
    c.rrect(x - r * 0.74, by - r * 0.86, x + r * 0.74, by - r * 0.76, 2, (37, 99, 235), a=a)
    c.rrect(x - r * 1.55, by + r * 0.1, x - r * 0.75, by + r * 0.34, r * 0.12, (191, 219, 254), (96, 140, 200), 1.5, a=a)


def rider(c, t, x=74, y=540, mood='happy', look=None, a=1.0):
    """Architect Penny parked in a corner: a small hop every 2.5 s and a new gaze, so holds never freeze."""
    ph = (t % 2.5) / 2.5
    hop = 16 * math.sin(math.pi * clamp(ph / 0.3)) if ph < 0.3 else 0
    looks = [(0.6, -0.4), (0.9, 0.0), (0.1, -0.8), (-0.5, -0.4)]
    architect(c, x, y - hop, 28, t, mood, look=look or looks[int(t / 2.5) % 4], a=a)


def house(c, x, y, s, col, p=1.0, fill=1.0, a=1.0, label=None, sign=None):
    """Blueprint house: white strokes draw on (p), then the colour fills in (fill). (x, y) = middle of the ground."""
    if a <= 0.01:
        return
    w, h, rh = 150 * s, 120 * s, 80 * s
    x0, x1, gy = x - w / 2, x + w / 2, y
    if fill > 0.01:
        c.rrect(x0, gy - h, x1, gy, 2, col, a=a * 0.9 * clamp(fill))
        c.poly([(x0 - 14 * s, gy - h), (x, gy - h - rh), (x1 + 14 * s, gy - h)], mix(col, INK, 0.25), a=a * clamp(fill))
        c.rrect(x - 20 * s, gy - 62 * s, x + 20 * s, gy, 3, mix(col, INK, 0.45), a=a * clamp(fill))
        for wx in (x0 + 34 * s, x1 - 34 * s):
            c.rrect(wx - 18 * s, gy - 92 * s, wx + 18 * s, gy - 60 * s, 2, (200, 230, 255), a=a * clamp(fill))
    outline = [(x0, gy), (x0, gy - h), (x0 - 14 * s, gy - h), (x, gy - h - rh), (x1 + 14 * s, gy - h), (x1, gy - h),
               (x1, gy), (x0, gy)]
    seg_line(c, outline, LINE, max(2, 3 * s), p, a)
    if p > 0.6:
        q = clamp((p - 0.6) / 0.4)
        seg_line(c, [(x - 20 * s, gy), (x - 20 * s, gy - 62 * s), (x + 20 * s, gy - 62 * s), (x + 20 * s, gy)], LINE,
                 max(1.5, 2 * s), q, a)
        for wx in (x0 + 34 * s, x1 - 34 * s):
            seg_line(c, [(wx - 18 * s, gy - 92 * s), (wx + 18 * s, gy - 92 * s), (wx + 18 * s, gy - 60 * s),
                         (wx - 18 * s, gy - 60 * s), (wx - 18 * s, gy - 92 * s)], LINE, max(1.5, 2 * s), q, a)
    c.line([(x0 - 40 * s, gy), (x1 + 40 * s, gy)], LINE, 2, a=a * 0.6 * clamp(p * 2))
    if label and fill > 0.3:
        c.text(x, gy - h - rh * 0.42, label, int(22 * s), INK, 400, a=a * clamp(fill), family=HEAD, shadow=False)
    if sign and fill > 0.3:
        chip(c, x, gy + 26 * s, sign, col, a * clamp(fill), int(15 * max(0.8, s * 0.8)))


def dim_line(c, x0, x1, y, label, col, k, size=16):
    """Architect's dimension line with arrow heads and a label."""
    if k <= 0.01:
        return
    xm = lerp(x0, x1, 0.5)
    xa, xb = lerp(xm, x0, k), lerp(xm, x1, k)
    c.line([(xa, y), (xb, y)], col, 2, a=k)
    for xe, d in ((xa, 1), (xb, -1)):
        c.line([(xe + 10 * d, y - 6), (xe, y), (xe + 10 * d, y + 6)], col, 2, a=k)
        c.line([(xe, y - 12), (xe, y + 12)], col, 1.5, a=k)
    f = font(size, 700, LBL, 1)
    w = f.getlength(label) + 18
    c.rrect(xm - w / 2, y - size * 0.8, xm + w / 2, y + size * 0.8, 4, (15, 46, 90), a=k)
    c.text(xm, y + 1, label, size, col, 700, a=k, family=LBL, shadow=False)


def vdim(c, x, y0, y1, label, col, k, size=15, side=1):
    if k <= 0.01:
        return
    c.line([(x, y0), (x, y1)], col, 2, a=k)
    for ye, d in ((y0, 1), (y1, -1)):
        c.line([(x - 6, ye + 10 * d), (x, ye), (x + 6, ye + 10 * d)], col, 2, a=k)
        c.line([(x - 12, ye), (x + 12, ye)], col, 1.5, a=k)
    c.text(x + 16 * side, (y0 + y1) / 2, label, size, col, 700, 'lm' if side > 0 else 'rm', a=k, family=LBL,
           shadow=False)


def coin_fly(c, t, t0, p0, p1, col, n=6, d=0.9):
    """A few coins arc from p0 to p1, one after another (Follow the Dollar)."""
    for i in range(n):
        u = clamp((t - t0 - i * 0.12) / d)
        if 0 < u < 1:
            x = lerp(p0[0], p1[0], u)
            y = lerp(p0[1], p1[1], u) - math.sin(math.pi * u) * 80
            c.circle(x, y, 9, col, mix(col, INK, 0.4), 2)


# --------------------------------------------------------------- scenes --
def s_hook(c, x):
    t = x.t
    L1, L2, L3, L4 = (ln(x, i) for i in range(1, 5))
    blueprint(c, t, split=clamp(t / 0.8))
    k_draw = clamp(0.55 + t / 1.2)
    k_fill = sp(t + 0.25, 9)
    gone = sp(t - L2 - 0.1, 10) * (1 - sp(t - L3 - 0.2, 10))
    hs = 1.25 - 0.25 * gone
    hy = 470 - 40 * gone
    house(c, 320, hy, hs, TEAL, k_draw, k_fill, label='RENT')
    house(c, 960, hy, hs, AMBER, k_draw, k_fill, label='BUY')
    say_in(c, 320, 96, 'YOU RENT IT', 30, TEAL, t, 0.5, fam=HEAD, wt=400)
    say_in(c, 960, 96, 'YOU BUY IT', 30, AMBER, t, 0.7, fam=HEAD, wt=400)
    if t < L2 + 0.3:
        kk = out_k(t, L2 + 0.1)
        chip(c, 960, 520, f'MEDIAN PRICE {usd(PRICE)}', AMBER, sp(t - L1 - 1.2, 13) * kk, 17)
        chip(c, 960, 566, f'30-YEAR RATE {RATE:.2f}%', PAPER, sp(t - L1 - 2.4, 13) * kk, 17)
        chip(c, 320, 520, 'RENT: ?', TEAL, sp(t - L1 - 0.4, 13) * kk, 17)
    if L2 <= t < L3 + 0.3:
        kk = out_k(t, L3 + 0.1)
        for j, s in enumerate(('THE RENT WHERE BUYING WINS', 'HOW LONG YOU STAY', 'REAL DATA, PLAIN MATH')):
            chip(c, 640, 470 + 44 * j, s, (TEAL, AMBER, PAPER)[j], sp(t - L2 - 0.6 - 1.2 * j, 14) * kk, 17)
    if t >= L3:
        kp = sp(t - L3 - 0.3, 10)
        person(c, 180, 560, 0.62, (56, 189, 248), t, 0.0, 'happy', kp)
        person(c, 1100, 560, 0.62, (251, 191, 36), t, 1.3, 'happy', kp)
        c.text(180, 410, 'JORDAN', 16, TEAL, 700, a=kp, family=LBL, shadow=False)
        c.text(1100, 410, 'SAM', 16, AMBER, 700, a=kp, family=LBL, shadow=False)
        chip(c, 640, 540, 'SAME INCOME · SAME SAVINGS · MADE-UP NEIGHBOURS', PAPER, sp(t - L3 - 2.2, 12) *
             out_k(t, L4), 15)
    if t >= L4:
        stamp(c, 640, 560, '7 YEARS LATER: WHO IS AHEAD?', PAPER, sp(t - L4 - 0.6, 16), 30)
    rider(c, t, x=640, y=330, mood='shocked' if t > L4 else 'happy', a=sp(t - 0.3, 8))
    if L1 <= t < L3:  # a month of payments: coins arc into each house on every other beat
        ph = (t - L1) % 2.0
        coin_fly(c, L1 + ph, L1, (180, 600), (300, 380), TEAL, 3, 0.8)
        coin_fly(c, L1 + ((t - L1 + 1.0) % 2.0), L1, (1100, 600), (980, 380), AMBER, 3, 0.8)


def s_cost(c, x):
    t = x.t
    L = [ln(x, i) for i in range(8)]
    blueprint(c, t)
    title_block(c, t, 1, 'THE REAL COST OF OWNING')
    house(c, 1080, 480, 1.0, AMBER, clamp(t / 0.8), sp(t - 0.6, 9), label='BUY')
    # assumptions
    if t < L[2] + 0.2:
        kk = out_k(t, L[2])
        head(c, t, 'THE GROUND RULES (ASSUMPTIONS)', 0.15, y=90, size=34)
        rows = [(f'20% DOWN: {usd(DOWN)}', AMBER, L[1] + 0.2), (f'LOAN: {usd(LOAN)}', PAPER, L[1] + 2.2),
                (f'30-YEAR FIXED AT {RATE:.2f}%', PAPER, L[1] + 4.2), ('FREDDIE MAC, WEEK OF DEC 17', MUTE, L[1] + 6.0)]
        for j, (s, col, t0) in enumerate(rows):
            chip(c, 450, 200 + 62 * j, s, col, sp(t - t0, 13) * kk, 20)
        chip(c, 450, 150, 'NOT YOUR EXACT SITUATION', RED, sp(t - 0.8, 12) * kk * (1 - sp(t - L[1], 8)), 16)
        rider(c, t, x=74, y=560)
        return
    # the payment splitter
    if t < L[4] + 0.2:
        kk = out_k(t, L[4])
        head(c, t, 'YOUR FIRST PAYMENT', L[2], y=90, size=36)
        v = count(t, L[2] + 0.3, 0, M_NOW, 1.2)
        big_num(c, 450, 200, 'MORTGAGE PAYMENT', usd(v), AMBER, sp(t - L[2] - 0.2, 12) * kk, 64)
        sk = sp(t - L[3] - 0.2, 6)
        if sk > 0.01:
            x0, x1, y0, y1 = 130, 770, 290, 360
            xs = lerp(x1, x0 + (x1 - x0) * FIRST_I / M_NOW, sk)
            c.rrect(x0, y0, xs, y1, 6, RED, a=kk)
            c.rrect(xs + 4, y0, x1, y1, 6, MINT, a=kk)
            c.text((x0 + xs) / 2, (y0 + y1) / 2, f'{usd(FIRST_I)} INTEREST', 22, INK, 700, a=kk * sk, family=LBL,
                   shadow=False)
            c.text(x1 + 12, y1 + 40, f'{usd(FIRST_P)} PAYS DOWN THE HOUSE', 18, MINT, 700, 'rm', a=kk * sp(t - L[3] - 1.6,
                   12), family=LBL, shadow=False)
            coin_fly(c, t, L[3] + 0.4, (450, 240), (300, 320), RED, 5)
            say_in(c, 450, 470, 'ALMOST 9 OF EVERY 10 DOLLARS GO TO THE LENDER', 20, PAPER, t, L[3] + 3.4)
            chip(c, 450, 530, f'30 YEARS OF INTEREST: ABOUT {r100(M_NOW * 360 - LOAN)}', RED, sp(t - L[3] - 8.0, 12) * kk, 18)
        rider(c, t, x=74, y=560)
        return
    # cost bricks
    kk = 1.0
    head(c, t, 'WHAT OWNING REALLY COSTS A MONTH', L[4], y=90, size=34)
    bricks = [('MORTGAGE', M_NOW, AMBER, L[4] + 0.2), ('PROPERTY TAX 1%', TAX_M, (147, 197, 253), L[4] + 4.0),
              ('INSURANCE 0.5%', INS_M, (196, 181, 253), L[4] + 5.6), ('UPKEEP 1%', UPK_M, (253, 186, 116), L[4] + 7.2)]
    yb = 560
    scale = 330 / OWN
    total = 0.0
    for name, v, col, t0 in bricks:
        k = sp(t - t0, 9)
        if k <= 0.01:
            continue
        hgt = v * scale
        top = yb - hgt
        drop = (1 - k) * -140
        c.rrect(300, top + drop, 600, yb + drop - 3, 5, col, mix(col, INK, 0.4), 2, a=clamp(k * 1.5))
        c.text(450, (top + yb) / 2 + drop, f'{name}  {usd(v)}', 16 if hgt > 30 else 13, INK, 700, a=clamp(k * 1.5),
               family=LBL, shadow=False)
        yb = top
        total += v * clamp(k * 1.2)
    vdim(c, 640, yb, 560, '', PAPER, sp(t - L[5], 10))
    if t >= L[5]:
        big_num(c, 790, 330, 'REAL MONTHLY COST', usd(count(t, L[5] + 0.3, M_NOW, OWN, 1.2)), PAPER,
                sp(t - L[5], 12), 52)
        say_in(c, 790, 400, f'+{usd(EXTRA)} ON TOP', 18, RED, t, L[5] + 1.2)
    if t >= L[6]:
        chip(c, 450, 150, 'RENT vs MORTGAGE ALONE = WRONG COMPARISON', RED, sp(t - L[6] - 0.2, 12), 16)
    if t >= L[7]:
        chip(c, 790, 470, 'SUBSCRIBE FOR MORE REAL MATH', RED, sp(t - L[7] - 0.2, 12), 16, fg=PAPER)
    rider(c, t, x=1180, y=560)
    src(c, t, 'Rate: Freddie Mac PMMS 12/17/2026 · Price: Census/HUD median sales price Q3 2026 (FRED MSPUS) · '
        'tax/insurance/upkeep %: assumptions', 0.8)


def door(c, x, y, k, col, year, price, rate, pay_v, sub):
    if k <= 0.01:
        return
    yy = y + 30 * (1 - k)
    c.rrect(x - 150, yy - 200, x + 150, yy + 150, 8, (10, 28, 58, 220), col, 3, a=k)
    c.text(x, yy - 170, year, 26, col, 400, a=k, family=HEAD, shadow=False)
    c.text(x, yy - 120, f'MEDIAN HOUSE {price}', 15, MUTE, 700, a=k, family=LBL, shadow=False)
    c.text(x, yy - 90, f'RATE {rate}', 15, MUTE, 700, a=k, family=LBL, shadow=False)
    c.text(x, yy - 10, pay_v, 62, PAPER, 400, a=k, family=HEAD, shadow=False)
    c.text(x, yy + 44, sub, 14, MUTE, 700, a=k, family=LBL, shadow=False)
    c.circle(x + 120, yy + 10, 7, col, a=k)


def s_then(c, x):
    t = x.t
    L = [ln(x, i) for i in range(7)]
    blueprint(c, t)
    title_block(c, t, 2, '2021 vs TODAY')
    if t < L[3] + 0.2:
        kk = out_k(t, L[3])
        head(c, t, 'THE SAME HOUSE, TWO MOMENTS', 0.15, y=90, size=34)
        door(c, 330, 330, sp(t - 0.4, 10) * kk, TEAL, 'JANUARY 2021', usd(PRICE21), f'{LOW21[1]:.2f}% (RECORD LOW)',
             usd(count(t, L[1] + 0.4, 0, M_21, 1.2)) if t > L[1] else '...', '20% DOWN · 30 YEARS')
        door(c, 950, 330, sp(t - L[2], 10) * kk, AMBER, 'DECEMBER 2026', usd(PRICE), f'{RATE:.2f}%',
             usd(count(t, L[2] + 0.4, M_21, M_NOW, 1.2)), '20% DOWN · 30 YEARS')
        if t > L[2] + 1.6:
            c.line([(490, 330), (790, 330)], PAPER, 4, a=sp(t - L[2] - 1.6, 10) * kk)
            c.line([(770, 316), (790, 330), (770, 344)], PAPER, 4, a=sp(t - L[2] - 1.6, 10) * kk)
            chip(c, 640, 290, f'+{usd(M_NOW - M_21)} A MONTH', RED, sp(t - L[2] - 2.0, 12) * kk, 17)
        rider(c, t, x=640, y=545)
        return
    head(c, t, 'WHAT GREW SINCE JANUARY 2021', L[3], y=90, size=34)
    bars = [('HOUSE PRICE', PRICE_UP, AMBER, L[3] + 0.3), ('NEW MORTGAGE PAYMENT', PAY_UP, RED, L[3] + 1.4),
            ('RENT (CPI)', RENT_UP, TEAL, L[4] + 0.2), ('HOURLY PAY', WAGE_UP, MINT, L[4] + 2.6)]
    base = 560
    for j, (name, v, col, t0) in enumerate(bars):
        k = sp(t - t0, 7)
        if k <= 0.01:
            continue
        bx = 230 + 220 * j
        h = 3.6 * v * k
        c.rrect(bx - 60, base - h, bx + 60, base, 6, col, a=clamp(k * 2))
        c.text(bx, base - h - 26, f'+{count(t, t0, 0, v, 1.0):.0f}%', 34, col, 400, a=clamp(k * 2), family=HEAD,
               shadow=False)
        c.text(bx, base + 20, name, 13, PAPER, 700, a=clamp(k * 2), family=LBL, shadow=False)
    c.line([(110, base), (1000, base)], LINE, 2)
    if t >= L[5]:
        stamp(c, 820, 200, 'PAYMENT GREW ~3X FASTER THAN RENT', PAPER, sp(t - L[5] - 0.4, 16) * out_k(t, L[6]), 24)
    if t >= L[6]:
        chip(c, 790, 170, f'PRICE PEAK {usd(PEAK)} (LATE 2022) · NOW -{PEAK_DN:.0f}%', AMBER, sp(t - L[6] - 0.4, 12), 16)
        chip(c, 790, 222, f'RATE PEAK {RATE_HI[1]:.2f}% (OCT 2023) · NOW {RATE:.2f}%', RED, sp(t - L[6] - 4.0, 12), 16)
    rider(c, t, x=1170, y=545)
    src(c, t, 'Freddie Mac PMMS; FRED: MSPUS, CUUR0000SEHA (rent), CES0500000003 (avg hourly earnings), Jan 2021-Nov 2026',
        0.8)


def shredder(c, x, y, k, t, label='GONE'):
    if k <= 0.01:
        return
    c.rrect(x - 90, y - 30, x + 90, y + 40, 8, (40, 48, 64), (90, 100, 120), 2, a=k)
    c.rrect(x - 70, y - 38, x + 70, y - 28, 3, (20, 24, 32), a=k)
    for i in range(8):
        sx = x - 63 + i * 18
        ln_ = 24 + 10 * math.sin(t * 6 + i)
        c.line([(sx, y + 40), (sx, y + 40 + ln_)], RED, 4, a=k * 0.8)
    c.text(x, y + 6, label, 20, RED, 400, a=k, family=HEAD, shadow=False)


def safe(c, x, y, k, label):
    if k <= 0.01:
        return
    c.rrect(x - 80, y - 70, x + 80, y + 60, 10, (60, 110, 90), MINT, 3, a=k)
    c.circle(x, y - 5, 28, None, MINT, 3, a=k)
    c.line([(x, y - 5), (x + 20, y - 15)], MINT, 3, a=k)
    c.text(x, y + 44, label, 13, PAPER, 700, a=k, family=LBL, shadow=False)


def s_gone(c, x):
    t = x.t
    L = [ln(x, i) for i in range(8)]
    blueprint(c, t, split=1.0)
    title_block(c, t, 3, 'MONEY YOU NEVER GET BACK')
    head(c, t, 'COMPARE THE MONEY THAT NEVER COMES BACK', 0.15, y=90, size=30, x=500)
    if t < L[1] + 0.2:
        kk = out_k(t, L[1])
        chip(c, 640, 250, 'NOT THIS: RENT vs MORTGAGE PAYMENT', RED, sp(t - 0.8, 12) * kk, 20)
        if t > 1.6:
            c.line([(430, 250), (lerp(430, 850, sp(t - 1.6, 8)), 250)], PAPER, 4, a=kk)
        chip(c, 640, 340, 'THIS: MONEY GONE vs MONEY GONE', TEAL, sp(t - 4.0, 12) * kk, 22)
    # renter side
    kr = sp(t - L[1], 10)
    chip(c, 320, 170, 'YOU, RENTING', TEAL, kr, 18)
    if kr > 0.01:
        c.rrect(220, 210, 420, 260, 6, TEAL, a=kr)
        c.text(320, 236, 'RENT', 22, INK, 400, a=kr, family=HEAD, shadow=False)
        shredder(c, 320, 420, kr, t)
        coin_fly(c, t % 2.0 + L[1] + 0.3 if t > L[1] + 0.3 else t, L[1] + 0.3, (320, 260), (320, 390), TEAL, 4, 0.8)
        say_in(c, 320, 520, 'ALL OF IT IS GONE', 18, PAPER, t, L[1] + 1.2)
    # owner side
    ko = sp(t - L[2], 10)
    chip(c, 960, 170, 'SAM, OWNING', AMBER, ko, 18)
    if ko > 0.01:
        safe(c, 1150, 300, sp(t - L[2] - 0.8, 10), f'KEPT: {usd(FIRST_P)} IN MONTH 1')
        coin_fly(c, t, L[2] + 1.0, (900, 230), (1140, 290), MINT, 4)
        shredder(c, 860, 420, sp(t - L[3], 10), t)
    if t >= L[3]:
        items = [('INTEREST', YR1_I, RED, L[3] + 0.6), ('PROPERTY TAX', TAX_Y, (147, 197, 253), L[4] + 1.0),
                 ('INSURANCE', INS_Y, (196, 181, 253), L[4] + 2.0), ('UPKEEP', UPK_Y, (253, 186, 116), L[4] + 3.0),
                 (f'LOST EARNINGS ON {usd(DOWN)} AT {TSY:.2f}%', LOST_Y, MINT, L[4] + 4.4)]
        yy = 200
        for name, v, col, t0 in items:
            k = sp(t - t0, 12) * out_k(t, L[5])
            if k > 0.01:
                c.rrect(680, yy, 1040 if name.startswith('LOST') else 980, yy + 30, 5, (10, 28, 58, 210), col, 2, a=k)
                c.text(694, yy + 15, name, 12, col, 700, 'lm', a=k, family=LBL, shadow=False)
                c.text(1030 if name.startswith('LOST') else 970, yy + 15, usd(v), 14, PAPER, 700, 'rm', a=k,
                       family=LBL, shadow=False)
            yy += 36
        if t >= L[4] + 6.0:
            big_num(c, 1150, 470, 'YEAR ONE, GONE', usd(count(t, L[4] + 6.0, 0, GONE, 1.2)), RED,
                    sp(t - L[4] - 6.0, 12), 40)
    if t >= L[5]:
        stamp(c, 700, 250, f'HIDDEN RENT: {usd(GONE_M)} A MONTH', AMBER, sp(t - L[5] - 0.6, 16), 30)
    if t >= L[6] + 0.2:
        chip(c, 640, 318, f'RENT A SIMILAR HOME FOR UNDER ABOUT {r100(GONE_M)} = LESS MONEY GONE (YEAR ONE)', TEAL,
             sp(t - L[6] - 0.4, 12), 15)
    if t >= L[7]:
        for j, s in enumerate(('THE HOUSE CAN GROW', 'RENT RISES', 'THE LOAN SHRINKS')):
            chip(c, 360 + 280 * j, 568, s, (AMBER, TEAL, MINT)[j], sp(t - L[7] - 1.0 - 1.0 * j, 13), 15)
    rider(c, t, x=74, y=560)
    src(c, t, 'Year one, before any change in the home\'s value · Treasury: FRED DGS10, 12/9/2026', 0.8)


def chart_xy(year, val, box, vmax):
    x0, y0, x1, y1 = box
    return x0 + (x1 - x0) * year / 10, y1 - (y1 - y0) * val / vmax


def race_chart(c, t, t0, rows, box, k, label, start_cash):
    if k <= 0.01:
        return
    x0, y0, x1, y1 = box
    vmax = 260000
    c.line([(x0, y1), (x1, y1)], LINE, 2, a=k)
    c.line([(x0, y0), (x0, y1)], LINE, 2, a=k)
    for v in (50000, 100000, 150000, 200000, 250000):
        yy = chart_xy(0, v, box, vmax)[1]
        c.line([(x0, yy), (x1, yy)], (255, 255, 255, 30), 1, a=k)
        c.text(x0 - 8, yy, f'${v // 1000}K', 11, MUTE, 600, 'rm', a=k, family=LBL, shadow=False)
    for yr in range(0, 11):
        c.text(chart_xy(yr, 0, box, vmax)[0], y1 + 16, str(yr), 12, MUTE, 600, a=k, family=LBL, shadow=False)
    c.text((x0 + x1) / 2, y1 + 34, 'YEARS', 11, MUTE, 700, a=k, family=LBL, shadow=False)
    p = clamp((t - t0) / 6.0)
    own = [(0, None)] + [(r[0], r[1]) for r in rows]
    ren = [(0, start_cash)] + [(r[0], r[2]) for r in rows]
    own_pts = [chart_xy(y, v, box, vmax) for y, v in own[1:]]
    ren_pts = [chart_xy(y, v, box, vmax) for y, v in ren]
    seg_line(c, [ren_pts[0]] + ren_pts[1:], TEAL, 5, p, k)
    seg_line(c, own_pts, AMBER, 5, clamp((p * 10 - 1) / 9), k)
    n = int(p * 10)
    if n >= 1:
        oy, ry = rows[n - 1][1], rows[n - 1][2]
        ox, oyy = chart_xy(n, oy, box, vmax)
        rx, ryy = chart_xy(n, ry, box, vmax)
        c.circle(ox, oyy, 7, AMBER, a=k)
        c.circle(rx, ryy, 7, TEAL, a=k)
    c.text(x1 + 10, chart_xy(10, rows[-1][2], box, vmax)[1], 'YOU', 14, TEAL, 700, 'lm', a=k * clamp(p * 1.2),
           family=LBL, shadow=False)
    c.text(x1 + 10, chart_xy(10, rows[-1][1], box, vmax)[1], 'SAM', 14, AMBER, 700, 'lm', a=k * clamp(p * 1.2),
           family=LBL, shadow=False)
    chip(c, (x0 + x1) / 2, y0 - 22, label, PAPER, k, 16)


def s_race(c, x):
    t = x.t
    L = [ln(x, i) for i in range(9)]
    blueprint(c, t)
    title_block(c, t, 4, 'THE SEVEN-YEAR RACE')
    start_cash = DOWN + BUYC
    if t < L[3] + 0.2:
        kk = out_k(t, L[3])
        head(c, t, 'SAME STARTING CASH', 0.15, y=90, size=36)
        big_num(c, 640, 220, 'DOWN PAYMENT + 3% BUYING COSTS', usd(count(t, 0.6, 0, start_cash, 1.4)), PAPER,
                sp(t - 0.5, 12) * kk, 56)
        chip(c, 330, 330, f'SAM: INTO THE HOUSE', AMBER, sp(t - L[1] + -0.1 - 1.4, 12) * kk, 17)
        chip(c, 950, 330, f'YOU: INVESTED AT {TSY:.2f}%', TEAL, sp(t - L[1] - 2.8, 12) * kk, 17)
        chip(c, 640, 380, 'IF OWNING COSTS MORE THAN RENT, YOU INVEST THE DIFFERENCE', PAPER, sp(t - L[1] - 6.0, 12) * kk,
             15)
        if t > L[2]:
            for j, (s, col) in enumerate(((f'HOUSE GROWS {G_H * 100:.1f}%/YR (20-YR AVG)', AMBER),
                                          (f'RENT GROWS {G_R * 100:.1f}%/YR (20-YR AVG)', TEAL),
                                          ('SELLING COSTS 6%', RED))):
                chip(c, 640, 440 + 44 * j, s, col, sp(t - L[2] - 0.3 - 2.6 * j, 12) * kk, 16)
        rider(c, t, x=1180, y=560)
        return
    box = (150, 170, 860, 540)
    if t < L[6] + 0.1:
        rows, lab, t0 = RACE_HI, 'RACE 1: A SIMILAR HOME RENTS FOR $2,700', L[3] + 0.4
    else:
        rows, lab, t0 = RACE_LO, 'RACE 2: A SIMILAR HOME RENTS FOR $2,100', L[6] + 0.4
    kk = sp(t - (L[3] if rows is RACE_HI else L[6]), 10) * (out_k(t, L[6]) if rows is RACE_HI else 1)
    race_chart(c, t, t0, rows, box, kk, lab, start_cash)
    rider(c, t, x=1225, y=560)
    if rows is RACE_HI:
        cross = next(r[0] for r in RACE_HI if r[1] > r[2])
        if t > L[4] + 1.0:
            px, py = chart_xy(cross, RACE_HI[cross - 1][1], box, 260000)
            stamp(c, 1060, 250, f'SAM PASSES YOU: YEAR {cross}', AMBER, sp(t - L[4] - 1.0, 16), 22)
        if t > L[5]:
            d7 = RACE_HI[6][1] - RACE_HI[6][2]
            big_num(c, 1060, 400, 'AFTER 7 YEARS, SAM AHEAD BY', r100(d7), AMBER, sp(t - L[5] - 0.6, 12), 44)
    else:
        if t > L[6] + 4.0:
            d7 = RACE_LO[6][2] - RACE_LO[6][1]
            big_num(c, 1060, 300, 'AFTER 7 YEARS, YOU AHEAD BY', r100(d7), TEAL, sp(t - L[6] - 4.0, 12), 44)
        if t > L[7]:
            stamp(c, 1060, 450, 'ONLY THE RENT CHANGED', PAPER, sp(t - L[7] - 0.3, 16) * out_k(t, L[8]), 22)
        if t > L[8]:
            chip(c, 1060, 430, 'EARLY: RENTER LEADS (BUYING COSTS)', TEAL, sp(t - L[8] - 0.4, 12), 14)
            chip(c, 1060, 480, 'LATER: BUYER CATCHES UP', AMBER, sp(t - L[8] - 5.0, 12), 14)
            stamp(c, 1060, 545, 'TIME HELPS THE BUYER', AMBER, sp(t - L[8] - 9.0, 16), 20)
    src(c, t, 'Model: monthly, 20% down, 7.15%, 3%/6% buy/sell costs, 2.5%/yr owner costs; growth: Case-Shiller + CPI rent'
        ' 2006-2026', 0.8)


def s_line(c, x):
    t = x.t
    L = [ln(x, i) for i in range(8)]
    blueprint(c, t)
    title_block(c, t, 5, 'THE RENT LINE')
    if t < L[3] + 0.2:
        kk = out_k(t, L[3])
        head(c, t, 'WHERE THE RACE ENDS IN A TIE', 0.15, y=90, size=34)
        y_line = 300
        k = sp(t - 0.6, 6) * kk
        c.line([(140, y_line), (lerp(140, 1140, k), y_line)], AMBER, 5, a=kk)
        chip(c, 640, y_line - 50, f'7-YEAR TIE RENT: ABOUT {r10(BE7)} A MONTH', AMBER, sp(t - 1.2, 12) * kk, 22)
        say_in(c, 380, y_line + 70, 'RENT BELOW THE LINE: RENTER AHEAD', 18, TEAL, t, L[1] + 0.3, leave=L[3])
        say_in(c, 900, y_line - 110, 'RENT ABOVE IT: BUYER AHEAD', 18, AMBER, t, L[1] + 2.2, leave=L[3])
        if t > L[2]:
            big_num(c, 400, 480, 'SAM: INTEREST IN 7 YEARS', usd(count(t, L[2] + 0.4, 0, DET['tot_int'], 1.2)), RED,
                    sp(t - L[2], 12) * kk, 38)
            big_num(c, 880, 480, 'YOU: RENT IN 7 YEARS', usd(count(t, L[2] + 2.4, 0, DET['tot_rent'], 1.2)), TEAL,
                    sp(t - L[2] - 2.0, 12) * kk, 38)
        rider(c, t, x=1180, y=560)
        return
    head(c, t, 'THE TIE RENT, BY HOW LONG YOU STAY', L[3], y=90, size=32)
    yrs = [2, 5, 7, 10, 15]
    starts = [L[4] + 0.3, L[4] + 3.0, L[4] + 4.6, L[4] + 5.8, L[4] + 7.4]
    for j, (n, t0) in enumerate(zip(yrs, starts)):
        k = sp(t - t0, 9)
        y = 170 + 78 * j
        c.text(200, y, f'STAY {n} YEARS', 18, PAPER, 700, 'rm', a=sp(t - L[3] - 0.6 - 0.3 * j, 12), family=LBL,
               shadow=False)
        if k <= 0.01:
            continue
        w = 640 * BE[n] / 3600 * k
        col = AMBER if n == 7 else (mix(TEAL, AMBER, j / 4))
        c.rrect(220, y - 22, 220 + w, y + 22, 6, col, a=clamp(k * 2))
        c.text(232 + w, y, r10(BE[n]), 26, PAPER, 400, 'lm', a=clamp(k * 2), family=HEAD, shadow=False)
    if t >= L[5]:
        say_in(c, 1080, 300, 'STAY LONGER:', 20, MUTE, t, L[5] + 0.2)
        say_in(c, 1080, 335, 'LOWER LINE', 26, AMBER, t, L[5] + 0.4, fam=HEAD, wt=400)
    if t >= L[6]:
        chip(c, 1060, 420, 'SHORT STAY: LEANS RENT', TEAL, sp(t - L[6] - 0.2, 12), 15)
        chip(c, 1060, 466, 'LONG STAY: LEANS BUY', AMBER, sp(t - L[6] - 1.6, 12), 15)
    if t >= L[7]:
        chip(c, 640, 590 - 30, 'YOUR CHECK: LOCAL RENT FOR A SIMILAR HOME vs THE LINE FOR YOUR STAY', PAPER,
             sp(t - L[7] - 0.3, 12), 15)
    rider(c, t, x=1200, y=560)
    src(c, t, 'Same model, solved for the starting rent that ties the two wallets', 0.8)


def scale(c, x, y, tilt, k, t):
    """Balance scale: RENT pan left (teal), BUY pan right (amber); tilt > 0 = buy side down."""
    if k <= 0.01:
        return
    c.rrect(x - 8, y - 10, x + 8, y + 180, 3, LINE, a=k)
    c.rrect(x - 70, y + 176, x + 70, y + 190, 4, LINE, a=k)
    ang = tilt * 0.22
    dx, dy = math.cos(ang) * 220, math.sin(ang) * 220
    c.line([(x - dx, y - dy), (x + dx, y + dy)], LINE, 6, a=k)
    c.circle(x, y, 10, AMBER, a=k)
    for sgn, col, lab in ((-1, TEAL, 'RENT'), (1, AMBER, 'BUY')):
        px, py = x + sgn * dx, y + sgn * dy
        c.line([(px, py), (px - 50, py + 80)], LINE, 2, a=k)
        c.line([(px, py), (px + 50, py + 80)], LINE, 2, a=k)
        c.ellipse(px, py + 84, 70, 14, col, a=k)
        c.text(px, py + 118, lab, 18, col, 400, a=k, family=HEAD, shadow=False)


def s_scale(c, x):
    t = x.t
    L = [ln(x, i) for i in range(6)]
    blueprint(c, t)
    title_block(c, t, 6, 'WHAT TIPS THE SCALE')
    head(c, t, 'THREE THINGS MOVE THE RENT LINE MOST', 0.15, y=90, size=32)
    state = 0
    for i in (1, 2, 3):
        if t >= L[i]:
            state = i
    vals = {0: BE7, 1: D['be7_rate1'], 2: D['be7_flat'], 3: D['be7_hot']}
    prev = vals[max(0, state - 1)] if state else BE7
    tgt = vals[state]
    v = count(t, (L[state] if state else 0) + 0.6, prev if state else BE7, tgt, 1.0)
    tilt = clamp((BE7 - v) / 900, -1, 1)
    scale(c, 380, 260, tilt, sp(t - 0.4, 8), t)
    k = sp(t - 0.8, 10)
    c.rrect(780, 170, 1160, 330, 10, (10, 28, 58, 225), AMBER, 2, a=k)
    c.text(970, 200, '7-YEAR TIE RENT', 15, MUTE, 700, a=k, family=LBL, shadow=False)
    c.text(970, 262, r10(v), 64, AMBER, 400, a=k, family=HEAD, shadow=False)
    labels = {0: f'BASE CASE: {RATE:.2f}%, PRICES +{G_H * 100:.1f}%/YR', 1: f'RATE 1 POINT LOWER: {RATE - 1:.2f}%',
              2: 'HOME PRICES FLAT FOR 7 YEARS', 3: 'PRICES +4.5%/YR (AVERAGE SINCE 2000)'}
    c.text(970, 308, labels[state], 13, PAPER, 700, a=k, family=LBL, shadow=False)
    for i in (1, 2, 3):
        kk = sp(t - L[i] - 0.2, 12)
        col = (MINT, TEAL, AMBER)[i - 1]
        chip(c, 970, 360 + 44 * i, f'{labels[i]}:  {r10(vals[i])}', col, kk * (1.0 if state == i else 0.55), 14)
    if t >= L[4]:
        stamp(c, 380, 520, 'A RANGE, NOT A PROMISE', PAPER, sp(t - L[4] - 0.3, 16) * out_k(t, L[5]), 24)
    if t >= L[5]:
        for j, s_ in enumerate(('CHEAPER HOUSE', 'BIGGER DOWN PAYMENT', 'DIFFERENT RENT')):
            chip(c, (170, 400, 640)[j], 540, s_, (AMBER, MINT, TEAL)[j], sp(t - L[5] - 0.6 - 1.2 * j, 12), 14)
    rider(c, t, x=1220, y=560)
    src(c, t, 'Case-Shiller US national index: +4.5%/yr Aug 2000-Aug 2026 (FRED CSUSHPINSA)', 0.8)


def s_notes(c, x):
    t = x.t
    L = [ln(x, i) for i in range(6)]
    blueprint(c, t, split=sp(t - L[2], 4))
    title_block(c, t, 7, 'WHAT THE MATH LEAVES OUT')
    head(c, t, 'THE FINE PRINT ON THIS BLUEPRINT', 0.15, y=90, size=32)
    if t < L[2] + 0.2:
        kk = out_k(t, L[2])
        notes = [('TAXES ON INVESTMENT GAINS: NOT COUNTED', L[1] + 0.2), ('MORTGAGE-INTEREST DEDUCTION: NOT COUNTED', L[1] + 2.0),
                 ('YOUR PROPERTY TAX: COULD BE HALF, OR DOUBLE', L[1] + 5.0)]
        for j, (s, t0) in enumerate(notes):
            k = sp(t - t0, 12) * kk
            y = 200 + 70 * j
            c.rrect(200, y - 24, 1000, y + 24, 6, (10, 28, 58, 210), LINE, 1.5, a=k)
            c.rrect(216, y - 12, 240, y + 12, 3, None, AMBER, 2, a=k)
            seg_line(c, [(220, y), (227, y + 7), (238, y - 9)], AMBER, 3, sp(t - t0 - 0.3, 10), k)
            c.text(260, y, s, 17, PAPER, 700, 'lm', a=k, family=LBL, shadow=False)
        stamp(c, 640, 330, 'LEFT OUT ON PURPOSE', AMBER, sp(t - 0.5, 16) * out_k(t, L[1] + 0.1), 30)
        rider(c, t, x=1180, y=560)
        return
    left = [('A PAYMENT THAT CAN\'T BE RAISED', L[2] + 0.4), ('PAINT THE WALLS', L[2] + 2.6)]
    right = [('MOVE FOR A JOB IN A MONTH', L[2] + 4.6), ('BROKEN FURNACE? LANDLORD\'S JOB', L[2] + 6.4)]
    say_in(c, 960, 160, 'OWNING GIVES YOU', 24, AMBER, t, L[2] + 0.2, fam=HEAD, wt=400)
    say_in(c, 320, 160, 'RENTING GIVES YOU', 24, TEAL, t, L[2] + 4.4, fam=HEAD, wt=400)
    for j, (s, t0) in enumerate(left):
        chip(c, 960, 220 + 52 * j, s, AMBER, sp(t - t0, 12), 16)
    for j, (s, t0) in enumerate(right):
        chip(c, 320, 220 + 52 * j, s, TEAL, sp(t - t0, 12), 16)
    if t >= L[3]:
        stamp(c, 640, 420, 'RENTER WINS ONLY IF THE DIFFERENCE IS INVESTED', PAPER, sp(t - L[3] - 0.4, 16), 22)
    if t >= L[4]:
        chip(c, 640, 500, 'A MORTGAGE IS A SAVINGS PLAN YOU CAN\'T SKIP', AMBER, sp(t - L[4] - 0.6, 12), 16)
    if t >= L[5]:
        chip(c, 640, 560, 'UNDER 20% DOWN: MORTGAGE INSURANCE ON TOP', RED, sp(t - L[5] - 0.8, 12), 16)
    rider(c, t, x=74, y=560)


def s_recap(c, x):
    t = x.t
    L1, L2 = ln(x, 1), ln(x, 2)
    blueprint(c, t, split=1.0)
    title_block(c, t, 8, 'RECAP')
    if t < L1 + 0.2:
        a = out_k(t, L1)
        head(c, t, 'THE WHOLE BLUEPRINT, IN 3 NUMBERS', 0.15, y=90, size=32)
        cards = [('OWNING, A MONTH', usd(OWN), f'NOT {usd(M_NOW)}', AMBER, 0.6),
                 ('MONEY GONE, YEAR ONE', f'{usd(GONE_M)}/MO', 'THE HIDDEN RENT', RED, 5.0),
                 ('7-YEAR TIE RENT', r10(BE7), 'LOWER IF YOU STAY LONGER', TEAL, 9.0)]
        for j, (lab, v, sub, col, t0) in enumerate(cards):
            k = sp(t - t0, 10) * a
            if k <= 0.01:
                continue
            cx = 240 + 400 * j
            c.rrect(cx - 170, 180 + 30 * (1 - k), cx + 170, 440 + 30 * (1 - k), 10, (10, 28, 58, 225), col, 3, a=k)
            c.text(cx, 220 + 30 * (1 - k), lab, 15, MUTE, 700, a=k, family=LBL, shadow=False)
            c.text(cx, 310 + 30 * (1 - k), v, 54, col, 400, a=k, family=HEAD, shadow=False)
            c.text(cx, 390 + 30 * (1 - k), sub, 14, PAPER, 700, a=k, family=LBL, shadow=False)
        rider(c, t, x=640, y=545, a=a)
        return
    kq = sp(t - L1 - 0.2, 12)
    house(c, 250, 430, 0.9, TEAL, 1.0, 1.0, a=kq, label='RENT')
    house(c, 1030, 430, 0.9, AMBER, 1.0, 1.0, a=kq, label='BUY')
    c.text(640, 200, 'WHAT DO YOU PAY IN RENT,', 44, PAPER, 400, a=kq, family=HEAD, shadow=False)
    c.text(640, 262, 'AND HOW LONG WILL YOU STAY?', 44, AMBER, 400, a=kq, family=HEAD, shadow=False)
    say_in(c, 640, 330, 'TELL ME IN THE COMMENTS', 20, MUTE, t, ln(x, 1, 0.5), wt=700)
    architect(c, 640, 420, 40, t, 'happy', look=(0, -0.4), a=kq, wave=True)
    chip(c, 640, 520, 'NEW MONEY DECISIONS, DRAWN OUT: SUBSCRIBE', RED, sp(t - L2, 12), 17, fg=PAPER)
    say_in(c, 640, 570, 'Education only, not financial advice.', 15, MUTE, t, ln(x, 2, 0.5), wt=600)


# --------------------------------------------------------------- script --
SCENES = [
    dict(gap=0.5, draw=s_hook, bg=BP, cam=(1.0, 1.05), lines=[
        "!Same house. Rent it, or buy it?",
        f"On the left, you rent it. On the right, you buy it, at today's median price of {usd(PRICE)}, with a "
        f"{RATE:.2f}% mortgage.",
        "By the end, you'll know the rent where buying starts to win, and why how long you stay can matter more "
        "than the house itself. Real data, plain math.",
        "Meet two made-up neighbors. Jordan rents. Sam buys the twin house next door. Same income, same savings, "
        "same street.",
        "!Seven years later, only one of them is ahead. Let's find out who, and how your own rent changes the answer.",
    ], punch=lambda L: [1.0, L[4] + 0.6],
        sfx=lambda L: [(0.2, 'whoosh'), (0.6, 'tick'), (1.0, 'pop'), (1.4, 'pop'), (L[1] + 0.4, 'pop'),
                       (L[1] + 1.2, 'ding'), (L[1] + 2.4, 'pop')] + [(L[2] + 0.6 + 1.2 * j, 'pop') for j in range(3)]
        + [(L[3] + 0.3, 'whoosh'), (L[3] + 2.2, 'pop'), (L[4] + 0.6, 'hit')]),
    dict(gap=0.5, draw=s_cost, bg=BP2, chapter='The real cost of owning', cam=(1.0, 1.04), lines=[
        "First, the ground rules. These are assumptions, not your exact situation, so we'll say each one out loud.",
        f"Sam puts twenty percent down, that's {usd(DOWN)}, and borrows the rest, {usd(LOAN)}, on a thirty-year fixed "
        f"loan at {RATE:.2f}%. That's Freddie Mac's average rate for the week of December seventeenth.",
        f"The mortgage payment: {usd(M_NOW)} a month. Now follow the first check Sam writes.",
        f"{usd(FIRST_I)} is interest. Only {usd(FIRST_P)} pays down the house. In month one, almost nine of every ten "
        "dollars you pay go to the lender. Keep this loan all thirty years, and the interest adds up to about "
        f"{r100(M_NOW * 360 - LOAN)}. That's more than the price of the house.",
        "And the mortgage isn't the whole bill. Owners also pay property tax, insurance and upkeep. We'll use round "
        "numbers: one percent of the home's value a year for tax, half a percent for insurance, and one percent for "
        "repairs.",
        f"That adds {usd(EXTRA)} a month. So owning this house really costs you about {usd(OWN)} a month, not "
        f"{usd(M_NOW)}.",
        "If you've ever compared your rent with a mortgage payment alone, you were comparing it with the wrong number.",
        "If you like seeing the real math, subscribe. Now, why your payment would be so much bigger than a few years ago.",
    ], punch=lambda L: [L[3] + 0.8, L[5] + 1.4],
        sfx=lambda L: [(0.2, 'whoosh'), (0.8, 'pop')] + [(L[1] + 0.2 + 2.0 * j, 'pop') for j in range(4)]
        + [(L[2] + 0.3, 'tick'), (L[2] + 1.4, 'ding'), (L[3] + 0.2, 'down'), (L[3] + 0.8, 'hit'), (L[3] + 3.4, 'pop'),
           (L[4] + 0.2, 'whoosh'), (L[4] + 4.0, 'pop'), (L[4] + 5.6, 'pop'), (L[4] + 7.2, 'pop'), (L[5] + 0.3, 'riser'),
           (L[5] + 1.4, 'hit'), (L[6] + 0.2, 'pop'), (L[7] + 0.2, 'ding')]),
    dict(gap=0.5, draw=s_then, bg=BP, chapter='2021 vs today', lines=[
        f"In January 2021, the average thirty-year rate fell to {LOW21[1]:.2f}%, the lowest in Freddie Mac's records, "
        "going back to 1971.",
        f"The median house sold for {usd(PRICE21)} that quarter. With the same twenty percent down, your payment would "
        f"have been {usd(M_21)} a month.",
        f"Today it's {usd(M_NOW)}. The house costs about {PRICE_UP:.0f}% more. The monthly payment costs about "
        f"{PAY_UP:.0f}% more.",
        f"Now look at renters. From January 2021 to November 2026, the government's rent index rose about "
        f"{RENT_UP:.0f}%.",
        f"Average hourly pay rose about {WAGE_UP:.0f}%. So rent outran your paycheck a little.",
        "But the cost of a brand-new mortgage grew almost three times as fast as rent. That's the biggest change in "
        "this whole debate since 2021.",
        f"One more twist. The median sale price peaked at {usd(PEAK)} at the end of 2022, and today's is about "
        f"{PEAK_DN:.0f}% below that. Rates peaked later, at {RATE_HI[1]:.2f}% in October 2023. Prices cooled a little. "
        "Rates did not cool nearly as much.",
    ], punch=lambda L: [L[2] + 2.6, L[5] + 0.8],
        sfx=lambda L: [(0.3, 'whoosh'), (0.6, 'pop'), (L[1] + 0.4, 'tick'), (L[1] + 1.6, 'ding'), (L[2] + 0.2, 'whoosh'),
                       (L[2] + 1.6, 'riser'), (L[2] + 2.0, 'hit'), (L[3] + 0.3, 'pop'), (L[3] + 1.4, 'pop'),
                       (L[4] + 0.2, 'pop'), (L[4] + 2.6, 'pop'), (L[5] + 0.4, 'hit')]),
    dict(gap=0.5, draw=s_gone, bg=BP2, chapter='The money you never get back', lines=[
        "Here's the idea that settles most rent-versus-buy fights. Don't compare rent with a mortgage. Compare the "
        "money each of you never gets back.",
        "For you, renting, that's simple. Your rent. All of it is gone once you pay it.",
        f"For Sam, it's not the whole payment. The part that pays down the loan, {usd(FIRST_P)} in month one, is still "
        "Sam's money. It's stored in the house.",
        f"What's gone is the interest, the tax, the insurance and the upkeep. In year one, the interest alone comes to "
        f"about {usd(YR1_I)}.",
        f"Add the tax, the insurance, the upkeep, and what that {usd(DOWN)} down payment could have earned in ten-year "
        f"Treasury bonds at {TSY:.2f}%, and Sam's money-gone pile for year one is about {usd(GONE)}.",
        f"That's about {usd(GONE_M)} a month. Think of it as the owner's hidden rent.",
        f"So in year one, if you rent a similar home for less than about {r100(GONE_M)} a month, you have less money "
        "gone than Sam does.",
        "But that's only year one. Over time, the house can grow in value, your rent rises, and Sam's loan shrinks. "
        "To see who really wins, you have to run the whole race.",
    ], punch=lambda L: [L[5] + 0.8],
        sfx=lambda L: [(0.3, 'whoosh'), (L[1] + 0.2, 'pop'), (L[1] + 0.8, 'down'), (L[2] + 0.2, 'pop'), (L[2] + 1.0, 'ding'),
                       (L[3] + 0.2, 'down'), (L[3] + 0.8, 'pop')] + [(L[4] + 1.0 * j + 1.0, 'tick') for j in range(5)]
        + [(L[4] + 6.0, 'riser'), (L[5] + 0.6, 'hit'), (L[6] + 0.4, 'pop'), (L[7] + 1.0, 'pop'), (L[7] + 2.0, 'pop'),
           (L[7] + 3.0, 'pop')]),
    dict(gap=0.5, draw=s_race, bg=BP, chapter='The seven-year race', lines=[
        "So let's race the two wallets, month by month, for seven years.",
        f"Same starting cash. Sam spends it on the down payment and about {r100(BUYC)} of buying costs. You keep it "
        f"invested at the Treasury rate. And whenever owning costs more than your rent, you invest the difference.",
        f"The house grows {G_H * 100:.1f}% a year, the average of the last twenty years in the Case-Shiller national "
        f"home price index. Your rent grows {G_R * 100:.1f}% a year, its twenty-year average. Yes, rent rose faster "
        "than home prices. And when Sam sells, six percent goes to selling costs.",
        "Race one. A home like this rents for $2,700 a month. Sam starts far behind, because buying and selling "
        f"costs dig a deep hole. On day one, if Sam had to sell, buying plus selling costs would already take about "
        f"{r100(PRICE * (A['buy_cost'] + A['sell_cost']))}.",
        f"But Sam's loan shrinks and the house grows, and Sam passes you in year "
        f"{next(r[0] for r in RACE_HI if r[1] > r[2])}.",
        f"After seven years, Sam is ahead by about {r100(RACE_HI[6][1] - RACE_HI[6][2])}.",
        f"Race two. Same house, but the rent is $2,100. Now you stay ahead the whole way. After seven years, you're "
        f"ahead by about {r100(RACE_LO[6][2] - RACE_LO[6][1])}, and even after ten, you're still in front.",
        "Same house, same rate, same everyone. The only thing we changed was your rent.",
        "And notice the shape of both races. The renter's lead is biggest at the very start, when the buying costs "
        "hit. The buyer's catch-up comes later, from a shrinking loan and a growing house. Time is on the buyer's side.",
    ], punch=lambda L: [L[4] + 1.0, L[6] + 4.0],
        sfx=lambda L: [(0.3, 'whoosh'), (L[1] + 0.2, 'pop'), (L[1] + 1.4, 'pop'), (L[1] + 2.8, 'pop'), (L[1] + 6.0, 'ding'),
                       (L[2] + 0.3, 'pop'), (L[2] + 2.9, 'pop'), (L[2] + 5.5, 'pop'), (L[3] + 0.4, 'whoosh'),
                       (L[3] + 1.0, 'riser'), (L[4] + 1.0, 'hit'), (L[5] + 0.6, 'ding'), (L[6] + 0.4, 'whoosh'),
                       (L[6] + 4.0, 'hit'), (L[7] + 0.3, 'hit')]),
    dict(gap=0.5, draw=s_line, bg=BP2, chapter='The rent line', lines=[
        f"So somewhere between those two, there's a rent where the race ends in a tie. For a seven-year stay, on these "
        f"assumptions, it's about {r10(BE7)} a month. Call it the rent line.",
        "If a home like the one you want rents for less than that, the renter ends up ahead. If it rents for more, "
        "the buyer does.",
        f"And look at what it takes to tie. In those seven years, Sam pays about {r100(DET['tot_int'])} in interest. "
        f"You pay about {r100(DET['tot_rent'])} in rent. And you still end up even.",
        "Here's the part most people miss. The rent line moves a lot with how long you stay.",
        f"Stay two years, and the tie rent is about {r10(BE[2])}, because buying and selling costs eat everything. "
        f"Five years: about {r10(BE[5])}. Seven: {r10(BE7)}. Ten: about {r10(BE[10])}. Fifteen: about {r10(BE[15])}.",
        "The longer you stay, the lower the rent has to be for renting to win.",
        "So short stays lean toward renting. Long stays lean toward buying. That one question, how long will you "
        "stay, can matter more than the house.",
        "To use it, you'd look up what a home like the one you want rents for near you, and check it against the "
        "line for how long you expect to stay.",
    ], punch=lambda L: [1.6, L[4] + 0.6],
        sfx=lambda L: [(0.3, 'whoosh'), (0.8, 'riser'), (1.4, 'hit'), (L[1] + 0.4, 'pop'), (L[1] + 2.4, 'pop'),
                       (L[2] + 0.4, 'tick'), (L[2] + 2.4, 'tick'), (L[3] + 0.2, 'whoosh')]
        + [(L[4] + d, 'pop') for d in (0.3, 3.0, 4.6, 5.8, 7.4)] + [(L[5] + 0.4, 'ding'), (L[6] + 0.3, 'pop'),
                                                                    (L[6] + 1.7, 'pop')]),
    dict(gap=0.5, draw=s_scale, bg=BP, chapter='What tips the scale', lines=[
        "Three things move that rent line the most.",
        f"The rate. If your mortgage rate were one point lower, {RATE - 1:.2f}%, the seven-year tie rent drops to about "
        f"{r10(D['be7_rate1'])}. Buying wins more often.",
        f"Home prices. If the house doesn't grow at all for seven years, the tie rent jumps to about "
        f"{r10(D['be7_flat'])}. Then renting wins far more often.",
        "And if prices grow 4.5% a year, the Case-Shiller average since the year 2000, the tie rent falls to about "
        f"{r10(D['be7_hot'])}.",
        "Nobody knows which of these you'll get. That's why the honest answer is a range, not a promise.",
        "And your own numbers will be different. A cheaper house, a bigger down payment, or a different rent all "
        "move the line, but the same math still works.",
        "Take a bigger down payment. It means a smaller loan and less interest, but also more of your cash locked in "
        "the walls instead of earning a return somewhere else. Every choice here is a trade.",
    ], punch=lambda L: [L[2] + 2.0],
        sfx=lambda L: [(0.3, 'whoosh'), (0.8, 'pop'), (L[1] + 0.2, 'pop'), (L[1] + 0.6, 'tick'), (L[1] + 1.6, 'ding'),
                       (L[2] + 0.2, 'pop'), (L[2] + 0.6, 'tick'), (L[2] + 1.6, 'hit'), (L[3] + 0.2, 'pop'),
                       (L[3] + 1.6, 'ding'), (L[4] + 0.3, 'hit')]),
    dict(gap=0.5, draw=s_notes, bg=BP2, chapter='What the math leaves out', lines=[
        "And some things this math leaves out on purpose.",
        "We didn't count taxes on investment gains, or the mortgage interest deduction, which only helps if you "
        "itemize. Your property tax could be half our number, or double it. And repairs don't arrive evenly: a "
        "new roof can land in a single year.",
        "Then there's life. Owning gives you a payment nobody can raise on a fixed loan, and walls you can paint. "
        "Renting gives you the freedom to move for a job in a month, and a broken furnace is your landlord's problem.",
        "And here's the catch for renters. Your side only wins if the difference really gets invested, month after "
        "month.",
        "If it gets spent, the house usually wins, because a mortgage is a savings plan you can't skip.",
        "One more on the owner's side of the ledger. Put down less than twenty percent, and most lenders add mortgage "
        "insurance, which pushes the monthly cost higher still.",
    ], punch=lambda L: [L[3] + 0.6],
        sfx=lambda L: [(0.3, 'whoosh'), (L[1] + 0.5, 'tick'), (L[1] + 2.3, 'tick'), (L[1] + 5.3, 'tick'),
                       (L[2] + 0.4, 'pop'), (L[2] + 2.6, 'pop'), (L[2] + 4.6, 'pop'), (L[2] + 6.4, 'pop'),
                       (L[3] + 0.4, 'hit'), (L[4] + 0.6, 'ding')]),
    dict(gap=0.5, draw=s_recap, bg=BP, chapter='Recap', tail=1.4, lines=[
        f"Quick recap. Owning the median house today costs about {usd(OWN)} a month, not {usd(M_NOW)}. The money that "
        f"never comes back is about {usd(GONE_M)} a month in year one. And for a seven-year stay, the rent line is "
        f"about {r10(BE7)}: lower if you stay longer, higher if you move sooner.",
        "!Your turn. What do you pay in rent, and how long do you plan to stay? Tell me in the comments.",
        "Got a money decision you keep going back and forth on? Subscribe, because we draw one out every week. This is "
        "education only, not financial advice.",
    ], punch=lambda L: [L[1] + 0.3],
        sfx=lambda L: [(0.6, 'pop'), (5.0, 'pop'), (9.0, 'pop'), (L[1] + 0.2, 'hit'), (L[2] + 0.3, 'ding')]),
]


def check_numbers():
    script = ' '.join(l for sc in SCENES for l in sc['lines'])
    words = len(script.split())
    assert D['fetched'][:10] == '2026-12-19'
    # prices, rates (MSPUS cached FRED; PMMS Freddie Mac)
    assert D['price']['q'] == '2026-07-01' and PRICE == 393300 and PRICE21 == 355000
    assert D['rate']['d'] == '2026-12-17' and RATE == 7.15
    assert list(LOW21) == ['2021-01-07', 2.65]
    pm = [l.split(',') for l in open(os.path.join(HERE, 'data', 'ep21_raw', 'PMMS_history.csv')).read().splitlines()[1:]]
    allr = [float(r[1].strip('"')) for r in pm if len(r) > 1 and r[1].strip('"')]
    assert min(allr) == 2.65 and pm[0][0] == '4/2/1971'                 # record low, records since 1971
    assert D['tsy'] == ['2026-12-09', 4.92]
    # mortgage math
    r = RATE / 1200
    assert abs(LOAN * r / (1 - (1 + r) ** -360) - M_NOW) < 0.01 and usd(M_NOW) == '$2,125'
    r21 = LOW21[1] / 1200
    assert abs(PRICE21 * 0.8 * r21 / (1 - (1 + r21) ** -360) - M_21) < 0.01 and usd(M_21) == '$1,144'
    assert (usd(DOWN), usd(LOAN)) == ('$78,660', '$314,640')
    assert (usd(FIRST_I), usd(FIRST_P)) == ('$1,875', '$250') and 0.85 < FIRST_I / M_NOW < 0.9
    assert usd(YR1_I) == '$22,396'
    assert r100(M_NOW * 360 - LOAN) == '$450,400' and M_NOW * 360 - LOAN > PRICE
    assert (usd(EXTRA), usd(OWN)) == ('$819', '$2,944') and abs(TAX_M + INS_M + UPK_M - EXTRA) < 0.01
    assert abs(YR1_I + TAX_Y + INS_Y + UPK_Y + LOST_Y - GONE) < 0.01
    assert (usd(GONE), usd(GONE_M), r100(GONE_M)) == ('$36,099', '$3,008', '$3,000')
    # 2021 vs now
    assert (round(PRICE_UP), round(PAY_UP), round(RENT_UP), round(WAGE_UP)) == (11, 86, 31, 27)
    assert 2.5 < PAY_UP / RENT_UP < 3.0 and RENT_UP > WAGE_UP
    assert D['price']['peak'] == ['2022-10-01', 442600] and round(PEAK_DN) == 11
    assert list(RATE_HI) == ['2023-10-26', 7.79] and RATE < RATE_HI[1]
    # growth rates (20-yr averages) and "rent rose faster than home prices"
    assert f'{G_H * 100:.1f}' == '3.1' and f'{G_R * 100:.1f}' == '3.5' and G_R > G_H
    cs = D['cs']
    assert abs((cs['2026-08-01'] / cs['2006-08-01']) ** (1 / 20) - 1 - G_H) < 1e-9
    csraw = dict((l.split(',')[0], l.split(',')[1]) for l in
                 open(os.path.join(HERE, 'data', 'ep21_raw', 'CSUSHPINSA.csv')).read().splitlines()[1:])
    hot = (float(csraw['2026-08-01']) / float(csraw['2000-08-01'])) ** (1 / 26) - 1
    assert abs(hot - 0.045262) < 1e-5 and f'{hot * 100:.1f}' == '4.5'
    # the race
    assert usd(round(BUYC, -2)) == '$11,800'
    cross = next(rw[0] for rw in RACE_HI if rw[1] > rw[2])
    assert cross == 5 and all(rw[1] < rw[2] for rw in RACE_HI[:4])
    assert r100(RACE_HI[6][1] - RACE_HI[6][2]) == '$37,100'
    assert all(rw[2] > rw[1] for rw in RACE_LO) and r100(RACE_LO[6][2] - RACE_LO[6][1]) == '$28,800'
    assert abs(RACE_BE[6][1] - RACE_BE[6][2]) < 5                       # tie at year 7
    # the rent line
    assert [r10(BE[n]) for n in (2, 5, 7, 10, 15)] == ['$3,510', '$2,560', '$2,360', '$2,190', '$2,030']
    assert BE[2] > BE[5] > BE[7] > BE[10] > BE[15] and 2100 < BE7 < 2700
    assert (r100(DET['tot_int']), r100(DET['tot_rent'])) == ('$151,300', '$220,300')
    assert (r10(D['be7_rate1']), r10(D['be7_flat']), r10(D['be7_hot'])) == ('$2,130', '$3,070', '$1,970')
    assert D['be7_rate1'] < BE7 < D['be7_flat'] and D['be7_hot'] < BE7
    assert '$2,360' in TITLE and len(TITLE) < 50
    # script hygiene
    for s_ in ('not financial advice', 'made-up', 'By the end', 'in the comments', 'subscribe', 'assumptions',
               'twenty percent down', 'property tax', 'Freddie Mac'):
        assert s_.lower() in script.lower(), s_
    assert script.count('not financial advice') == 1
    assert len(SCENES[0]['lines'][0].lstrip('!').split()) < 8 and 'By the end' in SCENES[0]['lines'][2]
    for banned in ('you should', 'should you', 'guarantee', 'will rise', 'will fall', 'predict', '401(k)',
                   'you need to', 'make sure', 'best mortgage'):
        assert banned not in script.lower(), banned
    toks = [w.strip('.,?!:;').lower() for w in script.split()]
    you = sum(toks.count(w) for w in ('you', 'your', "you're", "you'll", "you'd", "you've", 'yours'))
    print(f'rent vs buy math verified: {words} words / {len(script)} chars / {you / words * 100:.1f} you-words per 100 | '
          f'own {usd(OWN)}/mo, gone {usd(GONE_M)}/mo, tie rent 7y {r10(BE7)}')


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
    """Review grid of frames (ends and middles of lines; every second of the hook)."""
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
    with open(os.path.join(OUT, 'ep21_chapters.txt'), 'w') as f:
        for a, name in chapters:
            f.write(f'{fmt_time(a)} {name}\n')
    print(f'total {total / 60:.2f} min')
