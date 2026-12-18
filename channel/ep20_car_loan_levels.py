"""Episode 20: Your Car Loan at Every Level: $20K to $60K  (evergreen search explainer, Fri Dec 18 2026)

Angle: one new-car loan, climbed floor by floor through a parking garage. Each level is a car price ($20K, $30K,
$40K, $50K, $60K); on each floor we work out the monthly payment and the total interest at the average rate finance
companies charged on a five-year new-car loan (Fed G.19 via FRED, 7.54% in Aug 2026), plus how many hours of work
the payment takes at the average private-sector hourly wage. Then the hidden ramp: stretching to six years lowers the
payment and raises the total, and a "what monthly payment works for you?" target can quietly carry you up a level.
Then why it costs more than in 2021, and the three dials that move the total. Education only: an explainer of the
math, no "you should", no product, no lender.

What this video does better than the last one (ep19 bitcoin, ep18 bills: 0-8 views day 1; LEARNINGS Dec 18 notes):
1. Strategy: evergreen + searchable instead of yesterday's news. The animated channels that look like ours win with
   the "at Every Level" ladder (Dark Ledger "How Banks Treat You at Every Level of Wealth" 1.44M on 32K subs; Life
   in Levels "Your Life at Every Level of a Reverse Mortgage" 73x). The topic has search demand from small channels
   ("car loan interest" ~9,000 views/day median for the top videos, 12 of 15 from small channels). Title leads with
   the searched noun ("Car Loan") and the ladder; thumbnail carries "$12,205 IN INTEREST" (no shared words).
2. The ladder is the backbone, not a list: each level is its own floor of one garage (own color, own car, own
   device), the floor HUD (top right) always shows the level's price and total interest, and the structure pays off
   twice (the cutaway of all five floors from the roof at ~5 min as a re-hook, and the recap). The strongest device
   (the payment splitter: where the first $401 actually goes) sits in chapter 1, where every video loses the most.
3. Narration: first video on the stock narrator Brian (owner's switch, Dec 18). Assumptions are said out loud
   (full price borrowed, no down payment/trade-in, taxes and fees left out, 60 payments). Promise is hook line 3,
   first line 5 words, a made-up person (Maya) with a place and a moment, and a payoff loop (the salesperson's
   question) closed in "The payment trap". Pace check (--pace) runs BEFORE the full render; motion is built into the
   set (floor chevrons step on the 0.5 s beat, a headlight sweep crosses the wall every 6 s, Penny hops).

    python3 channel/ep20_car_loan_levels.py [--check] [--plan] [--pace] [--stills] [--only 3,5]

CREATIVE BRIEF
<inputs>    channel/data/ep20_numbers.json from channel/fetch_ep20.py (FRED CSVs in data/ep20_raw/):
            RIFLPBCIANM60NM 7.54% (Aug 2026; Aug 2021 4.60% = 2021 low; Aug 2024 8.40% = high since 2015),
            RIFLPBCIANM72NM 7.17%, TERMCBAUTO48NS 7.47% (banks), CEU0500000003 $38.22/h (Nov 2026; Nov 2019 $28.26),
            CUUR0000SETA01 new vehicles 179.958 (Nov 2026) vs 145.728 (Nov 2019) = +23.5%.
            Ladder at 7.54% / 60 months: $20K $401.14 / $4,068.35; $30K $601.71 / $6,102.53; $40K $802.28 /
            $8,136.71; $50K $1,002.85 / $10,170.89; $60K $1,203.42 / $12,205.06. Each +$10K = +$200.57/mo, +$2,034.18.
            $40K: first payment $251.33 interest / $550.95 principal; year 1 paid $9,627 of which $2,782.67 interest,
            balance $33,155.33; 72 mo @7.17% $685.23 / $9,336.57; 48 mo @7.47% $966.60 / $6,396.62; @4.60% $4,852.46.
            Payment trap: $802.28 x 72 mo @7.17% carries $46,833 (interest $10,931).
<direction> Family: Money Machine (main) on a new "parking garage" look (STYLE=bold base, own backgrounds): concrete
            wall, painted level band, ceiling beams with tube lights, asphalt floor with yellow bay lines and chevrons
            that step on the 0.5 s beat; roof level = night sky + city silhouette. Hero object: the car on each floor;
            governing rule: the floor HUD (top right, elevator-style) always shows the level, its price and its total
            interest. Level colors: P1 green #22C55E, P2 blue #3B82F6, P3 yellow #FACC15, P4 orange #F97316,
            P5 red #EF4444; interest red #EF4444, principal mint #34D399, paper #F6F1E6, ink #15171F. Fonts: Anton
            (numbers, signs; new pairing) + Nunito (labels). Devices: Garage Levels ladder (backbone), Payment Splitter
            (chapter 1, strongest), Time Clock (hours of work), Year-One Odometers, Split-Flap payment board,
            Building Cutaway (all five floors), Stretch Car (48/60/72 months), Hidden Ramp (payment trap), Rate Ramp
            (Timeline: rate 2015-2026), Three Dials (Money Machine). Anchor: Penny as a garage valet (navy cap with
            a gold badge, so she never looks like the "PENNY" channel's character) + floor HUD.
            BANNED: purple/neon tech gradients, rockets, lens flares, particle spam, constant shake, plain crossfades,
            bouncy UI easing, fake HUD numbers, text over text, holds > 1 s without motion, made-up numbers (Maya is
            made up and said so; every rate/wage is FRED), real people, logos, car brands, clip-art, "you should",
            lender/product names, predictions of rates.
<structure> 0:00 rooftop: a $60K car with a parking ticket printing INTEREST $12,205 | promise chips | Maya on the lot
            | L1 $20K (rules sign, rate sign, splitter $126/$275, ticket $4,068, time clock 10.5 h, subscribe) | L2
            $30K (elevator, $602, $6,103, 15.7 h, same toll per floor) | L3 $40K (odometers year 1) | L4 $50K
            (split-flap crosses $1,000, 26 h) | L5 roof $60K (31.5 h, ghost car = a fifth, cutaway of 5 floors) |
            Six-year stretch (3 car lengths) | Payment trap (ramp to almost L4) | Why it costs more than 2021 (rate
            ramp, CPI vs pay) | Three dials | Recap + comment question
<build>     PIL scenes via engine.build; critically damped springs; mask-rise text; count-ups that settle hard;
            floor chevrons stepped on the 0.5 s grid; slow push on every scene; build dir channel/build/<slug>.
<gotchas>   caption band from ~620: keep content above y=600. Whisper writes money as digits: low coverage on money-
            heavy lines is checked by ear, not re-voiced. No short lines with "401(k)". "six-year"/"five-year" in
            words (not "72-month"). The 6-year rate is lower than the 5-year one in this data: say so.
<start>     --plan (voice, real timings) -> --pace -> --stills contact sheet -> harsh critique -> fix 3 worst -> render
"""
import json
import math
import os
import sys

os.environ.setdefault('STYLE', 'bold')
# Dec 18: Brian (stock narrator) at the old default EL_SPEED 1.12 read ~190 words/min in sentences (too fast, 6.9 min
# for 1,040 words); 1.0 + a 0.45 s pause cap brings him to the ~160 wpm the top explainers use.
os.environ.setdefault('EL_SPEED', '1.0')
os.environ.setdefault('EL_MAXPAUSE', '0.45')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wk2_art import fmt_time  # noqa: E402
from engine import (build, narrate, compose, font, clamp, lerp, mix, penny, pace_report)  # noqa: E402

TITLE = "Your Car Loan at Every Level. $20K to $60K"
SLUG = 'ep20_car_loan_levels'
OUT = os.path.join(HERE, 'out')
BUILD = os.environ.get('EP_BUILD', os.path.join(HERE, 'build', SLUG))

# ------------------------------------------------------------------ data --
D = json.load(open(os.path.join(HERE, 'data', 'ep20_numbers.json')))
RT = D['rates']
R60, R72, R48 = RT['r60'], RT['r72'], RT['r48_bank']
WAGE = D['wage']['value']
LV = D['levels']
L20, L30, L40, L50, L60 = LV


def payment(P, rate, n):
    r = rate / 100 / 12
    return P * r / (1 - (1 + r) ** -n)


def carry(pay, rate, n):
    """Loan size a fixed monthly payment can carry."""
    r = rate / 100 / 12
    return pay * (1 - (1 + r) ** -n) / r


TRAP_P = carry(L40['pay'], R72, 72)            # ~$46,833
TRAP_I = L40['pay'] * 72 - TRAP_P              # ~$10,931
STEP_PAY = L30['pay'] - L20['pay']             # ~$200.57
STEP_INT = L30['interest'] - L20['interest']   # ~$2,034.18
YR1_PAID = L40['pay'] * 12
YR1_DOWN = 40000 - L40['bal_12']
LESS5K = L40['interest'] - (payment(35000, R60, 60) * 60 - 35000)
LESS1PT = L40['interest'] - L40['int_less1']
CPI = D['cpi_new_vehicles']
CPI_UP = (CPI['last'][1] / CPI['nov_2019'] - 1) * 100
RATE_ROWS = []
for ln_ in open(os.path.join(HERE, 'data', 'ep20_raw', 'RIFLPBCIANM60NM.csv')).read().splitlines()[1:]:
    d_, v_ = ln_.split(',')
    if v_ not in ('', '.'):
        RATE_ROWS.append((d_, float(v_)))
WROWS = dict((r.split(',')[0], float(r.split(',')[1])) for r in
             open(os.path.join(HERE, 'data', 'ep20_raw', 'CEU0500000003.csv')).read().splitlines()[1:]
             if r.split(',')[1] not in ('', '.'))
WAGE_UP = (WAGE / WROWS['2019-11-01'] - 1) * 100


def usd(v, cents=False):
    return f'${v:,.2f}' if cents else f'${v:,.0f}'


# ------------------------------------------------------------ palette --
WALL = ((44, 48, 56), (30, 33, 40))
WALL2 = ((40, 44, 54), (26, 29, 36))
ROOF = ((14, 22, 44), (40, 46, 74))
LVC = {1: (34, 197, 94), 2: (59, 130, 246), 3: (250, 204, 21), 4: (249, 115, 22), 5: (239, 68, 68)}
RED = (239, 68, 68)
MINT = (52, 211, 153)
PAPER = (246, 241, 230)
INK = (21, 23, 31)
STRIPE = (250, 204, 21)
CONC = (88, 92, 102)
ASPH = (22, 24, 30)
MUTE = (160, 168, 184)
CAP, CAP_D = (30, 46, 96), (18, 28, 62)
SIGN, LBL = 'Anton', 'Nunito'


# ------------------------------------------------------------ motion helpers --
def sp(u, w=15.0):
    """Spring (critically damped, w = stiffness) used on every entrance."""
    return 0.0 if u <= 0 else 1 - (1 + w * u) * math.exp(-w * u)


def ln(x, i, f=0.0):
    if i >= len(x.L):
        return 1e9
    return x.L[i] + f * (x.E[i] - x.L[i])


def count(t, t0, a, b, d=1.3):
    u = clamp((t - t0) / d)
    return lerp(a, b, 1 - (1 - u) ** 3)


def say_in(c, x, y, s, size, col, t, t0, fam=LBL, wt=800, anchor='mm', leave=None, w=14):
    """Garage-sign words: rise from a mask, exit quickly once `leave` passes."""
    k = sp(t - t0, w)
    if leave is not None and t > leave:
        k *= clamp(1 - (t - leave) / 0.2)
    if k <= 0.003:
        return 0
    c.text(x, y + 20 * (1 - min(1, k)), s, size, col, wt, anchor, a=clamp(k), family=fam, shadow=False)
    return k


def chip(c, x, y, s, bg, k, size=18, fg=INK):
    if k <= 0.01:
        return
    s_ = 0.88 + 0.12 * clamp(k)
    f = font(int(size * s_), 800, LBL, 1)
    w = f.getlength(s) + 34
    c.rrect(x - w / 2, y - size * s_, x + w / 2, y + size * s_, 8, bg, a=clamp(k))
    c.text(x, y, s, int(size * s_), fg, 800, a=clamp(k), family=LBL, shadow=False)


def stencil(c, x, y, s, col, k, size=40, bg=(0, 0, 0, 110)):
    """Painted garage sign: slams from 1.4x with a hard stop."""
    if k <= 0.01:
        return
    s_ = 1 + 0.4 * (1 - clamp(k * 1.5))
    f = font(int(size * s_), 400, SIGN, 1)
    w = f.getlength(s) + 40 * s_
    h = size * 1.45 * s_
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 6, bg, col, 4 * s_, a=clamp(k * 2))
    c.text(x, y + 1, s, int(size * s_), col, 400, a=clamp(k * 2), family=SIGN, shadow=False)


def head(c, t, s, t0=0.15, y=92, size=44, col=PAPER):
    say_in(c, 560, y, s, size, col, t, t0, fam=SIGN, wt=400)


def src(c, t, s, t0=0.6):
    c.text(1252, 604, s, 11, (190, 196, 210), 700, 'rm', a=0.85 * sp(t - t0, 10), family=LBL, shadow=False)


# ------------------------------------------------------------ the garage --
SKY_STARS = [((i * 211) % 1280, 70 + (i * 97) % 260, 1 + (i % 3) * 0.6) for i in range(40)]
CITY = [(0, 470), (60, 400), (110, 430), (150, 360), (210, 410), (260, 330), (320, 395), (380, 440), (440, 380),
        (500, 420), (560, 350), (620, 410), (700, 300), (760, 380), (830, 420), (890, 340), (960, 400),
        (1020, 360), (1090, 430), (1150, 380), (1210, 410), (1280, 450)]


def garage(c, t, lvl, roof=False, floor=585):
    """One garage floor: ceiling beams + tube lights (or the roof's night sky), painted level band, asphalt with bay
    lines and chevrons that step on the 0.5 s beat, and a headlight sweep across the wall every 6 s."""
    col = LVC[lvl]
    beat = int(t * 2)
    if roof:
        for i, (sx, sy, r) in enumerate(SKY_STARS):
            c.circle(sx, sy, r, (255, 255, 255, int(90 + 80 * math.sin(t * 1.5 + i))))
        pts = []
        for i, (x, y) in enumerate(CITY[:-1]):
            pts += [(x, y), (CITY[i + 1][0], y)]
        c.poly([(0, floor)] + pts + [(1280, CITY[-1][1]), (1280, floor)], (20, 26, 46))
        for i in range(60):  # lit windows, a few switch on the beat
            wx, wy = 20 + (i * 137) % 1240, 380 + (i * 53) % 180
            if wy < floor - 20:
                on = (i * 7 + beat // 2) % 5 != 0
                c.rrect(wx, wy, wx + 6, wy + 9, 1, (255, 214, 120, 150 if on else 30))
        c.rrect(0, floor - 34, 1280, floor - 22, 0, CONC)  # roof parapet
        for xx in range(0, 1290, 80):
            c.rrect(xx, floor - 46, xx + 10, floor - 22, 2, CONC)
    else:
        c.rrect(0, 0, 1280, floor, 0, (38, 42, 50, 120))
        c.rrect(0, 0, 1280, 46, 0, (24, 26, 32))
        for i, bx in enumerate(range(-40, 1320, 200)):
            c.rrect(bx, 0, bx + 34, 58, 0, (52, 56, 66))
            lx = bx + 100
            c.rrect(lx - 50, 40, lx + 50, 48, 3, (236, 240, 246))
        for yy in (190, 330, 470):  # concrete form lines
            c.line([(0, yy), (1280, yy)], (54, 58, 68), 2)
        sw = ((t % 6.0) / 6.0) * 1800 - 260  # headlight sweep
        c.poly([(sw - 120, 120), (sw + 140, 120), (sw + 260, floor - 40), (sw - 10, floor - 40)], (255, 250, 220, 16))
        c.rrect(0, floor - 44, 1280, floor - 30, 0, col)  # painted level band
        c.rrect(0, floor - 70, 150, floor - 30, 0, col)
        c.text(18, floor - 52, f'LEVEL {lvl}', 20, INK, 400, 'lm', family=SIGN, shadow=False)
    # floor
    c.rrect(0, floor - 30 if not roof else floor - 22, 1280, 740, 0, ASPH)
    for i, xx in enumerate(range(-80, 1360, 190)):
        c.line([(xx, floor - 22), (xx - 60, 740)], STRIPE, 4)
    for i in range(10):  # chevrons step on the beat
        on = (i - beat) % 4 == 0
        cx = 70 + i * 128
        a = 0.85 if on else 0.18
        c.line([(cx - 16, floor + 4), (cx + 6, floor + 14), (cx - 16, floor + 24)], (255, 255, 255), 5, a=a)


def valet(c, x, y, r, t, mood='happy', look=(0, 0), a=1.0, wave=False):
    """Penny as the garage valet: navy cap with a gold badge (keeps her distinct from other channels' mascots)."""
    penny(c, x, y, r, t, mood, look=look, a=a, wave=wave)
    by = y - abs(math.sin(t * 3.2)) * r * 0.06
    c.ellipse(x, by - r * 0.8, r * 0.7, r * 0.36, CAP, a=a)
    c.rrect(x - r * 0.72, by - r * 0.82, x + r * 0.72, by - r * 0.62, r * 0.08, CAP, a=a)
    c.ellipse(x + r * 0.45, by - r * 0.62, r * 0.55, r * 0.11, CAP_D, a=a)
    c.circle(x, by - r * 0.86, r * 0.14, (255, 212, 80), a=a)


def rider(c, t, x=74, y=530, mood='happy', look=None, a=1.0):
    """Valet Penny parked in a corner: a small hop each 2.5 s plus a new gaze, keeping the frame alive."""
    ph = (t % 2.5) / 2.5
    hop = 14 * math.sin(math.pi * clamp(ph / 0.2)) if ph < 0.2 else 0
    looks = [(0.6, -0.4), (0.9, 0.0), (0.1, -0.8), (-0.5, -0.4)]
    valet(c, x, y - hop, 30, t, mood, look=look or looks[int(t / 2.5) % 4], a=a)


def hud(c, t, lvl, price, interest, enter=0.3):
    """Persistent anchor: elevator-style floor display: level, the car price, and that level's total interest."""
    k = sp(t - enter, 12)
    if k <= 0.01:
        return
    x0, y0, x1, y1 = 1000, 58, 1264, 124
    yy = -10 * (1 - k)
    c.rrect(x0, y0 + yy, x1, y1 + yy, 10, (8, 10, 14, 230), (90, 96, 110), 1.5, a=k)
    col = LVC.get(lvl, PAPER)
    c.rrect(x0 + 8, y0 + 8 + yy, x0 + 58, y1 - 8 + yy, 6, col, a=k)
    c.text(x0 + 33, (y0 + y1) / 2 + yy, f'P{lvl}' if lvl else '--', 26, INK, 400, a=k, family=SIGN, shadow=False)
    c.text(x0 + 70, y0 + 19 + yy, f'{usd(price)} CAR' if price else 'GARAGE', 13, MUTE, 800, 'lm', a=k, family=LBL,
           shadow=False)
    c.text(x0 + 70, y0 + 44 + yy, f'INTEREST {usd(interest)}' if interest else '5-YEAR LOAN', 22, RED if interest
           else PAPER, 400, 'lm', a=k, family=SIGN, shadow=False)


def car(c, x, y, s, col, k=1.0, t=0.0, roll=0.0, stretch=1.0, sticker=None, kind=0):
    """Side-view car facing right; (x, y) = middle of the ground line. `kind` 0..4 = compact .. big SUV."""
    if k <= 0.01:
        return
    L = (96 + 10 * kind) * s * stretch
    hb = (34 + 4 * kind) * s
    roof_h = (30 + 3 * kind) * s
    wr = (17 + 1.5 * kind) * s
    gy = y - wr * 0.9
    c.ellipse(x, y + 2, L * 1.05, 8 * s, (0, 0, 0, 90), a=k)
    c.rrect(x - L, gy - hb, x + L, gy, 14 * s, col, mix(col, INK, 0.45), 2.5 * s, a=k)
    cab0, cab1 = x - L * 0.55, x + L * (0.32 if kind < 3 else 0.42)
    c.poly([(cab0, gy - hb + 2), (cab0 + 18 * s, gy - hb - roof_h), (cab1 - 26 * s, gy - hb - roof_h),
            (cab1 + 6 * s, gy - hb + 2)], mix(col, INK, 0.18), mix(col, INK, 0.45), 2.5 * s, a=k)
    mid = (cab0 + cab1) / 2
    c.poly([(cab0 + 10 * s, gy - hb - 2), (cab0 + 24 * s, gy - hb - roof_h + 7 * s), (mid - 4 * s, gy - hb - roof_h + 7 * s),
            (mid - 4 * s, gy - hb - 2)], (170, 200, 230), a=k)
    c.poly([(mid + 4 * s, gy - hb - 2), (mid + 4 * s, gy - hb - roof_h + 7 * s), (cab1 - 28 * s, gy - hb - roof_h + 7 * s),
            (cab1 - 4 * s, gy - hb - 2)], (170, 200, 230), a=k)
    c.rrect(x + L - 12 * s, gy - hb + 8 * s, x + L - 2 * s, gy - hb + 16 * s, 3, (255, 240, 180), a=k)
    c.rrect(x - L + 2 * s, gy - hb + 8 * s, x - L + 10 * s, gy - hb + 16 * s, 3, (220, 60, 60), a=k)
    for wx in (x - L * 0.62, x + L * 0.62):
        c.circle(wx, y - wr, wr, (30, 30, 36), a=k)
        c.circle(wx, y - wr, wr * 0.5, (180, 184, 194), a=k)
        for j in range(3):
            ang = roll + j * 2 * math.pi / 3
            c.line([(wx, y - wr), (wx + wr * 0.45 * math.cos(ang), y - wr + wr * 0.45 * math.sin(ang))], (90, 94, 104),
                   max(1.5, 2.5 * s), a=k)
    if sticker:
        sx, sy = mid + 2 * s, gy - hb - roof_h * 0.45
        c.rrect(sx - 34 * s, sy - 14 * s, sx + 34 * s, sy + 14 * s, 4, PAPER, (60, 60, 60), 1, a=k)
        c.text(sx, sy + 1, sticker, int(17 * s), INK, 400, a=k, family=SIGN, shadow=False)


def drive_in(t, t0, x_to, d=1.2):
    """x position and wheel roll of a car arriving from off-screen left."""
    u = sp(t - t0, 5.5)
    x = lerp(-260, x_to, u)
    return x, (x + 260) / 18


def ticket(c, x, y, w, h, top, big, col, k, sub=None, big_size=None, prn=1.0):
    """Parking ticket: paper slip with a colored header, barcode and a torn edge; `prn` reveals it like a printer."""
    if k <= 0.01:
        return
    hh = h * clamp(prn)
    yy = y + 30 * (1 - k)
    x0, y0 = x - w / 2, yy - h / 2
    c.rrect(x0 + 5, y0 + 7, x0 + w + 5, y0 + hh + 7, 6, (0, 0, 0, 80), a=k)
    c.rrect(x0, y0, x0 + w, y0 + hh, 6, PAPER, a=k)
    if hh > 32:
        c.rrect(x0, y0, x0 + w, y0 + 30, 6, col, a=k)
        c.text(x, y0 + 16, top, 14, INK if col in (STRIPE, MINT, PAPER) else PAPER, 800, a=k, family=LBL, shadow=False)
    if hh > h * 0.55:
        c.text(x, y0 + h * 0.56, big, big_size or int(h * 0.3), INK, 400, a=k, family=SIGN, shadow=False)
    if sub and hh > h * 0.8:
        c.text(x, y0 + h * 0.8, sub, 12, (100, 96, 88), 800, a=k, family=LBL, shadow=False)
    if hh > h * 0.92:
        for i in range(int((w - 40) / 6)):
            if (i * 7) % 5 < 3:
                c.line([(x0 + 20 + i * 6, y0 + h - 16), (x0 + 20 + i * 6, y0 + h - 6)], INK, 2, a=k)


def clock_card(c, x, y, hours, k, t, t0, col):
    """Time clock: a punch card whose hours count up, with a clock hand spinning while they do."""
    if k <= 0.01:
        return
    yy = y + 30 * (1 - k)
    c.rrect(x - 120, yy - 80, x + 120, yy + 80, 10, (236, 230, 214), (120, 112, 96), 2, a=k)
    c.text(x, yy - 60, 'HOURS OF WORK A MONTH', 12, INK, 900, a=k, family=LBL, shadow=False)
    h = count(t, t0, 0, hours, 1.4)
    c.circle(x - 62, yy + 10, 36, PAPER, INK, 3, a=k)
    ang = -math.pi / 2 + 2 * math.pi * h / 12
    c.line([(x - 62, yy + 10), (x - 62 + 28 * math.cos(ang), yy + 10 + 28 * math.sin(ang))], RED, 3, a=k)
    c.circle(x - 62, yy + 10, 4, INK, a=k)
    c.text(x + 44, yy + 6, f'{h:.1f}', 50, col, 400, a=k, family=SIGN, shadow=False)
    c.text(x + 44, yy + 46, 'HOURS', 13, INK, 900, a=k, family=LBL, shadow=False)


def level_title(c, t, lvl, price, t0=0.15):
    """Elevator doors open on the floor's number."""
    k = sp(t - t0, 12)
    if k <= 0.01:
        return
    col = LVC[lvl]
    c.rrect(380, 74, 740, 124, 8, (8, 10, 14, 220), col, 3, a=k)
    c.text(470, 99, f'LEVEL {lvl}', 34, col, 400, a=k, family=SIGN, shadow=False)
    c.text(640, 99, usd(price), 34, PAPER, 400, a=k, family=SIGN, shadow=False)


def big_num(c, x, y, label, val, col, k, size=64):
    if k <= 0.01:
        return
    c.text(x, y - size * 0.75, label, 14, MUTE, 900, a=k, family=LBL, shadow=False)
    c.text(x, y + 6 * (1 - k), val, size, col, 400, a=k, family=SIGN, shadow=False)


# --------------------------------------------------------------- scenes --
def s_hook(c, x):
    t = x.t
    L1, LP, L3, L4 = (ln(x, i) for i in range(1, 5))
    gone = sp(t - L3, 10)
    a = 1 - gone
    garage(c, t, 5, roof=True)
    if a > 0.01:
        # frame 0: the payoff picture: a $60K car on the roof, its ticket already printing INTEREST $12,205
        car(c, 360, 540, 1.55, LVC[5], a, t, 0, sticker='$60,000', kind=4)
        v = count(t, 0.2, 0, L60['interest'], 1.6)
        ticket(c, 900, 300, 300, 300, 'PARKING TICKET  ·  LEVEL 5', usd(v), RED, a, sub='INTEREST OVER 5 YEARS',
               big_size=64, prn=0.35 + 0.65 * clamp(t / 0.6))
        stencil(c, 900, 112, 'EXTRA, ON TOP OF THE CAR', STRIPE, sp(t - 1.8, 18) * a, 26)
        for j, s in enumerate(('5 PRICE LEVELS', 'PAYMENT + INTEREST', 'THE HIDDEN RAMP')):
            chip(c, 250 + 390 * j, 600 - 40, s, (LVC[1], LVC[2], STRIPE)[j], sp(t - LP - 0.4 - 1.4 * j, 14) * a, 17)
        for i in range(60):  # 60 monthly payments stamp across, one by one
            kp = sp(t - L1 - 0.6 - 0.05 * i, 18) * a * (1 - sp(t - LP - 0.1, 12))
            if kp > 0.01:
                r_, c_ = divmod(i, 12)
                c.rrect(150 + 22 * c_, 150 + 22 * r_ - 6 * kp, 168 + 22 * c_, 166 + 22 * r_, 3, RED, a=kp)
        if L1 + 1.0 < t < LP + 0.2:
            c.text(277, 275, f'60 PAYMENTS OF {usd(L60["pay"])}', 16, PAPER, 900, a=sp(t - L1 - 1.0, 12) *
                   (1 - sp(t - LP - 0.1, 12)), family=LBL, shadow=False)
        if L1 < 1e8:
            chip(c, 360, 300, f'{usd(L60["pay"])} A MONTH  ·  60 MONTHS', PAPER, sp(t - L1 - 0.5, 13) * a, 17)
        rider(c, t, x=1180, y=520, mood='shocked' if t < L1 else 'happy', a=a)
        return
    # Maya on the lot + the salesperson's question
    garage(c, t, 1)
    head(c, t, 'MAYA  ·  MADE-UP NURSE  ·  COLUMBUS, OHIO', L3 + 0.1, y=92, size=34)
    xc, roll = drive_in(t, L3 + 0.3, 420)
    car(c, xc, 545, 1.25, LVC[3], 1.0, t, roll, sticker='?', kind=2)
    kb = sp(t - L3 - 2.2, 12)
    if kb > 0.01:  # speech bubble
        c.rrect(700, 170, 1180, 290, 18, PAPER, a=kb)
        c.poly([(760, 288), (730, 330), (800, 288)], PAPER, a=kb)
        c.text(940, 212, '"WHAT MONTHLY PAYMENT', 30, INK, 400, a=kb, family=SIGN, shadow=False)
        c.text(940, 252, 'WORKS FOR YOU?"', 30, INK, 400, a=kb, family=SIGN, shadow=False)
    stencil(c, 940, 400, 'THE TRAP STARTS HERE', RED, sp(t - L4 - 0.4, 18), 34)
    valet(c, 1100, 520, 36, t, 'happy', look=(-0.8, -0.2), a=sp(t - L3 - 0.8, 12))


def s_l1(c, x):
    t = x.t
    L = [ln(x, i) for i in range(9)]
    garage(c, t, 1)
    if t < L[4] + 0.2:  # garage rules sign + the rate board
        a = 1 - clamp((t - L[4]) / 0.2)
        head(c, t, 'THE GROUND RULES (ASSUMPTIONS)', 0.15)
        kr = sp(t - 0.5, 11) * a
        if kr > 0.01:
            c.rrect(150, 150, 610, 520, 10, (240, 236, 226), (40, 40, 48), 4, a=kr)
            c.rrect(150, 150, 610, 200, 10, (40, 90, 170), a=kr)
            c.text(380, 175, 'GARAGE RULES', 30, PAPER, 400, a=kr, family=SIGN, shadow=False)
            rules = ('BORROW THE FULL PRICE', 'NO DOWN PAYMENT', 'NO TRADE-IN', 'TAXES + FEES LEFT OUT',
                     '5 YEARS = 60 PAYMENTS')
            stencil(c, 380, 330, 'ASSUMPTIONS', RED, sp(t - 1.4, 16) * (1 - sp(t - L[1] - 0.1, 14)) * kr, 40,
                    bg=(255, 255, 255, 0))
            for j, s in enumerate(rules):
                t0 = L[1] + 0.3 + 1.1 * j if j < 4 else L[1] + 5.0
                say_in(c, 180, 240 + 58 * j, f'{j + 1}.  {s}', 22, INK, t, t0, anchor='lm', w=14)
        kt = sp(t - L[2] - 0.3, 11) * a
        if kt > 0.01:
            c.rrect(700, 190, 1130, 470, 12, (10, 12, 16), (90, 96, 110), 3, a=kt)
            c.text(915, 228, "TODAY'S AVERAGE RATE", 20, MUTE, 900, a=kt, family=LBL, shadow=False)
            v = count(t, L[2] + 0.5, 0, R60, 1.2)
            c.text(915, 320, f'{v:.2f}%', 96, STRIPE, 400, a=kt, family=SIGN, shadow=False)
            c.text(915, 400, 'NEW CAR · 5 YEARS · FINANCE COMPANIES', 15, PAPER, 800, a=kt, family=LBL, shadow=False)
            c.text(915, 430, 'FEDERAL RESERVE, AUGUST 2026', 14, MUTE, 800, a=kt, family=LBL, shadow=False)
        stencil(c, 915, 512, 'INTEREST = THE PRICE OF BORROWING', STRIPE, sp(t - L[3] - 0.4, 16) * a, 20)
        hud(c, t, 1, 0, 0, 0.4)
        rider(c, t)
        src(c, t, 'Data: FRED RIFLPBCIANM60NM (Federal Reserve G.19)', 0.8)
        return
    level_title(c, t, 1, 20000, L[4] + 0.05)
    xc, roll = drive_in(t, L[4] + 0.2, 300)
    car(c, xc, 545, 1.15, LVC[1], 1.0, t, roll, sticker='$20,000', kind=0)
    if t < L[7] + 0.2:
        a = 1 - clamp((t - L[7]) / 0.2)
        # the payment coin and the splitter machine
        big_num(c, 300, 230, 'MONTHLY PAYMENT', usd(count(t, L[4] + 1.6, 0, L20['pay'], 1.1)), PAPER,
                sp(t - L[4] + 0.6 - 2.0, 12) * a, 66)
        km = sp(t - L[5] - 0.2, 10) * a * (1 - sp(t - L[6] - 0.1, 12))
        if km > 0.01:
            mx, my = 820, 260
            c.rrect(mx - 80, my - 70, mx + 80, my + 10, 12, (70, 76, 90), (130, 136, 150), 3, a=km)
            c.text(mx, my - 30, 'PAYMENT SPLITTER', 15, PAPER, 900, a=km, family=LBL, shadow=False)
            c.poly([(mx - 80, my + 10), (mx + 80, my + 10), (mx + 20, my + 50), (mx - 20, my + 50)], (70, 76, 90), a=km)
            # the coin drops in, then two streams come out
            u = clamp((t - L[5] - 0.4) / 0.6)
            if u < 1:
                c.circle(mx, lerp(150, my - 30, u ** 2), 26, (255, 212, 80), (180, 130, 20), 3, a=km)
                c.text(mx, lerp(150, my - 30, u ** 2), '$401', 14, INK, 400, a=km, family=SIGN, shadow=False)
            for j, (dx, val, lab, col) in enumerate(((-150, L20['first_int'], 'INTEREST', RED),
                                                     (150, L20['first_prin'], 'PAYS DOWN THE CAR', MINT))):
                kk = sp(t - L[5] - 1.0 - 1.4 * j, 11) * a * (1 - sp(t - L[6] - 0.1, 12))
                if kk <= 0.01:
                    continue
                c.line([(mx + (j * 2 - 1) * 10, my + 50), (mx + dx, my + 110)], col, 8, a=kk)
                c.rrect(mx + dx - 110, my + 110, mx + dx + 110, my + 220, 12, (12, 14, 18), col, 3, a=kk)
                c.text(mx + dx, my + 140, lab, 14, col, 900, a=kk, family=LBL, shadow=False)
                c.text(mx + dx, my + 185, usd(count(t, L[5] + 1.0 + 1.4 * j, 0, val, 0.8)), 46, col, 400, a=kk,
                       family=SIGN, shadow=False)
            chip(c, 820, 150, 'PAYMENT #1', PAPER, km, 15)
        if t >= L[6]:
            ticket(c, 820, 360, 300, 230, 'LEVEL 1  ·  5-YEAR TOTAL', usd(count(t, L[6] + 0.4, 0, L20['interest'], 1.2)),
                   RED, sp(t - L[6] - 0.2, 12) * a, sub='INTEREST', big_size=60, prn=clamp((t - L[6] - 0.2) / 0.5))
    else:
        clock_card(c, 820, 290, L20['hours'], sp(t - L[7] - 0.2, 12) * (1 - sp(t - L[8] - 0.1, 12)), t, L[7] + 0.6,
                   LVC[1])
        c.text(820, 410, f'AT {usd(WAGE, True)} AN HOUR', 18, PAPER, 900, a=sp(t - L[7] - 1.4, 12) *
               (1 - sp(t - L[8] - 0.1, 12)), family=LBL, shadow=False)
        if t >= L[8]:
            chip(c, 820, 300, 'SUBSCRIBE  ·  PLAIN MONEY MATH, EVERY WEEK', RED, sp(t - L[8] - 0.2, 12), 18, fg=PAPER)
            valet(c, 1110, 470, 40, t, 'happy', look=(-0.7, -0.3), a=sp(t - L[8] - 0.2, 12), wave=True)
    hud(c, t, 1, 20000, L20['interest'] if t > L[6] + 1.2 else 0, 0.4)
    rider(c, t)
    src(c, t, 'Payment: standard loan formula at 7.54%, 60 months', 0.8)


def elevator(c, t, t0, frm, to, x=1180, y0=150, y1=540):
    """Elevator shaft at the right edge: the cab rides from floor `frm` to `to` with the floor colors lighting up."""
    k = sp(t - t0, 10)
    al = 1 - sp(t - t0 - 2.6, 8)
    if al <= 0.01:
        return
    n = 5
    for f in range(1, n + 1):
        yy = y1 - (y1 - y0) * (f - 1) / (n - 1)
        c.rrect(x - 26, yy - 14, x + 26, yy + 14, 5, LVC[f] if f <= lerp(frm, to, k) + 0.01 else (60, 64, 74), a=al)
        c.text(x, yy, f'P{f}', 14, INK, 400, a=al, family=SIGN, shadow=False)
    fy = lerp(frm, to, k)
    yy = y1 - (y1 - y0) * (fy - 1) / (n - 1)
    c.rrect(x - 40, yy - 22, x + 40, yy + 22, 6, None, PAPER, 3, a=al)


def s_l2(c, x):
    t = x.t
    L1, LT, L2 = ln(x, 1), ln(x, 2), ln(x, 3)
    garage(c, t, 2)
    elevator(c, t, 0.1, 1, 2)
    level_title(c, t, 2, 30000, 0.4)
    xc, roll = drive_in(t, 0.6, 300)
    car(c, xc, 545, 1.25, LVC[2], 1.0, t, roll, sticker='$30,000', kind=1)
    a = 1 - sp(t - L2 - 0.1, 12)
    big_num(c, 300, 240, 'MONTHLY PAYMENT', usd(count(t, 1.2, L20['pay'], L30['pay'], 1.2)), PAPER, sp(t - 1.0, 12) * a,
            66)
    ticket(c, 690, 300, 260, 220, 'LEVEL 2  ·  5-YEAR TOTAL', usd(count(t, L1 + 0.4, 0, L30['interest'], 1.2)), RED,
           sp(t - L1 - 0.2, 12) * a, sub='INTEREST', big_size=54, prn=clamp((t - L1 - 0.2) / 0.5))
    clock_card(c, 980, 300, L30['hours'], sp(t - L1 - 2.8, 12) * a, t, L1 + 3.0, LVC[2])
    chip(c, 690, 450, f'+{usd(STEP_PAY * 60)} PAID OVER 5 YEARS', STRIPE, sp(t - LT - 0.4, 12) * a, 16)
    if t >= L2:  # same toll per floor: two bricks stacked, identical
        for j in range(2):
            kk = sp(t - L2 - 0.4 - 1.2 * j, 12)
            y = 420 - 130 * j
            c.rrect(560, y - 50, 1000, y + 50, 10, (12, 14, 18), LVC[j + 1], 3, a=kk)
            c.text(600, y, f'P{j + 1} -> P{j + 2}', 30, LVC[j + 1], 400, 'lm', a=kk, family=SIGN, shadow=False)
            c.text(980, y - 14, f'+{usd(STEP_PAY)} A MONTH', 22, PAPER, 400, 'rm', a=kk, family=SIGN, shadow=False)
            c.text(980, y + 18, f'+{usd(STEP_INT)} INTEREST', 22, RED, 400, 'rm', a=kk, family=SIGN, shadow=False)
        stencil(c, 780, 190, 'EVERY FLOOR, THE SAME TOLL', STRIPE, sp(t - L2 - 3.0, 16), 30)
    hud(c, t, 2, 30000, L30['interest'] if t > L1 + 1.4 else L20['interest'], 0.3)
    rider(c, t)


def odometer(c, x, y, label, val, col, k, w=330):
    if k <= 0.01:
        return
    c.rrect(x - w / 2, y - 44, x + w / 2, y + 44, 10, (10, 12, 16), col, 3, a=k)
    c.text(x, y - 60, label, 14, col, 900, a=k, family=LBL, shadow=False)
    s = usd(val)
    for i, ch in enumerate(s):
        cx = x - (len(s) - 1) * 17 + 34 * i
        c.rrect(cx - 15, y - 30, cx + 15, y + 30, 4, (34, 36, 44), a=k)
        c.text(cx, y + 2, ch, 40, PAPER, 400, a=k, family=SIGN, shadow=False)


def s_l3(c, x):
    t = x.t
    L1, L2, L3, L4 = ln(x, 1), ln(x, 2), ln(x, 3), ln(x, 4)
    garage(c, t, 3)
    elevator(c, t, 0.1, 2, 3)
    level_title(c, t, 3, 40000, 0.4)
    xc, roll = drive_in(t, 0.6, 290)
    car(c, xc, 545, 1.3, LVC[3], 1.0, t, roll, sticker='$40,000', kind=2)
    if t < L1 + 0.2:
        a = 1 - clamp((t - L1) / 0.2)
        big_num(c, 680, 250, 'MONTHLY PAYMENT', usd(count(t, 1.4, L30['pay'], L40['pay'], 1.0)), PAPER,
                sp(t - 1.2, 12) * a, 70)
        ticket(c, 680, 430, 300, 150, 'LEVEL 3  ·  5-YEAR INTEREST', usd(count(t, 3.4, 0, L40['interest'], 1.1)), RED,
               sp(t - 3.2, 12) * a, big_size=52, prn=clamp((t - 3.2) / 0.5))
    else:
        head(c, t, 'AFTER YEAR ONE', L1 + 0.1, y=160, size=36, col=STRIPE)
        u1 = clamp((t - L1 - 0.6) / 2.2)
        odometer(c, 690, 260, 'PAID IN 12 PAYMENTS', YR1_PAID * u1, PAPER, sp(t - L1 - 0.4, 12))
        odometer(c, 690, 400, 'LOAN SHRANK BY', YR1_DOWN * clamp((t - L2 - 0.3) / 1.6), MINT, sp(t - L2 - 0.2, 12))
        kgap = sp(t - L2 - 3.0, 12)
        if kgap > 0.01:
            c.rrect(890, 230, 1120, 430, 12, (40, 12, 14), RED, 3, a=kgap)
            c.text(1005, 270, 'THE REST', 15, RED, 900, a=kgap, family=LBL, shadow=False)
            c.text(1005, 330, usd(L40['yr1_int']), 46, RED, 400, a=kgap, family=SIGN, shadow=False)
            c.text(1005, 385, 'INTEREST', 16, PAPER, 900, a=kgap, family=LBL, shadow=False)
        if t >= L3:  # a third of all the interest, in year one: a bar split into 5 years
            kb = sp(t - L3 - 0.2, 10)
            sch, b, r = [], 40000.0, R60 / 1200
            for yr in range(5):
                yi = 0.0
                for _ in range(12):
                    i_ = b * r
                    yi += i_
                    b -= L40['pay'] - i_
                sch.append(yi)
            x0 = 520
            for yr, yi in enumerate(sch):
                w = 600 * yi / L40['interest'] * kb
                c.rrect(x0, 480, x0 + w - 3, 520, 4, RED if yr == 0 else mix(RED, (60, 64, 74), 0.25 * yr), a=kb)
                if w > 50:
                    c.text(x0 + w / 2, 500, f'YR {yr + 1}', 13, PAPER, 900, a=kb, family=LBL, shadow=False)
                x0 += w
            chip(c, 640, 555, 'YEAR 1 = ABOUT A THIRD OF ALL THE INTEREST', STRIPE, sp(t - L3 - 1.6, 12) *
                 (1 - sp(t - L4, 12)), 15)
        if t >= L4:
            chip(c, 640, 555, f"TRADE IN AFTER 1 YEAR: STILL OWE {usd(L40['bal_12'])}", RED, sp(t - L4 - 0.3, 12), 16,
                 fg=PAPER)
    hud(c, t, 3, 40000, L40['interest'] if t > 3.8 else L30['interest'], 0.3)
    rider(c, t)


def s_l4(c, x):
    t = x.t
    L1, LT, L2 = ln(x, 1), ln(x, 2), ln(x, 3)
    garage(c, t, 4)
    elevator(c, t, 0.1, 3, 4)
    level_title(c, t, 4, 50000, 0.4)
    xc, roll = drive_in(t, 0.6, 290)
    car(c, xc, 545, 1.35, LVC[4], 1.0, t, roll, sticker='$50,000', kind=3)
    a = 1 - sp(t - L2 - 0.1, 12)
    # split-flap payment board: the digits flip until they cross into four figures
    kb = sp(t - 1.0, 12) * a
    if kb > 0.01:
        c.rrect(560, 170, 1000, 330, 12, (10, 12, 16), (90, 96, 110), 3, a=kb)
        c.text(780, 195, 'MONTHLY PAYMENT', 15, MUTE, 900, a=kb, family=LBL, shadow=False)
        v = count(t, 1.6, L40['pay'], L50['pay'], 1.8)
        s = f'${v:,.0f}'.rjust(6)
        for i, ch in enumerate(s):
            cx = 650 + 52 * i
            c.rrect(cx - 23, 214, cx + 23, 306, 5, (40, 42, 50), a=kb)
            c.line([(cx - 23, 260), (cx + 23, 260)], (14, 14, 18), 2, a=kb)
            c.text(cx, 262, ch, 62, STRIPE if v >= 1000 else PAPER, 400, a=kb, family=SIGN, shadow=False)
    stencil(c, 780, 380, 'FOUR FIGURES A MONTH', STRIPE, sp(t - 3.6, 16) * a * (1 - sp(t - LT, 14)), 30)
    ticket(c, 780, 490, 320, 130, 'LEVEL 4  ·  5-YEAR INTEREST', usd(count(t, L1 + 0.4, 0, L50['interest'], 1.2)), RED,
           sp(t - L1 - 0.2, 12) * a, big_size=46, prn=clamp((t - L1 - 0.2) / 0.5))
    if LT <= t < L2 + 0.2:
        stencil(c, 780, 130 + 240, f"TOTAL PAID: {usd(L50['total'])}", PAPER, sp(t - LT - 0.3, 16) * a, 32)
    if t >= L2:
        clock_card(c, 700, 300, L50['hours'], sp(t - L2 - 0.2, 12), t, L2 + 0.4, LVC[4])
        for j in range(4):  # 8-hour workday blocks: three full, part of a fourth
            fill = clamp(L50['hours'] / 8 - j)
            kk = sp(t - L2 - 2.0 - 0.4 * j, 12)
            x0 = 880 + 80 * j
            c.rrect(x0, 240, x0 + 64, 360, 6, None, PAPER, 2, a=kk)
            c.rrect(x0 + 4, 356 - 112 * fill, x0 + 60, 356, 4, LVC[4], a=kk)
            c.text(x0 + 32, 380, f'DAY {j + 1}', 13, PAPER, 900, a=kk, family=LBL, shadow=False)
        chip(c, 1000, 430, '8-HOUR WORKDAYS', PAPER, sp(t - L2 - 2.4, 12), 15)
    if ln(x, 4) < 1e8 and t >= ln(x, 4):
        stencil(c, 1010, 500, 'INTEREST = 10+ PAYMENTS', RED, sp(t - ln(x, 4) - 1.2, 16), 28)
    hud(c, t, 4, 50000, L50['interest'] if t > L1 + 1.4 else L40['interest'], 0.3)
    rider(c, t)


def cutaway(c, t, t0, k, x0=380, x1=1000, y_top=150, y_bot=560, show_int=True):
    """The whole garage as a cross-section: five floors, each with its car and its interest ticket."""
    if k <= 0.01:
        return
    h = (y_bot - y_top) / 5
    for f in range(5):
        kk = sp(t - t0 - 0.35 * f, 11) * k
        if kk <= 0.01:
            continue
        y1 = y_bot - h * f
        y0 = y1 - h + 6
        lv = LV[f]
        c.rrect(x0, y0, x1, y1, 4, (36, 40, 48), (90, 96, 110), 2, a=kk)
        c.rrect(x0, y1 - 8, x1, y1, 0, LVC[f + 1], a=kk)
        c.text(x0 + 30, (y0 + y1) / 2 - 2, f'P{f + 1}', 30, LVC[f + 1], 400, a=kk, family=SIGN, shadow=False)
        car(c, x0 + 150, y1 - 8, 0.42, LVC[f + 1], kk, t, kind=f)
        c.text(x0 + 245, (y0 + y1) / 2 - 2, usd(lv['price']), 26, PAPER, 400, 'lm', a=kk, family=SIGN, shadow=False)
        c.text(x0 + 380, (y0 + y1) / 2 - 2, f"{usd(lv['pay'])}/MO", 24, PAPER, 400, 'lm', a=kk, family=SIGN, shadow=False)
        if show_int:
            c.text(x1 - 16, (y0 + y1) / 2 - 2, usd(lv['interest']), 28, RED, 400, 'rm', a=kk, family=SIGN, shadow=False)


def s_l5(c, x):
    t = x.t
    L = [ln(x, i) for i in range(5)]
    if t < L[3] + 0.2:
        a = 1 - clamp((t - L[3]) / 0.2)
        garage(c, t, 5, roof=True)
        elevator(c, t, 0.1, 4, 5)
        level_title(c, t, 5, 60000, 0.4)
        xc, roll = drive_in(t, 0.6, 300)
        car(c, xc, 545, 1.45, LVC[5], a, t, roll, sticker='$60,000', kind=4)
        big_num(c, 760, 230, 'MONTHLY PAYMENT', usd(count(t, L[1] + 0.2, L50['pay'], L60['pay'], 1.0)), PAPER,
                sp(t - L[1], 12) * a, 66)
        for j in range(4):
            fill = clamp(L60['hours'] / 8 - j)
            kk = sp(t - L[1] + 0.2 - 2.6 - 0.3 * j, 12) * a
            x0 = 640 + 72 * j
            c.rrect(x0, 300, x0 + 58, 400, 6, None, PAPER, 2, a=kk)
            c.rrect(x0 + 4, 396 - 92 * fill, x0 + 54, 396, 4, LVC[5], a=kk)
        chip(c, 780, 430, f"{L60['hours']} HOURS OF WORK A MONTH", PAPER, sp(t - L[1] - 3.6, 12) * a, 15)
        if t >= L[2]:  # ghost car: the interest as a second car filled to a fifth
            kg = sp(t - L[2] - 0.2, 10) * a
            ticket(c, 1040, 260, 240, 180, 'LEVEL 5  ·  INTEREST', usd(count(t, L[2] + 0.3, 0, L60['interest'], 1.2)),
                   RED, kg, big_size=46, prn=clamp((t - L[2] - 0.2) / 0.5))
            frac = L60['interest'] / 60000
            kf = sp(t - L[2] - 2.4, 5) * a
            c.rrect(640, 440, 1180, 480, 6, (60, 64, 74), a=kg)
            c.text(910, 460, 'THE CAR: $60,000', 16, PAPER, 900, a=kg * (1 - kf), family=LBL, shadow=False)
            c.rrect(640, 440, 640 + 540 * frac * kf, 480, 6, RED, a=kg)
            gx = 910
            chip(c, gx, 510, f'ABOUT 1/5 OF THE CAR, AGAIN', STRIPE, sp(t - L[2] - 3.2, 12) * a, 14)
        hud(c, t, 5, 60000, L60['interest'] if t > L[2] + 1.4 else L50['interest'], 0.3)
        rider(c, t, x=74, y=530)
        return
    garage(c, t, 5, roof=True)
    head(c, t, 'THE WHOLE GARAGE', L[3] + 0.1, y=100)
    cutaway(c, t, L[3] + 0.4, 1.0)
    kx = sp(t - L[3] - 3.6, 12)
    if kx > 0.01:
        c.line([(1030, 520), (1030, 190)], STRIPE, 4, a=kx)
        c.poly([(1018, 196), (1042, 196), (1030, 176)], STRIPE, a=kx)
        c.text(1050, 360, 'x3', 44, STRIPE, 400, 'lm', a=kx, family=SIGN, shadow=False)
    if t >= L[4]:  # the hidden ramp teased
        kr = sp(t - L[4] - 0.3, 10)
        c.poly([(160, 560), (360, 560), (360, 300)], (255, 212, 80, int(110 * kr)))
        stencil(c, 230, 230, 'HIDDEN RAMP?', STRIPE, sp(t - L[4] - 0.8, 16), 28)
    hud(c, t, 5, 60000, L60['interest'], 0.3)


def s_stretch(c, x):
    t = x.t
    L = [ln(x, i) for i in range(5)]
    garage(c, t, 3)
    head(c, t, 'SAME $40,000 CAR, STRETCHED', 0.15)
    rows = ((48, L40['pay48'], L40['int48'], 'BANKS, 4 YEARS', R48, L[3]),
            (60, L40['pay'], L40['interest'], 'FINANCE CO., 5 YEARS', R60, 0.6),
            (72, L40['pay72'], L40['int72'], 'FINANCE CO., 6 YEARS', R72, L[1]))
    for j, (n, pay, it, lab, rate, t0) in enumerate(rows):
        kk = sp(t - t0 - 0.2, 10)
        if kk <= 0.01:
            continue
        y = 200 + 118 * j
        st = 0.8 + 0.6 * ((n - 48) / 24) * sp(t - t0 - 0.6, 4) if n != 48 else 0.8
        if n == 60:
            st = 1.1
        car(c, 300, y + 40, 0.9, LVC[3], kk, t, stretch=st, kind=2)
        c.text(70, y - 30, f'{n} MONTHS', 22, STRIPE, 400, 'lm', a=kk, family=SIGN, shadow=False)
        c.text(70, y - 6, f'{lab} · {rate:.2f}%', 12, MUTE, 900, 'lm', a=kk, family=LBL, shadow=False)
        k2 = sp(t - t0 - 1.0, 12)
        c.text(720, y, f'{usd(pay)}/MO', 40, PAPER, 400, a=k2, family=SIGN, shadow=False)
        c.text(990, y, usd(it), 40, RED, 400, a=k2 if n != 72 else sp(t - L[2] - 0.8, 12), family=SIGN, shadow=False)
        if j == 0 or (j == 1 and kk > 0.01):
            c.text(720, 150, 'PAYMENT', 14, MUTE, 900, a=sp(t - 1.0, 12), family=LBL, shadow=False)
            c.text(990, 150, 'TOTAL INTEREST', 14, MUTE, 900, a=sp(t - 1.0, 12), family=LBL, shadow=False)
    # the six-year verdict
    kv = sp(t - L[1] - 4.5, 12) * (1 - sp(t - L[3], 12))
    chip(c, 720, 482, f'-{usd(L40["pay"] - L40["pay72"])} A MONTH', MINT, kv, 16)
    stencil(c, 990, 488, f'+{usd(L40["int72"] - L40["interest"])} MORE INTEREST', RED, sp(t - L[2] - 2.6, 16) *
            (1 - sp(t - L[4] - 0.1, 12)), 26)
    if t >= L[4]:
        kq = sp(t - L[4] - 0.2, 12)
        chip(c, 700, 490, 'SHORTER: BIGGER PAYMENT, SMALLER TOTAL  ·  LONGER: THE OPPOSITE', STRIPE, kq, 15)
    hud(c, t, 3, 40000, L40['interest'], 0.3)
    rider(c, t, x=1200, y=545)
    src(c, t, 'Data: FRED RIFLPBCIANM72NM, RIFLPBCIANM60NM, TERMCBAUTO48NS (Aug 2026)', 0.8)


def s_trap(c, x):
    t = x.t
    L = [ln(x, i) for i in range(5)]
    garage(c, t, 3)
    head(c, t, 'THE PAYMENT TRAP', 0.15)
    kb = sp(t - 0.6, 12) * (1 - sp(t - L[2] - 0.1, 12))
    if kb > 0.01:
        c.rrect(640, 170, 1160, 290, 18, PAPER, a=kb)
        c.poly([(700, 288), (670, 330), (740, 288)], PAPER, a=kb)
        c.text(900, 212, '"WHAT MONTHLY PAYMENT', 30, INK, 400, a=kb, family=SIGN, shadow=False)
        c.text(900, 252, 'WORKS FOR YOU?"', 30, INK, 400, a=kb, family=SIGN, shadow=False)
        valet(c, 380, 330, 50, t, 'happy', look=(0.8, -0.2), a=kb)
        chip(c, 380, 450, f'MAYA: "{usd(L40["pay"])}"', STRIPE, sp(t - L[1] - 0.6, 12) * kb, 20)
    if t >= L[2]:
        # the hidden ramp: the car climbs from level 3 toward level 4 with the same payment tag
        kr = sp(t - L[2] - 0.1, 9)
        c.poly([(180, 560), (1100, 560), (1100, 260)], (64, 68, 80), (110, 116, 130), 3, a=kr)
        for j in range(8):
            xx = 260 + j * 110
            yy = 560 - 300 * (xx - 180) / 920
            on = (j - int(t * 2)) % 4 == 0
            c.line([(xx - 14, yy - 12), (xx + 4, yy - 22), (xx - 14, yy - 32)], (255, 255, 255), 4, a=kr * (0.9 if on else 0.25))
        c.rrect(1100, 160, 1240, 210, 8, LVC[4], a=kr)
        c.text(1170, 185, 'TO LEVEL 4', 22, INK, 400, a=kr, family=SIGN, shadow=False)
        u = sp(t - L[2] - 1.0, 2.2)
        cx = lerp(260, 960, u)
        cy = 560 - 300 * (cx - 180) / 920
        car(c, cx, cy, 0.95 + 0.25 * u, LVC[3], kr, t, roll=cx / 18, sticker=usd(count(t, L[2] + 1.0, 40000, TRAP_P, 2.0)),
            kind=2)
        chip(c, 400, 200, f'SAME {usd(L40["pay"])} A MONTH  ·  6 YEARS', PAPER, sp(t - L[2] - 0.6, 12), 18)
        if t >= L[3]:
            ticket(c, 420, 330, 300, 150, 'TOTAL INTEREST', f'ABOUT {usd(round(TRAP_I, -2))}', RED,
                   sp(t - L[3] - 1.6, 12), big_size=40, prn=clamp((t - L[3] - 1.6) / 0.5))
        if t >= L[4]:
            stencil(c, 640, 130 + 330, 'PAYMENT = THIS MONTH  ·  TOTAL = THE COST', STRIPE, sp(t - L[4] - 0.5, 16), 26)
    hud(c, t, 3, 40000, L40['interest'], 0.3)
    rider(c, t, x=1200, y=545)


def s_then(c, x):
    t = x.t
    L = [ln(x, i) for i in range(5)]
    garage(c, t, 2)
    head(c, t, 'WHY IT COSTS MORE THAN 2021', 0.15)
    if t < L[3] + 0.2:
        a = 1 - clamp((t - L[3]) / 0.2)
        x0, x1, y0, y1 = 140, 1120, 160, 420
        rows = RATE_ROWS
        d0 = 2015.0

        def fx(d):
            return x0 + (x1 - x0) * (int(d[:4]) + (int(d[5:7]) - 1) / 12 - d0) / (2026.75 - d0)

        def fy(v):
            return y1 - (y1 - y0) * (v - 3.5) / 5.5
        ka = sp(t - 0.4, 10) * a
        for v in (4, 6, 8):
            c.line([(x0, fy(v)), (x1, fy(v))], (70, 74, 86), 1, a=ka)
            c.text(x0 - 10, fy(v), f'{v}%', 15, MUTE, 800, 'rm', a=ka, family=LBL, shadow=False)
        for yr in (2015, 2018, 2021, 2024):
            c.text(fx(f'{yr}-01-01'), y1 + 22, str(yr), 15, MUTE, 400, a=ka, family=SIGN, shadow=False)
        # the ramp: the rate line drawn as a concrete ramp with the area under it
        kd = clamp((t - 0.6) / 3.0)
        m = max(2, int(len(rows) * kd))
        pts = [(fx(d), fy(v)) for d, v in rows[:m]]
        c.poly(pts + [(pts[-1][0], y1), (pts[0][0], y1)], (88, 92, 102, 120), a=a)
        c.line(pts, STRIPE, 5, a=a)

        def pin(d, v, s, col, t0, dy=-40):
            k = sp(t - t0, 13) * a
            if k <= 0.01:
                return
            px, py = fx(d), fy(v)
            c.circle(px, py, 7, col, a=k)
            chip(c, px, py + dy, s, col, k, 15, fg=INK)
        pin(RT['low_2021'][0], RT['low_2021'][1], f"AUG 2021  {RT['low_2021'][1]:.2f}%", MINT, L[1] + 0.3, 40)
        pin(RT['high_since_2015'][0], RT['high_since_2015'][1], f"AUG 2024  {RT['high_since_2015'][1]:.2f}%", RED,
            L[1] + 3.0)
        pin(RT['r60_date'], R60, f'AUG 2026  {R60:.2f}%', STRIPE, L[1] + 5.6, -40)
        if t >= L[2]:
            for j, (lab, v, col) in enumerate(((f"AT {RT['low_2021'][1]:.2f}%", L40['int21'], MINT),
                                               (f'AT {R60:.2f}%', L40['interest'], RED))):
                ticket(c, 420 + 300 * j, 505, 240, 110, f'$40,000 · {lab}', usd(count(t, L[2] + 0.4 + 1.2 * j, 0, v, 1.0)),
                       col, sp(t - L[2] - 0.2 - 1.2 * j, 12) * a, big_size=40)
            stencil(c, 990, 505, f'+{usd(L40["interest"] - L40["int21"])}', STRIPE, sp(t - L[2] - 3.4, 16) * a, 34)
        src(c, t, 'Data: FRED RIFLPBCIANM60NM, quarterly months, 2015-2026', 0.8)
    else:
        # new-car prices vs pay since Nov 2019
        for j, (lab, v, col, t0) in enumerate((('NEW-CAR PRICE INDEX', CPI_UP, LVC[4], L[3] + 0.3),
                                               ('AVERAGE HOURLY PAY', WAGE_UP, MINT, L[3] + 2.2))):
            kk = sp(t - t0, 11)
            y = 240 + 130 * j
            c.text(360, y, lab, 20, PAPER, 900, 'rm', a=kk, family=LBL, shadow=False)
            w = 15 * v * kk
            c.rrect(380, y - 34, 380 + w, y + 34, 8, col, a=kk)
            c.text(396 + w, y, f'+{v:.0f}%', 46, col, 400, 'lm', a=kk, family=SIGN, shadow=False)
        chip(c, 640, 170, 'NOV 2019 -> NOV 2026', PAPER, sp(t - L[3] - 0.2, 12), 16)
        stencil(c, 640, 510, 'THE BIG CHANGE IS THE RATE', STRIPE, sp(t - L[4] - 0.4, 16), 30)
        src(c, t, 'Data: FRED CUUR0000SETA01, CEU0500000003 (BLS)', 0.8)
    hud(c, t, 3, 40000, L40['interest'], 0.3)
    rider(c, t, x=1200, y=545)


def dial(c, x, y, r, label, ang, col, k, val=None):
    if k <= 0.01:
        return
    c.circle(x, y, r + 10, (12, 14, 18), (90, 96, 110), 3, a=k)
    for i in range(11):
        a_ = math.radians(135 + 27 * i)
        c.line([(x + (r - 4) * math.cos(a_), y + (r - 4) * math.sin(a_)), (x + (r + 6) * math.cos(a_),
                y + (r + 6) * math.sin(a_))], MUTE, 2, a=k)
    a_ = math.radians(135 + 270 * ang)
    c.line([(x, y), (x + (r - 12) * math.cos(a_), y + (r - 12) * math.sin(a_))], col, 6, a=k)
    c.circle(x, y, 10, col, a=k)
    c.text(x, y + r + 34, label, 26, PAPER, 400, a=k, family=SIGN, shadow=False)
    if val:
        chip(c, x, y + r + 76, val, col, k, 16, fg=INK)


def s_dials(c, x):
    t = x.t
    L = [ln(x, i) for i in range(5)]
    garage(c, t, 3)
    head(c, t, 'THREE DIALS MOVE THE TOTAL', 0.15)
    specs = (('PRICE', f'-$5,000 = -{usd(LESS5K)}', MINT, L[1]), ('RATE', f'-1 POINT = -{usd(LESS1PT)}', MINT, L[2]),
             ('LENGTH', 'SHORTER = LESS INTEREST', STRIPE, L[3]))
    for j, (lab, val, col, t0) in enumerate(specs):
        kk = sp(t - 0.5 - 0.5 * j, 11)
        turn = 0.7 - 0.3 * sp(t - t0 - 0.6, 6) if t0 < 1e8 else 0.7
        if j == 2:
            turn = 0.7 - 0.25 * math.sin(math.pi * clamp((t - t0 - 0.4) / 3.0)) ** 1 * (1 if t > t0 else 0)
        dial(c, 300 + 340 * j, 280, 80, lab, turn, col, kk, val if t > t0 + 0.8 else None)
    if t >= L[4]:
        stencil(c, 640, 530, 'NOT ADVICE  ·  JUST THE MATH', STRIPE, sp(t - L[4] - 0.3, 16), 30)
    hud(c, t, 3, 40000, L40['interest'] - (LESS5K if L[1] < t < L[2] else (LESS1PT if L[2] < t < L[3] else 0)), 0.3)
    rider(c, t, x=1200, y=545)
    src(c, t, 'Level 3 ($40,000, 60 months) recomputed with each dial moved', 0.8)


def s_recap(c, x):
    t = x.t
    L1, L2 = ln(x, 1), ln(x, 2)
    garage(c, t, 5, roof=True)
    if t < L1 + 0.2:
        a = 1 - clamp((t - L1) / 0.2)
        head(c, t, 'RECAP', 0.15, y=100)
        cutaway(c, t, 0.4, a)
        chip(c, 690, 600 - 30, f'+{usd(STEP_PAY)} A MONTH PER $10,000  ·  LONGER LOAN = BIGGER TOTAL', STRIPE,
             sp(t - 8.0, 12) * a, 14)
        return
    kq = sp(t - L1 - 0.2, 12)
    c.text(640, 210, 'WHICH LEVEL IS YOUR', 56, PAPER, 400, a=kq, family=SIGN, shadow=False)
    c.text(640, 280, 'CAR PARKED ON?', 56, STRIPE, 400, a=kq, family=SIGN, shadow=False)
    for f in range(5):
        chip(c, 340 + 150 * f, 370, f'P{f + 1}', LVC[f + 1], sp(t - L1 - 0.6 - 0.25 * f, 14), 22)
    say_in(c, 640, 425, 'TELL ME IN THE COMMENTS', 20, MUTE, t, ln(x, 1, 0.5), wt=800)
    valet(c, 1110, 480, 44, t, 'happy', look=(-0.7, -0.4), a=kq, wave=True)
    chip(c, 640, 485, 'SUBSCRIBE FOR MORE PLAIN MONEY MATH', RED, sp(t - L2, 12), 18, fg=PAPER)
    say_in(c, 640, 540, 'Education only, not financial advice.', 15, MUTE, t, ln(x, 2, 0.5), wt=700)


# --------------------------------------------------------------- script --
SCENES = [
    dict(gap=0.55, draw=s_hook, bg=ROOF, cam=(1.0, 1.05), lines=[
        f"!This car costs {usd(L60['interest'])} extra.",
        f"That's the interest on a {usd(60000)} car loan, at today's average rate, paid off over five years. On top of the "
        "price of the car.",
        f"By the end, you'll see what a car loan really costs at every level, from a {usd(20000)} car to a "
        f"{usd(60000)} one, and the one choice that quietly adds thousands. Explained simply.",
        "Picture Maya, a made-up nurse from Columbus, on a car lot on a Saturday. The salesperson asks one friendly "
        "question: what monthly payment works for you?",
        "!That question is where the trap starts. So let's take the elevator up this garage, one level at a time.",
    ], punch=lambda L: [0.9, L[4] + 0.4],
        sfx=lambda L: [(0.2, 'tick'), (0.5, 'tick'), (0.8, 'tick'), (1.8, 'hit'), (L[1] + 0.5, 'pop')]
        + [(L[2] + 0.4 + 1.4 * j, 'pop') for j in range(3)]
        + [(L[3] + 0.2, 'whoosh'), (L[3] + 2.2, 'ding'), (L[4] + 0.4, 'hit')]),
    dict(gap=0.55, draw=s_l1, bg=WALL, chapter='Level 1: $20,000', cam=(1.0, 1.04), lines=[
        "First, the ground rules, so the math is honest. These are assumptions, not your real loan or anyone else's.",
        "We borrow the whole price: no down payment, no trade-in, and we leave out taxes and fees. Five years, sixty "
        "payments.",
        f"The rate is {R60:.2f}%. That's what finance companies charged, on average, for a five-year new-car loan in "
        "August 2026, the latest number from the Federal Reserve.",
        "And one word, in plain English. Interest is the price of borrowing: the lender's fee for letting you drive the "
        "car before you've paid for it.",
        f"Level one: a {usd(20000)} car. Your payment is {usd(L20['pay'])} a month.",
        f"But watch where the very first payment goes. {usd(L20['first_int'])} is interest. Only "
        f"{usd(L20['first_prin'])} actually pays down the car.",
        f"Over five years, the interest adds up to {usd(L20['interest'])}. That's level one's parking ticket.",
        f"At the average private-sector wage of {usd(WAGE, True)} an hour, that monthly payment takes about ten and a "
        "half hours of work.",
        "If plain math like this helps, subscribe. Now, up one floor.",
    ], punch=lambda L: [L[5] + 1.0, L[6] + 0.6],
        sfx=lambda L: [(0.2, 'whoosh'), (0.5, 'pop')] + [(L[1] + 0.3 + 1.1 * j, 'tick') for j in range(4)]
        + [(L[1] + 5.0, 'tick'), (L[2] + 0.3, 'pop'), (L[2] + 1.7, 'ding'), (L[4] + 0.2, 'whoosh'), (L[4] + 1.6, 'pop'),
           (L[5] + 0.4, 'down'), (L[5] + 1.0, 'hit'), (L[5] + 2.4, 'pop'), (L[6] + 0.2, 'tick'), (L[6] + 1.6, 'hit'),
           (L[7] + 0.2, 'pop'), (L[8] + 0.2, 'ding')]),
    dict(gap=0.55, draw=s_l2, bg=WALL2, chapter='Level 2: $30,000', lines=[
        f"Level two: {usd(30000)}. The payment climbs to {usd(L30['pay'])} a month.",
        f"Total interest: {usd(L30['interest'])}. And the payment now takes about {L30['hours']} hours of work, every "
        "month.",
        f"Over five years, that one floor adds {usd(STEP_PAY * 60)} to what you pay in total: the extra {usd(10000)} for "
        f"the car, plus {usd(STEP_INT)} of interest.",
        f"Notice the pattern. Every extra {usd(10000)} you borrow adds about {usd(STEP_PAY)} to the payment, and about "
        f"{usd(STEP_INT)} in interest. Every floor up costs the same toll.",
    ], sfx=lambda L: [(0.1, 'riser'), (0.6, 'whoosh'), (1.2, 'pop'), (L[1] + 0.2, 'pop'), (L[1] + 1.6, 'hit'),
                      (L[1] + 3.0, 'tick'), (L[2] + 0.4, 'pop'), (L[3] + 0.4, 'pop'), (L[3] + 1.6, 'pop'), (L[3] + 3.0, 'ding')]),
    dict(gap=0.55, draw=s_l3, bg=WALL, chapter='Level 3: $40,000', lines=[
        f"Level three, the middle of the garage: a {usd(40000)} car. That's {usd(L40['pay'])} a month, and "
        f"{usd(L40['interest'])} in interest.",
        f"Here's the part most people never see. After the first year, Maya has paid {usd(YR1_PAID)}.",
        f"But her loan only shrank by {usd(YR1_DOWN)}. The other {usd(L40['yr1_int'])} was interest.",
        "That first year eats about a third of all the interest on the whole loan. Interest is charged on what you "
        "still owe, and early on, you still owe almost everything.",
        f"So if you traded this car in after one year, you would still owe {usd(L40['bal_12'])} of the original "
        f"{usd(40000)}.",
    ], punch=lambda L: [L[2] + 3.0],
        sfx=lambda L: [(0.1, 'riser'), (0.6, 'whoosh'), (1.4, 'pop'), (3.2, 'hit'), (L[1] + 0.4, 'pop'),
                       (L[2] + 0.2, 'pop'), (L[2] + 3.0, 'hit'), (L[3] + 0.2, 'whoosh'), (L[3] + 1.6, 'ding'), (L[4] + 0.3, 'down')]),
    dict(gap=0.55, draw=s_l4, bg=WALL2, chapter='Level 4: $50,000', lines=[
        f"Level four: {usd(50000)}. And the payment crosses a line: {usd(L50['pay'])} a month.",
        f"The interest passes ten thousand dollars, too: {usd(L50['interest'])}.",
        f"Add it all up, and you pay {usd(L50['total'])} for a {usd(50000)} car.",
        "In hours, that payment is about 26 hours of work a month. More than three full eight-hour days, just for the "
        "car.",
        "And here's a strange one. At this level, the interest alone adds up to more than ten whole monthly payments.",
    ], punch=lambda L: [3.4],
        sfx=lambda L: [(0.1, 'riser'), (0.6, 'whoosh')] + [(1.6 + 0.15 * i, 'tick') for i in range(12)]
        + [(3.6, 'hit'), (L[1] + 0.2, 'pop'), (L[1] + 1.6, 'hit'), (L[2] + 0.3, 'hit'), (L[3] + 0.2, 'pop')]
        + [(L[3] + 2.0 + 0.4 * j, 'tick') for j in range(4)]),
    dict(gap=0.55, draw=s_l5, bg=ROOF, chapter='Level 5: the roof, $60,000', cam=(1.0, 1.05), lines=[
        f"And the roof. Level five: a {usd(60000)} car.",
        f"{usd(L60['pay'])} a month. That's about 31 and a half hours of work, almost four full workdays, every month, "
        "for five years.",
        f"And the interest is the number we started with: {usd(L60['interest'])}. That's like paying about a fifth of "
        "the car's price a second time.",
        f"From up here, you can see the whole garage. From level one to level five, the price triples, and the "
        f"interest triples right along with it: from {usd(L20['interest'])} to {usd(L60['interest'])}.",
        "But this garage has a hidden ramp. And it's the reason the salesperson asked about the monthly payment.",
    ], punch=lambda L: [L[2] + 1.6, L[3] + 3.6],
        sfx=lambda L: [(0.1, 'riser'), (0.6, 'whoosh'), (L[1] + 0.2, 'pop'), (L[1] + 2.4, 'tick'), (L[1] + 2.7, 'tick'),
                       (L[1] + 3.0, 'tick'), (L[2] + 0.3, 'hit'), (L[2] + 2.6, 'pop')]
        + [(L[3] + 0.4 + 0.35 * f, 'pop') for f in range(5)] + [(L[3] + 3.6, 'ding'), (L[4] + 0.3, 'riser')]),
    dict(gap=0.55, draw=s_stretch, bg=WALL2, chapter='The six-year stretch', lines=[
        f"Take Maya's {usd(40000)} car, and stretch the loan from five years to six.",
        f"Finance companies' average six-year rate in August was a little lower: {R72:.2f}%. So the payment drops to "
        f"{usd(L40['pay72'])}. That's {usd(L40['pay'] - L40['pay72'])} less, every month.",
        f"Sounds like a win for your budget. But you make twelve more payments, and the total interest climbs to "
        f"{usd(L40['int72'])}. About {usd(round(L40['int72'] - L40['interest'], -2))} more than the five-year loan.",
        f"Go the other way, and it flips. Banks' average four-year rate was {R48:.2f}%. On the same car, that's "
        f"{usd(L40['pay48'])} a month, but only {usd(L40['int48'])} in interest.",
        "Shorter loan: bigger payment, smaller total. Longer loan: smaller payment, bigger total. Same car, three "
        "different prices, set only by how long you take to pay it off.",
    ], punch=lambda L: [L[2] + 2.6],
        sfx=lambda L: [(0.2, 'whoosh'), (0.8, 'pop'), (L[1] + 0.2, 'pop'), (L[1] + 0.6, 'riser'), (L[2] + 1.2, 'pop'),
                       (L[2] + 2.6, 'hit'), (L[3] + 0.2, 'pop'), (L[3] + 1.2, 'down'), (L[4] + 0.2, 'ding')]),
    dict(gap=0.55, draw=s_trap, bg=WALL, chapter='The payment trap', lines=[
        "Now, back to that friendly question: what monthly payment works for you?",
        f"Say Maya answers {usd(L40['pay'])}, the level-three payment.",
        f"Stretched over six years, that same {usd(L40['pay'])} a month can carry a loan of about "
        f"{usd(round(TRAP_P, -2))}. That's almost level four.",
        f"The payment didn't change. But the car got bigger, the loan got longer, and the interest climbed to about "
        f"{usd(round(TRAP_I, -2))}.",
        "That's the trap in one sentence. The monthly payment tells you if it fits this month. The total tells you "
        "what it costs.",
    ], punch=lambda L: [L[2] + 3.0, L[4] + 0.5],
        sfx=lambda L: [(0.2, 'whoosh'), (0.6, 'pop'), (L[1] + 0.6, 'ding'), (L[2] + 0.1, 'whoosh'), (L[2] + 1.0, 'riser'),
                       (L[2] + 3.0, 'hit'), (L[3] + 1.6, 'pop'), (L[4] + 0.5, 'hit')]),
    dict(gap=0.55, draw=s_then, bg=WALL2, chapter='Why it costs more than 2021', lines=[
        "So why do these numbers feel so heavy? A big part of it is the rate.",
        f"In August 2021, the same kind of five-year loan averaged {RT['low_2021'][1]:.2f}%. In August 2024, it hit "
        f"{RT['high_since_2015'][1]:.2f}%, the highest since at least 2015. Now: {R60:.2f}%.",
        f"On Maya's {usd(40000)} car, the 2021 rate meant {usd(L40['int21'])} in interest. Today's rate: "
        f"{usd(L40['interest'])}. That's {usd(L40['interest'] - L40['int21'])} more, for the exact same car.",
        f"Car prices rose too. The government's price index for new vehicles is up about {CPI_UP:.0f}% since November "
        "2019.",
        f"But average hourly pay rose about {WAGE_UP:.0f}% over the same stretch. So the bigger change on a car loan "
        "isn't the sticker. It's the rate.",
    ], punch=lambda L: [L[2] + 3.4],
        sfx=lambda L: [(0.2, 'whoosh'), (0.6, 'riser'), (L[1] + 0.3, 'pop'), (L[1] + 3.0, 'pop'), (L[1] + 5.6, 'ding'),
                       (L[2] + 0.2, 'pop'), (L[2] + 1.4, 'pop'), (L[2] + 3.4, 'hit'), (L[3] + 0.3, 'whoosh'),
                       (L[4] + 0.2, 'pop'), (L[4] + 0.4, 'ding')]),
    dict(gap=0.55, draw=s_dials, bg=WALL, chapter='Three dials', lines=[
        "So what actually moves that total? In this math, there are three dials.",
        f"The price. Borrow {usd(5000)} less at level three, and the interest drops by about {usd(LESS5K)}.",
        f"The rate. One percentage point lower, {R60 - 1:.2f}% instead of {R60:.2f}%, cuts it by about "
        f"{usd(LESS1PT)}.",
        "And the length. Shorter means bigger payments, but less interest. Longer means the opposite.",
        "That isn't advice on what to buy. It's just the math that every car loan runs on.",
    ], sfx=lambda L: [(0.2, 'whoosh'), (0.5, 'pop'), (1.0, 'pop'), (1.5, 'pop'), (L[1] + 0.6, 'tick'),
                      (L[1] + 1.2, 'ding'), (L[2] + 0.6, 'tick'), (L[2] + 1.2, 'ding'), (L[3] + 0.6, 'tick'),
                      (L[4] + 0.3, 'hit')]),
    dict(gap=0.55, draw=s_recap, bg=ROOF, chapter='Recap', tail=1.4, lines=[
        f"Quick recap. At today's average rate, over five years, a {usd(20000)} car costs {usd(L20['interest'])} in "
        f"interest, and a {usd(60000)} car costs {usd(L60['interest'])}. Every {usd(10000)} adds about "
        f"{usd(STEP_PAY)} a month. And a longer loan lowers the payment, but raises the total.",
        "!Your turn. Which level is your car parked on? Tell me in the comments.",
        "Want the next money question worked out the same way? Subscribe. And remember: this video is education "
        "only, not financial advice.",
    ], punch=lambda L: [L[1] + 0.3],
        sfx=lambda L: [(0.4 + 0.35 * f, 'pop') for f in range(5)] + [(L[1] + 0.2, 'hit'), (L[2] + 0.3, 'ding')]),
]


def check_numbers():
    script = ' '.join(l for sc in SCENES for l in sc['lines'])
    words = len(script.split())
    U = D['urls']
    assert U['RIFLPBCIANM60NM'] == 'https://fred.stlouisfed.org/graph/fredgraph.csv?id=RIFLPBCIANM60NM&cosd=2015-01-01'
    assert D['fetched'][:10] == '2026-12-18'
    # rates (FRED, Fed G.19; latest observation Aug 2026)
    assert (R60, RT['r60_date']) == (7.54, '2026-08-01') and (R72, RT['r72_date']) == (7.17, '2026-08-01')
    assert (R48, RT['r48_date']) == (7.47, '2026-08-01')
    assert RATE_ROWS[-1] == ('2026-08-01', 7.54) and RATE_ROWS[0][0][:4] == '2015'
    assert RT['low_2021'] == ['2021-08-01', 4.6] and min(v for d, v in RATE_ROWS if d[:4] == '2021') == 4.6
    assert RT['high_since_2015'] == ['2024-08-01', 8.4] and max(v for _, v in RATE_ROWS) == 8.4
    assert (WAGE, D['wage']['date']) == (38.22, '2026-11-01') and WROWS['2019-11-01'] == 28.26
    assert round(WAGE_UP) == 35 and abs(WAGE_UP - 35.24) < 0.01
    assert CPI['last'] == ['2026-11-01', 179.958] and CPI['nov_2019'] == 145.728 and round(CPI_UP) == 23
    # the ladder, recomputed here with the standard amortization formula
    for lv in LV:
        P = lv['price']
        assert abs(payment(P, R60, 60) - lv['pay']) < 0.006 and abs(payment(P, R60, 60) * 60 - P - lv['interest']) < 0.01
        assert abs(lv['pay'] / WAGE - lv['hours']) < 0.05
    got = [(usd(l['pay']), usd(l['interest'])) for l in LV]
    assert got == [('$401', '$4,068'), ('$602', '$6,103'), ('$802', '$8,137'), ('$1,003', '$10,171'),
                   ('$1,203', '$12,205')], got
    assert [l['hours'] for l in LV] == [10.5, 15.7, 21.0, 26.2, 31.5]
    assert usd(STEP_PAY) == '$201' and abs(STEP_PAY - 200.57) < 0.01 and usd(STEP_INT) == '$2,034'
    assert all(abs((LV[i + 1]['pay'] - LV[i]['pay']) - STEP_PAY) < 0.02 for i in range(4))     # same toll per floor
    assert abs(L60['interest'] / L20['interest'] - 3) < 0.001                                  # "triples"
    assert 0.2 < L60['interest'] / 60000 < 0.21                                               # "about a fifth"
    assert 3.9 < L60['hours'] / 8 < 4 and 3 < L50['hours'] / 8 < 4 and round(L50['hours']) == 26
    assert 10 < L50['interest'] / L50['pay'] < 11
    assert 10 < L20['hours'] < 11 and L50['interest'] > 10000 > L40['interest'] and L50['pay'] > 1000 > L40['pay']
    # first payment split ($20K) and year one ($40K)
    assert (usd(L20['first_int']), usd(L20['first_prin'])) == ('$126', '$275')
    assert abs(L20['first_int'] - 20000 * R60 / 1200) < 0.01
    assert usd(YR1_PAID) == '$9,627' and usd(YR1_DOWN) == '$6,845' and usd(L40['yr1_int']) == '$2,783'
    assert abs(YR1_PAID - YR1_DOWN - L40['yr1_int']) < 0.05 and 0.32 < L40['yr1_int'] / L40['interest'] < 0.35
    # stretch / shrink ($40K)
    assert (usd(L40['pay72']), usd(L40['int72'])) == ('$685', '$9,337') and R72 < R60
    assert usd(L40['pay'] - L40['pay72']) == '$117' and round(L40['int72'] - L40['interest'], -2) == 1200
    assert (usd(L40['pay48']), usd(L40['int48'])) == ('$967', '$6,397')
    assert L40['pay48'] > L40['pay'] > L40['pay72'] and L40['int48'] < L40['interest'] < L40['int72']
    # payment trap
    assert round(TRAP_P, -2) == 46800 and 45000 < TRAP_P < 50000 and round(TRAP_I, -2) == 10900
    assert abs(payment(TRAP_P, R72, 72) - L40['pay']) < 0.01
    # 2021 vs now
    assert usd(L40['int21']) == '$4,852' and usd(L40['interest'] - L40['int21']) == '$3,284'
    # dials
    assert usd(LESS5K) == '$1,017' and usd(LESS1PT) == '$1,133' and f'{R60 - 1:.2f}' == '6.54'
    # script hygiene
    for s_ in ('not financial advice', 'made-up', 'By the end', 'in the comments', 'subscribe', 'Explained simply',
               'assumptions', 'no down payment', 'taxes and fees'):
        assert s_.lower() in script.lower(), s_
    assert script.count('not financial advice') == 1
    assert len(SCENES[0]['lines'][0].lstrip('!').split()) < 8 and 'By the end' in SCENES[0]['lines'][2]
    for banned in ('you should', 'should you', 'guarantee', 'will rise', 'will fall', 'predict', '401(k)', 'best loan',
                   'you need to', 'make sure'):
        assert banned not in script.lower(), banned
    assert len(TITLE) < 50
    you = sum(script.lower().split().count(w) for w in ('you', 'your', "you're", "you'll", "you'd"))
    print(f'ladder math verified: {words} words / {len(script)} chars / {you / words * 100:.1f} you-words per 100 | '
          f'rate {R60}%  $20K {usd(L20["pay"])}/{usd(L20["interest"])}  $60K {usd(L60["pay"])}/{usd(L60["interest"])}')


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
    """Stills grid for review: line ends + midpoints per scene, and one per second through the opening."""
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
    with open(os.path.join(OUT, 'ep20_chapters.txt'), 'w') as f:
        for a, name in chapters:
            f.write(f'{fmt_time(a)} {name}\n')
    print(f'total {total / 60:.2f} min')
