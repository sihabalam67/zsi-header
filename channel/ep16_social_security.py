"""Episode 16: Claim Social Security at 62? Do the Math First  (evergreen long explainer, Sat Dec 5 2026)

Angle: the claiming-age decision as three doors on one hallway (62 / 67 / 70) and a board-game race of lifetime
checks. Made-up Linda (benefit $2,000 at 67, a round example, not an average) shows the exact federal rules: 30% off
at 62, 8% a year added from 67 to 70, break-even ages by plain arithmetic, the 2027 earnings-test trap, and who each
door tends to fit (health, savings, work, marriage). Education only: no personal advice, every number sourced.

What this video does better than the last one (ep15, LEARNINGS 0, 0d, 0e, 1b):
1. Rule 0e opening: a 2-4 sentence micro-scene with a made-up named person, a time, a place and exact dollars
   ("Linda Ortiz just turned 62." -> 9:40 a.m., Dayton, Ohio, $1,400 / $2,000 / $2,480), then a pivot line ("if she
   lives only to 75, the early button wins"), and the promise stated by ~0:38 ("By the end of this video...").
2. The topic competitors prove works best for small channels (retirement / Social Security; the 62-vs-70 outlier is
   191x) on an evergreen search phrase ("social security at 62"), with a "Do the Math First" title shape our titles
   have never used; subscribe ask only at the end (rule 0e: 96% of the script), "you/your" on most lines.
3. A new look: `paper` (Paper & Marker family) instead of ep15's newsroom desk, with new devices: Three Doors (the
   hallway of claiming ages), a Board-Game Race (pawns race on cumulative dollars; flags at each break-even), a
   Reduction Machine (60 month-squares filling at 5/9% and 5/12%), Coins as Data (lifetime totals as coin stacks),
   and Penny as the recurring corner anchor. Written from a blank outline; originality.py must PASS.

    python3 channel/ep16_social_security.py [--check] [--plan] [--stills] [--only 3,5]

CREATIVE BRIEF
<inputs>    channel/data/ep16_numbers.json from channel/fetch_ep16.py: 20 CFR 404.409 / 404.410 / 404.313 / 404.430 /
            404.412 via the official eCFR API, and SSA's "Cost-of-Living Increase and Other Determinations for 2027"
            notice (Federal Register, Oct 26 2026: COLA 3.6%, earnings-test exempt amount $2,130 a month). ssa.gov
            itself returned 403 to this machine, so SSA's average retired-worker benefit is MISSING and left out.
<direction> Family: Paper & Marker on the `paper` look (warm notebook paper, ink text). Hero object: three doors on
            one hallway, each with its age plaque and monthly check (62 coral, 67 blue, 70 green). Governing rule:
            the three door colors mean the same ages in every scene, and after chapter 1 a three-chip door HUD sits
            top-left. Penny (gold coin mascot) lives in the top-right corner and reacts. Fonts: Bebas Neue (ages, big
            numbers), Nunito (labels). Palette: paper #FAF6EC/#ECE4D2, ink #222430, coral #D43E38 (62), blue
            #2264D2 (67), green #109260 (70), Penny gold #CC8000 (hero only).
            BANNED: purple/neon tech gradients, rockets, lens flares, particle spam, constant shake, plain
            crossfades, bouncy UI easing, fake HUD numbers, text over text, holds > 1 s without motion, made-up
            numbers (the example people are made up; every rule and amount is computed), real people, logos, clip-art.
<structure> 0:00 cold open: cake 62 -> clock 9:40 -> Dayton pin -> laptop button -> three doors $1,400/$2,000/$2,480
            -> age-90 bars (+$124,800) -> age-75 flip (62 wins by $69,600) -> promise | Three doors, one hallway |
            The 30% cut (month machine) | 8% a year for waiting (coin columns) | The break-even race (board game) |
            Same finish line (any benefit size; 2027 COLA 3.6%) | Scoreboard at 75 / 85 / 90 | The trap if you still
            work (earnings test) | Three people, three doors | 4 questions | Recap + comment question + subscribe
<build>     PIL scenes via engine.build (STYLE=paper); critically damped springs; count-ups settle hard; Penny corner
            anchor; pencil-boil underline stepped 8x/s; build dir on disk (channel/build/ep16), not /dev/shm.
<gotchas>   caption band starts ~620: keep everything above y=600. Break-even ages are in today's dollars (COLA
            raises all three doors by the same percent); no interest, taxes or spousal rules in the race.
            "Not an average" said out loud for the $2,000 example. Every number asserted in check_numbers.
<start>     --plan (narration, real timings) -> --stills contact sheet -> harsh critique -> fix 3 worst -> render
"""
import json
import math
import os
import sys

os.environ.setdefault('STYLE', 'paper')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wk2_art import *  # noqa: E402,F401,F403
from engine import build, narrate, compose  # noqa: E402

TITLE = "Claim Social Security at 62? Do the Math First"
SLUG = 'ep16_social_security'
OUT = os.path.join(HERE, 'out')
BUILD = os.environ.get('EP_BUILD', os.path.join(HERE, 'build', SLUG))

# ------------------------------------------------------------------ data --
D = json.load(open(os.path.join(HERE, 'data', 'ep16_numbers.json')))
R = D['rules']
PCT = {int(k): v for k, v in R['pct_of_pia'].items()}
FRA, EARLY, LATE = R['fra_born_1960_plus'], R['earliest_age'], R['latest_credit_age']
RED, DRC = R['reduction_at_62_pct'], R['drc_per_year_pct']
COLA = R['cola_2027_pct']
RET_M, RET_Y = R['earnings_test_2027_monthly'], R['earnings_test_2027_annual']
PIA = D['example']['pia_at_67']
BEN = {int(k): v for k, v in D['example']['monthly'].items()}
B62, B67, B70 = BEN[62], BEN[67], BEN[70]
BE = D['example']['breakeven_age']
BE67, BE70, BE6270 = BE['62v67'], BE['67v70'], BE['62v70']
TOT = {int(a): {int(s): v for s, v in d.items()} for a, d in D['example']['totals_by_age'].items()}
EARLY_MONTHS = (FRA - EARLY) * 12
CUT1, CUT2 = 36 * 5 / 9, (EARLY_MONTHS - 36) * 5 / 12          # 20% + 10%
HEAD67 = B62 * EARLY_MONTHS                                      # 62-claimer's head start by 67
GAP67 = B67 - B62
SKIP70 = B67 * (LATE - FRA) * 12                                 # checks skipped by waiting 67 -> 70
GAP70 = B70 - B67
HEAD6270 = B62 * (LATE - EARLY) * 12
GAP6270 = B70 - B62
WIN90 = TOT[90][70] - TOT[90][62]
WIN75 = TOT[75][62] - TOT[75][70]
# Marcus (made up): claims at 62 in 2027 and keeps working
M_PAY = 45560
M_OVER = M_PAY - RET_Y
M_HELD = M_OVER / 2
M_YEAR = B62 * 12


def ym(age):
    y = int(age + 1e-9)
    return y, round((age - y) * 12)


def age_words(age):
    y, m = ym(age)
    return f'{y}' if m == 0 else (f'{y} and a half' if m == 6 else f'{y} and {m} months')


def money(v):
    return f'${v:,.0f}'


# ------------------------------------------------------------ palette --
C62, C67, C70 = CORAL, SKY, MINT
DOORC = {62: C62, 67: C67, 70: C70}
PAPER_CARD = (255, 253, 246)
LINE = (60, 58, 70)
SOFT = (118, 114, 104)
NUM = 'BebasNeue'
LAB = 'Nunito'
SRC_CFR = 'SSA rules, 20 CFR 404.409/404.410/404.313 (eCFR)'


# ------------------------------------------------------------ helpers --
def spring(u, w=16.0):
    """0 -> 1 with no overshoot (critically damped)."""
    if u <= 0:
        return 0.0
    return 1 - (1 + w * u) * math.exp(-w * u)


def at(x, i, f=0.0):
    """Time of fraction f through line i (1e9 if the scene has no such line)."""
    L, E = x.L, x.E
    if i >= len(L):
        return 1e9
    return L[i] + f * (E[i] - L[i])


def show(c, x, y, text, size, col, t, t0, weight=900, family=LAB, anchor='mm', w=14):
    """Text rises 22 px through a mask line on a spring."""
    k = spring(t - t0, w)
    if k <= 0:
        return 0
    c.text(x, y + 22 * (1 - k), text, size, col, weight, anchor, a=k, family=family, shadow=False)
    return k


def pill(c, x, y, text, col, k, size=20, fg=(255, 255, 255)):
    if k <= 0:
        return
    s = 0.8 + 0.2 * clamp(k)
    f = font(int(size * s), 900, LAB, 1)
    w = f.getlength(text) + 30
    c.rrect(x - w / 2, y - size * 0.95 * s, x + w / 2, y + size * 0.95 * s, size * s, col, a=clamp(k))
    c.text(x, y, text, int(size * s), fg, 900, a=clamp(k), family=LAB, shadow=False)


def boil(t):
    """Pencil boil: wobble phase stepped 8 times a second."""
    return int(t * 8) % 4


def underline(c, x0, x1, y, t, k, col=GOLD, width=5):
    if k <= 0:
        return
    ph = boil(t)
    pts = []
    n = 14
    xe = lerp(x0, x1, clamp(k))
    for i in range(n + 1):
        xx = lerp(x0, xe, i / n)
        pts.append((xx, y + 2.2 * math.sin(i * 1.7 + ph * 1.3)))
    c.line(pts, col, width)


def title(c, t, text, y=56):
    k = spring(t - 0.05, 12)
    f = font(34, 900, NUM, 1)
    w = f.getlength(text)
    c.text(640, y + 10 * (1 - k), text, 34, WHITE, 400, a=k, family=NUM, shadow=False)
    underline(c, 640 - w / 2, 640 + w / 2, y + 24, t, clamp((t - 0.25) / 0.5), GOLD, 4)


def card(c, x0, y0, x1, y1, k=1.0, edge=LINE, fill=PAPER_CARD, width=3, r=18):
    """Paper card with an ink outline and a hard offset shadow (no blur)."""
    if k <= 0:
        return
    c.rrect(x0 + 6, y0 + 7, x1 + 6, y1 + 7, r, (40, 36, 30, 40), a=k)
    c.rrect(x0, y0, x1, y1, r, fill, edge, width, a=k)


def penny_corner(c, t, mood='happy', look=(-0.6, 0.3), x=1212, y=92, r=30, wave=False, enter=0.2):
    k = spring(t - enter, 12)
    if k <= 0:
        return
    penny(c, x, y + 50 * (1 - k), r, t, mood, look=look, a=k, wave=wave)


def door(c, x, base, age, amount, col, k, open_k=0.0, glow=0.0, w=150, h=250, sub=None, a=1.0, t=0.0):
    """A door on the hallway floor: frame, panel (swings open by narrowing), age plaque, monthly check below."""
    if k <= 0:
        return
    a = a * clamp(k)
    yy = base + 30 * (1 - clamp(k))
    x0, x1, y0 = x - w / 2, x + w / 2, yy - h
    if glow > 0:
        for i in range(3):
            c.rrect(x0 - 10 - 8 * i, y0 - 10 - 8 * i, x1 + 10 + 8 * i, yy + 4, 16, None,
                    mix(col, (255, 255, 255), 0.4), 3, a=a * glow * (0.5 - 0.15 * i))
    c.rrect(x0 - 10, y0 - 10, x1 + 10, yy + 6, 10, mix(col, (40, 30, 20), 0.35), a=a)
    c.rrect(x0, y0, x1, yy, 6, (255, 248, 222) if open_k > 0 else mix(col, (255, 255, 255), 0.1), a=a)
    if open_k > 0:  # light and coins behind the opening door
        c.rrect(x0 + 6, y0 + 6, x1 - 6, yy, 4, mix((255, 236, 170), col, 0.12), a=a * clamp(open_k * 1.5))
        for i in range(5):
            cy = yy - 18 - i * 15
            c.ellipse(x, cy, 26, 9, GOLD, GOLD_D if STYLE != 'paper' else (150, 92, 0), 2, a=a * clamp(open_k * 2 - i * 0.15))
    pw = w * (1 - 0.82 * ease(open_k))
    c.rrect(x0, y0, x0 + pw, yy, 6, col, mix(col, (20, 20, 30), 0.3), 3, a=a)
    if pw > 30:
        c.rrect(x0 + pw * 0.15, y0 + 22, x0 + pw * 0.85, y0 + h * 0.42, 6, None, mix(col, (255, 255, 255), 0.35), 3, a=a)
        c.rrect(x0 + pw * 0.15, y0 + h * 0.5, x0 + pw * 0.85, yy - 20, 6, None, mix(col, (255, 255, 255), 0.35), 3, a=a)
        c.circle(x0 + pw * 0.82, yy - h * 0.46, 7, GOLD, a=a)
    # age plaque
    c.rrect(x - 46, y0 - 58, x + 46, y0 - 12, 10, PAPER_CARD, col, 4, a=a)
    c.text(x, y0 - 34, str(age), 44, col, 400, a=a, family=NUM, shadow=False)
    if amount is not None:
        c.text(x, yy + 36, amount, 40, WHITE, 400, a=a, family=NUM, shadow=False)
    if sub:
        c.text(x, yy + 66, sub, 17, SOFT, 900, a=a, family=LAB, shadow=False)


def door_hud(c, t, ages=(62, 67, 70), hi=None):
    """Persistent anchor after chapter 1: three door chips top-left."""
    a = fade(t, 0.1)
    for i, ag in enumerate(ages):
        x = 26 + i * 112
        col = DOORC[ag]
        on = hi == ag
        c.rrect(x, 16, x + 104, 54, 10, col if on else PAPER_CARD, col, 3, a=a)
        c.text(x + 26, 35, str(ag), 24, (255, 255, 255) if on else col, 400, a=a, family=NUM, shadow=False)
        c.text(x + 92, 35, money(BEN[ag]), 18, (255, 255, 255) if on else WHITE, 900, anchor='rm', a=a, family=LAB,
               shadow=False)


def coin_column(c, x, base, height, col, k, label=None, w=56):
    """A stack of coins `height` px tall (drawn as coin edges), rising with k."""
    if k <= 0:
        return
    h = height * clamp(k)
    n = max(1, int(h / 12))
    for i in range(n):
        y = base - i * 12
        c.ellipse(x, y, w / 2, 8, mix(GOLD, col, 0.55), mix(col, (20, 20, 30), 0.4), 2)
    c.ellipse(x, base - n * 12, w / 2, 9, mix(mix(GOLD, col, 0.55), (255, 255, 255), 0.3), mix(col, (20, 20, 30), 0.4), 2)
    if label:
        c.text(x, base - n * 12 - 30, label, 24, col, 400, family=NUM, shadow=False, a=clamp(k * 2))


def count(v0, v1, t, t0, dur=1.2):
    return lerp(v0, v1, ease(clamp((t - t0) / dur)))


def figure(c, x, y, s, col, t=0.0, phase=0.0, mood='happy', a=1.0):
    """Round character with a light skin-tone head (engine.person() uses the ink color on paper); (x, y) = feet."""
    bob = math.sin(t * 2 + phase) * 2 * s
    edge = mix(col, (20, 20, 30), 0.35)
    c.rrect(x - 30 * s, y - 70 * s + bob, x + 30 * s, y, 26 * s, col, edge, 3 * s, a)
    c.circle(x, y - 98 * s + bob, 30 * s, (255, 226, 196), edge, 3 * s, a)
    face(c, x, y - 98 * s + bob, 30 * s, mood, (0, 0), a, t, phase)


def pawn(c, x, y, col, k=1.0, label=None, bob=0.0):
    if k <= 0:
        return
    y = y - bob
    c.ellipse(x, y + 24, 26, 8, (40, 36, 30, 50), a=k)
    c.poly([(x - 22, y + 22), (x + 22, y + 22), (x + 9, y - 10), (x - 9, y - 10)], col, mix(col, (20, 20, 30), 0.35), 2, a=k)
    c.circle(x, y - 22, 17, col, mix(col, (20, 20, 30), 0.35), 2, a=k)
    if label:
        c.text(x, y - 22, label, 17, (255, 255, 255), 900, a=k, family=LAB, shadow=False)


# ------------------------------------------------------------------ scenes --
def s_hook(c, x):
    t = x.t
    E1 = at(x, 1)
    # beat 1: the birthday cake slams in (0.15 s), candles flicker, name label
    if t < E1 - 0.2:
        k = spring(t - 0.12, 16)
        sq = 1 + 0.12 * math.exp(-(t - 0.12) * 9) if t > 0.12 else 1
        cx, cy = 640, 400
        c.rrect(cx - 200 * sq, cy - 60 / sq, cx + 200 * sq, cy + 80, 20, (250, 214, 226), (200, 120, 140), 4, a=k)
        c.rrect(cx - 200 * sq, cy - 60 / sq, cx + 200 * sq, cy - 20, 20, (255, 250, 252), (200, 120, 140), 3, a=k)
        c.text(cx, cy + 30, 'HAPPY BIRTHDAY, LINDA', 28, (170, 70, 100), 900, a=k, family=LAB, shadow=False)
        for i, dgt in enumerate('62'):
            xx = cx - 70 + 140 * i
            c.text(xx, cy - 150, dgt, 150, C62, 400, a=k, family=NUM, shadow=False)
            fl = 0.8 + 0.2 * math.sin(t * 13 + i * 2)
            c.ellipse(xx, cy - 240, 10 * fl, 18 * fl, GOLD, a=k)
        if len(x.L) > 1 and t > at(x, 1, 0.0):
            pass
        pill(c, 640, 560, 'LINDA ORTIZ, AGE 62 (MADE UP)', LINE, spring(t - 1.3, 14), 20)
    # beat 2 (line 1): clock 9:40 -> Dayton pin -> laptop button
    if len(x.L) > 1 and at(x, 1) - 0.2 <= t < at(x, 2) - 0.2:
        t1 = at(x, 1)
        k = spring(t - t1, 14)
        # clock
        cx, cy = 300, 300
        c.circle(cx, cy + 20 * (1 - k), 110, PAPER_CARD, LINE, 5, a=k)
        for h in range(12):
            an = h / 12 * 2 * math.pi
            c.line([(cx + 92 * math.sin(an), cy - 92 * math.cos(an)), (cx + 100 * math.sin(an), cy - 100 * math.cos(an))],
                   LINE, 3, a=k)
        sp = spring(t - t1 - 0.3, 10)
        ah = math.radians((9 + 40 / 60) * 30) * sp
        am = math.radians(40 * 6) * sp
        c.line([(cx, cy), (cx + 55 * math.sin(ah), cy - 55 * math.cos(ah))], LINE, 7, a=k)
        c.line([(cx, cy), (cx + 85 * math.sin(am), cy - 85 * math.cos(am))], C67, 5, a=k)
        c.circle(cx, cy, 8, LINE, a=k)
        show(c, cx, cy + 150, '9:40 A.M., TUESDAY', 32, WHITE, t, t1 + 0.6, 400, NUM)
        # Dayton pin
        kp = spring(t - at(x, 1, 0.3), 14)
        if kp > 0:
            c.icon('map-pin', 640, 250 - 30 * (1 - kp), 90, C62, a=kp)
            show(c, 640, 330, 'DAYTON, OHIO', 32, WHITE, t, at(x, 1, 0.3) + 0.2, 400, NUM)
        # laptop + button
        kl = spring(t - at(x, 1, 0.6), 14)
        if kl > 0:
            lx, ly = 980, 300
            c.rrect(lx - 170, ly - 120 + 20 * (1 - kl), lx + 170, ly + 90, 14, LINE, a=kl)
            c.rrect(lx - 155, ly - 105 + 20 * (1 - kl), lx + 155, ly + 75, 8, PAPER_CARD, a=kl)
            c.rrect(lx - 210, ly + 90, lx + 210, ly + 110, 8, (120, 116, 110), a=kl)
            g = 0.5 + 0.5 * math.sin(t * 5)
            c.rrect(lx - 120, ly - 30, lx + 120, ly + 30, 14, C67, mix(C67, (255, 255, 255), g * 0.6), 3, a=kl)
            c.text(lx, ly, 'START MY BENEFITS', 20, (255, 255, 255), 900, a=kl, family=LAB, shadow=False)
            cur = spring(t - at(x, 1, 0.8), 10)
            c.icon('mouse-pointer-click', lerp(lx + 150, lx + 40, cur), lerp(ly + 90, ly + 18, cur), 40, LINE, a=kl)
    # beat 3 (line 2): three doors with their checks
    if len(x.L) > 2 and at(x, 2) - 0.2 <= t < at(x, 3) - 0.2:
        for i, (ag, f) in enumerate(((62, 0.0), (67, 0.4), (70, 0.75))):
            k = spring(t - at(x, 2, f) + (0.2 if f == 0 else 0), 14)
            amt = count(0, BEN[ag], t, at(x, 2, f) + 0.1, 0.9)
            door(c, 300 + 340 * i, 470, ag, money(amt), DOORC[ag], k, open_k=0.5 * spring(t - at(x, 2, f) - 0.5, 8),
                 sub='A MONTH', w=140, h=230, t=t)
    # beat 4 (line 3): by age 90, waiting wins by $124,800
    if len(x.L) > 3 and at(x, 3) - 0.2 <= t < at(x, 4) - 0.2:
        bars_at(c, t, x, 3, 90)
    # beat 5 (line 4): the flip at 75
    if len(x.L) > 4 and at(x, 4) - 0.2 <= t < at(x, 5) - 0.2:
        bars_at(c, t, x, 4, 75)
    # beat 6 (line 5): the promise
    if len(x.L) > 5 and t >= at(x, 5) - 0.2:
        t5 = at(x, 5)
        show(c, 640, 110, 'BY THE END, YOU\'LL KNOW', 54, WHITE, t, t5 + 0.1, 400, NUM)
        underline(c, 420, 860, 146, t, clamp((t - t5 - 0.5) / 0.6), GOLD, 5)
        items = [('door-open', 'the rule behind the three checks', 62), ('flag', 'the age where waiting starts to pay', 67),
                 ('circle-help', 'four questions for your own answer', 70)]
        for i, (ic, it, ag) in enumerate(items):
            k = spring(t - at(x, 5, 0.2 + 0.18 * i), 14)
            if k <= 0:
                continue
            y = 240 + i * 105
            card(270 and c, 270, y - 40 + 20 * (1 - k), 1010, y + 40 + 20 * (1 - k), k, DOORC[ag])
            c.icon(ic, 322, y + 20 * (1 - k), 40, DOORC[ag], a=k)
            c.text(370, y + 20 * (1 - k), it, 32, WHITE, 900, anchor='lm', a=k, family=LAB, shadow=False)
    penny_corner(c, t, 'shocked' if (len(x.L) > 3 and at(x, 3) < t < at(x, 5)) else 'happy', enter=0.6)
    if t > at(x, 2):
        source(c, t, SRC_CFR + '; Linda is made up')


def bars_at(c, t, x, li, age):
    """Lifetime checks by a given age, one bar per door (drawn on lines 3 and 4 of the hook)."""
    t0 = at(x, li)
    show(c, 640, 100, f'TOTAL CHECKS BY AGE {age}', 52, WHITE, t, t0, 400, NUM)
    vmax = TOT[90][70]
    base, top = 530, 250
    for i, ag in enumerate((62, 67, 70)):
        k = clamp((t - t0 - 0.3 - 0.35 * i) / 1.2)
        if k <= 0:
            continue
        v = TOT[age][ag] * ease(k)
        bx = 380 + 260 * i
        hh = (base - top) * v / vmax
        c.rrect(bx - 70, base - hh, bx + 70, base, 10, DOORC[ag], mix(DOORC[ag], (20, 20, 30), 0.3), 3)
        c.text(bx, base - hh - 30, money(v), 34, DOORC[ag], 400, family=NUM, shadow=False)
        c.text(bx, base + 30, f'CLAIM AT {ag}', 22, WHITE, 900, family=LAB, shadow=False)
    c.line([(270, base), (1010, base)], LINE, 3)
    win, txt = (70, f'+{money(WIN90)} FOR WAITING') if age == 90 else (62, f'+{money(WIN75)} FOR GOING EARLY')
    k = pop(t, at(x, li, 0.6))
    if k > 0:
        bx = 380 + 260 * (0 if win == 62 else 2)
        pill(c, 640, 160, txt, DOORC[win], k, 24)
        c.icon('crown', bx, base - (base - top) * TOT[age][win] / vmax - 78, 40, GOLD, a=clamp(k))


def s_doors(c, x):
    t = x.t
    title(c, t, 'THREE DOORS, ONE HALLWAY')
    # the age ruler
    x0, x1, ry = 170, 1110, 560

    def X(a):
        return x0 + (x1 - x0) * (a - 62) / 9
    k = clamp((t - 0.3) / 1.2)
    c.line([(x0, ry), (lerp(x0, x1, k), ry)], LINE, 4)
    for ag in range(62, 72):
        kk = clamp((t - 0.3 - (ag - 62) * 0.12) / 0.3)
        if kk > 0:
            c.line([(X(ag), ry - 8), (X(ag), ry + 8)], LINE, 3, a=kk)
            c.text(X(ag), ry + 28, str(ag), 22, SOFT, 400, a=kk, family=NUM, shadow=False)
    pill(c, 640, 120, 'BORN IN 1960 OR LATER', LINE, spring(t - at(x, 0, 0.1), 14), 20)
    # 67 door first: full retirement age
    k67 = spring(t - at(x, 0, 0.35), 12)
    door(c, X(67), ry - 110, 67, '100%', C67, k67, glow=0.6 * clamp((t - at(x, 1)) / 0.5) if t < at(x, 2) else 0,
         w=130, h=200, t=t)
    if t > at(x, 0, 0.7):
        pill(c, X(67), 172, 'FULL RETIREMENT AGE', C67, pop(t, at(x, 0, 0.7)), 18)
    if at(x, 0, 0.95) < t < at(x, 1, 0.2):
        pill(c, X(67) + 170, 300, 'AGE 67', C67, pop(t, at(x, 0, 0.95)), 18)
    if at(x, 1, 0.45) < t < at(x, 2):
        pill(c, 350, 225, 'PRIMARY INSURANCE AMOUNT', GOLD, pop(t, at(x, 1, 0.45)), 16)
    if at(x, 1, 0.2) < t < at(x, 2):
        pill(c, X(67) + 170, 300, 'YOU GET 100%', C67, pop(t, at(x, 1, 0.2)), 18)
    if at(x, 1, 0.75) < t < at(x, 2):
        pill(c, X(67) - 170, 300, 'BASE CHECK', GOLD, pop(t, at(x, 1, 0.75)), 18)
    # 62: the earliest door; 70: the last one that grows
    k62 = spring(t - at(x, 2, 0.05), 12)
    door(c, X(62), ry - 110, 62, 'EARLIEST', C62, k62, w=130, h=200, t=t)
    if t > at(x, 2, 0.45):
        kk = clamp((t - at(x, 2, 0.45)) / 1.4)
        c.line([(X(67) + 80, 300), (lerp(X(67) + 80, X(70) - 80, ease(kk)), 300)], C70, 6)
        if kk >= 1:
            c.poly([(X(70) - 80, 288), (X(70) - 60, 300), (X(70) - 80, 312)], C70)
        c.text((X(67) + X(70)) / 2, 332, 'bigger', 20, C70, 900, a=kk, family=LAB, shadow=False)
        c.text((X(67) + X(70)) / 2, 356, 'every month', 20, C70, 900, a=kk, family=LAB, shadow=False)
    k70 = spring(t - at(x, 2, 0.6), 12)
    door(c, X(70), ry - 110, 70, 'LAST RAISE', C70, k70, w=130, h=200, t=t)
    if t > at(x, 3):
        kk = spring(t - at(x, 3, 0.2), 12)
        c.rrect(X(71) - 10, 300, X(71) + 70, ry - 110, 6, (200, 196, 186), a=kk)
        c.text(X(71) + 30, 280, '71+', 26, SOFT, 400, a=kk, family=NUM, shadow=False)
        c.text(X(71) + 30, 380, '+0', 34, SOFT, 400, a=kk, family=NUM, shadow=False)
    if t > at(x, 4):
        kk = spring(t - at(x, 4, 0.1), 14)
        c.rrect(0, 90, W, H, 0, (250, 246, 236, int(225 * fade(t, at(x, 4), 0.3))))
        card(c, 360, 200, 920, 330, kk, GOLD)
        c.text(640, 240, "LINDA'S CHECK AT 67", 22, SOFT, 900, a=kk, family=LAB, shadow=False)
        c.text(640, 292, money(count(0, PIA, t, at(x, 4, 0.15), 1.0)) + ' A MONTH', 54, GOLD, 400, a=kk, family=NUM,
               shadow=False)
        pill(c, 640, 362, 'MADE-UP ROUND NUMBER, NOT AN AVERAGE', LINE, pop(t, at(x, 4, 0.5)), 17)
    penny_corner(c, t, 'happy')
    source(c, t, '20 CFR 404.409 and 404.313 (eCFR)')


def s_cut(c, x):
    t = x.t
    door_hud(c, t, hi=62)
    title(c, t, 'THE 30% CUT, MONTH BY MONTH')
    # 60 month-squares: 5 rows x 12
    gx, gy, s = 150, 150, 38
    filled = 0
    if t > at(x, 0, 0.3):
        filled = int(clamp((t - at(x, 0, 0.3)) / 2.0) * EARLY_MONTHS) if t < at(x, 1) else EARLY_MONTHS
    c.text(gx + 6 * s, gy - 20, f'{EARLY_MONTHS} MONTHS EARLY (62 TO 67)', 22, WHITE, 400, family=NUM, shadow=False,
           a=fade(t, at(x, 0, 0.2)))
    for i in range(EARLY_MONTHS):
        r, col_ = divmod(i, 12)
        x0, y0 = gx + col_ * s, gy + r * s
        first = i < 36
        lit = (first and t > at(x, 1, 0.15) + i * 0.03) or (not first and t > at(x, 2, 0.15) + (i - 36) * 0.04)
        fill = (mix(C62, (255, 255, 255), 0.55) if first else mix(C62, (255, 255, 255), 0.2)) if lit else PAPER_CARD
        if i < filled:
            c.rrect(x0 + 3, y0 + 3, x0 + s - 3, y0 + s - 3, 6, fill, LINE, 2)
    if t > at(x, 1, 0.1):
        k = pop(t, at(x, 1, 0.1))
        pill(c, gx + 6 * s, gy + 5 * s + 30, 'FIRST 36: 5/9 OF 1% EACH', mix(C62, (255, 255, 255), 0.0), k, 18)
    if t > at(x, 2, 0.1):
        pill(c, gx + 6 * s, gy + 5 * s + 76, 'NEXT 24: 5/12 OF 1% EACH', mix(C62, (20, 20, 30), 0.3), pop(t, at(x, 2, 0.1)), 18)
    # the percent meter on the right
    pct = 0.0
    if t > at(x, 1, 0.15):
        pct = count(0, CUT1, t, at(x, 1, 0.15), 36 * 0.03)
    if t > at(x, 2, 0.15):
        pct = CUT1 + count(0, CUT2, t, at(x, 2, 0.15), 24 * 0.04)
    k = spring(t - at(x, 0, 0.5), 12)
    card(c, 700, 140, 1120, 360, k, C62)
    c.text(910, 180, 'TAKEN OFF', 24, SOFT, 900, a=k, family=LAB, shadow=False)
    c.text(910, 270, f'{pct:.0f}%', 130, C62, 400, a=k, family=NUM, shadow=False)
    # line 3: $2,000 becomes $1,400
    if t > at(x, 3):
        kk = spring(t - at(x, 3, 0.1), 12)
        v = count(PIA, B62, t, at(x, 3, 0.3), 1.2)
        card(c, 700, 380, 1120, 560, kk, LINE)
        c.text(910, 420, 'LINDA AT 62', 22, SOFT, 900, a=kk, family=LAB, shadow=False)
        c.text(910, 490, money(v), 80, C62 if v < PIA - 1 else WHITE, 400, a=kk, family=NUM, shadow=False)
        if t > at(x, 3, 0.6):
            c.line([(820, 535), (1000, 535)], C62, 3, a=fade(t, at(x, 3, 0.6)))
    # line 4: the ladder of ages 62..66 replaces the grid
    if t > at(x, 4):
        kk = fade(t, at(x, 4), 0.3)
        c.rrect(120, 110, 680, 590, 0, BG1, a=kk)
        for i, ag in enumerate((62, 63, 64, 65, 66)):
            ki = spring(t - at(x, 4, 0.05 + 0.13 * i), 14)
            y = 160 + i * 82
            w = 440 * PCT[ag] / 100 * ki
            c.text(150, y, str(ag), 40, C62, 400, a=ki, family=NUM, shadow=False)
            c.rrect(200, y - 24, 200 + w, y + 24, 10, mix(C62, (255, 255, 255), 0.45 - 0.08 * i), a=ki)
            c.text(210 + w, y, f'{PCT[ag]:.0f}%', 28, WHITE, 400, anchor='lm', a=ki, family=NUM, shadow=False)
    if at(x, 4, 0.72) < t < at(x, 5):
        pill(c, 400, 585, 'COUNTED MONTH BY MONTH', LINE, pop(t, at(x, 4, 0.72)), 17)
    if t > at(x, 5):
        pill(c, 910, 595 - 10, 'THE SMALLER CHECK STAYS SMALLER, FOR LIFE', LINE, pop(t, at(x, 5, 0.2)), 17)
    penny_corner(c, t, 'shocked' if at(x, 3) < t < at(x, 4) else 'happy')
    source(c, t, '20 CFR 404.410 (eCFR); $2,000 is a made-up example')


def s_credit(c, x):
    t = x.t
    door_hud(c, t, hi=70)
    title(c, t, 'WAIT PAST 67: +8% A YEAR')
    base = 500
    ages = (67, 68, 69, 70)
    for i, ag in enumerate(ages):
        t0 = at(x, 0, 0.4) if i == 0 else at(x, 1, 0.1 + 0.25 * (i - 1))
        k = clamp((t - t0) / 0.9)
        xx = 230 + 190 * i
        h = 260 * PCT[ag] / 124
        coin_column(c, xx, base, h, C70 if ag > 67 else C67, k, f'{PCT[ag]:.0f}%')
        c.text(xx, base + 34, str(ag), 30, C70 if ag > 67 else C67, 400, a=clamp(k * 2), family=NUM, shadow=False)
        if ag > 67 and k > 0:
            pill(c, xx - 95, base - 60, '+8%', C70, pop(t, t0 + 0.3), 16)
    # monthly ticks: 2/3 of 1% each month
    if at(x, 1) < t < at(x, 3, 0.55):
        kk = pop(t, at(x, 1, 0.0))
        pill(c, 420, 140, '+2/3 OF 1% EVERY MONTH YOU WAIT', C70, kk, 18)
    # $2,480 card
    if t > at(x, 2):
        kk = spring(t - at(x, 2, 0.1), 12)
        card(c, 860, 160, 1180, 360, kk, C70)
        c.text(1020, 200, 'LINDA AT 70', 22, SOFT, 900, a=kk, family=LAB, shadow=False)
        c.text(1020, 280, money(count(PIA, B70, t, at(x, 2, 0.3), 1.2)), 84, C70, 400, a=kk, family=NUM, shadow=False)
        c.text(1020, 335, f'{PCT[70]:.0f}% of her $2,000', 20, WHITE, 900, a=kk, family=LAB, shadow=False)
    if at(x, 2, 0.7) < t:
        pill(c, 1020, 380, f'+{money(GAP70)} A MONTH VS 67', C70, pop(t, at(x, 2, 0.7)), 16) if t < at(x, 4) else None
    if at(x, 3, 0.6) < t < at(x, 4):
        pill(c, 640, 140, 'NO PRIZE FOR WAITING PAST 70', SOFT, pop(t, at(x, 3, 0.6)), 17)
    if t > at(x, 4, 0.6):
        pill(c, 640, 140, 'NOT A STOCK PICK: A RULE', LINE, pop(t, at(x, 4, 0.6)), 17)
    if t > at(x, 3):
        kk = spring(t - at(x, 3, 0.1), 12)
        xx = 230 + 190 * 4
        c.rrect(xx - 30, base - 60, xx + 30, base, 8, (200, 196, 186), a=kk)
        c.text(xx, base + 34, '71', 30, SOFT, 400, a=kk, family=NUM, shadow=False)
        c.text(xx, base - 90, '+0%', 34, SOFT, 400, a=kk, family=NUM, shadow=False)
    if t > at(x, 4):
        kk = spring(t - at(x, 4, 0.1), 12)
        card(c, 860, 390, 1180, 560, kk, LINE)
        c.icon('badge-check', 910, 445, 44, C70, a=kk)
        c.text(940, 445, 'written in', 22, WHITE, 900, anchor='lm', a=kk, family=LAB, shadow=False)
        c.text(940, 480, 'federal rules', 22, WHITE, 900, anchor='lm', a=kk, family=LAB, shadow=False)
        c.text(1020, 528, '20 CFR 404.313', 20, SOFT, 900, a=kk, family=LAB, shadow=False)
    penny_corner(c, t, 'shocked' if at(x, 2) < t < at(x, 3) else 'happy')
    source(c, t, '20 CFR 404.313 (eCFR); $2,000 is a made-up example')


RACE_MAX = 460000


def race_age(t, x):
    """The race clock: age as a function of time (piecewise per line)."""
    segs = [(0, 62, 67), (1, 67, 71), (2, 71, BE67), (3, BE67, BE70), (4, BE70, BE70)]
    age = 62
    for li, a0, a1 in segs:
        if t >= at(x, li, 0.05):
            age = lerp(a0, a1, ease(clamp((t - at(x, li, 0.05)) / max(0.5, (at(x, li) and (x.E[li] - x.L[li]) * 0.85)))))
    return age


def lifetime(start, age):
    return BEN[start] * max(0.0, (age - start) * 12)


def s_race(c, x):
    t = x.t
    door_hud(c, t)
    title(c, t, 'THE BREAK-EVEN RACE')
    age = race_age(t, x)
    x0, x1 = 230, 1110

    def X(v):
        return x0 + (x1 - x0) * v / RACE_MAX
    # board: three lanes of squares (every $50,000)
    for li, ag in enumerate((62, 67, 70)):
        y = 230 + li * 110
        k = spring(t - 0.3 - 0.2 * li, 14)
        for j in range(int(RACE_MAX / 50000) + 1):
            xx = X(j * 50000)
            c.rrect(xx - 4, y - 26, xx + (X(50000) - X(0)) - 4, y + 26, 8,
                    mix(DOORC[ag], (255, 255, 255), 0.8 if j % 2 else 0.88), a=k)
        c.text(x0 - 30, y, f'CLAIM {ag}', 22, DOORC[ag], 400, anchor='rm', a=k, family=NUM, shadow=False)
        v = lifetime(ag, age)
        started = age >= ag
        pawn(c, X(v), y - 8, DOORC[ag], k, str(ag), bob=6 * abs(math.sin(t * 6)) if started and age < BE70 else 0)
        c.text(X(v), y + 44, money(v), 20, DOORC[ag], 900, a=k * (1 if started else 0.4), family=LAB, shadow=False)
    for j in range(0, RACE_MAX + 1, 100000):
        c.text(X(j), 570, money(j), 15, SOFT, 900, a=fade(t, 0.6), family=LAB, shadow=False)
    # age clock
    y_, m_ = ym(age)
    card(c, 560, 98, 720, 160, 1.0, LINE)
    c.text(640, 129, f'AGE {y_}' + (f' + {m_} MO' if m_ else ''), 30, WHITE, 400, family=NUM, shadow=False)
    # flags at the catch-ups
    if age >= BE67 - 1e-6 and t > at(x, 2):
        k = pop(t, at(x, 2, 0.75))
        pill(c, X(lifetime(67, BE67)) + 40, 340 - 72, f'67 CATCHES 62 AT {age_words(BE67).upper()}', C67, k, 17)
    if t > at(x, 1):
        pill(c, 1000, 200 - 60, f'GAP CLOSES {money(GAP67)} A MONTH', C67, pop(t, at(x, 1, 0.4)), 16) if t < at(x, 2, 0.7) else None
    if t > at(x, 0, 0.5) and t < at(x, 1, 0.5):
        pill(c, 990, 140, f'HEAD START BY 67: {money(HEAD67)}', C62, pop(t, at(x, 0, 0.6)), 17)
    if age >= BE70 - 1e-6 and t > at(x, 3):
        k = pop(t, at(x, 3, 0.8))
        pill(c, X(lifetime(70, BE70)) - 60, 450 + 48, f'70 CATCHES 67 AT {age_words(BE70).upper()}', C70, k, 17)
    if t > at(x, 4):
        k = spring(t - at(x, 4, 0.1), 12)
        card(c, 250, 180, 1030, 520, k * 0.97, GOLD)
        rows = [(62, 67, BE67), (62, 70, BE6270), (67, 70, BE70)]
        c.text(640, 222, 'WAITING STARTS TO PAY AROUND...', 30, WHITE, 400, a=k, family=NUM, shadow=False)
        for i, (a_, b_, be) in enumerate(rows):
            kk = spring(t - at(x, 4, 0.15 + 0.2 * i), 14)
            y = 300 + i * 72
            c.text(300, y, f'{a_} VS {b_}', 34, DOORC[b_], 400, anchor='lm', a=kk, family=NUM, shadow=False)
            c.icon('flag', 610, y, 34, DOORC[b_], a=kk)
            c.text(650, y, f'AGE {age_words(be).upper()}', 34, WHITE, 400, anchor='lm', a=kk, family=NUM, shadow=False)
    penny_corner(c, t, 'shocked' if at(x, 2, 0.7) < t < at(x, 3) else 'happy', look=(-0.8, 0.5))
    source(c, t, 'Our arithmetic on 20 CFR 404.410/404.313; no COLA, interest or taxes; made-up $2,000 example')


def s_same(c, x):
    t = x.t
    door_hud(c, t)
    title(c, t, 'SAME FINISH LINE')
    # two mini races: a $1,000 and a $3,500 benefit at 67
    for i, p in enumerate((1000, 3500)):
        y = 200 + i * 170
        k = spring(t - at(x, 0, 0.1 + 0.35 * i), 12)
        card(c, 140, y - 60, 820, y + 70, k, LINE)
        b62, b67 = p * PCT[62] / 100, p
        c.text(170, y - 30, f'BENEFIT AT 67: {money(p)}', 26, WHITE, 400, anchor='lm', a=k, family=NUM, shadow=False)
        c.text(170, y + 8, f'62: {money(b62)}   67: {money(b67)}', 22, SOFT, 900, anchor='lm', a=k, family=LAB,
               shadow=False)
        be = 67 + b62 * EARLY_MONTHS / (b67 - b62) / 12
        assert abs(be - BE67) < 1e-9
        kk = pop(t, at(x, 0, 0.55 + 0.2 * i))
        pill(c, 680, y + 20, f'BREAK-EVEN {age_words(be).upper()}', C67, kk, 17)
        c.icon('flag', 680, y - 30, 30, C67, a=clamp(kk))
    if t > at(x, 1):
        pill(c, 480, 470, 'EVERY DOOR IS A FIXED % OF THE SAME CHECK', LINE, pop(t, at(x, 1, 0.3)), 18)
    # the 2027 COLA card
    if t > at(x, 2):
        k = spring(t - at(x, 2, 0.05), 12)
        card(c, 860, 120, 1180, 330, k, GOLD)
        c.text(1020, 160, '2027 RAISE (COLA)', 22, SOFT, 900, a=k, family=LAB, shadow=False)
        c.text(1020, 235, f'+{count(0, COLA, t, at(x, 2, 0.2), 1.0):.1f}%', 96, GOLD, 400, a=k, family=NUM, shadow=False)
        c.text(1020, 300, 'paid from January 2027', 20, WHITE, 900, a=k, family=LAB, shadow=False)
        if t < at(x, 3):
            pill(c, 1020, 380, 'COST-OF-LIVING RAISE', GOLD, pop(t, at(x, 2, 0.65)), 16)
    if t > at(x, 3):
        for i, ag in enumerate((62, 67, 70)):
            kk = pop(t, at(x, 3, 0.1 + 0.15 * i))
            pill(c, 905 + 115 * i, 380, f'{ag}: +{COLA}%', DOORC[ag], kk, 15)
        k = spring(t - at(x, 3, 0.6), 12)
        card(c, 860, 420, 1180, 560, k, C67)
        c.icon('flag', 905, 490, 40, C67, a=k)
        c.text(940, 470, 'finish line', 22, WHITE, 900, anchor='lm', a=k, family=LAB, shadow=False)
        c.text(940, 505, "doesn't move", 22, WHITE, 900, anchor='lm', a=k, family=LAB, shadow=False)
        c.text(1020, 540, "(in today's dollars)", 17, SOFT, 900, a=k, family=LAB, shadow=False)
    penny_corner(c, t, 'happy')
    source(c, t, 'SSA COLA notice for 2027 (Federal Register, Oct 26 2026); our arithmetic; made-up amounts')


def s_score(c, x):
    t = x.t
    door_hud(c, t)
    title(c, t, 'THE SCOREBOARD AT 75, 85 AND 90')
    groups = (75, 85, 90)
    base = 520
    vmax = TOT[90][70]
    for gi, ag in enumerate(groups):
        t0 = at(x, gi, 0.1)
        gx = 260 + 380 * gi
        kg = spring(t - t0, 12)
        if kg <= 0:
            continue
        c.text(gx, base + 36, f'BY AGE {ag}', 30, WHITE, 400, a=kg, family=NUM, shadow=False)
        best = max((62, 67, 70), key=lambda s: TOT[ag][s])
        for j, s in enumerate((62, 67, 70)):
            k = clamp((t - t0 - 0.2 - 0.25 * j) / 1.0)
            xx = gx - 100 + 100 * j
            h = 300 * TOT[ag][s] / vmax
            coin_column(c, xx, base, h, DOORC[s], k, None, w=60)
            if k > 0:
                c.text(xx, base - h * k - 30, f'{TOT[ag][s] / 1000 * ease(k):,.0f}K', 22, DOORC[s], 400, family=NUM,
                       shadow=False)
                c.text(xx, base + 70, str(s), 18, DOORC[s], 900, a=clamp(k * 2), family=LAB, shadow=False)
        kc = pop(t, t0 + 1.4)
        if kc > 0:
            j = (62, 67, 70).index(best)
            c.icon('crown', gx - 100 + 100 * j, base - 300 * TOT[ag][best] / vmax - 72, 40, GOLD, a=clamp(kc))
    for gi, (ag, win, lose) in enumerate(((75, 62, 70), (85, 70, 62), (90, 70, 62))):
        if at(x, gi, 0.6) < t < at(x, gi + 1):
            pill(c, 640, 118, f'{win} AHEAD BY {money(TOT[ag][win] - TOT[ag][lose])}', DOORC[win], pop(t, at(x, gi, 0.6)), 18)
    if t > at(x, 3):
        k = fade(t, at(x, 3), 0.35)
        c.rrect(0, 0, W, H, 0, (250, 246, 236, int(235 * k)))
        show(c, 640, 250, 'THE BEST DOOR DEPENDS ON ONE NUMBER', 52, WHITE, t, at(x, 3, 0.1), 400, NUM)
        show(c, 640, 330, 'nobody gets to see in advance', 34, C62, t, at(x, 3, 0.5), 900, LAB)
        kk = spring(t - at(x, 3, 0.6), 10)
        c.icon('hourglass', 640, 450, 90 * kk, GOLD, a=kk)
    penny_corner(c, t, 'shocked' if t > at(x, 3) else 'happy')
    source(c, t, 'Our arithmetic: monthly check x months; no COLA, interest or taxes; made-up $2,000 example')


def s_bridge(c, x):
    t = x.t
    door_hud(c, t, hi=70)
    title(c, t, 'THE PRICE OF THE BIG DOOR')
    # 96 skipped checks as a grid of small bills that fill in
    gx, gy, cw, ch = 150, 130, 44, 40
    n = (LATE - EARLY) * 12
    t0 = at(x, 1, 0.15)
    for i in range(n):
        r, col_ = divmod(i, 12)
        k = spring(t - t0 - 0.025 * i, 18)
        if k <= 0:
            continue
        xx, yy = gx + col_ * cw, gy + r * ch
        bill(c, xx + cw / 2, yy + ch / 2 + 8 * (1 - k), cw - 6, a=k)
    if t > at(x, 1, 0.1):
        c.text(gx + 6 * cw, gy + 8 * ch + 24, f'{n} SKIPPED CHECKS OF {money(B62)}', 24, WHITE, 400, family=NUM,
               shadow=False, a=fade(t, at(x, 1, 0.1)))
    if t > at(x, 1, 0.55):
        k = spring(t - at(x, 1, 0.55), 12)
        card(c, 760, 130, 1150, 300, k, C62)
        c.text(955, 170, 'TO COVER FROM 62 TO 70', 22, SOFT, 900, a=k, family=LAB, shadow=False)
        c.text(955, 245, money(count(0, HEAD6270, t, at(x, 1, 0.6), 1.4)), 80, C62, 400, a=k, family=NUM, shadow=False)
    if t > at(x, 2):
        k = spring(t - at(x, 2, 0.1), 12)
        card(c, 760, 320, 1150, 440, k, LINE)
        c.text(955, 355, 'PER YEAR, FOR 8 YEARS', 20, SOFT, 900, a=k, family=LAB, shadow=False)
        c.text(955, 405, money(HEAD6270 / (LATE - EARLY)), 54, WHITE, 400, a=k, family=NUM, shadow=False)
    if at(x, 2, 0.65) < t < at(x, 3):
        pill(c, 422, 560, 'COULD YOU COVER IT WITHOUT THE CHECK?', C62, pop(t, at(x, 2, 0.65)), 17)
    if t > at(x, 3, 0.55):
        pill(c, 422, 560, 'MONEY NOW, OR A BIGGER CHECK LATER', LINE, pop(t, at(x, 3, 0.55)), 17)
    if t > at(x, 3):
        k = spring(t - at(x, 3, 0.1), 12)
        card(c, 760, 460, 1150, 580, k, C70)
        c.text(955, 495, 'EVERY CHECK AFTER 70', 20, SOFT, 900, a=k, family=LAB, shadow=False)
        c.text(955, 545, f'+{money(GAP6270)} A MONTH', 50, C70, 400, a=k, family=NUM, shadow=False)
    if t < at(x, 1):
        for i, (ic, lab) in enumerate((('briefcase', 'a paycheck'), ('piggy-bank', 'savings'), ('users', "a spouse's income"))):
            k = spring(t - at(x, 0, 0.45 + 0.15 * i), 14)
            c.icon(ic, 330 + 310 * i, 300, 80 * clamp(k), GOLD, a=k)
            c.text(330 + 310 * i, 380, lab, 26, WHITE, 900, a=k, family=LAB, shadow=False)
    penny_corner(c, t, 'shocked' if at(x, 1, 0.6) < t < at(x, 2) else 'happy')
    source(c, t, 'Our arithmetic on the made-up $2,000 example (20 CFR 404.410/404.313)')


def s_work(c, x):
    t = x.t
    door_hud(c, t, hi=62)
    title(c, t, 'THE TRAP IF YOU STILL WORK')
    # Marcus's pay stub
    k = spring(t - at(x, 0, 0.1), 12)
    card(c, 120, 110, 600, 560, k, LINE)
    figure(c, 190, 250, 0.8, C67, t, mood='happy' if t < at(x, 2) else 'worried', a=k)
    c.text(250, 160, 'MARCUS, 62 (MADE UP)', 24, WHITE, 400, anchor='lm', a=k, family=NUM, shadow=False)
    c.text(250, 195, 'claims early in 2027', 20, SOFT, 900, anchor='lm', a=k, family=LAB, shadow=False)
    rows = [(at(x, 1, 0.1), 'PAY THIS YEAR', money(M_PAY), WHITE),
            (at(x, 1, 0.45), '2027 LIMIT', money(RET_Y), C67),
            (at(x, 2, 0.05), 'OVER THE LIMIT', money(M_OVER), C62),
            (at(x, 2, 0.45), '$1 HELD FOR EVERY $2', money(M_HELD), C62)]
    for i, (t0, lab, val, col) in enumerate(rows):
        kk = spring(t - t0, 14)
        if kk <= 0:
            continue
        y = 300 + i * 60
        c.text(160 + 20 * (1 - kk), y, lab, 22, SOFT, 900, anchor='lm', a=kk, family=LAB, shadow=False)
        c.text(570, y, val, 36, col, 400, anchor='rm', a=kk, family=NUM, shadow=False)
        if i == 2:
            c.line([(160, y - 30), (570, y - 30)], LINE, 2, a=kk)
    # right: his year of checks with a chunk held back
    if t > at(x, 1, 0.6):
        kk = spring(t - at(x, 1, 0.6), 12)
        c.text(890, 140, f'HIS 12 CHECKS: {money(M_YEAR)}', 28, WHITE, 400, a=kk, family=NUM, shadow=False)
        held = M_HELD / B62
        for i in range(12):
            r, col_ = divmod(i, 4)
            xx, yy = 700 + col_ * 100, 190 + r * 110
            gone = t > at(x, 2, 0.6) and i < math.ceil(held)
            kk2 = spring(t - at(x, 1, 0.65) - 0.05 * i, 16)
            fill = (220, 214, 204) if gone else mix(C62, (255, 255, 255), 0.75)
            c.rrect(xx - 40, yy - 40 + 15 * (1 - kk2), xx + 40, yy + 40 + 15 * (1 - kk2), 10, fill,
                    C62 if not gone else SOFT, 3, a=kk2)
            c.text(xx, yy + 15 * (1 - kk2), '$1,400' if not gone else 'HELD', 20, C62 if not gone else SOFT, 900,
                   a=kk2, family=LAB, shadow=False)
    if t > at(x, 3):
        kk = pop(t, at(x, 3, 0.4))
        pill(c, 890, 545, "NOT LOST: COUNTED BACK AT FULL RETIREMENT AGE", C70, kk, 16)
    if t > at(x, 4):
        pill(c, 890, 585, "BUT NOT IN HIS POCKET AT 62", C62, pop(t, at(x, 4, 0.2)), 16)
    penny_corner(c, t, 'shocked' if at(x, 2) < t < at(x, 3) else 'happy')
    source(c, t, 'SSA 2027 COLA notice ($2,130 a month x 12); 20 CFR 404.430, 404.412 (eCFR)')


def s_who(c, x):
    t = x.t
    door_hud(c, t)
    title(c, t, 'THREE PEOPLE, THREE DOORS')
    people = [(62, 'ROSA', 'heart-pulse', ['poor health', 'no savings', 'needs cash now']),
              (67, 'DEV', 'briefcase', ['works until 67', 'early check would', 'be held back']),
              (70, 'HELEN', 'piggy-bank', ['healthy, long-lived', 'family, savings', 'to bridge the gap'])]
    for i, (ag, name, ic, notes) in enumerate(people):
        t0 = at(x, i + 1, 0.05)
        k = spring(t - t0, 12)
        if k <= 0:
            continue
        cx = 260 + 380 * i
        card(c, cx - 165, 130 + 25 * (1 - k), cx + 165, 545 + 25 * (1 - k), k, DOORC[ag])
        figure(c, cx - 80, 280 + 25 * (1 - k), 0.85, DOORC[ag], t, phase=i, a=k)
        c.text(cx + 40, 180 + 25 * (1 - k), name, 40, DOORC[ag], 400, a=k, family=NUM, shadow=False)
        c.icon(ic, cx + 40, 240 + 25 * (1 - k), 44, DOORC[ag], a=k)
        for j, nline in enumerate(notes):
            kk = spring(t - t0 - 0.5 - 0.35 * j, 14)
            c.text(cx, 340 + 36 * j + 25 * (1 - k), nline, 22, WHITE, 900, a=kk, family=LAB, shadow=False)
        pill(c, cx, 500 + 25 * (1 - k), f'DOOR {ag}', DOORC[ag], pop(t, t0 + 1.5), 20)
    if t < at(x, 1):
        show(c, 640, 300, 'MADE-UP PEOPLE, NOT ADVICE', 52, WHITE, t, 0.3, 400, NUM)
        show(c, 640, 370, 'same math, different lives', 30, SOFT, t, at(x, 0, 0.4), 900, LAB)
        for i, ag in enumerate((62, 67, 70)):
            pill(c, 480 + 160 * i, 460, f'DOOR {ag}', DOORC[ag], pop(t, at(x, 0, 0.62 + 0.08 * i)), 22)
    if t > at(x, 4):
        kk = pop(t, at(x, 4, 0.2))
        c.icon('users', 360, 590, 30, C70, a=clamp(kk))
        pill(c, 640, 590, 'MARRIED? THE HIGHER EARNER\'S AGE CAN SHAPE THE SURVIVOR\'S CHECK', C70, kk, 15)
    penny_corner(c, t, 'happy')
    source(c, t, 'Made-up examples; education only')


def s_questions(c, x):
    t = x.t
    door_hud(c, t)
    title(c, t, '4 QUESTIONS BEFORE YOU PRESS THE BUTTON')
    qs = [('heart-pulse', 'How is my health, and how long do people in my family live?', 62),
          ('piggy-bank', 'Do I have savings to live on while I wait?', 70),
          ('briefcase', 'Will I keep working before 67?', 67),
          ('users', 'Am I married, and who earns more?', 70)]
    for i, (ic, q, ag) in enumerate(qs):
        t0 = at(x, i + 1, 0.05)
        k = spring(t - t0, 14)
        if k <= 0:
            continue
        y = 150 + i * 98
        on = t > at(x, i + 2) if i < 3 else False
        card(c, 150 + 30 * (1 - k), y - 40, 1130, y + 40, k, DOORC[ag] if not on else SOFT)
        c.circle(205 + 30 * (1 - k), y, 26, DOORC[ag] if not on else SOFT, a=k)
        c.text(205 + 30 * (1 - k), y, str(i + 1), 34, (255, 255, 255), 400, a=k, family=NUM, shadow=False)
        c.icon(ic, 265 + 30 * (1 - k), y, 36, DOORC[ag] if not on else SOFT, a=k)
        c.text(300 + 30 * (1 - k), y, q, 27, WHITE if not on else SOFT, 900, anchor='lm', a=k, family=LAB, shadow=False)
        kt = pop(t, at(x, i + 1, 0.6))
        if kt > 0:
            c.circle(1168, y, 22 * clamp(kt), GOLD)
            c.text(1168, y, '?', 26, (255, 255, 255), 900, a=clamp(kt), family=LAB, shadow=False)
    if t < at(x, 1):
        k = spring(t - 0.3, 12)
        g = 0.5 + 0.5 * math.sin(t * 5)
        c.rrect(480, 260, 800, 340, 20, C67, mix(C67, (255, 255, 255), g * 0.6), 3, a=k)
        c.text(640, 300, 'START MY BENEFITS', 26, (255, 255, 255), 900, a=k, family=LAB, shadow=False)
        pill(c, 640, 400, 'PAUSE: FOUR QUESTIONS FIRST', GOLD, pop(t, 1.6), 20)
    if t > at(x, 5):
        kk = spring(t - at(x, 5, 0.1), 12)
        card(c, 230, 530, 1050, 590, kk, C67)
        c.icon('laptop', 270, 560, 30, C67, a=kk)
        txt = ('Your own estimate at every age: your my Social Security account' if t < at(x, 5, 0.55) else
               'For your situation: a licensed financial professional')
        c.text(300, 560, txt, 21, WHITE, 900, anchor='lm', a=kk, family=LAB, shadow=False)
    penny_corner(c, t, 'happy')
    source(c, t, 'Education only, not financial advice')


def s_recap(c, x):
    t = x.t
    title(c, t, 'RECAP')
    for i, ag in enumerate((62, 67, 70)):
        k = spring(t - at(x, 0, 0.05 + 0.12 * i), 12)
        door(c, 300 + 340 * i, 420, ag, money(BEN[ag]), DOORC[ag], k, open_k=0.5 * spring(t - at(x, 0, 0.3 + 0.12 * i), 8),
             sub=['-30%, FOR LIFE', '100%', '+24%'][i], w=130, h=210, t=t)
    if t > at(x, 0, 0.55):
        pill(c, 470, 140, f'67 PASSES 62: ~{age_words(BE67).upper()}', C67, pop(t, at(x, 0, 0.55)), 16)
        pill(c, 810, 140, f'70 PASSES 67: ~{age_words(BE70).upper()}', C70, pop(t, at(x, 0, 0.75)), 16)
    if t > at(x, 1):
        k = fade(t, at(x, 1), 0.3)
        c.rrect(0, 0, W, H, 0, (250, 246, 236, int(240 * k)))
        show(c, 640, 200, 'WHICH DOOR ARE YOU PLANNING ON?', 54, WHITE, t, at(x, 1, 0.05), 400, NUM)
        for i, ag in enumerate((62, 67, 70)):
            pill(c, 440 + 200 * i, 310, str(ag), DOORC[ag], pop(t, at(x, 1, 0.35 + 0.12 * i)), 40)
        show(c, 640, 400, 'tell me why in the comments', 30, SOFT, t, at(x, 1, 0.7), 900, LAB)
    if t > at(x, 2):
        g = 0.5 + 0.5 * math.sin(t * 5)
        k = pop(t, at(x, 2, 0.1))
        c.rrect(520, 460, 760, 520, 30, C62, mix(C62, (255, 255, 255), g * 0.6), 3, a=clamp(k))
        c.icon('bell', 560, 490, 28, (255, 255, 255), a=clamp(k))
        c.text(655, 490, 'SUBSCRIBE', 26, (255, 255, 255), 900, a=clamp(k), family=LAB, shadow=False)
        c.text(640, 560, 'Education only, not financial advice', 20, SOFT, 900, a=fade(t, at(x, 2, 0.6)), family=LAB,
               shadow=False)
    penny_corner(c, t, 'happy', wave=t > at(x, 2))
    source(c, t, SRC_CFR + '; SSA 2027 COLA notice')


# ------------------------------------------------------------------ script --
SS = 'Social Security'
SCENES = [
    dict(draw=s_hook, cam=(1.0, 1.03), lines=[
        "!Linda Ortiz just turned 62.",
        "It's {9:40|nine forty} on a Tuesday morning in Dayton, Ohio, and she's at her kitchen table, looking at one "
        "button: start my benefits.",
        f"!If she presses it today, her check is {money(B62)} a month. If she waits until 67, it's {money(B67)}. If she "
        f"waits until 70, it's {money(B70)}.",
        f"By her 90th birthday, waiting until 70 would put {money(WIN90)} more in her pocket than pressing it today.",
        f"!But here's the twist. If she only lives to 75, the early button wins, by {money(WIN75)}.",
        "By the end of this video, you'll know the exact rule behind those three checks, the age where waiting "
        "starts to pay, the trap that catches people who claim early and keep working, and four questions that decide "
        "your own answer. Explained simply.",
    ], punch=lambda L: [L[0] + 0.15, L[2] + 0.3, L[4] + 0.4],
        sfx=lambda L: [(0.12, 'hit'), (1.3, 'pop'), (L[1] + 0.1, 'whoosh'), (L[1] + 0.5, 'tick'), (L[1] + 2.6, 'pop'),
                       (L[1] + 4.5, 'pop'), (L[2] + 0.2, 'whoosh'), (L[2] + 2.4, 'pop'), (L[2] + 4.6, 'pop'),
                       (L[3] + 0.3, 'riser'), (L[3] + 3.5, 'ding'), (L[4] + 0.2, 'down'), (L[4] + 3.0, 'hit'),
                       (L[5] + 0.2, 'whoosh')] + [(L[5] + 1.6 + 2.0 * i, 'pop') for i in range(3)]),
    dict(draw=s_doors, chapter='Three doors, one hallway', lines=[
        "Picture your retirement as a hallway with three doors. If you were born in 1960 or later, the middle door is "
        "your full retirement age: 67.",
        f"That's the age where {SS} pays you 100% of your full benefit. The rules call it your primary insurance "
        "amount. Think of it as your base check. Every other number in this video is a "
        "percentage of it.",
        "The first door opens at 62, the earliest you can claim. The last one is 70. Between 67 and 70, your check "
        "keeps growing every month you leave the door shut.",
        "After 70, it stops growing. So there's no reward for waiting past 70.",
        f"To keep the math easy, let's say Linda's base check at 67 is {money(PIA)} a month. That's a made-up round "
        "number, not an average. Your number is on your own statement.",
    ], sfx=lambda L: [(0.4, 'whoosh'), (L[0] + 2.2, 'pop'), (L[1] + 0.3, 'ding'), (L[2] + 0.3, 'pop'),
                      (L[2] + 3.5, 'whoosh'), (L[2] + 4.2, 'pop'), (L[3] + 0.4, 'down'), (L[4] + 0.4, 'pop'),
                      (L[4] + 2.6, 'tick')]),
    dict(draw=s_cut, chapter='The 30% cut, month by month', lines=[
        f"Now, the first door. Claim at 62 and you're claiming {EARLY_MONTHS} months before 67. {SS} trims your check "
        "for every one of those months.",
        f"For the first 36 months, it takes {{5/9|five ninths}} of 1% each. Thirty-six times {{5/9|five ninths}} is "
        f"{CUT1:.0f}%.",
        f"For the other {EARLY_MONTHS - 36} months, it's {{5/12|five twelfths}} of 1% each. That's another "
        f"{CUT2:.0f}%.",
        f"!Add them up: {RED:.0f}% off. Linda's {money(PIA)} becomes {money(B62)} a month.",
        f"Claim at 64 instead, and you get {PCT[64]:.0f}%. At 65, about {PCT[65]:.0f}%. At 66, about {PCT[66]:.0f}%. "
        "Each year you wait shrinks the cut. And you don't have to wait for a birthday: the cut is counted month by "
        "month, so every month you wait trims it a little.",
        "And here's what people miss. This isn't a fee you pay once. The smaller check stays the smaller check, for "
        "the rest of your life.",
    ], punch=lambda L: [L[3] + 0.3],
        sfx=lambda L: [(L[0] + 0.4, 'whoosh')] + [(L[1] + 0.3 + 0.24 * i, 'tick') for i in range(6)] +
        [(L[2] + 0.3 + 0.24 * i, 'tick') for i in range(4)] + [(L[3] + 0.3, 'hit'), (L[3] + 1.6, 'down'),
                                                                 (L[4] + 0.3, 'pop'), (L[4] + 1.6, 'pop'),
                                                                 (L[5] + 2.0, 'pop')]),
    dict(draw=s_credit, chapter='Wait past 67: +8% a year', lines=[
        "The other direction works the opposite way. If you leave the door shut after 67, your check gets a raise, and all you have to do to earn it is wait.",
        f"Every month you wait adds {{2/3|two thirds}} of 1%. That's {DRC:.0f}% for each full year, up to age 70.",
        f"!Three years of waiting is {PCT[70] - 100:.0f}% more. Linda's {money(PIA)} becomes {money(B70)} a month.",
        "At 71, nothing more is added. So there's no prize for being the last person in the hallway.",
        f"And notice where that {DRC:.0f}% comes from. Not a stock pick. A rule written into {SS}'s own regulations.",
    ], punch=lambda L: [L[2] + 0.4],
        sfx=lambda L: [(L[0] + 0.5, 'pop'), (L[1] + 0.4, 'pop'), (L[1] + 1.6, 'pop'), (L[1] + 2.8, 'pop'),
                       (L[2] + 0.3, 'riser'), (L[2] + 2.0, 'ding'), (L[3] + 0.3, 'down'), (L[4] + 0.4, 'pop')]),
    dict(draw=s_race, chapter='The break-even race', lines=[
        f"So which door pays more? Let's race them: same person, same base check, three start dates. Linda at 62 starts collecting first. By 67, she's already "
        f"banked {money(HEAD67)}.",
        f"Now the 67 pawn starts moving, and it moves faster: {money(GAP67)} more every month.",
        f"{money(HEAD67)} divided by {money(GAP67)} is {HEAD67 / GAP67:.0f} months. So the 67 pawn catches up at about "
        f"age {age_words(BE67)}.",
        f"The 70 pawn skips {money(SKIP70)} of checks, then gains {money(GAP70)} a month on the 67 pawn. It draws level "
        f"at {age_words(BE70)}.",
        f"!And 70 against 62? About age {age_words(BE6270)}. Live past that, and waiting was the bigger total. Die "
        "before it, and the early door was.",
    ], punch=lambda L: [L[2] + 3.0, L[4] + 0.4],
        sfx=lambda L: [(L[0] + 0.4, 'whoosh'), (L[0] + 3.0, 'pop'), (L[1] + 0.4, 'pop'), (L[2] + 3.0, 'ding'),
                       (L[3] + 0.4, 'pop'), (L[3] + 4.0, 'ding'), (L[4] + 0.3, 'hit'), (L[4] + 1.0, 'pop'),
                       (L[4] + 1.6, 'pop'), (L[4] + 2.2, 'pop')]),
    dict(draw=s_same, chapter='Same finish line for everyone', lines=[
        f"Here's a surprise. Your check size doesn't move those ages. Try {money(1000)} at 67, or {money(3500)}. The "
        "race ends at the same birthday.",
        "That's because every door is a fixed percentage of the same base check. Scale the check up or down, and "
        "the whole race scales with it.",
        f"What about yearly raises? {SS} announced a {COLA}% cost-of-living raise for 2027, starting with the "
        "checks paid in January.",
        "Raises like that go on all three doors by the same percentage. So in today's dollars, the finish line stays "
        "right where it is.",
    ], sfx=lambda L: [(L[0] + 0.4, 'pop'), (L[0] + 1.8, 'pop'), (L[0] + 3.0, 'ding'), (L[0] + 4.0, 'ding'),
                      (L[1] + 1.0, 'pop'), (L[2] + 0.3, 'riser'), (L[2] + 1.5, 'ding'), (L[3] + 0.3, 'pop'),
                      (L[3] + 0.8, 'pop'), (L[3] + 1.3, 'pop'), (L[3] + 2.4, 'pop')]),
    dict(draw=s_score, chapter='The scoreboard at 75, 85 and 90', lines=[
        f"Let's check the scoreboard. By age 75, the early door is ahead: {money(TOT[75][62])} in checks, against "
        f"{money(TOT[75][70])} for waiting until 70.",
        f"By 85, it flips. Waiting until 70 has paid {money(TOT[85][70])}. Claiming at 62, {money(TOT[85][62])}.",
        f"By 90, the gap is {money(WIN90)}. Same person, same work history, same base check. Only the button day "
        "changed.",
        "!So the best door depends on one number: how long you'll collect. And nobody gets to see that number in "
        "advance.",
    ], punch=lambda L: [L[3] + 0.4],
        sfx=lambda L: [(L[0] + 0.4, 'pop'), (L[0] + 0.7, 'pop'), (L[0] + 1.0, 'pop'), (L[0] + 1.8, 'ding'),
                       (L[1] + 0.4, 'pop'), (L[1] + 1.8, 'ding'), (L[2] + 0.4, 'pop'), (L[2] + 1.8, 'ding'),
                       (L[3] + 0.2, 'down'), (L[3] + 2.4, 'hit')]),
    dict(draw=s_bridge, chapter='The price of the big door', lines=[
        "Here's the part most break-even charts skip. Waiting isn't free. While your door stays shut, something else "
        "has to pay your bills: a paycheck, your savings, or a spouse's income.",
        f"If Linda waits from 62 all the way to 70, she skips {(LATE - EARLY) * 12} checks of {money(B62)}. That's "
        f"{money(HEAD6270)} she has to cover some other way.",
        f"Spread over those eight years, it's {money(HEAD6270 / (LATE - EARLY))} a year. Ask yourself honestly: could "
        "you cover that without the check?",
        f"!In return, every check after 70 is {money(GAP6270)} bigger, for the rest of her life. That's the real trade: "
        "money now, for a bigger check later.",
    ], punch=lambda L: [L[3] + 0.4],
        sfx=lambda L: [(L[0] + 0.5, 'pop'), (L[0] + 3.5, 'pop'), (L[0] + 5.0, 'pop'), (L[1] + 0.4, 'riser'),
                       (L[1] + 4.0, 'ding'), (L[2] + 0.4, 'pop'), (L[3] + 0.4, 'hit')]),
    dict(draw=s_work, chapter='The trap if you still work', lines=[
        "Before you pick door 62, there's one trap. It catches people who claim early and keep working.",
        f"Meet Marcus. He's 62, he's made up, and he claims in 2027 while earning {money(M_PAY)}. For 2027, the "
        f"limit for people under full retirement age is {money(RET_Y)} a year.",
        f"!He's {money(M_OVER)} over the limit. {SS} holds back $1 for every $2 over, so about {money(M_HELD)} of his "
        f"{money(M_YEAR)} in checks gets withheld that year.",
        "Those months aren't lost forever. At full retirement age, the withheld months are taken back out of his "
        "early-claiming cut, so his check goes up.",
        "But that money isn't in his pocket at 62, which was the whole point of claiming early. If you're still "
        "working, run this math before you claim.",
    ], punch=lambda L: [L[2] + 0.4],
        sfx=lambda L: [(L[0] + 0.4, 'whoosh'), (L[1] + 0.4, 'pop'), (L[1] + 3.0, 'pop'), (L[1] + 5.5, 'pop'),
                       (L[2] + 0.4, 'hit'), (L[2] + 3.0, 'down'), (L[3] + 2.0, 'ding'), (L[4] + 0.4, 'pop')]),
    dict(draw=s_who, chapter='Three people, three doors', lines=[
        "So who tends to pick which door? Here are three made-up people. This isn't advice, just how the math meets "
        "real life. Notice what changes for each of them. It's never the math. It's their life.",
        "Rosa has serious health problems and almost no savings. For her, a smaller check now can beat a bigger one "
        "she may not live to collect. Door 62 can make sense.",
        "Dev loves his job and plans to work until 67. If he claimed early, the earnings limit would hold back much of "
        "his check anyway. Door 67 fits his plan.",
        "Helen is healthy, her parents lived into their nineties, and she has savings to live on for a few years. For "
        "her, door 70 buys the biggest check for the longest life.",
        "And if you're married, the higher earner's claiming age can also shape the check the surviving spouse keeps "
        "later. That alone can tip the choice.",
    ], sfx=lambda L: [(L[0] + 0.4, 'whoosh'), (L[1] + 0.2, 'pop'), (L[1] + 3.0, 'pop'), (L[2] + 0.2, 'pop'),
                      (L[2] + 3.0, 'pop'), (L[3] + 0.2, 'pop'), (L[3] + 3.0, 'pop'), (L[4] + 0.6, 'ding')]),
    dict(draw=s_questions, chapter='4 questions before you press the button', lines=[
        "So before you press that button, here are four questions worth asking yourself. Questions, not answers.",
        "One: how is your health, and how long do people in your family tend to live? That's the number the whole race "
        "turns on.",
        "Two: do you have savings, or other income, to live on while you wait? A bigger check later only helps if you "
        "can pay the bills now.",
        "Three: will you keep working before 67? If you will, remember Marcus and the earnings limit.",
        "Four: are you married, and who earns more? Your choice can follow your spouse for decades.",
        "Your own estimate at every age is in your my Social Security account. And for your situation, a licensed "
        "financial professional can help you weigh it.",
    ], sfx=lambda L: [(0.4, 'pop'), (1.6, 'pop'), (L[1] + 0.2, 'pop'), (L[2] + 0.2, 'pop'), (L[3] + 0.2, 'pop'),
                      (L[4] + 0.2, 'pop'), (L[5] + 0.3, 'ding')]),
    dict(draw=s_recap, chapter='Recap', tail=1.4, lines=[
        f"Quick recap. Claim at 62 and your check is {RED:.0f}% smaller for life. Wait past 67 and it grows "
        f"{DRC:.0f}% a year until 70. In our example, 67 passes 62 at about {age_words(BE67)}, and 70 passes 67 at "
        f"about {age_words(BE70)}.",
        "!Now I want to hear from you. Which door are you planning on: 62, 67, or 70? And why? Tell me in the comments.",
        "If this made the math clearer, subscribe for more money decisions, explained simply. Everything here is "
        "education only, not financial advice.",
    ], punch=lambda L: [L[1] + 0.3],
        sfx=lambda L: [(L[0] + 0.3, 'pop'), (L[0] + 0.6, 'pop'), (L[0] + 0.9, 'pop'), (L[0] + 6.0, 'ding'),
                       (L[1] + 0.3, 'hit'), (L[1] + 0.8, 'pop'), (L[1] + 1.0, 'pop'), (L[1] + 1.2, 'pop'),
                       (L[2] + 0.4, 'ding')]),
]
SHORTS = {}


def check_numbers():
    script = ' '.join(l for sc in SCENES for l in sc['lines'])
    words = len(script.split())
    srcs = D['sources']
    for s in ('404.409', '404.410', '404.313', '404.430', '404.412'):
        assert srcs[s]['url'].startswith('https://www.ecfr.gov/') and srcs[s]['fetched'][:4] == '2026', s
    assert srcs['cola_2027']['agency'] == 'Social Security Administration' and srcs['cola_2027']['published'] == '2026-10-26'
    assert 'average_retired_worker_benefit' in D['missing']          # left out on purpose
    assert (FRA, EARLY, LATE) == (67, 62, 70)
    assert (round(CUT1, 6), round(CUT2, 6), RED, DRC) == (20, 10, 30, 8)
    assert PCT == {62: 70, 63: 75, 64: 80, 65: 86 + 2 / 3, 66: 93 + 1 / 3, 67: 100, 68: 108, 69: 116, 70: 124}
    assert round(PCT[65]) == 87 and round(PCT[66]) == 93
    assert (COLA, RET_M, RET_Y) == (3.6, 2130, 25560)
    assert (PIA, B62, B67, B70) == (2000, 1400, 2000, 2480)
    assert (HEAD67, GAP67, HEAD67 / GAP67) == (84000, 600, 140)
    assert (SKIP70, GAP70, SKIP70 / GAP70) == (72000, 480, 150)
    assert (HEAD6270, GAP6270) == (134400, 1080)
    assert ym(BE67) == (78, 8) and ym(BE70) == (82, 6) and ym(BE6270) == (80, 4)
    assert abs(BE6270 - (70 + HEAD6270 / GAP6270 / 12)) < 1e-9
    assert TOT[75] == {62: 218400, 67: 192000, 70: 148800} and WIN75 == 69600
    assert TOT[85] == {62: 386400, 67: 432000, 70: 446400} and TOT[85][70] - TOT[85][62] == 60000
    assert TOT[90] == {62: 470400, 67: 552000, 70: 595200} and WIN90 == 124800
    assert max(TOT[75], key=TOT[75].get) == 62 and max(TOT[85], key=TOT[85].get) == 70
    assert (M_OVER, M_HELD, M_YEAR) == (20000, 10000, 16800)
    assert HEAD6270 / (LATE - EARLY) == 16800 and (LATE - EARLY) * 12 == 96
    assert age_words(BE67) == '78 and 8 months' and age_words(BE70) == '82 and a half' and age_words(BE6270) == '80 and 4 months'
    for s in ('not financial advice', 'made-up round number, not an average', 'licensed financial', 'made up',
              'By the end of this video', 'in the comments', 'subscribe'):
        assert s in script, s
    assert script.count('not financial advice') == 1 and script.lower().count('subscribe') == 1
    assert 'subscribe' in SCENES[-1]['lines'][-1]                     # subscribe ask only at the end
    assert len(SCENES[0]['lines'][0].split()) < 8                     # first line under 8 words
    for banned in ('guarantee', 'you should claim', 'you should wait', 'average benefit', 'average check',
                   'the average retiree'):
        assert banned not in script.lower(), banned
    you = sum(script.lower().split().count(w) for w in ('you', 'your', "you're", "you'll", 'yourself'))
    print(f'numbers check: OK  ({words} words, you/your {you / words * 100:.1f} per 100)  '
          f'62/67/70 = {B62}/{B67}/{B70}  break-even {BE67:.3f} {BE70:.3f} {BE6270:.3f}  COLA {COLA}%  '
          f'earnings limit {RET_Y}')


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
    """Contact sheet timed to the voiced plan (or a rough 4 s per line before narration): each line's last frame per
    scene, plus the hook once a second."""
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
    with open(os.path.join(OUT, 'ep16_chapters.txt'), 'w') as f:
        for a, name in chapters:
            f.write(f'{fmt_time(a)} {name}\n')
    print(f'total {total / 60:.2f} min')
