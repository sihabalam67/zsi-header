"""Episode 18: Your Bills Went Up 31%. Did Your Pay?  (evergreen everyday-money long video, Wed Dec 16 2026)

Angle: what $100 of each everyday monthly bill in November 2019 costs in November 2026, item by item (rent, power,
heating gas, groceries, eating out, gasoline, the car, the phone), the one thing that got cheaper (toys), all of them
ranked against the all-items average, and whether average pay kept up. Framed around the viewer's own monthly bills.
Education only: no forecast, no reason for any price move we can't source, no personal advice.

What this video does better than the last one (ep17, and the Shorts that are still getting reach; LEARNINGS Dec 8-16):
1. Topic: the everyday "$X then = $Y today" frame that carries our best Shorts (sx03 1,207 views; sx26 dinner out and
   sx27 airfares are the only Shorts with reach this week), stretched into a long video with 8 bills the viewer pays
   every month, instead of an index move (ep17's market topic got 8 views on day 1). No Fed: the last 2026 FOMC was Dec 8-9.
2. Rule 0e + Nov 24 hook rule: opens ON the payoff picture (a 2019 bill envelope already on screen, $100 rolling to
   $130.65), first line 7 words, a made-up person with a time, place and exact money (Maya, Columbus, Sunday night),
   a pivot with THREE open loops (+55% bill, a bill that barely moved, one thing cheaper) paid off in chapters 3, 7, 8,
   and the promise by ~0:30.
3. New title shape "[statement with N]. [3-word question]?" (S1 | Q1, 1 of 79 titles), a new main family (Receipt &
   Recipe as the MAIN family on a new "kitchen table mail day" look: teal wall, oak table, cream envelopes), and
   devices never used in ep14-ep17: Bill Envelope re-stamp (hero), Fridge Board progress anchor, Price Ladder,
   Real-Data Gift Line (toys), Loot Reveal paycheck chest. Written from a blank outline; originality.py must PASS.

    python3 channel/ep18_bills_since_2019.py [--check] [--plan] [--stills] [--only 3,5]

CREATIVE BRIEF
<inputs>    channel/data/ep18_numbers.json from channel/fetch_ep18.py (FRED CSVs, November NSA, raw in data/ep18_raw/):
            $100 in Nov 2019 -> Nov 2026: rent CUUR0000SEHA $134.77 (+34.8%), electricity CUUR0000SEHF01 $145.44
            (+45.4%), piped gas CUUR0000SEHF02 $155.36 (+55.4%), food at home CUUR0000SAF11 $133.86 (+33.9%), food away
            CUUR0000SEFV $140.00 (+40.0%), gasoline CUUR0000SETB01 $145.13 (+45.1%; +22.2% y/y), used cars
            CUUR0000SETA02 $128.95 (+29.0%; -4.9% y/y), telephone services CUUR0000SEED $107.92 (+7.9%), toys
            CUUR0000SERE01 $99.82 (-0.2%; +8.7% y/y), all items CPIAUCNS $130.65 (+30.6%), eggs APU0000708111 $1.41 ->
            $2.30 (-19.5% y/y), avg hourly earnings CEU0500000003 $28.26 -> $38.22 (+35.2%).
<direction> Family: Receipt & Recipe (main) on a new "mail day" kitchen look (STYLE=newsroom base, own backgrounds).
            Hero object: the bill envelope (cream, flap, window, postmark). Governing rule: every bill is a 2019
            envelope that gets re-stamped 2026; the window always shows "$100 -> now". Red = rose more than average,
            amber = rose less, mint = cheaper or pay. Persistent anchor: the Fridge Board pill top-right (8 slots that
            fill with each priced bill) + Penny in the bottom-left corner reacting. Fonts: DM Serif (numbers,
            headings), Nunito (labels). Palette: wall #123C44/#0B2B31, oak #8A5A36/#6E4529, paper #F6EFDF, ink #23262E,
            red #E8483B, amber #F2A93B, mint #2BB673, gold Penny.
            BANNED: purple/neon tech gradients, rockets, lens flares, particle spam, constant shake, plain crossfades,
            bouncy UI easing, fake HUD numbers, text over text, holds > 1 s without motion, made-up numbers (Maya is
            made up and said so; every price is FRED), real people, logos, clip-art, any claim about WHY a price moved.
<structure> 0:00 cold open: envelope $100 -> $130.65, calendars 2019/2026, Maya's 8 envelopes fan out, 3 mystery tags,
            promise chips | How we priced it (tag cloud, Nov vs Nov) | Rent (envelope + $1,200 -> $1,617 door tag) |
            Power and heat (2 envelopes, #1 ribbon, subscribe) | Grocery bag (bag fills, egg tags) | Eating out (cook vs
            order bars) | The car (gas vs used car, y/y arrows) | The bill that barely moved (phone vs everything) |
            One thing got cheaper (toys real line) | All eight lined up (Price Ladder, dashed average) | Did pay keep
            up? (Loot chest, pay vs prices bars, x1.31 check) | Recap (fridge board) + comment question
<build>     PIL scenes via engine.build, critically damped springs, mask-rise text, count-ups that settle hard, slow push
            on every scene, build dir channel/build/ep18_bills_since_2019.
<gotchas>   caption band starts ~620: keep content above y=600. CPI tracks the price of the same item, not anyone's
            actual bill; say so once. Average pay is an average. Every number asserted in check_numbers.
<start>     --plan (voice, real timings) -> --stills contact sheet -> harsh critique -> fix 3 worst -> render
"""
import csv
import json
import math
import os
import sys

os.environ.setdefault('STYLE', 'newsroom')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wk2_art import fmt_time  # noqa: E402
from engine import (build, narrate, compose, font, clamp, lerp, mix, penny)  # noqa: E402

TITLE = "Your Bills Went Up 31%. Did Your Pay?"
SLUG = 'ep18_bills_since_2019'
OUT = os.path.join(HERE, 'out')
BUILD = os.environ.get('EP_BUILD', os.path.join(HERE, 'build', SLUG))

# ------------------------------------------------------------------ data --
D = json.load(open(os.path.join(HERE, 'data', 'ep18_numbers.json')))
I = D['items']
ORDER = ['rent', 'electric', 'heat_gas', 'groceries', 'eating_out', 'gasoline', 'used_car', 'phone']
NAMES = {'rent': 'RENT', 'electric': 'ELECTRICITY', 'heat_gas': 'HEATING GAS', 'groceries': 'GROCERIES',
         'eating_out': 'EATING OUT', 'gasoline': 'GASOLINE', 'used_car': 'USED CAR', 'phone': 'PHONE',
         'toys': 'TOYS', 'all': 'EVERYTHING'}
ICONS = {'rent': 'house', 'electric': 'lightbulb', 'heat_gas': 'flame', 'groceries': 'shopping-basket',
         'eating_out': 'utensils', 'gasoline': 'fuel', 'used_car': 'car', 'phone': 'smartphone', 'toys': 'gift',
         'all': 'wallet'}
NOW = {k: v['per100'] for k, v in I.items()}
PCT = {k: v['pct'] for k, v in I.items()}
YY = {k: v['yy_pct'] for k, v in I.items()}
ALL = NOW['all']
SEQ = ['electric', 'heat_gas', 'rent', 'groceries', 'eating_out', 'gasoline', 'used_car', 'phone']  # chapter order
RANK = sorted(ORDER, key=lambda k: -NOW[k])
ABOVE = [k for k in ORDER if NOW[k] > ALL]
RENT0 = 1200
RENT1 = RENT0 * NOW['rent'] / 100
WAGE0, WAGE1 = I['wage']['base'], I['wage']['now']
EGG0, EGG1 = I['eggs']['base'], I['eggs']['now']
PAY20 = 20 * ALL / 100
RENT_YR = 12 * (RENT1 - RENT0)
CART1 = 150 * NOW['groceries'] / 100
FILL1 = 40 * NOW['gasoline'] / 100
# Maya's made-up 2019 month (dollar amounts made up; each one moves by its real FRED change)
MAYA = [('rent', 1200), ('electric', 110), ('heat_gas', 70), ('groceries', 450), ('eating_out', 150),
        ('gasoline', 140), ('phone', 80)]
MAYA0 = sum(v for _, v in MAYA)
MAYA1 = sum(v * NOW[k] / 100 for k, v in MAYA)
MAYA_PCT = (MAYA1 / MAYA0 - 1) * 100


def load(sid, start='2019-11-01'):
    rows = []
    for r in list(csv.reader(open(os.path.join(HERE, 'data', 'ep18_raw', f'{sid}.csv'))))[1:]:
        if len(r) == 2 and r[1] not in ('', '.') and start <= r[0] <= D['now']:
            rows.append((r[0], float(r[1])))
    return rows


TOYS = load('CUUR0000SERE01')
TOYS100 = [(d, 100 * v / TOYS[0][1]) for d, v in TOYS]  # Oct 2025 has no value (no CPI that month); the line joins Sep-Nov
TOY_YAGO = dict(TOYS100)['2025-11-01']


def usd(v, cents=True):
    return f'${v:,.2f}' if cents else f'${v:,.0f}'


def pc(v):
    return f'{abs(v):.1f}%'


# ------------------------------------------------------------ palette --
WALL = ((18, 60, 68), (11, 43, 49))
WALL2 = ((22, 52, 70), (12, 34, 48))
OAK, OAK_D, OAK_L = (138, 90, 54), (110, 69, 41), (168, 116, 74)
PAPER = (246, 239, 223)
PAPER_D = (222, 210, 186)
INK = (35, 38, 46)
RED = (232, 72, 59)
AMBER = (242, 169, 59)
MINTC = (43, 182, 115)
MUTE = (160, 182, 186)
CREAM = (250, 245, 235)
NUM, LAB = 'DMSerif', 'Nunito'


def tone(k):
    """Color for a bill by how it did against the all-items average."""
    v = NOW[k]
    return MINTC if v < 100 else (RED if v >= ALL else AMBER)


# ------------------------------------------------------------ helpers --
def spring(u, w=16.0):
    if u <= 0:
        return 0.0
    return 1 - (1 + w * u) * math.exp(-w * u)


def at(x, i, f=0.0):
    if i >= len(x.L):
        return 1e9
    return x.L[i] + f * (x.E[i] - x.L[i])


def rise(c, x, y, s, size, col, t, t0, fam=LAB, wt=800, anchor='mm', w=15, out=None):
    """Mask-rise label: springs up from below its baseline, exits in a quarter second after `out`."""
    k = spring(t - t0, w)
    if out is not None and t > out:
        k *= clamp(1 - (t - out) / 0.25)
    if k <= 0.003:
        return 0
    c.text(x, y + 18 * (1 - min(1, k)), s, size, col, wt, anchor, a=clamp(k), family=fam, shadow=False)
    return k


def pill(c, x, y, s, col, k, size=18, fg=INK):
    if k <= 0.01:
        return
    sc = 0.85 + 0.15 * clamp(k)
    f = font(int(size * sc), 800, LAB, 1)
    w = f.getlength(s) + 30
    c.rrect(x - w / 2, y - size * 0.95 * sc, x + w / 2, y + size * 0.95 * sc, size * sc, col, a=clamp(k))
    c.text(x, y, s, int(size * sc), fg, 800, a=clamp(k), family=LAB, shadow=False)


def roll(t, t0, a, b, d=1.2):
    """Count-up that rolls only while moving, then settles hard."""
    u = clamp((t - t0) / d)
    return lerp(a, b, 1 - (1 - u) ** 3)


def room(c, t, table_y=470):
    """Mail-day kitchen: faint wallpaper stripes on the wall, oak table edge with planks."""
    for i, xx in enumerate(range(-40, 1320, 80)):
        c.line([(xx, 0), (xx, table_y)], (255, 255, 255, 9 if i % 2 else 5), 26)
    u = (t % 6.0) / 6.0  # soft window light drifting across the wall, one pass every 6 s
    lx = -300 + 1900 * u
    c.poly([(lx, 0), (lx + 170, 0), (lx + 20, table_y), (lx - 150, table_y)], (255, 244, 214, 34))
    c.rrect(-10, table_y, 1290, 740, 0, OAK)
    c.line([(-10, table_y + 2), (1290, table_y + 2)], OAK_L, 4)
    for yy in (table_y + 70, table_y + 150):
        c.line([(-10, yy), (1290, yy)], OAK_D, 2)
    c.rrect(-10, table_y - 4, 1290, table_y + 4, 0, (0, 0, 0, 40))


def postmark(c, x, y, year, col, k, r=40):
    if k <= 0.01:
        return
    rr = r * (1.25 - 0.25 * clamp(k))
    c.circle(x, y, rr, None, col, 3, a=k)
    c.circle(x, y, rr * 0.78, None, col, 1.5, a=k)
    c.text(x, y - rr * 0.22, 'NOV', int(rr * 0.34), col, 900, a=k, family=LAB, shadow=False)
    c.text(x, y + rr * 0.22, str(year), int(rr * 0.4), col, 900, a=k, family=LAB, shadow=False)


def stamp(c, x, y, s, col, k, size=34):
    """Rubber stamp that slams in (scale 1.4 -> 1) with a hard stop."""
    if k <= 0.01:
        return
    sc = 1 + 0.4 * (1 - clamp(k * 1.4))
    f = font(int(size * sc), 900, LAB, 1)
    w = f.getlength(s) + 34 * sc
    h = size * 1.5 * sc
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 10 * sc, (255, 255, 255, 30), col, 4 * sc, a=clamp(k * 2))
    c.text(x, y, s, int(size * sc), col, 900, a=clamp(k * 2), family=LAB, shadow=False)


def envelope(c, cx, cy, s, t, t_in, t_now, key, label=None, then=100.0, now=None, stamp_s=None):
    """The hero: a 2019 bill envelope that slides in, opens, and is re-stamped 2026 while its window rolls to now."""
    k = spring(t - t_in, 13)
    if k <= 0.005:
        return
    now = NOW[key] if now is None else now
    y = cy + 240 * (1 - k)
    w, h = 470 * s, 270 * s
    x0, y0, x1, y1 = cx - w / 2, y - h / 2, cx + w / 2, y + h / 2
    c.rrect(x0 + 8, y0 + 12, x1 + 8, y1 + 12, 16 * s, (0, 0, 0, 70), a=k)
    c.rrect(x0, y0, x1, y1, 16 * s, PAPER, PAPER_D, 2, a=k)
    ko = spring(t - (t_now - 0.5), 11)
    tip = y0 + h * 0.42 * (1 - 2 * ko)
    c.poly([(x0 + 6 * s, y0 + 2), (x1 - 6 * s, y0 + 2), (cx, tip)], mix(PAPER, PAPER_D, 0.55 if ko < 0.5 else 0.9),
           PAPER_D, 2, a=k)
    col = tone(key) if key in NOW else INK
    c.icon(ICONS.get(key, 'mail'), x0 + 46 * s, y0 + 50 * s, 40 * s, INK, a=k)
    c.text(x0 + 76 * s, y0 + 50 * s, label or NAMES.get(key, key.upper()), int(22 * s), INK, 900, 'lm', a=k,
           family=LAB, shadow=False)
    wx0, wy0, wx1, wy1 = x0 + 34 * s, y0 + 118 * s, x1 - 34 * s, y1 - 30 * s
    c.rrect(wx0, wy0, wx1, wy1, 10 * s, (255, 255, 255), (190, 178, 152), 2, a=k)
    v = roll(t, t_now, then, now)
    live = t >= t_now
    c.text(cx, (wy0 + wy1) / 2 + 4 * s, usd(v), int(64 * s), col if live else INK, 400, a=k, family=NUM, shadow=False)
    c.text(wx0 + 12 * s, wy0 + 16 * s, 'NOV 2026' if live else 'NOV 2019', int(13 * s), (130, 120, 100), 900, 'lm',
           a=k, family=LAB, shadow=False)
    postmark(c, x1 - 58 * s, y0 + 58 * s, 2019, (120, 112, 96), k * (1 - 0.6 * spring(t - t_now, 10)), 38 * s)
    postmark(c, x1 - 70 * s, y0 + 66 * s, 2026, col, spring(t - t_now - 0.2, 18), 40 * s)
    if stamp_s is not False:
        sp = stamp_s or (('+' if PCT.get(key, 0) >= 0 else '-') + pc(PCT[key]))
        stamp(c, x1 - 40 * s, y1 + 6 * s, sp, col, spring(t - t_now - 1.3, 20), int(30 * s))


def board(c, t, done, enter=0.3, hot=None):
    """Persistent anchor: the fridge board pill with 8 bill slots that fill as each is priced."""
    k = spring(t - enter, 12)
    if k <= 0:
        return
    x0, y0, x1, y1 = 940, 22, 1256, 74
    c.rrect(x0, y0 - 8 * (1 - k), x1, y1 - 8 * (1 - k), 14, (6, 22, 26, 215), (70, 110, 116), 1.5, a=k)
    c.text(x0 + 14, y0 + 15, f'BILLS PRICED  {len(done)} OF 8', 11, MUTE, 900, 'lm', a=k, family=LAB, shadow=False)
    for i, key in enumerate(ORDER):
        cx = x0 + 26 + i * 37
        cy = y1 - 18
        if key in done:
            kk = 1 if key != hot else spring(t - enter - 0.4, 14)
            c.circle(cx, cy, 13 * (0.6 + 0.4 * kk), tone(key), a=k)
            c.icon(ICONS[key], cx, cy, 15, CREAM, a=k * kk)
        else:
            c.circle(cx, cy, 12, None, (70, 110, 116), 1.5, a=k)


def corner(c, t, mood='happy', look=(0.6, -0.3), wave=False, a=1.0):
    """Penny reads the bills with us: a small hop and a new glance every 2.5 s, so no frame ever freezes."""
    ph = (t % 2.5) / 2.5
    hop = 18 * math.sin(math.pi * clamp(ph / 0.22)) if ph < 0.22 else 0
    looks = [(0.7, -0.3), (0.2, -0.8), (0.9, 0.1), (-0.4, -0.6)]
    lk = looks[int(t / 2.5) % 4] if look == (0.6, -0.3) else look
    penny(c, 74, 538 - hop, 34, t, mood, look=lk, a=a, wave=wave, scale_y=1 - 0.08 * (ph > 0.22) * math.exp(-30 * (ph - 0.22)))


def source(c, t, s, t0=0.6):
    k = spring(t - t0, 10)
    c.text(1252, 596, s, 11, (230, 214, 190), 700, 'rm', a=0.8 * k, family=LAB, shadow=False)


def heading(c, t, s, t0=0.15, y=110, col=CREAM, size=40):
    rise(c, 640, y, s, size, col, t, t0, fam=NUM, wt=400)


# --------------------------------------------------------------- scenes --
def s_hook(c, x):
    t = x.t
    room(c, t)
    L1, LP, L2, L3 = (at(x, i) for i in range(1, 5))  # LP = promise, L2 = Maya, L3 = pivot
    for j, s in enumerate(('8 BILLS, PRICED', 'THE BIGGEST JUMP', 'DID PAY KEEP UP?')):
        kk = spring(t - LP - 0.4 - 1.2 * j, 14) * (1 - clamp((t - L2) / 0.3))
        pill(c, 300 + 340 * j, 540, s, (CREAM, AMBER, MINTC)[j], kk, 22)
    # 0-1: the payoff picture is already on screen at frame 0, rolling from $100 to today's price
    big = 1 - spring(t - L2, 9)
    if big > 0.01:
        a = big
        envelope(c, 640, 300, 1.15, t, -1.0, 0.45, 'all', label='YOUR BILLS', stamp_s='+' + pc(PCT['all']))
        kc = spring(t - L1, 13)
        for i, (xx, yr, col) in enumerate(((210, 2019, (120, 112, 96)), (1070, 2026, RED))):
            kk = spring(t - 2.3 - 1.2 * i, 13) * a
            if kk <= 0.01:
                continue
            cy = 280 + 30 * (1 - kk)
            c.rrect(xx - 74, cy - 80, xx + 74, cy + 80, 14, CREAM, (190, 178, 152), 2, a=kk)
            c.rrect(xx - 74, cy - 80, xx + 74, cy - 38, 14, col, a=kk)
            c.text(xx, cy - 59, 'NOVEMBER', 15, CREAM, 900, a=kk, family=LAB, shadow=False)
            c.text(xx, cy + 18, str(yr), 46, INK, 400, a=kk, family=NUM, shadow=False)
        pill(c, 640, 88, 'SAME STUFF  ·  SAME MONTH  ·  7 YEARS APART', CREAM, kc * a, 18)
        return
    # 2: Maya's stack fans out across the table, one envelope per beat
    rise(c, 640, 92, "MAYA'S NOVEMBER BILLS", 34, CREAM, t, L2 + 0.1, fam=NUM, wt=400)
    pill(c, 640, 140, 'MADE-UP EXAMPLE  ·  COLUMBUS, OHIO  ·  SUNDAY NIGHT', (12, 34, 40), spring(t - L2 - 0.6, 12), 13,
         fg=MUTE)
    for i, key in enumerate(ORDER):
        kk = spring(t - L2 - 0.4 - 0.3 * i, 14)
        if kk <= 0.01:
            continue
        cx = 120 + i * 126
        cy = 330 + 30 * abs(i - 3.5) / 3.5 + 120 * (1 - kk)
        c.rrect(cx - 72 + 5, cy - 54 + 7, cx + 72 + 5, cy + 54 + 7, 8, (0, 0, 0, 60), a=kk)
        c.rrect(cx - 72, cy - 54, cx + 72, cy + 54, 8, PAPER, PAPER_D, 1.5, a=kk)
        c.poly([(cx - 70, cy - 53), (cx + 70, cy - 53), (cx, cy - 8)], PAPER_D, a=kk)
        c.icon(ICONS[key], cx, cy + 20, 38, INK, a=kk)
        mystery = {'heat_gas': '+' + pc(PCT['heat_gas']), 'phone': '+' + pc(PCT['phone'])}
        q = spring(t - L3 - (0.3 if key == 'heat_gas' else 1.6), 16) if key in mystery else 0
        if q > 0.01:
            stamp(c, cx, cy - 100, mystery[key], RED if key == 'heat_gas' else AMBER, q, 28)
    q3 = spring(t - L3 - 2.9, 14)
    if q3 > 0.01:
        cx, cy = 1180, 330
        c.rrect(cx - 56, cy - 48 - 20 * (1 - q3), cx + 56, cy + 48, 10, MINTC, a=q3)
        c.icon('gift', cx, cy - 4, 46, CREAM, a=q3)
        stamp(c, cx, cy - 100, 'CHEAPER?', MINTC, q3, 24)


def s_rules(c, x):
    t = x.t
    room(c, t)
    board(c, t, SEQ[:2], 0.4)
    corner(c, t, 'happy')
    L1, L2, L3 = at(x, 1), at(x, 2), at(x, 3)
    heading(c, t, 'How we priced it', 0.2)
    # 1: thousands of price tags, the CPI tag cloud (deterministic positions)
    if t < L2 + 0.3:
        out = clamp((t - L2) / 0.3)
        a = 1 - out
        for i in range(48):
            kk = spring(t - L1 - 0.08 * i, 16) * a
            if kk <= 0.01:
                continue
            col_ = i % 8
            gx, gy = 190 + (col_ * 128) + (18 if (i // 8) % 2 else 0), 200 + (i // 8) * 52
            c.rrect(gx - 44, gy - 16, gx + 44, gy + 16, 8, PAPER, PAPER_D, 1.2, a=kk)
            c.circle(gx - 32, gy, 4, OAK_D, a=kk)
            c.text(gx + 6, gy, f'${(i * 37) % 90 + 1}', 14, INK, 900, a=kk, family=LAB, shadow=False) if False else \
                c.line([(gx - 18, gy), (gx + 30, gy)], (190, 178, 152), 3, a=kk)
        kq = spring(t - L1 - 0.6, 12) * a
        pill(c, 640, 540, 'CONSUMER PRICE INDEX  =  THE MONTHLY PRICE CHECK', AMBER, kq, 18)
        return
    # 2-3: November vs November, and the one unit: $100
    for i, (xx, yr, col) in enumerate(((330, 2019, (120, 112, 96)), (950, 2026, RED))):
        kk = spring(t - L2 - 0.2 - 0.6 * i, 13)
        if kk <= 0.01:
            continue
        cy = 300 + 30 * (1 - kk)
        c.rrect(xx - 110, cy - 120, xx + 110, cy + 120, 16, CREAM, (190, 178, 152), 2, a=kk)
        c.rrect(xx - 110, cy - 120, xx + 110, cy - 60, 16, col, a=kk)
        c.text(xx, cy - 90, 'NOVEMBER', 22, CREAM, 900, a=kk, family=LAB, shadow=False)
        c.text(xx, cy + 10, str(yr), 66, INK, 400, a=kk, family=NUM, shadow=False)
        v = '$100' if i == 0 else ('?' if t < L3 + 1.0 else 'SAME STUFF')
        c.text(xx, cy + 78, v, 28 if i == 0 or v == '?' else 22, col, 900, a=kk * spring(t - L3, 12), family=LAB,
               shadow=False)
    ka = spring(t - L2 - 1.0, 12)
    if ka > 0.01:
        c.line([(470, 300), (470 + 330 * ka, 300)], CREAM, 5)
        if ka > 0.9:
            c.poly([(808, 300), (786, 288), (786, 312)], CREAM)
    rise(c, 640, 262, 'SAME MONTH', 18, CREAM, t, L2 + 1.3, wt=900)
    rise(c, 640, 342, 'NOT SEASONALLY ADJUSTED', 12, MUTE, t, L2 + 1.8, wt=900)
    source(c, t, 'Data: FRED, St. Louis Fed (BLS CPI, U.S. city average)', L2)


def bill_scene(keys, extra=None, sub=None):
    """Factory: one or two envelopes, re-stamped on the line that names each price."""
    def draw(c, x):
        t = x.t
        room(c, t)
        done_before = SEQ[:SEQ.index(keys[0])]
        tn = [at(x, ln, 0.25) for _, ln in keys_lines]
        done = done_before + [k for k, tt in zip(keys, tn) if t >= tt + 1.3]
        board(c, t, done, 0.3, hot=done[-1] if done and done[-1] in keys else None)
        if len(keys) == 1:
            envelope(c, 430 if extra else 640, 290, 1.0, t, 0.2, tn[0], keys[0])
        else:
            for j, k in enumerate(keys):
                envelope(c, 345 + 590 * j, 290, 0.92, t, 0.2 + 0.35 * j, tn[j], k)
        if extra:
            extra(c, x, tn)
        mood = 'shocked' if any(NOW[k] > 144 and t > tt + 1.3 for k, tt in zip(keys, tn)) else 'happy'
        corner(c, t, mood)
        if sub:
            source(c, t, sub)
    keys_lines = [(k, ln) for k, ln in keys]
    keys = [k for k, _ in keys]
    return draw


def x_rent(c, x, tn):
    t = x.t
    L2, L3 = at(x, 2), at(x, 3)
    kd = spring(t - L2 - 0.3, 12) * (1 - clamp((t - L3 - 6) / 0.3))
    if kd > 0.01:
        cx, cy = 980, 290
        c.rrect(cx - 130, cy - 170, cx + 130, cy + 160, 12, (60, 40, 30), a=kd)
        c.rrect(cx - 112, cy - 152, cx + 112, cy + 160, 8, (176, 84, 58), a=kd)
        for yy in (cy - 120, cy - 20, cy + 80):
            c.rrect(cx - 92, yy, cx + 92, yy + 70, 6, None, (140, 62, 42), 3, a=kd)
        c.circle(cx + 80, cy + 20, 9, AMBER, a=kd)
        k1 = spring(t - L2 - 0.8, 14)
        pill(c, cx, cy - 60, f'{usd(RENT0, False)} A MONTH IN 2019', CREAM, k1 * kd, 16)
        k2 = spring(t - L2 - 2.4, 14)
        pill(c, cx, cy + 10, f'ABOUT {usd(RENT1, False)} NOW', RED, k2 * kd, 22, fg=CREAM)
        rise(c, cx, cy + 205, 'MADE-UP RENT, REAL PRICE CHANGE', 12, CREAM, t, L2 + 1.0, wt=900)
    k3 = spring(t - at(x, 3, 0.55), 14)
    pill(c, 430, 520, f'+{pc(YY["rent"])} IN THE LAST YEAR ALONE', AMBER, k3, 17)


def x_power(c, x, tn):
    t = x.t
    L3, L4 = at(x, 3), at(x, 4)
    k = spring(t - at(x, 2, 0.7), 14)
    if k > 0.01:
        cx, cy = 935, 128
        c.rrect(cx - 120, cy - 22, cx + 120, cy + 22, 22, RED, a=k)
        c.text(cx, cy, '#1 BIGGEST JUMP', 20, CREAM, 900, a=k, family=LAB, shadow=False)
    kk = spring(t - L3 - 0.3, 12)
    if kk > 0.01:
        c.rrect(260, 470, 1020, 560, 16, (6, 22, 26, 225), a=kk)
        c.text(450, 515, 'SKIP A DINNER OUT?', 20, CREAM, 900, a=kk, family=LAB, shadow=False)
        c.text(830, 515, 'SKIP HEAT IN DECEMBER?', 20, AMBER, 900, a=spring(t - L3 - 1.6, 12), family=LAB,
               shadow=False)
    pill(c, 640, 600 - 14, 'SUBSCRIBE  ·  ONE EVERYDAY PRICE CHECK EVERY WEEK', RED, spring(t - L4 - 0.2, 12) *
         (1 - clamp((t - L4 - 7) / 0.3)), 15, fg=CREAM)


def x_grocery(c, x, tn):
    t = x.t
    L2, L3 = at(x, 2), at(x, 3)
    # the bag fills layer by layer while the envelope rolls
    bx, by = 985, 330
    kb = spring(t - 0.5, 11)
    if kb > 0.01:
        c.poly([(bx - 120, by - 120), (bx + 120, by - 120), (bx + 145, by + 150), (bx - 145, by + 150)], (196, 160, 112),
               (150, 116, 76), 2, a=kb)
        fill = clamp((t - tn[0]) / 1.4)
        layers = [(MINTC, 'PRODUCE'), (AMBER, 'BREAD'), (CREAM, 'DAIRY'), (RED, 'MEAT')]
        for j, (col, nm) in enumerate(layers):
            f = clamp(fill * 4 - j)
            if f <= 0:
                continue
            top = by + 140 - 62 * j - 58 * f
            c.rrect(bx - 128 + 4 * j, top, bx + 128 - 4 * j, by + 140 - 62 * j, 6, col, a=kb * 0.92)
            c.text(bx, top + 29 * f, nm, 13, INK, 900, a=kb * f, family=LAB, shadow=False)
    # eggs: real average prices
    ke = spring(t - L2 - 0.2, 13) * (1 - clamp((t - L3 - 5) / 0.3))
    if ke > 0.01:
        c.rrect(300, 470, 980, 568, 16, (6, 22, 26, 230), a=ke)
        c.icon('egg', 340, 519, 34, CREAM, a=ke)
        c.text(470, 504, 'A DOZEN EGGS', 14, MUTE, 900, a=ke, family=LAB, shadow=False)
        c.text(470, 534, f'{usd(EGG0)}  to  {usd(EGG1)}', 24, CREAM, 400, a=ke, family=NUM, shadow=False)
        pill(c, 700, 519, f'+{I["eggs"]["pct"]:.0f}% SINCE 2019', RED, spring(t - L2 - 2.0, 14) * ke, 15, fg=CREAM)
        pill(c, 880, 519, f'-{pc(YY["eggs"])} THIS YEAR', MINTC, spring(t - L2 - 4.5, 14) * ke, 15, fg=CREAM)
    kw = spring(t - at(x, 4, 0.35), 13)
    if kw > 0.01:
        c.rrect(330, 478, 950, 560, 16, (6, 22, 26, 230), a=kw)
        c.icon('shopping-bag', 372, 519, 32, CREAM, a=kw)
        c.text(420, 519, 'WEEKLY RUN', 15, MUTE, 900, 'lm', a=kw, family=LAB, shadow=False)
        c.text(780, 519, f'$150  to  {usd(roll(t, at(x, 4, 0.45), 150, CART1, 1.0), False)}', 30, CREAM, 400, a=kw,
               family=NUM, shadow=False)


def x_eatout(c, x, tn):
    t = x.t
    L2 = at(x, 2)
    k = spring(t - L2, 12)
    if k <= 0.01:
        return
    x0, w = 760, 420
    for j, (key, lab) in enumerate((('groceries', 'COOK IT'), ('eating_out', 'ORDER IT'))):
        y = 190 + 110 * j
        g = spring(t - L2 - 0.3 - 0.8 * j, 10)
        c.text(x0, y - 30, lab, 16, CREAM, 900, 'lm', a=k, family=LAB, shadow=False)
        c.rrect(x0, y - 14, x0 + w, y + 22, 8, (255, 255, 255, 30), a=k)
        ww = w * (NOW[key] - 90) / 60 * g
        c.rrect(x0, y - 14, x0 + ww, y + 22, 8, AMBER if j == 0 else RED, a=k)
        c.text(x0 + ww + 10, y + 4, usd(roll(t, L2 + 0.3 + 0.8 * j, 100, NOW[key], 1.0)), 24, CREAM, 400, 'lm', a=k * g,
               family=NUM, shadow=False)
    pill(c, x0 + 210, 430, 'SAME $100, NOVEMBER 2019', CREAM, spring(t - L2 - 2.0, 14), 14)


def x_car(c, x, tn):
    t = x.t
    L3 = at(x, 3)
    for j, key in enumerate(('gasoline', 'used_car')):
        k = spring(t - at(x, 1 + j, 0.75), 13)
        if k <= 0.01:
            continue
        cx, cy = 345 + 590 * j, 505
        up = YY[key] > 0
        col = RED if up else MINTC
        c.rrect(cx - 150, cy - 28, cx + 150, cy + 28, 14, (6, 22, 26, 225), a=k)
        dy = 1 if up else -1
        c.poly([(cx - 118, cy + 12 * dy), (cx - 98, cy - 12 * dy), (cx - 78, cy + 12 * dy)], col, a=k)
        c.text(cx + 14, cy, f'{"+" if up else "-"}{pc(YY[key])} IN ONE YEAR', 17, col, 900, a=k, family=LAB, shadow=False)
    kq = spring(t - L3 - 0.3, 12)
    pill(c, 640, 120, 'FILLING THE TANK  vs  BUYING THE CAR', CREAM, kq * (1 - clamp((t - at(x, 4)) / 0.3)), 15)
    kf = spring(t - at(x, 4, 0.4), 13)
    pill(c, 640, 120, f'ONE FILL-UP:  $40  TO  {usd(roll(t, at(x, 4, 0.5), 40, FILL1, 1.0), False)}', AMBER, kf, 22)


def x_phone(c, x, tn):
    t = x.t
    L2, L3 = at(x, 2), at(x, 3)
    k = spring(t - L3, 12)
    if k > 0.01:
        x0, w = 770, 410
        for j, (key, lab) in enumerate((('phone', 'YOUR PHONE'), ('all', 'EVERYTHING ON AVERAGE'))):
            y = 220 + 100 * j
            g = spring(t - L3 - 0.3 - 0.9 * j, 10)
            c.text(x0, y - 30, lab, 15, CREAM, 900, 'lm', a=k, family=LAB, shadow=False)
            c.rrect(x0, y - 14, x0 + w, y + 22, 8, (255, 255, 255, 30), a=k)
            ww = w * PCT[key] / 35 * g
            c.rrect(x0, y - 14, x0 + max(ww, 4), y + 22, 8, AMBER if j == 0 else CREAM, a=k)
            c.text(x0 + ww + 10, y + 4, '+' + pc(PCT[key]), 22, CREAM, 900, 'lm', a=k * g, family=LAB, shadow=False)
        pill(c, 975, 430, 'RELATIVE TO EVERYTHING ELSE: CHEAPER', MINTC, spring(t - L3 - 3.0, 14), 14, fg=CREAM)
    kc = spring(t - L2 - 0.2, 12) * (1 - clamp((t - L3) / 0.3))
    if kc > 0.01:
        c.rrect(760, 200, 1200, 380, 16, (6, 22, 26, 225), a=kc)
        c.text(980, 250, 'THE INDEX PRICES', 18, MUTE, 900, a=kc, family=LAB, shadow=False)
        c.text(980, 290, 'THE SAME SERVICE', 30, CREAM, 400, a=kc, family=NUM, shadow=False)
        c.text(980, 336, 'your own plan may have changed', 15, AMBER, 800, a=kc, family=LAB, shadow=False)


def s_toys(c, x):
    t = x.t
    room(c, t)
    board(c, t, ORDER, 0.3)
    corner(c, t, 'happy', wave=t > at(x, 1, 0.6))
    L1, L2, L3 = at(x, 1), at(x, 2), at(x, 3)
    heading(c, t, 'One thing got cheaper', 0.15, y=120)
    envelope(c, 330, 330, 0.88, t, 0.3, at(x, 1, 0.35), 'toys', stamp_s='-' + pc(PCT['toys']))
    # the real monthly line, Nov 2019 = 100
    box = (650, 200, 1200, 440)
    k = spring(t - L2 + 0.2, 10)
    if k > 0.01:
        c.rrect(box[0] - 20, box[1] - 30, box[2] + 20, box[3] + 40, 14, (6, 22, 26, 225), a=k)
        lo, hi = 85, 105
        yy = lambda v: lerp(box[3], box[1], (v - lo) / (hi - lo))  # noqa: E731
        c.line([(box[0], yy(100)), (box[2], yy(100))], (255, 255, 255, 70), 2, a=k)
        c.text(box[0] + 4, yy(100) - 12, '2019 PRICE', 11, MUTE, 900, 'lm', a=k, family=LAB, shadow=False)
        n = len(TOYS100)
        m = max(2, int(n * clamp((t - L2) / 3.0)))
        pts = [(lerp(box[0], box[2], i / (n - 1)), yy(v)) for i, (_, v) in enumerate(TOYS100[:m])]
        c.line(pts, MINTC, 4, a=k)
        c.circle(pts[-1][0], pts[-1][1], 6, CREAM, a=k)
        c.text(box[0], box[3] + 22, '2019', 13, MUTE, 900, 'lm', a=k, family=LAB, shadow=False)
        c.text(box[2], box[3] + 22, '2026', 13, MUTE, 900, 'rm', a=k, family=LAB, shadow=False)
        kj = spring(t - L3 - 0.2, 14)
        if kj > 0.01:
            pill(c, box[2] - 80, yy(TOYS100[-1][1]) - 40, f'+{pc(YY["toys"])} THIS YEAR', AMBER, kj, 14)
            ya = yy(TOY_YAGO)
            pill(c, box[2] - 150, ya + 30, f'A YEAR AGO: {usd(TOY_YAGO)}', MINTC, spring(t - L3 - 1.6, 14), 13, fg=CREAM)
    source(c, t, 'Toys CPI (CUUR0000SERE01), November 2019 = $100', L2)


def s_ladder(c, x):
    t = x.t
    room(c, t, table_y=560)
    board(c, t, ORDER, 0.3)
    L1, L2, L3 = at(x, 1), at(x, 2), at(x, 3)
    heading(c, t, 'All eight bills, lined up', 0.1, y=70, size=34)
    x0, x1 = 330, 1130
    xv = lambda v: lerp(x0, x1, (v - 100) / 60)  # noqa: E731
    span = max(0.1, at(x, 1, 1.0) - L1)
    for i, key in enumerate(RANK):
        y = 130 + i * 52
        k0 = spring(t - 0.4 - 0.25 * i, 14)
        if k0 <= 0.01:
            continue
        k = spring(t - L1 - span * (i / 8) + 0.2, 12)
        c.icon(ICONS[key], 60, y, 26, CREAM, a=k0)
        c.text(84, y, NAMES[key], 17, CREAM, 900, 'lm', a=k0, family=LAB, shadow=False)
        c.rrect(x0, y - 16, x1, y + 16, 8, (255, 255, 255, 22), a=k0)
        if k <= 0.01:
            continue
        ww = (xv(NOW[key]) - x0) * clamp(k)
        c.rrect(x0, y - 16, x0 + max(ww, 6), y + 16, 8, tone(key), a=k)
        c.text(x0 + ww + 10, y, usd(NOW[key]), 20, CREAM, 400, 'lm', a=k, family=NUM, shadow=False)
    kd = spring(t - L2 - 0.2, 12)
    if kd > 0.01:
        xa = xv(ALL)
        yy = 112
        while yy < 112 + 8 * 52 * kd:
            c.line([(xa, yy), (xa, min(yy + 12, 112 + 8 * 52))], CREAM, 3)
            yy += 20
        pill(c, xa, 536, f'EVERYTHING: {usd(ALL)}', CREAM, kd, 14)
    kq = spring(t - L3 - 0.3, 12)
    if kq > 0.01:
        pill(c, 640, 100, f'{len(ABOVE)} OF 8 ABOVE THE AVERAGE', RED, kq, 16, fg=CREAM)


def s_month(c, x):
    """Receipt & Recipe: Maya's month prints line by line, 2019 column then the 2026 column, total rolls."""
    t = x.t
    room(c, t)
    board(c, t, ORDER, 0.3)
    L1, L2, L3 = at(x, 1), at(x, 2), at(x, 3)
    heading(c, t, "Maya's month, added up", 0.15, y=70, size=34)
    n = len(MAYA)
    kr = spring(t - 0.3, 10)
    rx0, rx1 = 330, 950
    top = 110
    length = 70 + 44 * n + 90
    shown = clamp((t - L1) / max(0.5, at(x, 1, 0.85) - L1))
    h = (40 + (44 * n + 30) * shown + (60 if t > L1 + 0.2 and shown >= 1 else 0)) * kr
    h = min(length, h)
    c.rrect(rx0 + 8, top + 10, rx1 + 8, top + h + 10, 6, (0, 0, 0, 70), a=kr)
    c.rrect(rx0, top, rx1, top + h, 6, (252, 250, 244), a=kr)
    zz = rx0
    while zz < rx1:  # torn bottom edge
        c.poly([(zz, top + h), (zz + 10, top + h + 9), (zz + 20, top + h)], (252, 250, 244), a=kr)
        zz += 20
    c.text(rx0 + 30, top + 26, 'MAYA  ·  ONE MONTH', 15, (120, 112, 96), 900, 'lm', a=kr, family=LAB, shadow=False)
    c.text(rx1 - 230, top + 26, 'NOV 2019', 15, (120, 112, 96), 900, 'mm', a=kr, family=LAB, shadow=False)
    k26 = spring(t - L2, 12)
    c.text(rx1 - 90, top + 26, 'NOV 2026', 15, RED, 900, 'mm', a=kr * k26, family=LAB, shadow=False)
    for i, (key, v) in enumerate(MAYA):
        ki = clamp(shown * n - i)
        if ki <= 0:
            continue
        y = top + 70 + 44 * i
        c.icon(ICONS[key], rx0 + 44, y, 22, INK, a=ki)
        c.text(rx0 + 70, y, NAMES[key], 16, INK, 900, 'lm', a=ki, family=LAB, shadow=False)
        c.text(rx1 - 230, y, usd(v, False), 24, INK, 400, a=ki, family=NUM, shadow=False)
        kj = spring(t - L2 - 0.25 * i, 14)
        if kj > 0.01:
            c.text(rx1 - 90, y, usd(v * NOW[key] / 100, False), 24, tone(key), 400, a=kj, family=NUM, shadow=False)
    if shown >= 1:
        y = top + 70 + 44 * n + 10
        kt = spring(t - L1 - 0.2 - (at(x, 1, 0.85) - L1), 12)
        c.line([(rx0 + 24, y - 18), (rx1 - 24, y - 18)], (190, 178, 152), 2, a=kt)
        c.text(rx0 + 70, y + 8, 'TOTAL', 20, INK, 900, 'lm', a=kt, family=LAB, shadow=False)
        c.text(rx1 - 230, y + 8, usd(MAYA0, False), 28, INK, 400, a=kt, family=NUM, shadow=False)
        if t > L2:
            tv = roll(t, L2 + 0.25 * n, MAYA0, MAYA1, 1.4)
            c.text(rx1 - 90, y + 8, usd(tv, False), 28, RED, 400, a=k26, family=NUM, shadow=False)
    k3 = spring(t - L3 - 0.2, 14)
    if k3 > 0.01:
        stamp(c, 1100, 300, f'+{pc(MAYA_PCT)}', RED, k3, 34)
        pill(c, 1100, 380, f'+{usd(MAYA1 - MAYA0, False)} A MONTH', CREAM, spring(t - L3 - 1.4, 14), 17)
    corner(c, t, 'shocked' if t > L3 else 'happy')
    source(c, t, 'Made-up amounts. Each line moves by its real FRED price change, Nov 2019 to Nov 2026.', L1)


def s_pay(c, x):
    t = x.t
    room(c, t, table_y=500)
    board(c, t, ORDER, 0.3)
    L1, L2, L3, L4 = (at(x, i) for i in range(1, 5))
    heading(c, t, 'Did pay keep up?', 0.15, y=86)
    # Loot reveal: the paycheck chest charges, bursts, and the hourly pay rolls up
    cx, cy = 330, 380
    kc = spring(t - 0.3, 11)
    burst_t = L1 + 1.2
    if kc > 0.01 and t < L3 + 0.4:
        a = kc * (1 - clamp((t - L3) / 0.4))
        shake = 3 * math.sin(t * 60) * clamp((t - L1) / 1.2) * (t < burst_t)
        c.rrect(cx - 130 + shake, cy - 20, cx + 130 + shake, cy + 110, 14, (122, 72, 38), (80, 46, 24), 3, a=a)
        c.rrect(cx - 130 + shake, cy + 30, cx + 130 + shake, cy + 50, 0, AMBER, a=a)
        lid = spring(t - burst_t, 14)
        c.rrect(cx - 136, cy - 70 - 60 * lid, cx + 136, cy - 14 - 60 * lid, 18, (140, 84, 44), (80, 46, 24), 3, a=a)
        if lid > 0.01:
            c.ellipse(cx, cy - 34, 120 * lid, 22 * lid, (255, 214, 102, 120), a=a)
            for i in range(14):
                ang = -math.pi * (0.1 + 0.8 * i / 13)
                u = clamp((t - burst_t - 0.02 * i) / 0.9)
                px = cx + math.cos(ang) * 260 * u
                py = cy - 30 + math.sin(ang) * 230 * u + 260 * u * u
                c.circle(px, py, 14, AMBER, (180, 110, 20), 2, a=a * (1 - u))
        wv = roll(t, burst_t, WAGE0, WAGE1, 1.4) if t >= burst_t else WAGE0
        c.text(cx, cy - 235, usd(wv), 64, CREAM if t < burst_t else MINTC, 400, a=a, family=NUM, shadow=False)
        c.text(cx, cy - 185, 'AVERAGE HOURLY PAY  ·  NOV ' + ('2026' if t >= burst_t else '2019'), 13, MUTE, 900,
               a=a, family=LAB, shadow=False)
    # pay vs prices bars, per $100 of 2019
    kb = spring(t - L2, 12)
    if kb > 0.01:
        x0, w = 640, 520
        for j, (val, lab, col) in enumerate(((I['wage']['per100'], 'PAY', MINTC), (ALL, 'PRICES', RED))):
            y = 220 + 100 * j
            g = spring(t - L2 - 0.4 - 0.9 * j, 10)
            c.text(x0, y - 32, lab, 17, CREAM, 900, 'lm', a=kb, family=LAB, shadow=False)
            c.rrect(x0, y - 16, x0 + w, y + 20, 8, (255, 255, 255, 25), a=kb)
            ww = w * (val - 100) / 40 * g
            c.rrect(x0, y - 16, x0 + max(ww, 4), y + 20, 8, col, a=kb)
            c.text(x0 + ww + 10, y + 2, usd(val), 24, CREAM, 400, 'lm', a=kb * g, family=NUM, shadow=False)
        pill(c, x0 + 260, 412, 'PER $100 OF NOVEMBER 2019', CREAM, spring(t - L2 - 2.2, 14), 13)
    # the bills you can't skip rose faster than the average raise
    k3 = spring(t - L3 - 0.4, 12)
    if k3 > 0.01:
        for j, key in enumerate(('heat_gas', 'electric', 'gasoline')):
            kk = spring(t - L3 - 0.6 - 0.5 * j, 14)
            pill(c, 220 + 0 * j, 250 + 70 * j, f'{NAMES[key]}  +{pc(PCT[key])}', RED, kk * (1 - clamp((t - L4) / .3)),
                 16, fg=CREAM)
    # do-it-yourself check
    k4 = spring(t - L4 - 0.3, 12)
    if k4 > 0.01:
        c.rrect(80, 200, 560, 450, 18, CREAM, a=k4)
        c.text(320, 240, 'QUICK CHECK', 16, (120, 112, 96), 900, a=k4, family=LAB, shadow=False)
        c.text(320, 300, '2019 hourly pay  x  1.31', 26, INK, 400, a=k4, family=NUM, shadow=False)
        ke = spring(t - L4 - 2.5, 14)
        c.text(320, 360, f'$20.00  to  {usd(PAY20)}', 34, RED, 400, a=k4 * ke, family=NUM, shadow=False)
        c.text(320, 410, 'just to buy the same things', 15, (120, 112, 96), 800, a=k4 * ke, family=LAB, shadow=False)
    corner(c, t, 'happy' if t < L3 else 'proud', wave=L2 < t < L3)
    source(c, t, 'Pay: CEU0500000003 (NSA). Prices: CPIAUCNS. November 2019 vs November 2026.', L1)


def s_recap(c, x):
    t = x.t
    room(c, t)
    board(c, t, ORDER, 0.2)
    L1, L2 = at(x, 1), at(x, 2)
    if t < L1 + 0.3:
        a = 1 - clamp((t - L1) / 0.3)
        heading(c, t, 'Every $100 of 2019, today', 0.1, y=96, size=36)
        rows = [('all', usd(ALL)), ('heat_gas', '+' + pc(PCT['heat_gas'])), ('phone', '+' + pc(PCT['phone'])),
                ('toys', '-' + pc(PCT['toys'])), ('wage', '+' + pc(PCT['wage']))]
        labs = {'all': 'EVERYTHING', 'heat_gas': 'BIGGEST: HEAT', 'phone': 'SMALLEST: PHONE', 'toys': 'CHEAPER: TOYS',
                'wage': 'AVERAGE PAY'}
        for i, (key, val) in enumerate(rows):
            kk = spring(t - 0.4 - 1.5 * i, 13) * a
            if kk <= 0.01:
                continue
            y = 170 + i * 74
            col = MINTC if key in ('toys', 'wage') else (RED if key == 'heat_gas' else (AMBER if key == 'phone' else CREAM))
            c.rrect(300, y - 28 + 14 * (1 - kk), 980, y + 28 + 14 * (1 - kk), 14, (6, 22, 26, 225), a=kk)
            c.icon(ICONS.get(key, 'wallet'), 340, y, 28, col, a=kk)
            c.text(372, y, labs[key], 19, CREAM, 900, 'lm', a=kk, family=LAB, shadow=False)
            c.text(950, y, val, 30, col, 400, 'rm', a=kk, family=NUM, shadow=False)
        corner(c, t, 'happy')
        return
    kq = spring(t - L1, 12)
    c.rrect(240, 190, 1040, 400, 24, (6, 22, 26, 240), AMBER, 3, a=kq)
    c.text(640, 255, 'WHICH OF YOUR BILLS', 40, CREAM, 400, a=kq, family=NUM, shadow=False)
    c.text(640, 310, 'JUMPED THE MOST?', 40, AMBER, 400, a=kq, family=NUM, shadow=False)
    rise(c, 640, 365, 'TELL ME IN THE COMMENTS', 18, MUTE, t, at(x, 1, 0.5), wt=900)
    penny(c, 1110, 470, 46, t, 'happy', look=(-0.7, -0.4), a=kq, wave=True)
    ks = spring(t - L2, 12)
    pill(c, 640, 470, 'SUBSCRIBE FOR A NEW PRICE CHECK EVERY WEEK', RED, ks, 18, fg=CREAM)
    rise(c, 640, 525, 'Education only, not financial advice.', 14, MUTE, t, at(x, 2, 0.5), wt=700)


def bill(keys, extra=None, sub=None):
    return bill_scene(keys, extra, sub)


# --------------------------------------------------------------- script --
SCENES = [
    dict(draw=s_hook, bg=WALL, cam=(1.0, 1.04), lines=[
        f"!Your $100 of bills now costs {usd(ALL, False)}.",
        "Same stuff, same month. November 2019, against November 2026.",
        "By the end, you'll know what eight everyday bills cost today, which one rose the most, and whether the "
        "average paycheck kept up. Explained simply.",
        "Picture Maya, a made-up bus driver in Columbus, Ohio. It's Sunday night, and she's opening eight bills at "
        "the kitchen table.",
        f"!But her bills didn't climb together. One jumped {pc(PCT['heat_gas'])}. One barely moved. And one thing on "
        "her list now costs less than it did in 2019.",
    ], punch=lambda L: [0.5, L[4] + 0.3],
        sfx=lambda L: [(0.45, 'tick'), (0.9, 'tick'), (1.75, 'hit'), (L[1] + 0.1, 'pop'), (L[1] + 0.6, 'pop')]
        + [(L[2] + 0.4 + 1.2 * j, 'pop') for j in range(3)] + [(L[3] + 0.1, 'whoosh')]
        + [(L[3] + 0.45 + 0.3 * i, 'tick') for i in range(8)]
        + [(L[4] + 0.35, 'hit'), (L[4] + 1.65, 'pop'), (L[4] + 2.95, 'ding')]),
    dict(draw=s_rules, bg=WALL, chapter='How we priced it', lines=[
        "Before the other six, the ground rules, in one breath.",
        "Every number here comes from the Consumer Price Index. Think of it as the government's monthly price check "
        "on thousands of things people buy. I pulled each series from FRED, the St. Louis Fed's free data library.",
        "We compare November with November, so holiday sales and winter heating can't tilt the result.",
        f"And we use one simple unit. If you spent {{$100|a hundred dollars}} on something in November 2019, what "
        "does the same thing cost this November?",
    ], sfx=lambda L: [(0.2, 'whoosh')] + [(L[1] + 0.1 + 0.4 * i, 'tick') for i in range(6)]
        + [(L[2] + 0.2, 'pop'), (L[2] + 0.8, 'pop'), (L[2] + 1.0, 'whoosh'), (L[3] + 0.1, 'ding')]),
]
SC_RENT = dict(draw=None, bg=WALL2, chapter='The biggest bill: rent', lines=[
    "Now the biggest bill of all for most renters. Rent takes more of the month than anything else.",
    f"{{$100|A hundred dollars}} of rent in November 2019 is {usd(NOW['rent'])} today. Up {pc(PCT['rent'])}.",
    f"Put that on a real lease. A rent of {usd(RENT0, False)} a month back then would be about {usd(RENT1, False)} "
    "now, for the same kind of place.",
    f"Over a full year, that's about {usd(round(RENT_YR, -2), False)} more for the same home. And it hasn't stopped: rent is up "
    f"{pc(YY['rent'])} in just the last twelve months.",
], punch=lambda L: [L[1] + 1.6],
    sfx=lambda L: [(0.2, 'whoosh'), (L[1] + 0.25, 'tick'), (L[1] + 1.55, 'hit'), (L[2] + 0.3, 'whoosh'),
                   (L[2] + 1.1, 'pop'), (L[2] + 2.7, 'pop'), (L[3] + 0.2, 'ding')])
SC_RENT['draw'] = bill([('rent', 1)], x_rent, 'Rent of primary residence, CUUR0000SEHA')
SC_POWER = dict(draw=bill([('electric', 1), ('heat_gas', 2)], x_power,
                          'Electricity CUUR0000SEHF01  ·  Utility gas service CUUR0000SEHF02'),
                bg=WALL2, chapter='Power and heat: the biggest jump', lines=[
    "Let's start with the biggest surprise: the bills that keep the lights on.",
    f"Electricity: {{$100|a hundred dollars}} then, {usd(NOW['electric'])} now. Up {pc(PCT['electric'])}.",
    f"And if your home is heated with natural gas, that bill grew even faster. {{$100|A hundred dollars}} then, "
    f"{usd(NOW['heat_gas'])} now. Up {pc(PCT['heat_gas'])}, the biggest jump of all eight bills.",
    "These are also the hardest to cut. You can skip a dinner out. It's much harder to skip heat in December.",
    "If side-by-side numbers like these help, subscribe. Every week, we price one more thing you pay for.",
], punch=lambda L: [L[2] + 3.0],
    sfx=lambda L: [(0.2, 'whoosh'), (0.55, 'whoosh'), (L[1] + 0.3, 'tick'), (L[1] + 1.55, 'hit'),
                   (L[2] + 0.4, 'tick'), (L[2] + 1.65, 'hit'), (L[2] + 2.5, 'ding'), (L[3] + 0.3, 'pop'),
                   (L[3] + 1.6, 'pop'), (L[4] + 0.2, 'ding')])
SC_FOOD = dict(draw=bill([('groceries', 1)], x_grocery, 'Food at home CUUR0000SAF11  ·  Eggs APU0000708111'),
               bg=WALL, chapter='The grocery bag', lines=[
    "Next, the grocery bag.",
    f"{{$100|A hundred dollars}} of groceries in November 2019 costs {usd(NOW['groceries'])} now. Up "
    f"{pc(PCT['groceries'])}.",
    f"Eggs show how bumpy one aisle can get. A dozen averaged {usd(EGG0)} in November 2019 and {usd(EGG1)} this "
    f"November. That's {I['eggs']['pct']:.0f}% more than in 2019, even after falling {pc(YY['eggs'])} over the last "
    "year.",
    "So a price can drop this year and still sit far above where it started.",
    f"For a whole cart, that adds up fast. A {{$150|hundred-and-fifty-dollar}} weekly grocery run in 2019 is about "
    f"{usd(CART1, False)} for the same bags today.",
], sfx=lambda L: [(0.2, 'whoosh'), (L[1] + 0.25, 'tick'), (L[1] + 1.55, 'hit'), (L[2] + 0.2, 'whoosh'),
                  (L[2] + 2.0, 'pop'), (L[2] + 4.5, 'down'), (L[3] + 0.2, 'ding')])
SC_OUT = dict(draw=bill([('eating_out', 1)], x_eatout, 'Food away from home, CUUR0000SEFV'), bg=WALL2,
              chapter='Dinner out', lines=[
    "Eating out climbed faster than cooking at home.",
    f"{{$100|A hundred dollars}} at restaurants in November 2019 is {usd(NOW['eating_out'])} today. Up "
    f"{pc(PCT['eating_out'])}.",
    f"Line the two up. The same {{$100|hundred dollars}} of 2019 food is about {usd(NOW['groceries'], False)} to cook "
    f"yourself and {usd(NOW['eating_out'], False)} to have it cooked for you.",
    "A restaurant bill pays for the food, plus the people and the place that serve it. Seven years later, that "
    "extra part grew faster.",
], sfx=lambda L: [(0.2, 'whoosh'), (L[1] + 0.25, 'tick'), (L[1] + 1.55, 'hit'), (L[2] + 0.3, 'pop'),
                  (L[2] + 1.1, 'pop'), (L[3] + 0.3, 'ding')])
SC_CAR = dict(draw=bill([('gasoline', 1), ('used_car', 2)], x_car,
                        'Gasoline CUUR0000SETB01  ·  Used cars and trucks CUUR0000SETA02'),
              bg=WALL, chapter='The car, two ways', lines=[
    "Now the car, which shows up twice in a budget: the fuel, and the car itself.",
    f"Gasoline: {{$100|a hundred dollars}} of gas in November 2019 costs {usd(NOW['gasoline'])} now. Up "
    f"{pc(PCT['gasoline'])}. And a big piece of that is recent: gas is up {pc(YY['gasoline'])} from a year ago.",
    f"Used cars went the other way lately. {{$100|A hundred dollars}} of used car in 2019 is {usd(NOW['used_car'])} "
    f"now, up {pc(PCT['used_car'])}. But over the last year, used car prices fell {pc(YY['used_car'])}.",
    "So this year, buying the car got a little cheaper, while filling it got a lot more expensive.",
    f"In pump terms, a {{$40|forty-dollar}} fill-up in late 2019 takes about {usd(FILL1, False)} today.",
], punch=lambda L: [L[1] + 4.0],
    sfx=lambda L: [(0.2, 'whoosh'), (0.55, 'whoosh'), (L[1] + 0.3, 'tick'), (L[1] + 1.55, 'hit'),
                   (L[1] + 3.0, 'pop'), (L[2] + 0.4, 'tick'), (L[2] + 1.65, 'pop'), (L[2] + 3.4, 'down'),
                   (L[3] + 0.3, 'ding')])
SC_PHONE = dict(draw=bill([('phone', 1)], x_phone, 'Telephone services CUUR0000SEED  ·  All items CPIAUCNS'),
                bg=WALL2, chapter='The bill that barely moved', lines=[
    "Remember the bill that barely moved? It's probably in your pocket.",
    f"Your phone. {{$100|A hundred dollars}} of phone service in November 2019 is {usd(NOW['phone'])} now. Up just "
    f"{pc(PCT['phone'])} in seven years.",
    "One honest note: the index prices the same service over time. Your own bill can still be higher if your plan "
    "changed.",
    f"But compare it with everything else. Over the same seven years, prices overall rose {pc(PCT['all'])}. So next "
    "to the rest of your budget, the phone actually got cheaper.",
], punch=lambda L: [L[1] + 1.6],
    sfx=lambda L: [(0.2, 'whoosh'), (L[1] + 0.25, 'tick'), (L[1] + 1.55, 'ding'), (L[2] + 0.3, 'pop'),
                   (L[3] + 0.3, 'pop'), (L[3] + 1.2, 'pop'), (L[3] + 3.0, 'ding')])
SCENES.insert(1, SC_POWER)
SCENES += [SC_RENT, SC_FOOD, SC_OUT, SC_CAR, SC_PHONE]
SCENES += [
    dict(draw=s_toys, bg=WALL, chapter='One thing got cheaper', lines=[
        "And the one thing on Maya's list that costs less than in 2019? The gifts.",
        f"{{$100|A hundred dollars}} of toys in November 2019 costs {usd(NOW['toys'])} today. Slightly less, seven "
        "years later.",
        "Here's the real monthly line, with November 2019 set to a hundred.",
        f"Toys did jump {pc(YY['toys'])} this past year. But they started from so low that a year ago, the same toys "
        f"cost about {usd(TOY_YAGO, False)}. It's not a monthly bill, but in December, it counts.",
    ], punch=lambda L: [L[1] + 1.6],
        sfx=lambda L: [(0.2, 'whoosh'), (L[1] + 0.3, 'tick'), (L[1] + 1.6, 'ding'), (L[2] + 0.2, 'whoosh'),
                       (L[3] + 0.4, 'pop'), (L[3] + 2.0, 'pop')]),
    dict(draw=s_ladder, bg=WALL2, chapter='All eight bills, lined up', lines=[
        "Now let's line all eight bills up, from the biggest jump to the smallest.",
        f"Heating gas, {usd(NOW['heat_gas'], False)}. Electricity and gasoline, both about {usd(NOW['electric'], False)}. "
        f"Eating out, {usd(NOW['eating_out'], False)}. Rent, {usd(NOW['rent'], False)}. Groceries, "
        f"{usd(NOW['groceries'], False)}. Used cars, {usd(NOW['used_car'], False)}. And the phone, "
        f"{usd(NOW['phone'], False)}.",
        f"The dashed line is the average for everything people buy: {usd(ALL)}.",
        f"{len(ABOVE)} of your eight bills sit above that line. So if your budget is mostly rent, power, heat, food "
        "and gas, your own increase may be bigger than the headline number.",
    ], sfx=lambda L: [(0.2, 'whoosh')] + [(L[1] + 0.3 + i * 1.1, 'tick') for i in range(8)]
        + [(L[2] + 0.2, 'whoosh'), (L[3] + 0.3, 'hit')]),
    dict(draw=s_month, bg=WALL, chapter="Maya's month, added up", lines=[
        "Now let's go back to Maya's kitchen table and add up one whole month.",
        f"Her made-up 2019 month: {usd(1200, False)} of rent, {{$110|a hundred and ten}} for electricity, "
        f"{{$70|seventy}} for heat, {{$450|four hundred fifty}} of groceries, {{$150|a hundred fifty}} eating out, "
        f"{{$140|a hundred forty}} of gas, and an {{$80|eighty-dollar}} phone bill. That's {usd(MAYA0, False)}.",
        f"Same bills, same habits, priced this November: about {usd(MAYA1, False)}.",
        f"That's {pc(MAYA_PCT)} more, or about {usd(MAYA1 - MAYA0, False)} a month, to live the exact month she lived "
        "in 2019.",
    ], punch=lambda L: [L[3] + 0.3],
        sfx=lambda L: [(0.3, 'whoosh')] + [(L[1] + 0.5 + 1.3 * i, 'tick') for i in range(7)]
        + [(L[2] + 0.25 * i, 'pop') for i in range(7)] + [(L[3] + 0.3, 'hit'), (L[3] + 1.6, 'pop')]),
    dict(draw=s_pay, bg=WALL2, chapter='Did pay keep up?', lines=[
        "Which brings us to the big question. Did pay keep up with all of that?",
        f"Average hourly pay for private-sector workers was {usd(WAGE0)} in November 2019. This November, it's "
        f"{usd(WAGE1)}. Up {pc(PCT['wage'])}. Over a 40-hour week, that's {usd(WAGE0 * 40, False)} then and "
        f"{usd(WAGE1 * 40, False)} now.",
        f"Prices overall rose {pc(PCT['all'])}. So on average, yes. Every {{$100|hundred dollars}} of 2019 pay is now "
        f"{usd(I['wage']['per100'])}, against {usd(ALL)} of prices.",
        f"But an average hides a lot. Maya's month rose {pc(MAYA_PCT)}, a bit more than that average raise, "
        "because heat, electricity and gasoline, the bills that are hardest to skip, all rose faster.",
        f"Here's a quick check you can do yourself. Take your hourly pay from late 2019 and multiply it by 1.31. If "
        f"you made {{$20|twenty dollars}} an hour then, you'd need about {usd(PAY20)} today just to buy the same things.",
    ], punch=lambda L: [L[1] + 1.2, L[2] + 1.5],
        sfx=lambda L: [(0.3, 'whoosh'), (L[1] + 0.2, 'riser'), (L[1] + 1.2, 'hit'), (L[2] + 0.4, 'pop'),
                       (L[2] + 1.3, 'pop'), (L[3] + 0.6, 'pop'), (L[3] + 1.1, 'pop'), (L[3] + 1.6, 'pop'),
                       (L[4] + 0.3, 'whoosh'), (L[4] + 2.5, 'ding')]),
    dict(draw=s_recap, bg=WALL, chapter='Recap', tail=1.4, lines=[
        f"Quick recap. Every {{$100|hundred dollars}} of everyday spending in 2019 costs {usd(ALL)} now. Heating gas "
        f"rose the most, {pc(PCT['heat_gas'])}. The phone barely moved, {pc(PCT['phone'])}. Toys got a little "
        f"cheaper. And average pay rose {pc(PCT['wage'])}.",
        "!Now your turn. Which of your bills jumped the most since 2019? Tell me in the comments.",
        "If this helped you see your own budget a little clearer, tap subscribe. This video is education only, not "
        "financial advice.",
    ], punch=lambda L: [L[1] + 0.3],
        sfx=lambda L: [(0.4 + 1.5 * i, 'pop') for i in range(5)] + [(L[1] + 0.2, 'hit'), (L[2] + 0.3, 'ding')]),
]


def check_numbers():
    script = ' '.join(l for sc in SCENES for l in sc['lines'])
    words = len(script.split())
    for sid, s_ in D['sources'].items():
        assert s_['url'] == f'https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&cosd=2019-01-01', sid
        assert s_['last'] == '2026-11-01', sid
    assert D['base'] == '2019-11-01' and D['now'] == '2026-11-01' and D['fetched'][:10] == '2026-12-16'
    ids = {k: v['id'] for k, v in I.items()}
    assert ids == {'rent': 'CUUR0000SEHA', 'electric': 'CUUR0000SEHF01', 'heat_gas': 'CUUR0000SEHF02',
                   'groceries': 'CUUR0000SAF11', 'eating_out': 'CUUR0000SEFV', 'gasoline': 'CUUR0000SETB01',
                   'used_car': 'CUUR0000SETA02', 'phone': 'CUUR0000SEED', 'toys': 'CUUR0000SERE01',
                   'airfare': 'CUUR0000SETG01', 'all': 'CPIAUCNS', 'wage': 'CEU0500000003',
                   'coffee': 'APU0000717311', 'eggs': 'APU0000708111'}
    raw = {k: (v['base'], v['now']) for k, v in I.items()}
    assert raw['rent'] == (335.819, 452.596) and raw['electric'] == (210.365, 305.957)
    assert raw['heat_gas'] == (171.629, 266.646) and raw['groceries'] == (241.726, 323.57)
    assert raw['eating_out'] == (287.255, 402.163) and raw['gasoline'] == (232.575, 337.531)
    assert raw['used_car'] == (137.407, 177.193) and raw['phone'] == (90.172, 97.313)
    assert raw['toys'] == (30.012, 29.959) and raw['all'] == (257.208, 336.04)
    assert raw['wage'] == (28.26, 38.22) and raw['eggs'] == (1.405, 2.301)
    for k, v in I.items():  # every derived value recomputed from the raw November values
        assert abs(v['per100'] - 100 * v['now'] / v['base']) < 0.005 and abs(v['pct'] - (v['now'] / v['base'] - 1) * 100) < 0.05
    assert NOW == {**NOW, 'rent': 134.77, 'electric': 145.44, 'heat_gas': 155.36, 'groceries': 133.86,
                   'eating_out': 140.0, 'gasoline': 145.13, 'used_car': 128.95, 'phone': 107.92, 'toys': 99.82,
                   'all': 130.65}
    assert {k: PCT[k] for k in ORDER + ['toys', 'all', 'wage']} == {
        'rent': 34.8, 'electric': 45.4, 'heat_gas': 55.4, 'groceries': 33.9, 'eating_out': 40.0, 'gasoline': 45.1,
        'used_car': 29.0, 'phone': 7.9, 'toys': -0.2, 'all': 30.6, 'wage': 35.2}
    assert (YY['rent'], YY['gasoline'], YY['used_car'], YY['eggs'], YY['toys']) == (3.0, 22.2, -4.9, -19.5, 8.7)
    assert round(ALL) == 131 and round(PCT['all']) == 31                     # "now costs $130.65" / title "31%"
    assert RANK == ['heat_gas', 'electric', 'gasoline', 'eating_out', 'rent', 'groceries', 'used_car', 'phone']
    assert max(ORDER, key=lambda k: PCT[k]) == 'heat_gas' and min(ORDER, key=lambda k: PCT[k]) == 'phone'
    assert round(NOW['electric']) == 145 and round(NOW['gasoline']) == 145      # "both about $145"
    assert ABOVE == ['rent', 'electric', 'heat_gas', 'groceries', 'eating_out', 'gasoline'] and len(ABOVE) == 6
    assert round(RENT1) == 1617 and RENT0 == 1200
    assert (usd(EGG0), usd(EGG1), round(I['eggs']['pct'])) == ('$1.41', '$2.30', 64)
    assert round(NOW['groceries']) == 134 and round(NOW['eating_out']) == 140
    assert NOW['toys'] < 100 and round(TOY_YAGO) == 92 and TOYS100[0][0] == '2019-11-01' and len(TOYS100) == 84 and '2025-10-01' not in dict(TOYS100)
    assert (WAGE0, WAGE1, I['wage']['per100']) == (28.26, 38.22, 135.24) and PCT['wage'] > PCT['all']
    assert all(PCT[k] > PCT['wage'] for k in ('heat_gas', 'electric', 'gasoline'))   # "rose faster than that raise"
    assert round(ALL / 100, 2) == 1.31 and usd(PAY20) == '$26.13'
    assert 2026 - 2019 == 7 and len(ORDER) == 8
    assert round(RENT_YR, -1) == 5010 and usd(round(RENT_YR, -2), False) == '$5,000' and usd(CART1, False) == '$201'
    assert usd(FILL1, False) == '$58' and (usd(WAGE0 * 40, False), usd(WAGE1 * 40, False)) == ('$1,130', '$1,529')
    assert MAYA0 == 2200 and usd(MAYA1, False) == '$2,988' and round(MAYA_PCT, 1) == 35.8
    assert usd(MAYA1 - MAYA0, False) == '$788' and MAYA_PCT > PCT['wage']
    for s_ in ('not financial advice', 'made-up', 'By the end', 'in the comments', 'subscribe', 'Explained simply',
               'same service'):
        assert s_.lower() in script.lower(), s_
    assert script.count('not financial advice') == 1
    assert len(SCENES[0]['lines'][0].lstrip('!').split()) < 8 and 'By the end' in SCENES[0]['lines'][2]
    for banned in ('because of', 'caused by', 'will rise', 'will fall', 'you should', 'guarantee', 'greed',
                   'tariff', 'the fed'):
        assert banned not in script.lower(), banned
    you = sum(script.lower().split().count(w) for w in ('you', 'your', "you're", "you'll", "you'd"))
    print(f'numbers check: OK  ({words} words, {len(script)} chars, you/your {you / words * 100:.1f} per 100)  '
          f'all {ALL}  heat {NOW["heat_gas"]}  phone {NOW["phone"]}  toys {NOW["toys"]}  pay +{PCT["wage"]}%')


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
    """One grid image of every scene at each line end and mid-line, using the voiced timings when they exist."""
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
    if '--stills' in sys.argv:
        stills()
        sys.exit()
    only = [int(a) for a in sys.argv[sys.argv.index('--only') + 1].split(',')] if '--only' in sys.argv else None
    out_mp4 = os.environ.get('EP_OUT', os.path.join(OUT, f'{SLUG}.mp4'))
    total, chapters = build(SCENES, out_mp4, BUILD, only=only, srt_path=os.path.join(OUT, f'{SLUG}.en.srt'))
    with open(os.path.join(OUT, 'ep18_chapters.txt'), 'w') as f:
        for a, name in chapters:
            f.write(f'{fmt_time(a)} {name}\n')
    print(f'total {total / 60:.2f} min')
