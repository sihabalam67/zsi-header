"""Episode 22: How Credit Cards Make Money. $160 Billion a Year  (evergreen "how X actually makes money", Sun Dec 20 2026)

Angle: follow one $100 dinner swipe, then every other dollar a credit card earns, through a brass pneumatic-tube money
room. Four machines run inside every card: the swipe fee (paid by the store), interest (paid by people who carry a
balance), fees (late and annual), and the rewards that flow back out. We size each one with the regulators' own
numbers, ask who really pays for "free" rewards (the midpoint re-hook), check how profitable the business is, and end
with which machines a cardholder can switch off. Education only: how the business works, never what to buy.

What this video does better than the last one (ep21 rent vs buy, 10:10, 1,510 words, 4.0 you-words per 100):
1. Format: the animated "How X Actually Makes Money" business breakdown (Marcus Explains "How Pawn Shops Actually
   Make Money", 525K, 14.2x) framed around the viewer's own card, and longer: ~1,900 words for 12-13 minutes (ep21 ran
   10:10; the winners run 15-26), split into more, shorter scenes so no device sits on screen past ~100 s.
2. The strongest device opens chapter 1 (the Tube Splitter: three $100 capsules on three cards, the bank's cut shoots
   up to the vault: $2.60 / $2.10 / 27 cents), the hook opens on the finished payoff picture (the machine already
   built, money already split) and the midpoint re-hook is a promised question ("who pays for your rewards?") answered
   with a Coins-as-Data stack (1 coin = $4 billion) and two made-up cardholders.
3. New look and type (pneumatic-tube money room, new font pairing Big Shoulders + Work Sans), a background that moves
   on the 0.5 s beat by itself (capsules in the wall pipes, indicator lamps), and the you-rate kept >= 4 per 100.

    python3 channel/ep22_card_money.py [--check] [--plan] [--pace] [--stills] [--only 3,5]

CREATIVE BRIEF
<inputs>    channel/data/ep22_numbers.json from channel/fetch_ep22.py (every phrase asserted in the saved source text):
            CFPB Consumer Credit Card Market report (Dec 30, 2025; 2024 data): interest $160B (2022 $105B, +52%; cardholders
            +9%), fees $31.3B (2022 $25.4B, +23%), late $17.0B, annual $8.7B, rewards $47.5B (points $23.9B, cash back
            $16.6B, miles $6.6B), 92% of general purpose spending on rewards cards, avg balance ~$5,300, APR 25.2% general
            purpose / 31.3% store cards, deep subprime 14% of accounts -> 40% of late fees, ~1/3 of spending on intro-promo
            cards, grace period + autopay sentences. Fed G.19 (Dec 7, 2026): card rate on accounts assessed interest 16.45%
            (2021) -> 22.36% (2026 Q3); all accounts 21.19%; personal loan 11.90%; new car 7.54%; revolving $1,361.3B (Oct).
            FRED TERMCBCCINTNS (cached): record 23.37% Aug 2024, series since Nov 1994. Fed card profitability report
            (Nov 2025): ROA 3.87% vs 1.38% all banks, interest income 13.94% / noninterest 6.34% of assets, provisions
            3.62%, 2009 -5.33%, top 10 issuers 83%, 64.5B transactions / $6.2T, >60% nearly always pay in full, 20% of
            accounts revolving 12 months hold ~2/3 of revolving balances. Visa USA interchange sheet (Oct 24, 2026):
            restaurant 2.60% premium / 2.10% traditional rewards; supermarket tier 0 1.18% + 5c / 1.65% + 5c; regulated
            debit 0.05% + 21c (+1c fraud) = 27c on $100.
<direction> Family: Money Machine (main) on a new "pneumatic-tube money room" look (base STYLE=paper, own backgrounds): bottle
            green walls #0C3E36 -> #06261F with deco pinstripe panels, a brass pipe along the top where capsules zip on the
            0.5 s beat, a row of indicator lamps that step on the beat, a floor band at y=600. Brass #D6A44C (pipes), cream
            #F6EEDC (labels), coral #FF6B5E (money to the bank), sky #6EC6FF (you), mint #7FE3A8 (money back to you), amber
            #FFBE3C (highlights). Fonts: Big Shoulders (headings, numbers) + Work Sans (labels): new pairing. Governing rule:
            money always travels inside capsules through brass tubes; coral = toward the bank, mint = back to you.
            Anchor: Penny as the tube-room operator (green eyeshade visor + brass badge; nothing like the "PENNY" channel's
            character) + the Money Map lamp panel top right (SWIPE / INTEREST / FEES / REWARDS light up as we cover them).
            Devices: Tube Splitter (hook + ch1, strongest), Rate Thermometer with the real 1994-2026 rate line (ch2), Fee
            Drawers (ch3), Coin Columns + Two Cardholders seesaw (midpoint re-hook, ch4), Profit Gauges + ROA bars (ch5),
            Four Switches (ch6), recap capsules.
            BANNED: purple/neon tech gradients, rockets, lens flares, particle spam, constant shake, plain crossfades,
            bouncy UI easing, fake HUD numbers, text over text, holds > 1 s without motion, made-up numbers (Alex and Jamie
            are made up and said so; every amount is sourced), real people, logos, card or bank brand art, "you should",
            predictions of rates.
<structure> 0:00 payoff picture (card -> junction -> $2.60 to the bank's vault), promise chips, $160B count-up, rewards gift
            "?", FOLLOW THE MONEY | The $2.60 swipe (Tube Splitter: 3 cards, $2.60 / $2.10 / 27c; grocery row; menu price;
            64.5B swipes; subscribe) | The big one (thermometer 16.45% -> 22.36%, record 23.37%, rate line; your $5,300 =
            $99/mo; $1.36T; $105B -> $160B; 14c vs 6c per $1 of assets) | Fee drawers ($17.0B / $8.7B / $5.6B = $31.3B; 14%
            -> 40%; store 31.3% vs 25.2%) | Who pays for rewards (re-hook; $47.5B split; 92%; coin columns 12 vs 40; Alex vs
            Jamie; 60% / 20% -> 2/3) | Is it a good business (gauges 3.87% vs 1.38%, ROA bars 2001-2024 with 2009, 3.62c,
            83%) | Your side of the machine (four switches, 1/3 promo, minimum-payment Short, 22.36 vs 11.90 vs 7.54) | Recap
<build>     PIL scenes via engine.build; critically damped springs; tubes that draw on; capsules that ride tubes; count-ups that
            settle hard; motion in the set itself on the beat; slow push on every scene.
<gotchas>   caption band from ~620: content above y=600. Penny hop window >= 0.3 of the 2.5 s cycle (pace sampler). Whisper
            writes money as digits: check low-coverage money lines by ear, don't re-voice. Promise = hook line 3. No
            "401(k)". Spell "27 cents" out (not $0.27). Budget capped with ELEVENLABS_CHAR_BUDGET.
<start>     --plan (voice) -> --pace -> --stills contact sheet -> critique -> fix -> full render
"""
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
from engine import (build, narrate, compose, font, clamp, lerp, mix, penny, person, pace_report)  # noqa: E402

TITLE = "How Credit Cards Make Money. $160 Billion a Year"
SLUG = 'ep22_card_money'
OUT = os.path.join(HERE, 'out')
BUILD = os.environ.get('EP_BUILD', os.path.join(HERE, 'build', SLUG))

# ------------------------------------------------------------------ data --
D = json.load(open(os.path.join(HERE, 'data', 'ep22_numbers.json')))
G, C, F, V = D['g19'], D['cfpb'], D['fed'], D['visa']
R21, RNOW = G['assessed'][0], G['assessed'][-1]          # 16.45, 22.36
RALL = G['all_accounts'][-1]                              # 21.19
PERS, CAR = G['personal24'][-1], G['car60'][-1]           # 11.90, 7.54
REV = G['revolving_sa']['Oct']                            # 1,361.3 ($ billions)
REC_D, REC = D['rate_record']                             # 2024-08-01, 23.37
SERIES = [(int(d[:4]) + (int(d[5:7]) - 1) / 12, v) for d, v in D['rate_series']]
PREM, BASIC = V['rest_premium'], V['rest_basic']           # % on a $100 restaurant bill
DEBIT = V['debit'][0] + V['debit'][1] + V['debit'][2]     # 0.05% of $100 + 21c + 1c = 27c
GROC_B = V['groc_basic'][0] + V['groc_basic'][1]           # $1.23
GROC_P = V['groc_premium'][0] + V['groc_premium'][1]       # $1.70
BAL = C['avg_balance']
INT_M = BAL * RNOW / 100 / 12
INT_Y = BAL * RNOW / 100
OTHER_FEES = C['fees'] - C['late'] - C['annual']
PER_REWARD = C['interest'] / C['rewards']
INC_SHARE = F['int_inc'] / (F['int_inc'] + F['nonint_inc'])
ROA_X = F['roa_card'] / F['roa_all']
COIN = 4  # one drawn coin = $4 billion
ROA = [(2001, 4.83), (2002, 6.06), (2003, 6.73), (2004, 6.30), (2005, 4.40), (2006, 7.65), (2007, 5.08), (2008, 2.60),
       (2009, -5.33), (2010, 2.41), (2011, 5.37), (2012, 4.80), (2013, 5.20), (2014, 4.94), (2015, 4.36), (2016, 4.04),
       (2017, 3.37), (2018, 3.79), (2019, 4.14), (2020, 2.40), (2021, 6.93), (2022, 4.68), (2023, 3.31), (2024, 3.87)]


def min_pay_months(bal=5000.0, apr=RALL):
    """The sx02 Short's minimum-payment math: minimum = interest + 1% of the balance, $25 floor."""
    r, m, paid = apr / 1200, 0, 0.0
    while bal > 0.005 and m < 1200:
        i = bal * r
        pay = min(bal + i, max(25.0, i + bal * 0.01))
        bal, paid, m = bal + i - pay, paid + pay, m + 1
    return m


MIN_YEARS = min_pay_months() / 12


def usd(v, d=0):
    return f'${v:,.{d}f}'


# ------------------------------------------------------------ palette --
BG = ((12, 62, 54), (6, 38, 31))
BG2 = ((14, 70, 61), (7, 44, 36))
BRASS, BRASS_L, BRASS_D = (214, 164, 76), (247, 216, 142), (128, 88, 32)
CREAM = (246, 238, 220)
CORAL = (255, 107, 94)
SKY = (110, 198, 255)
MINT = (127, 227, 168)
AMBER = (255, 190, 60)
INK = (12, 28, 25)
MUTE = (150, 192, 178)
PANEL = (8, 34, 29)
HEAD, LBL = 'BigShoulders', 'WorkSans'


# ------------------------------------------------------------ motion helpers --
def sp(u, w=15.0):
    """Spring that settles without overshoot (w = stiffness)."""
    return 0.0 if u <= 0 else 1 - (1 + w * u) * math.exp(-w * u)


def ln(x, i, f=0.0):
    if i >= len(x.L):
        return 1e9
    return x.L[i] + f * (x.E[i] - x.L[i])


def grow(t, t0, a, b, d=1.2):
    u = clamp((t - t0) / d)
    return lerp(a, b, 1 - (1 - u) ** 3)


def gone(t, t_out, d=0.22):
    return 1.0 if t < t_out else clamp(1 - (t - t_out) / d)


def word(c, x, y, s, size, col, t, t0, fam=LBL, wt=700, anchor='mm', leave=None, w=14):
    """Text rises through a mask line; leaves fast once `leave` passes."""
    k = sp(t - t0, w)
    if leave is not None:
        k *= gone(t, leave)
    if k <= 0.003:
        return 0
    c.text(x, y + 16 * (1 - min(1, k)), s, size, col, wt, anchor, a=clamp(k), family=fam, shadow=False)
    return k


def head(c, t, s, t0=0.15, y=88, size=46, col=CREAM, x=500, leave=None):
    word(c, x, y, s, size, col, t, t0, fam=HEAD, wt=800, leave=leave)


def tag(c, x, y, s, bg, k, size=17, fg=INK):
    """Rounded label pill."""
    if k <= 0.01:
        return
    s_ = 0.86 + 0.14 * clamp(k)
    f = font(int(size * s_), 700, LBL, 1)
    w = f.getlength(s) + 32
    c.rrect(x - w / 2, y - size * s_, x + w / 2, y + size * s_, size * s_, bg, a=clamp(k))
    c.text(x, y + 1, s, int(size * s_), fg, 700, a=clamp(k), family=LBL, shadow=False)


def plate(c, x, y, s, col, k, size=36):
    """Brass name plate that slams in from 1.35x with a hard stop."""
    if k <= 0.01:
        return
    s_ = 1 + 0.35 * (1 - clamp(k * 1.7))
    f = font(int(size * s_), 900, HEAD, 1)
    w = f.getlength(s) + 50 * s_
    h = size * 1.55 * s_
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 8, BRASS_D, BRASS_L, 3 * s_, a=clamp(k * 2))
    c.rrect(x - w / 2 + 6, y - h / 2 + 6, x + w / 2 - 6, y + h / 2 - 6, 5, None, BRASS, 1.5, a=clamp(k * 2))
    for sx in (x - w / 2 + 14, x + w / 2 - 14):
        c.circle(sx, y, 3.2 * s_, BRASS_L, a=clamp(k * 2))
    c.text(x, y + 2, s, int(size * s_), col, 900, a=clamp(k * 2), family=HEAD, shadow=False)


def big(c, x, y, label, val, col, k, size=72, lab=MUTE):
    if k <= 0.01:
        return
    c.text(x, y - size * 0.74, label, 15, lab, 700, a=k, family=LBL, shadow=False)
    c.text(x, y + 6 * (1 - k), val, size, col, 900, a=k, family=HEAD, shadow=False)


def src(c, t, s, t0=0.6):
    c.text(1252, 604, s, 11, MUTE, 600, 'rm', a=0.9 * sp(t - t0, 10), family=LBL, shadow=False)


def trace(pts, p):
    """Part of a polyline up to fraction p of its length; returns (points, end point)."""
    L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    goal, out, acc = sum(L) * clamp(p), [pts[0]], 0.0
    for i, l_ in enumerate(L):
        if acc + l_ <= goal:
            out.append(pts[i + 1])
            acc += l_
        else:
            u = (goal - acc) / l_ if l_ else 0
            out.append((lerp(pts[i][0], pts[i + 1][0], u), lerp(pts[i][1], pts[i + 1][1], u)))
            break
    return out, out[-1]


def tube(c, pts, p=1.0, w=18, a=1.0):
    """Brass pneumatic tube along a polyline, drawn on up to fraction p."""
    if p <= 0 or a <= 0.01:
        return
    q, _ = trace(pts, p)
    if len(q) < 2:
        return
    c.line(q, BRASS_D, w + 6, a=a)
    c.line(q, BRASS, w, a=a)
    c.line([(x_, y_ - w * 0.22) for x_, y_ in q], BRASS_L, max(2, w * 0.22), a=a * 0.8)
    for x_, y_ in q[1:-1]:  # brass collars at the joints
        c.circle(x_, y_, w * 0.75, BRASS_D, BRASS_L, 2, a=a)


def capsule(c, x, y, s, col, label=None, k=1.0, size=15):
    """A money capsule (rounded glass tube with end caps)."""
    if k <= 0.01:
        return
    w, h = 64 * s, 26 * s
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, h / 2, col, mix(col, INK, 0.45), 2.5, a=k)
    c.rrect(x - w / 2, y - h / 2, x - w / 2 + 11 * s, y + h / 2, 5 * s, BRASS, BRASS_D, 1.5, a=k)
    c.rrect(x + w / 2 - 11 * s, y - h / 2, x + w / 2, y + h / 2, 5 * s, BRASS, BRASS_D, 1.5, a=k)
    c.line([(x - w * 0.3, y - h * 0.22), (x + w * 0.25, y - h * 0.22)], (255, 255, 255), 2, a=k * 0.55)
    if label:
        c.text(x, y + 1, label, int(size * s), INK, 800, a=k, family=LBL, shadow=False)


def ride(c, pts, u, col, label=None, s=1.0, k=1.0):
    """Capsule riding a tube path at fraction u."""
    if 0 < u < 1:
        _, (x_, y_) = trace(pts, u)
        capsule(c, x_, y_, s, col, label, k)


def coin(c, x, y, r, col=AMBER, a=1.0, rim=None):
    c.ellipse(x, y, r, r * 0.38, mix(col, INK, 0.35), a=a)
    c.ellipse(x, y - r * 0.14, r, r * 0.38, col, rim or mix(col, INK, 0.45), 1.5, a=a)


def card(c, x, y, s, col, label='YOUR CARD', a=1.0, tilt=0.0):
    """A plain, brand-free credit card."""
    if a <= 0.01:
        return
    w, h = 190 * s, 120 * s
    c.rrect(x - w / 2, y - h / 2 + tilt, x + w / 2, y + h / 2 - tilt, 12 * s, col, mix(col, INK, 0.4), 2.5, a=a)
    c.rrect(x - w / 2, y - h * 0.22, x + w / 2, y - h * 0.06, 0, mix(col, INK, 0.25), a=a * 0.7)
    c.rrect(x - w * 0.38, y + h * 0.02, x - w * 0.18, y + h * 0.2, 4 * s, BRASS_L, BRASS_D, 1.5, a=a)
    for j in range(4):
        c.rrect(x - w * 0.38 + j * 30 * s, y + h * 0.3, x - w * 0.38 + j * 30 * s + 22 * s, y + h * 0.36, 2,
                (255, 255, 255), a=a * 0.6)
    c.text(x + w * 0.42, y - h * 0.34, label, int(13 * s), INK, 800, 'rm', a=a, family=LBL, shadow=False)


def vault(c, x, y, s, k=1.0, glow=0.0, label="YOUR CARD'S BANK"):
    if k <= 0.01:
        return
    w, h = 170 * s, 130 * s
    if glow > 0.01:
        c.circle(x, y, 120 * s, (255, 107, 94, 50), a=glow * k)
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 12, (60, 70, 72), (30, 36, 38), 3, a=k)
    c.circle(x, y, 40 * s, (90, 100, 104), BRASS, 4, a=k)
    for j in range(6):
        an = j * math.pi / 3
        c.line([(x, y), (x + math.cos(an) * 34 * s, y + math.sin(an) * 34 * s)], BRASS_L, 3, a=k)
    c.circle(x, y, 9 * s, BRASS, a=k)
    tag(c, x, y + h / 2 + 22, label, CORAL, k, 14)


def till(c, x, y, s, k=1.0, label='RESTAURANT'):
    if k <= 0.01:
        return
    c.rrect(x - 80 * s, y - 40 * s, x + 80 * s, y + 50 * s, 10, (232, 222, 200), (120, 110, 90), 3, a=k)
    c.rrect(x - 60 * s, y - 80 * s, x + 60 * s, y - 40 * s, 6, (40, 50, 48), (120, 110, 90), 2, a=k)
    c.text(x, y - 60 * s, '$100.00', int(18 * s), MINT, 800, a=k, family=LBL, shadow=False)
    for j in range(3):
        for i in range(4):
            c.rrect(x - 56 * s + i * 30 * s, y - 28 * s + j * 22 * s, x - 34 * s + i * 30 * s,
                    y - 12 * s + j * 22 * s, 3, (200, 190, 168), a=k)
    tag(c, x, y + 74 * s, label, CREAM, k, 14)


# ------------------------------------------------------------ the tube room --
def room(c, t, floor=True):
    """Bottle-green tube room: deco pinstripe panels, a brass pipe along the top with capsules zipping on the 0.5 s beat,
    indicator lamps stepping on the beat, a floor band. Something in the set moves on every beat."""
    beat = int(t * 2)
    for x in range(0, 1281, 160):
        c.line([(x, 34), (x, 600)], (255, 255, 255, 14), 2)
        c.line([(x + 8, 34), (x + 8, 600)], (255, 255, 255, 8), 1)
    c.rrect(0, 0, 1280, 34, 0, PANEL)
    c.line([(0, 22), (1280, 22)], BRASS_D, 14)
    c.line([(0, 22), (1280, 22)], BRASS, 9)
    c.line([(0, 19), (1280, 19)], BRASS_L, 2, a=0.7)
    for j in range(3):  # capsules racing along the top pipe
        u = ((t * 0.55 + j / 3) % 1.0)
        x_ = lerp(-60, 1340, u)
        c.rrect(x_ - 22, 15, x_ + 22, 29, 7, (CORAL, MINT, AMBER)[j], INK, 1.5, a=0.95)
    for i in range(16):  # lamp row on the beat
        on = (beat + i) % 8 == 0
        c.circle(40 + i * 80, 44, 4, AMBER if on else (60, 90, 80), a=1.0 if on else 0.7)
    if floor:
        c.rrect(0, 600, 1280, 720, 0, (5, 24, 20))
        c.line([(0, 600), (1280, 600)], BRASS_D, 3)
    sw = ((t % 7.0) / 7.0) * 1900 - 300  # slow glass reflection crossing the wall
    c.poly([(sw - 60, 34), (sw + 30, 34), (sw + 150, 600), (sw + 60, 600)], (255, 255, 255, 9))


MAP = ('SWIPE', 'INTEREST', 'FEES', 'REWARDS')


def money_map(c, t, lit, enter=0.25):
    """Persistent anchor: the Money Map panel (top right). Lamps light for what we've covered; `lit` = list of idx."""
    k = sp(t - enter, 12)
    if k <= 0.01:
        return
    x0, y0 = 968, 58
    yy = -10 * (1 - k)
    c.rrect(x0, y0 + yy, 1266, y0 + 58 + yy, 8, (6, 28, 24, 230), BRASS, 2, a=k)
    c.text(x0 + 12, y0 + 13 + yy, 'THE MONEY MAP', 10, MUTE, 700, 'lm', a=k, family=LBL, shadow=False)
    for i, s in enumerate(MAP):
        x = x0 + 40 + i * 72
        on = i in lit
        pulse = 0.6 + 0.4 * math.sin(t * 5) if (on and i == max(lit)) else 1.0
        c.circle(x, y0 + 32 + yy, 7, (AMBER if on else (50, 74, 66)), BRASS_D, 1.5, a=k * (pulse if on else 1))
        c.text(x, y0 + 48 + yy, s, 9, CREAM if on else MUTE, 700, a=k, family=LBL, shadow=False)


def operator(c, x, y, r, t, mood='happy', look=(0, 0), a=1.0, wave=False):
    """Penny as the tube-room operator: green eyeshade visor and a brass badge."""
    penny(c, x, y, r, t, mood, look=look, a=a, wave=wave)
    by = y - abs(math.sin(t * 3.2)) * r * 0.06
    c.poly([(x - r * 0.95, by - r * 0.55), (x + r * 0.95, by - r * 0.55), (x + r * 1.15, by - r * 0.3),
            (x - r * 1.15, by - r * 0.3)], (40, 170, 120, 200), (20, 90, 60), 1.5, a=a)
    c.rrect(x - r * 0.9, by - r * 0.62, x + r * 0.9, by - r * 0.52, 2, (20, 90, 60), a=a)
    c.circle(x + r * 0.5, by + r * 0.55, r * 0.16, BRASS_L, BRASS_D, 1.5, a=a)


def rider(c, t, x=78, y=548, mood='happy', look=None, a=1.0):
    """Operator Penny parked in a corner: a hop every 2.5 s (window 0.35 of the cycle) and a new gaze."""
    ph = (t % 2.5) / 2.5
    hop = 18 * math.sin(math.pi * clamp(ph / 0.35)) if ph < 0.35 else 0
    looks = [(0.7, -0.3), (0.9, 0.1), (0.2, -0.8), (-0.5, -0.3)]
    operator(c, x, y - hop, 28, t, mood, look=look or looks[int(t / 2.5) % 4], a=a)


def bar(c, x0, y0, x1, y1, col, p, a=1.0, vertical=False):
    if p <= 0.001:
        return
    if vertical:
        c.rrect(x0, y1 - (y1 - y0) * clamp(p), x1, y1, 4, col, a=a)
    else:
        c.rrect(x0, y0, x0 + (x1 - x0) * clamp(p), y1, 4, col, a=a)


# --------------------------------------------------------------- scenes --
CARD_P = [(250, 330), (560, 330)]
UP_P = [(560, 330), (560, 170), (840, 170)]
RIGHT_P = [(560, 330), (760, 330), (760, 440), (930, 440)]


def s_hook(c, x):
    t = x.t
    L1, L2, L3, L4, L5 = (ln(x, i) for i in range(1, 6))
    room(c, t)
    # the payoff picture is already built at frame 0: card, tubes, vault, till
    tube(c, CARD_P, 1.0)
    tube(c, UP_P, 1.0)
    tube(c, RIGHT_P, 1.0)
    c.circle(560, 330, 26, BRASS_D, BRASS_L, 3)
    c.circle(560, 330, 12, BRASS)
    swipe = sp(t - 0.15, 10)
    card(c, 150, 330 - 10 * math.sin(math.pi * clamp(t / 0.6)), 1.15, SKY, a=1.0)
    gl = sp(t - 1.4, 9) * (1 - 0.5 * sp(t - L3, 6))
    vault(c, 930, 170, 0.9, 1.0, glow=gl)
    till(c, 1010, 430, 0.85)
    # the $100 capsule rides in on a 2.4 s loop; the bank's cut always splits off at the junction
    ph = (t % 2.4) / 2.4
    ride(c, CARD_P, clamp(ph / 0.35), CREAM, '$100', 1.35, swipe)
    if ph > 0.35:
        u = (ph - 0.35) / 0.65
        ride(c, UP_P, u, CORAL, '$2.60', 1.2)
        ride(c, RIGHT_P, u, MINT, 'THE REST', 1.3)
    k26 = sp(t - 1.3, 14)
    if k26 > 0.01 and t < L3 + 0.3:
        kk = gone(t, L3 + 0.1)
        c.text(700, 118, '$2.60', 72, CORAL, 900, a=k26 * kk, family=HEAD, shadow=False)
    word(c, 160, 420, '$100 DINNER', 26, CREAM, t, 0.3, fam=HEAD, wt=800, leave=L3)
    if L1 <= t < L3:
        tag(c, 930, 290, 'GONE BEFORE THE RESTAURANT GETS PAID', CORAL, sp(t - L1 - 1.0, 13) * gone(t, L2 + 0.2), 14)
    if L2 <= t < L3 + 0.3:
        kk = gone(t, L3 + 0.1)
        for j, s in enumerate(('EVERY WAY YOUR CARD EARNS', 'THE BIGGEST ONE', 'WHAT YOU CAN SWITCH OFF')):
            tag(c, 300, 470 + 42 * j, s, (CREAM, AMBER, MINT)[j], sp(t - L2 - 0.8 - 1.3 * j, 14) * kk, 16)
    if t >= L3:
        kp = sp(t - L3 - 0.1, 10) * gone(t, L4 + 0.1)
        c.rrect(310, 110, 950, 300, 18, (6, 28, 24, 235), BRASS, 3, a=kp)
        v = grow(t, L3 + 1.0, 0, C['interest'], 1.6)
        c.text(640, 175, f'${v:,.0f} BILLION', 78, AMBER, 900, a=kp, family=HEAD, shadow=False)
        c.text(640, 250, 'CREDIT CARD INTEREST CHARGED TO AMERICANS IN 2024', 16, CREAM, 700, a=kp, family=LBL,
               shadow=False)
    if t >= L4:
        kb = sp(t - L4 - 0.2, 11) * gone(t, L5 + 0.1)
        bx, by = 640, 230 - 8 * abs(math.sin(t * 4))
        c.rrect(bx - 70, by - 50, bx + 70, by + 50, 8, MINT, mix(MINT, INK, 0.4), 3, a=kb)
        c.rrect(bx - 80, by - 70, bx + 80, by - 42, 6, mix(MINT, INK, 0.15), mix(MINT, INK, 0.4), 3, a=kb)
        c.rrect(bx - 10, by - 70, bx + 10, by + 50, 2, CORAL, a=kb)
        c.text(bx, by + 8, '?', 64, INK, 900, a=kb, family=HEAD, shadow=False)
        tag(c, 640, 330, 'WHO PAYS FOR YOUR REWARDS?', MINT, sp(t - L4 - 0.7, 12) * gone(t, L5 + 0.1), 17)
    if t >= L5:
        plate(c, 640, 200, 'FOLLOW THE MONEY', CREAM, sp(t - L5 - 0.4, 16), 44)
    money_map(c, t, [i for i in range(4) if t > L3 + 0.6 + 0.4 * i], enter=0.6)
    rider(c, t, x=640, y=548, mood='shocked' if L1 + 0.8 < t < L2 else 'happy', a=sp(t - 0.5, 8))


LANES = [('PREMIUM REWARDS CARD', 'rest_premium', CORAL), ('BASIC REWARDS CARD', 'rest_basic', AMBER),
         ('BIG-BANK DEBIT CARD', 'debit', MINT)]


def s_swipe(c, x):
    t = x.t
    L = [ln(x, i) for i in range(8)]
    room(c, t)
    money_map(c, t, [0])
    if t < L[3] + 0.2:  # the route of a tap
        kk = gone(t, L[3])
        head(c, t, 'TWO SECONDS AFTER YOU TAP', 0.15, leave=L[3])
        stops = [(150, 'YOU', SKY), (420, 'THE NETWORK', CREAM), (700, "YOUR CARD'S BANK", CORAL),
                 (980, 'RESTAURANT', MINT)]
        path = [(150, 330), (1100, 330)]
        tube(c, path, sp(t - 0.3, 3), a=kk)
        for j, (sx, s, col) in enumerate(stops):
            ks = sp(t - (0.5 if j == 0 else L[1] + 0.3 + 1.1 * (j - 1)), 12) * kk
            c.circle(sx, 330, 34, PANEL, col, 4, a=ks)
            c.circle(sx, 330, 12, col, a=ks)
            tag(c, sx, 400, s, col, ks, 14)
        ph = ((t - 0.6) % 2.0) / 2.0
        ride(c, path, ph, CREAM, '$100', 1.0, kk)
        if t > L[2]:
            kc = sp(t - L[2] - 0.2, 12) * kk
            c.text(700, 230, 'INTERCHANGE', 40, CORAL, 900, a=kc, family=HEAD, shadow=False)
            c.text(700, 262, '= THE SWIPE FEE', 18, CREAM, 700, a=kc, family=LBL, shadow=False)
            tag(c, 700, 480, 'RATE SHEET EFFECTIVE OCT 24, 2026', CREAM, sp(t - L[2] - 2.6, 12) * kk, 14)
        rider(c, t)
        src(c, t, 'Source: card network interchange rate sheet, rates effective Oct 24, 2026')
        return
    if t < L[7] + 0.2:  # the Tube Splitter: three cards, three cuts
        kk = gone(t, L[7])
        head(c, t, 'SAME $100 DINNER, THREE CARDS', L[3], leave=L[7])
        t0s = [L[3] + 0.6, L[4] + 0.3, L[5] + 1.2]
        for j, (name, key, col) in enumerate(LANES):
            y = 190 + 130 * j
            kl = sp(t - t0s[j], 11) * kk
            if kl <= 0.01:
                continue
            card(c, 150, y, 0.55, (SKY, (200, 210, 220), (170, 230, 200))[j], label='', a=kl)
            c.text(150, y + 48, name, 12, CREAM, 700, a=kl, family=LBL, shadow=False)
            path = [(225, y), (640, y)]
            tube(c, path, kl, w=14)
            up = [(640, y), (640, y - 46), (760, y - 46)]
            tube(c, up, sp(t - t0s[j] - 0.5, 6), w=10, a=kl)
            cut = PREM if key == 'rest_premium' else BASIC if key == 'rest_basic' else DEBIT
            u = clamp((t - t0s[j] - 0.2) / 0.9)
            ride(c, path, u, CREAM, '$100', 0.9, kl)
            if u >= 1:
                u2 = clamp((t - t0s[j] - 1.1) / 0.6)
                ride(c, up, u2, col, '', 0.6, kl)
                kv = sp(t - t0s[j] - 1.6, 14) * kk
                lab = f'${cut:.2f}' if cut >= 1 else f'{cut * 100:.0f} CENTS'
                c.text(800, y - 46, lab, 52, col, 900, 'lm', a=kv, family=HEAD, shadow=False)
                pct = f'{cut:.2f}% OF $100' if cut >= 1 else '0.05% + 21c + 1c'
                c.text(800, y - 6, pct, 13, MUTE, 700, 'lm', a=kv, family=LBL, shadow=False)
                coin(c, 760, y - 46, 8 + 14 * clamp(cut / PREM), col, a=kv)
        if t > L[5]:
            tag(c, 1090, 450, 'A FEDERAL RULE CAPS IT', MINT, sp(t - L[5] - 0.4, 12) * gone(t, L[6]), 14)
        if t > L[6]:
            plate(c, 1080, 470, f'~{PREM / DEBIT:.0f}x THE FEE', AMBER, sp(t - L[6] - 1.2, 14) * kk, 30)
        rider(c, t)
        src(c, t, 'Restaurant rates, Visa USA interchange reimbursement fees, Oct 24, 2026 (regulated debit + 1c fraud)')
        return
    if t < ln(x, 9):  # groceries + who pays
        kk = gone(t, ln(x, 9) - 0.1)
        head(c, t, 'AT THE GROCERY STORE', L[7], leave=ln(x, 9) - 0.1)
        for j, (s, v, col) in enumerate((('BASIC REWARDS', GROC_B, AMBER), ('PREMIUM REWARDS', GROC_P, CORAL))):
            kj = sp(t - L[7] - 0.8 - 1.4 * j, 12) * kk
            cx = 380 + 420 * j
            c.rrect(cx - 150, 170, cx + 150, 400, 16, (6, 28, 24, 220), col, 3, a=kj)
            c.text(cx, 210, s, 16, CREAM, 700, a=kj, family=LBL, shadow=False)
            c.text(cx, 290, usd(grow(t, L[7] + 1.0 + 1.4 * j, 0, v, 0.9), 2), 72, col, 900, a=kj, family=HEAD,
                   shadow=False)
            c.text(cx, 360, 'ON A $100 CART', 14, MUTE, 700, a=kj, family=LBL, shadow=False)
        if t > ln(x, 8):
            tag(c, 590, 470, '+ THE NETWORK AND THE STORE\'S BANK TAKE SMALLER FEES', CREAM,
                sp(t - ln(x, 8) - 0.3, 12) * kk, 14)
        rider(c, t)
        src(c, t, 'Supermarket tier 0 credit rates: 1.18% + 5c and 1.65% + 5c (Visa USA, Oct 24, 2026)')
        return
    if t < ln(x, 10):  # the menu: who pays
        kk = gone(t, ln(x, 10) - 0.1)
        L9 = ln(x, 9)
        head(c, t, 'WHO PAYS THE SWIPE FEE?', L9, leave=ln(x, 10) - 0.1)
        km = sp(t - L9 - 0.3, 10) * kk
        c.rrect(420, 150, 860, 520, 14, CREAM, BRASS_D, 4, a=km)
        c.text(640, 190, 'MENU', 34, INK, 900, a=km, family=HEAD, shadow=False)
        for j, (s, p_) in enumerate((('Burger', '$18'), ('Pasta', '$22'), ('Salad', '$14'), ('Dessert', '$9'))):
            c.text(470, 250 + 48 * j, s, 20, INK, 600, 'lm', a=km, family=LBL, shadow=False)
            c.text(810, 250 + 48 * j, p_, 20, INK, 700, 'rm', a=km, family=LBL, shadow=False)
        ki = sp(t - L9 - 2.6, 12) * kk
        c.rrect(460, 440, 820, 490, 10, CORAL, a=ki)
        c.text(640, 466, 'CARD COSTS ARE PART OF EVERY PRICE', 15, INK, 800, a=ki, family=LBL, shadow=False)
        tag(c, 1030, 300, 'EVEN FOR CASH PAYERS', AMBER, sp(t - L9 - 5.0, 12) * kk, 15)
        rider(c, t)
        return
    # scale: the swipe machine, nationwide
    L10 = ln(x, 10)
    head(c, t, 'NOW MULTIPLY', L10)
    v = grow(t, L10 + 0.6, 0, F['txns'], 1.4)
    big(c, 380, 300, 'CARD PURCHASES + CASH ADVANCES, 2024', f'{v:.1f} BILLION', AMBER, sp(t - L10 - 0.4, 12), 70)
    v2 = grow(t, L10 + 2.6, 0, F['volume'], 1.2)
    big(c, 900, 300, 'DOLLAR VOLUME', f'${v2:.1f} TRILLION+', CORAL, sp(t - L10 - 2.4, 12), 70)
    for j in range(14):  # a stream of capsules feeding the national pipe
        u = ((t * 0.7 + j / 14) % 1.0)
        capsule(c, lerp(80, 1200, u), 420 + 10 * math.sin(u * 9), 0.6, (CORAL, AMBER, CREAM)[j % 3], None, 0.8)
    tube(c, [(60, 470), (1220, 470)], 1.0, 10, a=0.8)
    L11 = ln(x, 11)
    if t > L11:
        plate(c, 640, 540, 'SUBSCRIBE: ONE DOLLAR, FOLLOWED, EVERY WEEK', CREAM, sp(t - L11 - 0.3, 14), 26)
    rider(c, t, x=1200, y=548)
    src(c, t, 'Source: Federal Reserve, Profitability of Credit Card Operations, Nov 2025 (citing the Nilson Report)')


def thermo(c, x, y0, y1, frac, col, k):
    """Brass thermometer; frac 0..1 filled."""
    if k <= 0.01:
        return
    c.rrect(x - 22, y0, x + 22, y1, 22, (6, 28, 24), BRASS, 4, a=k)
    c.circle(x, y1 + 10, 36, col, BRASS, 4, a=k)
    hgt = (y1 - y0 - 20) * clamp(frac)
    c.rrect(x - 12, y1 - hgt, x + 12, y1 + 5, 12, col, a=k)


def rate_y(v, y0=520, y1=150, lo=10, hi=25):
    return lerp(y0, y1, (v - lo) / (hi - lo))


def s_interest(c, x):
    t = x.t
    L = [ln(x, i) for i in range(8)]
    room(c, t)
    money_map(c, t, [0, 1])
    if t < L[5] + 0.2:  # the rate thermometer + the real rate line
        kk = gone(t, L[5])
        head(c, t, 'THE BIG MACHINE: INTEREST', 0.15, leave=L[5])
        v = grow(t, L[1] + 2.0, 10, R21, 1.0) if t < L[2] else grow(t, L[2] + 0.4, R21, RNOW, 1.4)
        thermo(c, 170, 150, 500, (v - 10) / 15, CORAL, sp(t - 0.4, 10) * kk)
        c.text(250, 300, f'{v:.2f}%', 60, CORAL, 900, 'lm', a=sp(t - L[1], 10) * kk, family=HEAD, shadow=False)
        c.text(250, 345, 'CARD RATE, ACCOUNTS PAYING INTEREST', 12, MUTE, 700, 'lm', a=sp(t - L[1], 10) * kk,
               family=LBL, shadow=False)
        # rate line 1994-2026 drawn left to right
        x0, x1 = 560, 1220
        kx = lambda yr: lerp(x0, x1, (yr - 1994.8) / (2026.7 - 1994.8))  # noqa: E731
        kc = sp(t - L[1] - 0.2, 8) * kk
        if kc > 0.01:
            c.line([(x0, 520), (x1, 520)], MUTE, 1.5, a=kc)
            for v_, lab in ((15, '15%'), (20, '20%'), (25, '25%')):
                c.line([(x0, rate_y(v_)), (x1, rate_y(v_))], (255, 255, 255, 30), 1, a=kc)
                c.text(x0 - 8, rate_y(v_), lab, 12, MUTE, 600, 'rm', a=kc, family=LBL, shadow=False)
            for yr in (1995, 2005, 2015, 2025):
                c.text(kx(yr), 540, str(yr), 12, MUTE, 600, a=kc, family=LBL, shadow=False)
            p = clamp((t - L[1] - 0.4) / 4.0)
            pts = [(kx(a_), rate_y(b_)) for a_, b_ in SERIES]
            q, end = trace(pts, p)
            c.line(q, CORAL, 3.5, a=kc)
            c.circle(end[0], end[1], 6, AMBER, a=kc)
        if t > L[3]:
            rx = kx(2024 + 7 / 12)
            kr = sp(t - L[3] - 0.3, 12) * kk
            c.circle(rx, rate_y(REC), 10, None, AMBER, 3, a=kr)
            tag(c, rx - 60, rate_y(REC) - 34, f'RECORD {REC:.2f}% (AUG 2024)', AMBER, kr, 13)
        if t > L[4]:
            tag(c, 880, 600 - 30, f'ALL ACCOUNTS, PAY-IN-FULL INCLUDED: {RALL:.2f}%', CREAM, sp(t - L[4] - 0.3, 12) * kk, 13)
        rider(c, t, x=400, y=548)
        src(c, t, 'Source: Federal Reserve G.19, Dec 7, 2026; series TERMCBCCINTNS since Nov 1994')
        return
    # your balance: the monthly drip
    kk = 1.0
    head(c, t, 'NOW MAKE IT YOURS', L[5])
    kb = sp(t - L[5] - 0.4, 11)
    card(c, 300, 250, 1.3, SKY, a=kb)
    c.text(300, 370, f'BALANCE ABOUT {usd(BAL)}', 22, CREAM, 800, a=kb, family=LBL, shadow=False)
    if t > L[6]:
        ki = sp(t - L[6] - 0.3, 11)
        v = grow(t, L[6] + 0.8, 0, INT_M, 1.2)
        c.text(840, 200, f'${v:,.0f}', 110, CORAL, 900, a=ki, family=HEAD, shadow=False)
        c.text(840, 270, 'INTEREST A MONTH', 20, CREAM, 700, a=ki, family=LBL, shadow=False)
        kyr = sp(t - L[6] - 4.0, 11)
        c.text(840, 330, f'ABOUT {usd(INT_Y)} A YEAR', 26, AMBER, 800, a=kyr, family=LBL, shadow=False)
        for j in range(12):  # twelve capsules leave, one per month, toward the bank
            u = clamp((t - L[6] - 1.0 - j * 0.45) / 1.4)
            if 0 < u < 1:
                capsule(c, lerp(400, 1120, u), 470 - 60 * math.sin(math.pi * u), 0.9, CORAL, '$99', 1.0, 13)
        tube(c, [(400, 470), (1180, 470)], ki, 8, a=0.6)
        vault(c, 1180, 430, 0.45, ki, label='BANK')
    rider(c, t)
    src(c, t, f'Balance: CFPB 2025 report (2024 avg ~$5,300). Interest = {usd(BAL)} x {RNOW:.2f}% / 12, all carried')


def s_interest2(c, x):
    t = x.t
    L = [ln(x, i) for i in range(6)]
    room(c, t)
    money_map(c, t, [0, 1])
    if t < L[1] + 0.1:
        head(c, t, 'EVERYONE TOGETHER', 0.15, leave=L[1])
        v = grow(t, 0.6, 0, REV / 1000, 1.4)
        c.text(640, 280, f'${v:.2f} TRILLION', 100, CORAL, 900, a=sp(t - 0.4, 11) * gone(t, L[1]), family=HEAD,
               shadow=False)
        c.text(640, 350, 'OWED ON REVOLVING CREDIT, MOSTLY CARDS (OCT 2026)', 17, CREAM, 700,
               a=sp(t - 0.8, 11) * gone(t, L[1]), family=LBL, shadow=False)
        for j in range(10):
            coin(c, 380 + j * 58, 470 - 6 * abs(math.sin(t * 3 + j)), 22, AMBER, a=sp(t - 1.0 - j * 0.12, 12) * gone(t, L[1]))
        rider(c, t)
        src(c, t, 'Source: Federal Reserve G.19, Dec 7, 2026 ($1,361.3 billion, seasonally adjusted)')
        return
    if t < L[3] + 0.1:  # $105B -> $160B
        kk = gone(t, L[3])
        head(c, t, 'INTEREST CHARGED, PER YEAR', L[1], leave=L[3])
        for j, (yr, v, col, t0) in enumerate(((2022, C['interest22'], (200, 150, 140), L[1] + 1.0),
                                               (2024, C['interest'], CORAL, L[1] + 2.4))):
            kj = sp(t - t0, 10) * kk
            bx = 470 + 340 * j
            hh = 330 * v / 170 * sp(t - t0, 6)
            c.rrect(bx - 80, 520 - hh, bx + 80, 520, 8, col, a=kj)
            c.text(bx, 500 - hh - 30, f'${v:.0f}B', 50, col, 900, a=kj, family=HEAD, shadow=False)
            c.text(bx, 545, str(yr), 18, CREAM, 700, a=kj, family=LBL, shadow=False)
        if t > L[2]:
            plate(c, 1090, 240, f'+{C["int_growth"]}%', AMBER, sp(t - L[2] - 0.2, 14) * kk, 44)
            tag(c, 1090, 320, f'CARDHOLDERS: ONLY +{C["card_growth"]}%', CREAM, sp(t - L[2] - 2.6, 12) * kk, 14)
        rider(c, t)
        src(c, t, 'Source: CFPB, The Consumer Credit Card Market, Dec 2025 (large issuers, Y-14+ data)')
        return
    # per $1 of assets: interest vs everything else
    head(c, t, 'WHAT A CARD BANK EARNS PER $1 IT OWNS', L[3], size=40)
    for j, (s, v, col, t0) in enumerate((('INTEREST', F['int_inc'], CORAL, L[3] + 1.2),
                                          ('EVERYTHING ELSE (SWIPE FEES, FEES...)', F['nonint_inc'], AMBER, L[4]))):
        kj = sp(t - t0, 10)
        y = 230 + 150 * j
        c.text(170, y - 40, s, 16, CREAM, 700, 'lm', a=kj, family=LBL, shadow=False)
        bar(c, 170, y - 18, 170 + 60 * 14, y + 30, (6, 28, 24), 1.0, a=kj)
        bar(c, 170, y - 18, 170 + 60 * 14, y + 30, col, (v / 14) * sp(t - t0 - 0.2, 5), a=kj)
        c.text(170 + 60 * v + 20, y + 6, f'{v:.0f} CENTS', 34, col, 900, 'lm', a=kj, family=HEAD, shadow=False)
    if t > L[5]:
        plate(c, 640, 540, f'ABOUT 2 OF EVERY 3 DOLLARS = INTEREST', CREAM, sp(t - L[5] - 0.5, 14), 28)
    rider(c, t, x=1200, y=548)
    src(c, t, 'Fed card profitability report, Nov 2025, table 2: 13.94% and 6.34% of average assets, 2024')


def s_rate(c, x):
    t = x.t
    L = [ln(x, i) for i in range(5)]
    room(c, t)
    money_map(c, t, [0, 1])
    if t < L[2] + 0.1:  # prime + markup = your APR (labels only, no numbers)
        kk = gone(t, L[2])
        head(c, t, 'WHO SETS YOUR RATE?', 0.15, leave=L[2])
        kp = sp(t - L[0] - 2.4, 9) * kk
        km = sp(t - L[0] - 4.4, 9) * kk
        bx = 420
        hp = 150 + 50 * sp(t - L[1] - 1.5, 5)  # the benchmark block grows when the Fed raises rates
        c.rrect(bx - 110, 500 - hp * kp, bx + 110, 500, 6, SKY, a=kp)
        c.text(bx, 500 - hp * kp / 2, 'PRIME RATE', 22, INK, 800, a=kp, family=LBL, shadow=False)
        c.rrect(bx - 110, 500 - hp - 130 * km, bx + 110, 500 - hp - 4, 6, CORAL, a=km)
        c.text(bx, 500 - hp - 65 * km, "BANK'S MARKUP", 22, INK, 800, a=km, family=LBL, shadow=False)
        kv = sp(t - L[0] - 6.0, 10) * kk
        c.text(700, 330, '=', 80, CREAM, 900, a=kv, family=HEAD, shadow=False)
        c.text(940, 330, 'YOUR APR', 70, AMBER, 900, a=kv, family=HEAD, shadow=False)
        if t > L[1]:
            tag(c, 900, 430, 'FED RAISED RATES 2022-23: PRIME FOLLOWED', SKY, sp(t - L[1] - 0.5, 12) * kk, 14)
            tag(c, 900, 480, 'CFPB: MOST OF THE 2022-24 APR JUMP', CREAM, sp(t - L[1] - 4.5, 12) * kk, 14)
        rider(c, t, x=1200, y=548)
        src(c, t, 'Source: CFPB, The Consumer Credit Card Market, Dec 2025')
        return
    if t < L[3] + 0.1:  # new accounts, 2014 vs 2024
        kk = gone(t, L[3])
        head(c, t, 'AVERAGE APR ON A BRAND-NEW CARD', L[2], size=40, leave=L[3])
        for j, (yr, v, col, t0) in enumerate(((2014, C['apr_new14'], (200, 150, 140), L[2] + 3.6),
                                               (2024, C['apr_new'], CORAL, L[2] + 0.8))):
            kj = sp(t - t0, 10) * kk
            bx = 470 + 340 * j
            hh = 330 * v / 30 * sp(t - t0, 6)
            c.rrect(bx - 80, 520 - hh, bx + 80, 520, 8, col, a=kj)
            c.text(bx, 500 - hh - 30, f'{v}%', 54, col, 900, a=kj, family=HEAD, shadow=False)
            c.text(bx, 545, str(yr), 18, CREAM, 700, a=kj, family=LBL, shadow=False)
        rider(c, t, x=1200, y=548)
        src(c, t, 'Source: CFPB, The Consumer Credit Card Market, Dec 2025 (general purpose accounts)')
        return
    if t < L[4] + 0.1:  # half revolve, 15% minimum only
        kk = gone(t, L[4])
        head(c, t, 'WHO CARRIES A BALANCE', L[3], leave=L[4])
        for j, (s_, n, col, t0) in enumerate((('ACCOUNTS CARRYING A BALANCE', C['revolve_share'], AMBER, L[3] + 0.5),
                                               ('PAID ONLY THE MINIMUM', C['min_only'], CORAL, L[3] + 4.0))):
            ox = 250 + 470 * j
            kj = sp(t - t0, 10) * kk
            c.text(ox + 135, 160, s_, 16, CREAM, 800, a=kj, family=LBL, shadow=False)
            for i in range(100):
                gx, gy = ox + (i % 10) * 30, 200 + (i // 10) * 30
                on = i < n * clamp((t - t0 - 0.5) / 1.0)
                c.circle(gx, gy, 10, col if on else (40, 70, 62), a=kj)
            c.text(ox + 135, 530, f'~{n}%' if j == 0 else f'{n}%', 48, col, 900, a=sp(t - t0 - 1.4, 12) * kk,
                   family=HEAD, shadow=False)
        rider(c, t, x=1200, y=548)
        src(c, t, 'Source: CFPB, The Consumer Credit Card Market, Dec 2025 (2024; minimum: general purpose cardholders)')
        return
    head(c, t, 'STRAIGHT INTO THE BIG MACHINE', L[4], size=40)
    path = [(80, 330), (900, 330)]
    tube(c, path, 1.0, 22)
    for j in range(10):
        u = ((t * 0.5 + j / 10) % 1.0)
        ride(c, path, u, (CORAL, AMBER)[j % 2], None, 0.8)
    gx, gy = 1020, 330
    for j in range(10):  # a turning gear = the interest engine
        an = t * 1.6 + j * math.pi / 5
        c.rrect(gx + math.cos(an) * 110 - 16, gy + math.sin(an) * 110 - 16, gx + math.cos(an) * 110 + 16,
                gy + math.sin(an) * 110 + 16, 4, BRASS, BRASS_D, 2)
    c.circle(gx, gy, 100, BRASS, BRASS_D, 4)
    c.circle(gx, gy, 40, (60, 82, 74), BRASS_L, 3)
    c.text(gx, gy + 150, 'INTEREST', 30, CORAL, 900, family=HEAD, shadow=False)
    rider(c, t)


def drawer(c, x, y, w, h, label, val, col, k, out=0.0):
    if k <= 0.01:
        return
    dx = 60 * out
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 6, (30, 44, 40), BRASS_D, 3, a=k)
    c.rrect(x - w / 2 + 6 + dx, y - h / 2 + 6, x + w / 2 - 6 + dx, y + h / 2 - 6, 5, (60, 82, 74), BRASS, 2, a=k)
    c.rrect(x - 30 + dx, y + h / 2 - 22, x + 30 + dx, y + h / 2 - 12, 4, BRASS_L, a=k)
    c.text(x - w / 2 + 24 + dx, y - 8, label, 18, CREAM, 800, 'lm', a=k, family=LBL, shadow=False)
    c.text(x + w / 2 - 24 + dx, y - 6, val, 44, col, 900, 'rm', a=k, family=HEAD, shadow=False)


def s_fees(c, x):
    t = x.t
    L = [ln(x, i) for i in range(8)]
    room(c, t)
    money_map(c, t, [0, 1, 2])
    if t < L[5] + 0.1:
        kk = gone(t, L[5])
        head(c, t, 'MACHINE THREE: FEES', 0.15, leave=L[5])
        v = grow(t, 0.8, 0, C['fees'], 1.3)
        c.text(1050, 200, f'${v:.1f}B', 84, AMBER, 900, a=sp(t - 0.5, 11) * kk, family=HEAD, shadow=False)
        c.text(1050, 260, 'FEES IN 2024, A RECORD', 16, CREAM, 700, a=sp(t - 0.5, 11) * kk, family=LBL, shadow=False)
        tag(c, 1050, 310, f'2022: ${C["fees22"]}B  (+{C["fee_growth"]}%)', CREAM, sp(t - L[1] - 0.3, 12) * kk, 14)
        rows = [('LATE FEES', C['late'], CORAL, L[2]), ('ANNUAL FEES', C['annual'], AMBER, L[3]),
                ('EVERYTHING ELSE', OTHER_FEES, CREAM, L[4])]
        for j, (s, v_, col, t0) in enumerate(rows):
            drawer(c, 470, 200 + 120 * j, 560, 100, s, f'${v_:.1f}B', col, sp(t - 0.4 - 0.15 * j, 10) * kk,
                   out=sp(t - t0 - 0.2, 9))
        rider(c, t, x=1200, y=548)
        src(c, t, 'Source: CFPB, The Consumer Credit Card Market, Dec 2025 (other fees = 31.3 - 17.0 - 8.7)')
        return
    if t < L[6] + 0.1:  # 14% of accounts, 40% of late fees: two 100-dot grids
        kk = gone(t, L[6])
        head(c, t, 'WHO PAYS THE LATE FEES', L[5], leave=L[6])
        for j, (s, n, t0) in enumerate((('CARD ACCOUNTS', C['subprime_acct'], L[5] + 1.0),
                                         ('LATE FEES', C['subprime_late'], L[5] + 4.5))):
            ox = 250 + 470 * j
            kj = sp(t - t0, 10) * kk
            c.text(ox + 135, 160, s, 18, CREAM, 800, a=kj, family=LBL, shadow=False)
            for i in range(100):
                gx, gy = ox + (i % 10) * 30, 200 + (i // 10) * 30
                on = i < n * clamp((t - t0 - 0.5) / 1.0)
                c.circle(gx, gy, 10, CORAL if on else (40, 70, 62), a=kj)
            c.text(ox + 135, 530, f'{n}%', 48, CORAL, 900, a=sp(t - t0 - 1.4, 12) * kk, family=HEAD, shadow=False)
        tag(c, 640, 300, 'DEEP SUBPRIME', CORAL, sp(t - L[5] - 0.6, 12) * kk, 14)
        rider(c, t)
        src(c, t, 'Source: CFPB, The Consumer Credit Card Market, Dec 2025, section 3.3.2')
        return
    head(c, t, 'AVERAGE APR, 2024', L[6])
    for j, (s, v, col, t0) in enumerate((('STORE CARDS', C['apr_pl'], CORAL, L[6] + 2.0),
                                          ('GENERAL PURPOSE CARDS', C['apr_gp'], AMBER, L[6] + 5.0))):
        kj = sp(t - t0, 10)
        cx = 420 + 440 * j
        c.poly([(cx - 130, 200), (cx + 100, 200), (cx + 150, 300), (cx + 100, 400), (cx - 130, 400)], col,
               mix(col, INK, 0.4), 3, a=kj)
        c.circle(cx + 95, 300, 12, BG[1], a=kj)
        c.text(cx - 20, 285, f'{grow(t, t0 + 0.3, 0, v, 1.0):.1f}%', 72, INK, 900, a=kj, family=HEAD, shadow=False)
        c.text(cx - 20, 350, s, 16, INK, 800, a=kj, family=LBL, shadow=False)
    if t > ln(x, 7):
        plate(c, 640, 510, 'HARDEST ON THOSE WHO CAN LEAST AFFORD IT', CREAM, sp(t - ln(x, 7) - 0.4, 14), 26)
    rider(c, t, x=1200, y=548)
    src(c, t, 'Source: CFPB, The Consumer Credit Card Market, Dec 2025 (private label = store cards)')


def s_rewards(c, x):
    t = x.t
    L = [ln(x, i) for i in range(7)]
    room(c, t)
    money_map(c, t, [0, 1, 2, 3])
    if t < L[3] + 0.1:  # the gift opens: rewards split
        kk = gone(t, L[3])
        head(c, t, 'WHO PAYS FOR YOUR REWARDS?', 0.15, size=52, leave=L[3])
        kg = sp(t - 0.4, 10) * kk
        lid = sp(t - L[1] - 0.2, 8)
        bx, by = 300, 380
        c.rrect(bx - 110, by - 80, bx + 110, by + 80, 10, MINT, mix(MINT, INK, 0.4), 3, a=kg)
        c.rrect(bx - 125, by - 110 - 60 * lid, bx + 125, by - 76 - 60 * lid, 8, mix(MINT, INK, 0.15),
                mix(MINT, INK, 0.4), 3, a=kg)
        c.rrect(bx - 14, by - 80, bx + 14, by + 80, 2, CORAL, a=kg)
        v = grow(t, L[1] + 0.6, 0, C['rewards'], 1.4)
        c.text(820, 200, f'${v:.1f} BILLION', 80, MINT, 900, a=sp(t - L[1] - 0.4, 11) * kk, family=HEAD, shadow=False)
        c.text(820, 262, 'REWARDS EARNED BY CARDHOLDERS, 2024', 16, CREAM, 700, a=sp(t - L[1] - 0.4, 11) * kk,
               family=LBL, shadow=False)
        for j, (s, v_) in enumerate((('POINTS', C['points']), ('CASH BACK', C['cashback']), ('MILES', C['miles']))):
            kj = sp(t - L[2] - 0.3 - 1.6 * j, 12) * kk
            y = 330 + 60 * j
            bar(c, 600, y - 18, 600 + 18 * v_, y + 18, MINT, sp(t - L[2] - 0.5 - 1.6 * j, 6), a=kj)
            c.text(590, y, s, 15, CREAM, 700, 'rm', a=kj, family=LBL, shadow=False)
            c.text(612 + 18 * v_, y, f'${v_}B', 28, MINT, 900, 'lm', a=kj, family=HEAD, shadow=False)
            coin(c, bx - 60 + 60 * j, by - 120 - 70 * clamp((t - L[2] - 0.3 - 1.6 * j) / 0.8), 18, MINT, a=kj)
        rider(c, t, x=1200, y=548)
        src(c, t, 'Source: CFPB, The Consumer Credit Card Market, Dec 2025, section 7.1')
        return
    if t < L[5] + 0.1:  # 92% + coin columns
        kk = gone(t, L[5])
        if t < L[4]:
            head(c, t, 'REWARDS CARDS RULE', L[3], leave=L[4])
            k9 = sp(t - L[3] - 0.3, 10) * gone(t, L[4])
            c.arc(640, 330, 140, -90, -90 + 360 * C['rewards_share'] / 100 * sp(t - L[3] - 0.5, 4), MINT, 36, a=k9)
            c.arc(640, 330, 140, -90 + 360 * C['rewards_share'] / 100, 270, (40, 70, 62), 36, a=k9)
            c.text(640, 320, f'{C["rewards_share"]}%', 80, MINT, 900, a=k9, family=HEAD, shadow=False)
            c.text(640, 380, 'OF CARD SPENDING', 15, CREAM, 700, a=k9, family=LBL, shadow=False)
        else:
            head(c, t, 'ONE COIN = $4 BILLION', L[4], leave=L[5])
            for j, (s, v, col, t0) in enumerate((('REWARDS', C['rewards'], MINT, L[4] + 2.0),
                                                  ('INTEREST', C['interest'], CORAL, L[4] + 4.4))):
                n = round(v / COIN)
                cx = 460 + 360 * j
                kj = sp(t - t0, 10) * kk
                shown = int(n * clamp((t - t0) / 1.6))
                for i in range(shown):
                    col_i, row = i // 20, i % 20
                    coin(c, cx - 30 + 60 * col_i, 540 - row * 19, 26, col, a=kj)
                c.text(cx, 130, f'{s}: {n} COINS', 22, col, 800, a=kj, family=LBL, shadow=False)
            if t > L[4] + 6.6:
                plate(c, 1080, 300, f'${PER_REWARD:.2f} : $1', AMBER, sp(t - L[4] - 6.8, 14) * kk, 40)
        rider(c, t, x=1200, y=548)
        src(c, t, 'CFPB 2025 report: rewards $47.5B, interest $160B (2024); 160 / 47.5 = 3.37')
        return
    # Alex and Jamie
    head(c, t, 'TWO CARDHOLDERS (MADE UP)', L[5])
    ka = sp(t - L[5] - 0.6, 10)
    person(c, 330, 480, 1.6, SKY, t, 0.0, 'happy', ka)
    person(c, 950, 480, 1.6, AMBER, t, 1.4, 'happy', ka)
    c.text(330, 530, 'ALEX: PAYS IN FULL', 20, SKY, 800, a=ka, family=LBL, shadow=False)
    c.text(950, 530, 'JAMIE: CARRIES A BALANCE', 20, AMBER, 800, a=ka, family=LBL, shadow=False)
    if len(x.L) > 6:
        L6 = ln(x, 6)
        kq = sp(t - L6 - 0.2, 12)
        tag(c, 330, 200, 'INTEREST: $0', MINT, kq, 17)
        tag(c, 330, 248, 'REWARDS: EVERY SWIPE', MINT, sp(t - L6 - 1.6, 12), 15)
    if len(x.L) > 7:
        L7 = ln(x, 7)
        tag(c, 950, 200, 'INTEREST EVERY MONTH', CORAL, sp(t - L7 - 0.2, 12), 17)
        tag(c, 950, 248, '+ THE ODD LATE FEE', CORAL, sp(t - L7 - 1.8, 12), 15)
    rider(c, t, x=640, y=548)


def s_rewards2(c, x):
    t = x.t
    L = [ln(x, i) for i in range(5)]
    room(c, t)
    money_map(c, t, [0, 1, 2, 3])
    if t < L[1] + 0.1:  # the pot: where rewards come from
        kk = gone(t, L[1])
        head(c, t, 'THE REWARDS POT', 0.15, leave=L[1])
        pot = [(640, 380)]
        srcs = [((170, 200), 'SWIPE FEES (STORES)', CREAM), ((640, 175), 'INTEREST', CORAL), ((1110, 200), 'FEES', AMBER)]
        for j, (p0, s, col) in enumerate(srcs):
            kj = sp(t - 0.6 - 1.2 * j, 11) * kk
            path = [p0, (p0[0], 300), (640, 300), pot[0]] if j != 1 else [p0, pot[0]]
            tube(c, path, kj, 12)
            tag(c, p0[0], p0[1] - 30, s, col, kj, 14)
            ride(c, path, ((t * 0.6 + j * 0.3) % 1.0), col, None, 0.6, kj)
        c.ellipse(640, 430, 140, 60, (60, 82, 74), BRASS, 4, a=kk)
        c.rrect(500, 380, 780, 480, 12, (60, 82, 74), BRASS, 4, a=kk)
        c.text(640, 440, 'THE BANK', 22, CREAM, 800, a=kk, family=LBL, shadow=False)
        out_ = [(780, 440), (980, 440), (980, 540)]
        tube(c, out_, sp(t - 4.0, 6) * kk, 12)
        ride(c, out_, ((t * 0.5) % 1.0), MINT, None, 0.6, sp(t - 4.0, 6) * kk)
        tag(c, 1080, 540, 'YOUR REWARDS', MINT, sp(t - 4.4, 12) * kk, 15)
        rider(c, t)
        return
    if t < L[3] + 0.1:  # 60% / 20% -> two-thirds
        kk = gone(t, L[3])
        head(c, t, 'HOW MANY JAMIES?', L[1], leave=L[3])
        k1 = sp(t - L[1] - 1.0, 10) * kk
        c.text(330, 170, 'NEARLY ALWAYS PAY IN FULL', 17, SKY, 800, a=k1, family=LBL, shadow=False)
        c.text(330, 250, f'{F["pay_full"]}%+', 90, SKY, 900, a=k1, family=HEAD, shadow=False)
        c.text(330, 300, 'OF CARDHOLDERS', 15, CREAM, 700, a=k1, family=LBL, shadow=False)
        k2 = sp(t - L[2] - 0.3, 10) * kk
        c.text(900, 160, 'ACCOUNTS WITH A BALANCE ALL 12 MONTHS', 15, AMBER, 800, a=k2, family=LBL, shadow=False)
        bar(c, 700, 190, 1100, 240, (40, 70, 62), 1.0, a=k2)
        bar(c, 700, 190, 1100, 240, AMBER, 0.20 * sp(t - L[2] - 0.6, 5), a=k2)
        c.text(1110, 215, '20% OF ACCOUNTS', 15, AMBER, 800, 'lm', a=k2, family=LBL, shadow=False)
        k3 = sp(t - L[2] - 3.4, 10) * kk
        c.text(900, 300, 'SHARE OF BALANCES THAT ROLL OVER', 15, CORAL, 800, a=k3, family=LBL, shadow=False)
        bar(c, 700, 330, 1100, 380, (40, 70, 62), 1.0, a=k3)
        bar(c, 700, 330, 1100, 380, CORAL, 0.667 * sp(t - L[2] - 3.7, 5), a=k3)
        c.text(900, 430, 'ABOUT TWO-THIRDS', 40, CORAL, 900, a=k3, family=HEAD, shadow=False)
        rider(c, t)
        src(c, t, 'Source: Federal Reserve card profitability report, Nov 2025 (citing the SCF and a Fed FEDS Note)')
        return
    head(c, t, 'THE WHOLE BUSINESS IN ONE PICTURE', L[3], size=40)
    tilt = 0.18 * sp(t - L[3] - 0.8, 3)
    cx, cy = 640, 420
    dx, dy = math.cos(tilt) * 360, math.sin(tilt) * 360
    c.poly([(cx - 30, cy + 70), (cx + 30, cy + 70), (cx, cy)], BRASS, BRASS_D, 2)
    c.line([(cx - dx, cy + dy), (cx + dx, cy - dy)], BRASS, 12)
    person(c, cx - dx, cy + dy - 6, 0.8, AMBER, t, 1.4, 'happy', 1.0)
    for j in range(8):
        coin(c, cx - dx + 60, cy + dy - 30 - j * 14, 22, CORAL)
    for j in range(12):
        person(c, cx + dx - 140 + (j % 6) * 32, cy - dy - 6 - (j // 6) * 58, 0.32, SKY, t, j * 0.7, 'happy', 1.0)
    tag(c, cx - 330, 200, 'A FEW PAY A LOT', AMBER, sp(t - L[3] - 1.6, 12), 16)
    tag(c, cx + 330, 200, 'MANY PAY ALMOST NOTHING', SKY, sp(t - L[3] - 3.2, 12), 16)
    rider(c, t, x=1200, y=548)


def s_profit(c, x):
    t = x.t
    L = [ln(x, i) for i in range(8)]
    room(c, t)
    money_map(c, t, [0, 1, 2, 3])
    if t < L[3] + 0.1:  # two gauges
        kk = gone(t, L[3])
        head(c, t, 'IS IT A GOOD BUSINESS?', 0.15, leave=L[3])
        kr = sp(t - 0.5, 10) * gone(t, L[1] + 0.3)
        if kr > 0.01:  # the Fed's yearly report lands on the desk
            ry = 330 - 8 * math.sin(t * 2)
            c.rrect(500, ry - 150, 780, ry + 150, 8, CREAM, BRASS_D, 3, a=kr)
            c.text(640, ry - 100, 'REPORT TO CONGRESS', 18, INK, 800, a=kr, family=LBL, shadow=False)
            c.text(640, ry - 50, 'PROFITABILITY OF', 26, INK, 900, a=kr, family=HEAD, shadow=False)
            c.text(640, ry - 18, 'CREDIT CARD OPERATIONS', 26, INK, 900, a=kr, family=HEAD, shadow=False)
            for j in range(5):
                c.rrect(540, ry + 30 + j * 20, 740 - (j % 2) * 50, ry + 38 + j * 20, 2, (180, 170, 150), a=kr)
            plate(c, 640, ry + 175, 'EVERY YEAR', AMBER, sp(t - 3.0, 14) * kr, 24)
        for j, (s, v, col, t0) in enumerate((('CREDIT CARD BANKS', F['roa_card'], CORAL, L[1] + 0.6),
                                              ('ALL BANKS', F['roa_all'], CREAM, L[1] + 4.0))):
            kj = sp(t - t0, 10) * kk
            cx, cy = 420 + 440 * j, 380
            c.arc(cx, cy, 150, 180, 360, (40, 70, 62), 26, a=kj)
            vv = grow(t, t0 + 0.3, 0, v, 1.3)
            an = math.radians(180 + 180 * vv / 5)
            c.arc(cx, cy, 150, 180, 180 + 180 * vv / 5, col, 26, a=kj)
            c.line([(cx, cy), (cx + math.cos(an) * 120, cy + math.sin(an) * 120)], BRASS_L, 6, a=kj)
            c.circle(cx, cy, 14, BRASS, a=kj)
            c.text(cx, cy + 60, f'{vv:.2f}%', 60, col, 900, a=kj, family=HEAD, shadow=False)
            c.text(cx, cy + 108, s, 16, CREAM, 700, a=kj, family=LBL, shadow=False)
        if t > L[2]:
            plate(c, 640, 170, f'ABOUT {ROA_X:.1f}x', AMBER, sp(t - L[2] - 0.3, 14) * kk, 44)
        rider(c, t, x=1200, y=548)
        src(c, t, 'Pretax return on assets, 2024. Source: Federal Reserve report to Congress, Nov 2025')
        return
    if t < L[6] + 0.1:  # ROA bars 2001-2024
        kk = gone(t, L[6])
        head(c, t, 'CARD BANK RETURNS, 2001-2024', L[3], leave=L[6])
        x0, base = 170, 400
        for i, (yr, v) in enumerate(ROA):
            kb = sp(t - L[3] - 0.5 - i * 0.12, 10) * kk
            bx = x0 + i * 40
            hh = v * 30 * kb
            col = CORAL if v < 0 else AMBER
            if v >= 0:
                c.rrect(bx, base - hh, bx + 28, base, 3, col, a=kk)
            else:
                c.rrect(bx, base, bx + 28, base - hh, 3, col, a=kk)
            if yr % 4 == 1 or yr == 2024:
                c.text(bx + 14, base + 14, str(yr), 11, MUTE, 600, a=kk * (0 if yr == 2009 else 1), family=LBL,
                       shadow=False)
        c.line([(x0 - 10, base), (x0 + 24 * 40, base)], CREAM, 2, a=kk)
        c.line([(x0 - 10, base - F['roa_all'] * 30), (x0 + 24 * 40, base - F['roa_all'] * 30)], SKY, 2, a=kk * 0.9)
        c.text(x0 + 24 * 40 + 6, base - F['roa_all'] * 30, 'ALL BANKS 2024', 11, SKY, 700, 'lm', a=kk,
               family=LBL, shadow=False)
        if t > L[4]:
            kx = sp(t - L[4] - 0.5, 12) * kk
            bx = x0 + 8 * 40 + 14
            tag(c, bx + 110, base + 120, f'2009: {F["roa_2009"]:.2f}%', CORAL, kx, 14)
        if t > L[5]:
            tag(c, 860, 150, f'SET ASIDE FOR LOSSES: {F["prov"]:.2f} CENTS PER $1', CREAM, sp(t - L[5] - 0.6, 12) * kk, 14)
        rider(c, t, x=1200, y=548)
        src(c, t, 'Source: Federal Reserve, Profitability of Credit Card Operations, Nov 2025, tables 1-2')
        return
    head(c, t, 'A SMALL CLUB', L[6])
    kp = sp(t - L[6] - 0.5, 10)
    c.arc(640, 330, 150, -90, -90 + 360 * F['top10'] / 100 * sp(t - L[6] - 0.8, 4), CORAL, 60, a=kp)
    c.arc(640, 330, 150, -90 + 360 * F['top10'] / 100, 270, (40, 70, 62), 60, a=kp)
    c.text(640, 320, f'{F["top10"]}%', 80, CORAL, 900, a=kp, family=HEAD, shadow=False)
    c.text(640, 375, 'OF BALANCES', 15, CREAM, 700, a=kp, family=LBL, shadow=False)
    tag(c, 640, 540, 'HELD BY THE 10 BIGGEST CARD ISSUERS', CREAM, sp(t - L[6] - 1.6, 12), 16)
    rider(c, t, x=1200, y=548)
    src(c, t, 'Source: Federal Reserve, Profitability of Credit Card Operations, Nov 2025')


SWITCHES = [('SWIPE FEES', 'NOT ON YOUR BILL', CREAM), ('INTEREST', 'PAY IN FULL = $0', CORAL),
            ('LATE FEES', 'AUTOPAY THE MINIMUM', AMBER), ('ANNUAL FEE', 'REWARDS > FEE?', MINT)]


def lever(c, x, y, on, col, label, sub, k):
    if k <= 0.01:
        return
    c.rrect(x - 90, y - 120, x + 90, y + 120, 14, (30, 44, 40), BRASS, 3, a=k)
    an = math.radians(-60 + 120 * on)
    c.line([(x, y + 30), (x + math.sin(an) * 80, y + 30 - math.cos(an) * 80)], BRASS_L, 10, a=k)
    c.circle(x + math.sin(an) * 80, y + 30 - math.cos(an) * 80, 16, col, BRASS_D, 2, a=k)
    c.circle(x, y + 30, 14, BRASS, a=k)
    c.text(x, y - 92, label, 20, CREAM, 800, a=k, family=LBL, shadow=False)
    c.text(x, y + 150, sub, 16, col, 800, a=k * clamp(on * 1.5), family=LBL, shadow=False)


def s_switches(c, x):
    t = x.t
    L = [ln(x, i) for i in range(7)]
    room(c, t)
    money_map(c, t, [0, 1, 2, 3])
    head(c, t, 'YOUR SIDE OF THE MACHINE', 0.15)
    flips = [L[1] + 1.0, L[2] + 2.0, L[4] + 2.2, L[5] + 1.4]
    for j, (s, sub, col) in enumerate(SWITCHES):
        lever(c, 220 + 280 * j, 330, sp(t - flips[j], 9), col, s, sub, sp(t - 0.5 - 0.3 * j, 10))
    if t > L[3]:
        tag(c, 500, 545, 'PAY $1 LESS = LOSE THE GRACE PERIOD', CORAL, sp(t - L[3] - 0.4, 12) * gone(t, L[4]), 15)
    if t > L[4]:
        tag(c, 780, 545, 'CFPB: AUTOPAY IS AN EFFECTIVE TOOL', AMBER, sp(t - L[4] - 0.6, 12) * gone(t, L[5]), 15)
    rider(c, t, x=1210, y=548)
    src(c, t, 'Grace period + autopay: CFPB, The Consumer Credit Card Market, Dec 2025')


def s_switches2(c, x):
    t = x.t
    L = [ln(x, i) for i in range(5)]
    room(c, t)
    money_map(c, t, [0, 1, 2, 3])
    if t < L[1] + 0.1:
        kk = gone(t, L[1])
        head(c, t, 'THE 0% INTRO OFFER', 0.15, leave=L[1])
        kp = sp(t - 0.5, 10) * kk
        c.arc(400, 340, 130, -90, -90 + 120 * sp(t - 0.8, 4), AMBER, 50, a=kp)
        c.arc(400, 340, 130, 30, 270, (40, 70, 62), 50, a=kp)
        c.text(400, 340, '1/3', 70, AMBER, 900, a=kp, family=HEAD, shadow=False)
        c.text(400, 510, 'OF 2024 CARD SPENDING', 15, CREAM, 700, a=kp, family=LBL, shadow=False)
        kc = sp(t - 4.5, 10) * kk
        card(c, 900, 300, 1.2, (200, 220, 230), label='0% INTRO', a=kc)
        tag(c, 900, 430, 'THEN THE REGULAR RATE', CORAL, sp(t - 6.5, 12) * kk, 16)
        rider(c, t, x=1200, y=548)
        src(c, t, 'Source: CFPB, The Consumer Credit Card Market, Dec 2025')
        return
    if t < L[2] + 0.1:
        kk = gone(t, L[2])
        head(c, t, 'THE SLOWEST SWITCH', L[1], leave=L[2])
        kq = sp(t - L[1] - 0.4, 10) * kk
        c.rrect(420, 150, 860, 500, 18, (6, 28, 24, 235), AMBER, 3, a=kq)
        c.text(640, 210, 'MINIMUM PAYMENTS ON $5,000', 20, CREAM, 800, a=kq, family=LBL, shadow=False)
        c.text(640, 310, f'~{MIN_YEARS:.0f} YEARS', 90, AMBER, 900, a=kq, family=HEAD, shadow=False)
        c.text(640, 400, 'OUR SHORT HAS THE FULL MATH', 16, MUTE, 700, a=kq, family=LBL, shadow=False)
        rider(c, t)
        return
    if t < L[3]:
        kk = gone(t, L[3] - 0.1)
        head(c, t, 'TWO WAYS TO USE A CARD', L[2], leave=L[3] - 0.1)
        for j, (s_, col, t0) in enumerate((('A SHORT, FREE LOAN THAT PAYS YOU BACK', MINT, L[2] + 1.2),
                                            ('ONE OF THE PRICIEST WAYS TO BORROW', CORAL, L[2] + 4.0))):
            kj = sp(t - t0, 11) * kk
            cx = 360 + 560 * j
            card(c, cx, 300 - 6 * math.sin(t * 3 + j), 1.3, (SKY, (230, 120, 110))[j], label='', a=kj)
            tag(c, cx, 430, s_, col, kj, 15)
        rider(c, t, x=640, y=548)
        return
    head(c, t, 'WHAT THE SAME BORROWING COSTS', L[3], size=40)
    rows = [('CREDIT CARD (PAYING INTEREST)', RNOW, CORAL), ('2-YEAR PERSONAL LOAN', PERS, AMBER),
            ('5-YEAR NEW CAR LOAN', CAR, MINT)]
    for j, (s, v, col) in enumerate(rows):
        kj = sp(t - L[3] - 0.3 - 1.4 * j, 10)
        y = 210 + 110 * j
        c.text(170, y - 34, s, 15, CREAM, 700, 'lm', a=kj, family=LBL, shadow=False)
        bar(c, 170, y - 16, 170 + 36 * 24, y + 26, (40, 70, 62), 1.0, a=kj)
        bar(c, 170, y - 16, 170 + 36 * 24, y + 26, col, v / 24 * sp(t - L[3] - 0.5 - 1.4 * j, 5), a=kj)
        c.text(186 + 36 * v, y + 5, f'{v:.2f}%', 34, col, 900, 'lm', a=kj, family=HEAD, shadow=False)
    rider(c, t, x=1200, y=548)
    src(c, t, 'Commercial bank rates, Federal Reserve G.19, Dec 7, 2026 (2026 Q3)')


def s_recap(c, x):
    t = x.t
    L1, L2 = ln(x, 1), ln(x, 2)
    room(c, t)
    money_map(c, t, [0, 1, 2, 3])
    head(c, t, 'THE MONEY MAP', 0.15)
    items = [('SWIPE', f'${PREM:.2f}', 'PER $100 DINNER (PREMIUM)', CORAL, 0.8),
             ('INTEREST', f'${C["interest"]}B', f'2024, AT RATES NEAR {RNOW:.2f}%', CORAL, 5.0),
             ('FEES', f'${C["fees"]}B', 'LATE + ANNUAL + OTHER', AMBER, 9.0),
             ('REWARDS', f'${C["rewards"]}B', 'BACK TO CARDHOLDERS', MINT, 12.0)]
    for j, (s, v, sub, col, t0) in enumerate(items):
        kj = sp(t - t0, 11) * (1 - 0.6 * sp(t - L1, 6))
        cx = 200 + 293 * j
        c.rrect(cx - 125, 160, cx + 125, 400, 16, (6, 28, 24, 230), col, 3, a=kj)
        tag(c, cx, 200, s, col, kj, 15)
        c.text(cx, 290, v, 64, col, 900, a=kj, family=HEAD, shadow=False)
        c.text(cx, 350, sub, 12, CREAM, 700, a=kj, family=LBL, shadow=False)
    if t >= L1:
        tag(c, 640, 470, 'PAY IN FULL, OR CARRY A BALANCE? TELL ME IN THE COMMENTS', CREAM, sp(t - L1 - 0.3, 12), 17)
    if t >= L2:
        plate(c, 640, 545, 'SUBSCRIBE', AMBER, sp(t - L2 - 0.3, 14), 32)
    rider(c, t, x=1200, y=548, mood='happy', a=1.0)


SCENES = [
    dict(gap=0.45, draw=s_hook, bg=BG, chapter='Where your swipe goes', lines=[
        "!You just paid $100 for dinner.",
        "Before the restaurant keeps a cent of your money, $2.60 of it has already shot off to the bank that gave you "
        "your card.",
        "By the end of this video, you'll know every way your card makes money, which one is the biggest by far, "
        "and which ones you can switch off.",
        f"Because that swipe is the small one. In 2024, Americans were charged {C['interest']} billion dollars in "
        "credit card interest. Some of that may have been yours.",
        "And the people quietly paying for your free rewards? It's probably not who you think.",
        "So let's follow your money through the machine, one tube at a time.",
    ], punch=lambda L: [1.4, L[3] + 2.6],
        sfx=lambda L: [(0.15, 'whoosh'), (0.9, 'pop'), (1.4, 'ding'), (3.3, 'whoosh'), (3.8, 'pop'), (L[1] + 1.0, 'hit'),
                       (L[2] + 0.8, 'pop'), (L[2] + 2.1, 'pop'), (L[2] + 3.4, 'pop'), (L[3] + 0.2, 'riser'),
                       (L[3] + 1.0, 'tick'), (L[3] + 2.6, 'hit'), (L[4] + 0.3, 'pop'), (L[4] + 0.8, 'ding'),
                       (L[5] + 0.4, 'hit')]),
    dict(gap=0.5, draw=s_swipe, bg=BG2, chapter='The $2.60 swipe', lines=[
        "Here's what happens in the two seconds after you tap your card, before you've even put it back in your "
        "wallet.",
        "Your $100 doesn't go straight to the restaurant. It travels through the card network, the company whose "
        "name is on your card, to the bank that issued your card.",
        "That bank keeps a cut called the interchange fee, the swipe fee. The networks publish their rates, and we "
        "read the current sheet from one of the biggest, effective October 24, 2026.",
        f"At a restaurant, on a premium rewards card, the rate is {PREM:.1f}%. That's ${PREM:.2f} out of your $100.",
        f"If yours is a basic rewards card, it's {BASIC:.1f}%, or ${BASIC:.2f}.",
        f"Now pay with a debit card from a big bank. A federal rule caps that fee. Same $100 dinner: about "
        f"{DEBIT * 100:.0f} cents.",
        "Same meal, same restaurant, almost ten times the fee, just because of which card you pulled out of your "
        "wallet.",
        f"When you shop for groceries, the rates are lower. About ${GROC_B:.2f} on that basic card for your $100 cart, and "
        f"${GROC_P:.2f} on a premium one.",
        "And the network itself, and the restaurant's own bank, take their own smaller fees on top.",
        "So who pays the swipe fee? The restaurant does, not you, at least not directly. But every price on the menu "
        "you're reading has to cover the restaurant's costs, and card fees are one of them. So in a way, everyone at the table "
        "pays a little, even the person paying cash.",
        f"Now multiply your dinner by a whole country. In 2024, Americans made {F['txns']} billion credit card purchases and cash "
        f"advances, worth more than {F['volume']} trillion dollars. Take a small slice of every one of those, and it "
        "adds up to serious money.",
        "If you like seeing where your money really goes, subscribe. Every week we follow one dollar to the end.",
    ], punch=lambda L: [L[3] + 2.4, L[6] + 0.6],
        sfx=lambda L: [(0.3, 'whoosh'), (0.6, 'pop'), (L[1] + 0.3, 'pop'), (L[1] + 1.4, 'pop'), (L[1] + 2.5, 'pop'),
                       (L[2] + 0.3, 'ding'), (L[3] + 0.6, 'whoosh'), (L[3] + 2.2, 'hit'), (L[4] + 0.3, 'whoosh'),
                       (L[4] + 1.9, 'pop'), (L[5] + 1.2, 'whoosh'), (L[5] + 2.8, 'ding'), (L[6] + 1.2, 'hit'),
                       (L[7] + 0.8, 'pop'), (L[7] + 2.2, 'pop'), (L[8] + 0.3, 'tick'), (L[9] + 0.3, 'pop'),
                       (L[9] + 2.6, 'pop'), (L[9] + 5.0, 'ding'), (L[10] + 0.6, 'riser'), (L[10] + 2.4, 'hit'),
                       (L[11] + 0.3, 'ding')]),
    dict(gap=0.5, draw=s_interest, bg=BG, chapter='The big one: interest', lines=[
        "But the swipe fee is the small machine. The big one only switches on when you don't pay your whole bill, and "
        "it's the one that can cost you the most.",
        f"The Federal Reserve tracks the average rate on card accounts that actually pay interest. In 2021, it was "
        f"{R21:.2f}%.",
        f"In the third quarter of 2026, it's {RNOW:.2f}%.",
        f"The highest ever recorded was {REC:.2f}%, in August 2024, in data going back to 1994. So today's rate sits "
        "just below the record.",
        f"If you include everyone, even the people who pay in full, the average card rate is {RALL:.2f}%.",
        f"Now make it yours. Picture your own card carrying the average balance, about {usd(BAL)} in 2024.",
        f"Carry that whole balance at {RNOW:.2f}%, and you'd pay about {usd(INT_M)} a month in interest. That's "
        f"roughly {usd(INT_Y)} a year, for nothing you can eat, wear or drive.",
    ], punch=lambda L: [L[2] + 1.6, L[6] + 2.0],
        sfx=lambda L: [(0.3, 'whoosh'), (0.6, 'pop'), (L[1] + 0.4, 'riser'), (L[1] + 2.0, 'tick'), (L[2] + 0.4, 'riser'),
                       (L[2] + 1.6, 'hit'), (L[3] + 0.4, 'ding'), (L[4] + 0.4, 'pop'), (L[5] + 0.4, 'whoosh'),
                       (L[6] + 0.4, 'pop'), (L[6] + 2.0, 'hit')] + [(L[6] + 1.0 + j * 0.45, 'tick') for j in range(12)]),
    dict(gap=0.5, draw=s_interest2, bg=BG2, lines=[
        f"Add up everyone, and Americans owe {REV / 1000:.2f} trillion dollars on revolving credit, which is mostly "
        "credit cards.",
        f"The interest on all of that? {C['interest']} billion dollars in 2024. Two years earlier, it was "
        f"{C['interest22']} billion.",
        f"That's up {C['int_growth']}% in two years, while the number of cardholders grew only {C['card_growth']}%. "
        "Most of the jump came from higher rates and bigger balances.",
        "The Fed's own report on credit card banks shows how central this is. For every dollar a card bank owned in "
        f"2024, interest brought in almost {F['int_inc']:.0f} cents.",
        f"Everything else combined, swipe fees and other fees included, brought in about {F['nonint_inc']:.0f} cents.",
        "So about two of every three dollars these banks take in come from interest. When you carry a balance, "
        "you're feeding the real engine.",
    ], punch=lambda L: [L[1] + 1.4, L[2] + 0.8],
        sfx=lambda L: [(0.3, 'whoosh'), (0.6, 'riser'), (2.0, 'hit'), (L[1] + 1.0, 'pop'), (L[1] + 2.4, 'pop'),
                       (L[2] + 0.4, 'hit'), (L[2] + 2.8, 'pop'), (L[3] + 0.4, 'whoosh'), (L[3] + 1.4, 'pop'),
                       (L[4] + 0.3, 'pop'), (L[5] + 0.6, 'ding')]),
    dict(gap=0.5, draw=s_rate, bg=BG, lines=[
        "So who sets your card's rate? Most cards have a variable rate. It's a benchmark called the prime rate, plus "
        "a markup the bank picks for you.",
        "When the Fed raised rates in 2022 and 2023, the prime rate rose with them, and so did your card. The CFPB "
        "found that most of the jump in card rates from 2022 to 2024 came from the prime rate.",
        f"And if you opened a brand-new card in 2024, the average rate was {C['apr_new']}%. Ten years earlier, a new "
        f"card averaged {C['apr_new14']}%.",
        f"About half of all card accounts carry a balance from one month to the next. And about {C['min_only']}% of "
        "cardholders with general purpose cards paid only the minimum in 2024, the highest share since at least 2015.",
        "Every one of those balances is a tube running straight into the big machine, month after month, until it's "
        "paid off.",
    ], punch=lambda L: [L[2] + 1.6, L[4] + 0.8],
        sfx=lambda L: [(0.3, 'whoosh'), (2.6, 'pop'), (4.6, 'pop'), (6.2, 'hit'), (L[1] + 0.5, 'pop'),
                       (L[1] + 1.6, 'riser'), (L[1] + 4.5, 'pop'), (L[2] + 0.8, 'whoosh'), (L[2] + 1.6, 'hit'),
                       (L[2] + 3.6, 'whoosh'), (L[3] + 0.5, 'tick'), (L[3] + 4.0, 'tick'), (L[4] + 0.4, 'whoosh')]),
    dict(gap=0.5, draw=s_fees, bg=BG2, chapter='The fee drawers', lines=[
        f"Machine number three: fees. In 2024, cardholders paid {C['fees']} billion dollars in fees, the most the "
        "CFPB has ever recorded in its data.",
        f"That's up {C['fee_growth']}% from 2022.",
        f"The biggest drawer, by far: late fees. {C['late']:.0f} billion dollars in a single year.",
        f"Next, annual fees, the yearly price you pay just to hold some cards: {C['annual']} billion dollars, also a record.",
        f"The rest, about {OTHER_FEES:.1f} billion, is a mix of other charges.",
        f"Now the uncomfortable part. Cardholders with the lowest credit scores, called deep subprime, hold about "
        f"{C['subprime_acct']}% of card accounts. They pay {C['subprime_late']}% of all late fees.",
        f"And store cards, the ones a cashier might offer you at checkout, averaged an interest rate of {C['apr_pl']}% in 2024. "
        f"General purpose cards averaged {C['apr_gp']}%.",
        "So the fee machine lands hardest on the people who can least afford it. If you've ever paid a late fee, "
        "you've met it.",
    ], punch=lambda L: [L[2] + 1.6, L[5] + 5.0],
        sfx=lambda L: [(0.3, 'whoosh'), (0.8, 'riser'), (2.1, 'hit'), (L[1] + 0.3, 'pop'), (L[2] + 0.2, 'whoosh'),
                       (L[2] + 1.6, 'hit'), (L[3] + 0.2, 'whoosh'), (L[4] + 0.2, 'whoosh'), (L[5] + 0.3, 'pop'),
                       (L[5] + 1.5, 'tick'), (L[5] + 5.0, 'hit'), (L[6] + 2.0, 'pop'), (L[6] + 5.0, 'pop'),
                       (L[7] + 0.4, 'ding')]),
    dict(gap=0.5, draw=s_rewards, bg=BG2, chapter='Who pays for your rewards?', lines=[
        "Okay. Remember the question from the start? If your card hands you cash back and points, who's actually "
        "paying for it? Is it you?",
        f"First, how big are rewards? In 2024, cardholders earned {C['rewards']} billion dollars in rewards.",
        f"Points cards earned {C['points']} billion, cash back cards {C['cashback']} billion, and miles cards "
        f"{C['miles']} billion.",
        f"And {C['rewards_share']}% of all the spending on general purpose cards now happens on rewards cards.",
        f"Now stack them up. Each coin here is {COIN} billion dollars. Rewards: about {round(C['rewards'] / COIN)} "
        f"coins. Interest charged: {round(C['interest'] / COIN)} coins. For every dollar of rewards, about "
        f"${PER_REWARD:.2f} of interest.",
        "Now meet two cardholders. They're made up, but the pattern is real, and you're probably one of them.",
        "Alex pays the full statement every month. Alex never pays interest, thanks to the grace period, and "
        "collects rewards on every swipe.",
        "Jamie carries a balance. Jamie pays interest every month, and the occasional late fee. Jamie earns rewards "
        "too, but for Jamie, the interest is far bigger than the rewards.",
    ], punch=lambda L: [0.6, L[4] + 7.0],
        sfx=lambda L: [(0.3, 'riser'), (0.6, 'hit'), (L[1] + 0.2, 'whoosh'), (L[1] + 0.8, 'ding'),
                       (L[2] + 0.4, 'pop'), (L[2] + 2.0, 'pop'), (L[2] + 3.6, 'pop'), (L[3] + 0.4, 'whoosh'),
                       (L[4] + 0.3, 'whoosh')] + [(L[4] + 2.0 + j * 0.2, 'tick') for j in range(8)]
        + [(L[4] + 4.4 + j * 0.1, 'tick') for j in range(16)] + [(L[4] + 7.0, 'hit'), (L[5] + 0.6, 'pop'),
                                                                  (L[6] + 0.3, 'ding'), (L[7] + 0.3, 'down')]),
    dict(gap=0.5, draw=s_rewards2, bg=BG, lines=[
        "The bank pays rewards out of what it earns. And what does it earn? Swipe fees, paid by stores. Interest and "
        "fees, paid mostly by people like Jamie.",
        f"So how many Jamies are there? The Fed's report says more than {F['pay_full']}% of cardholders nearly always "
        "pay their balance in full.",
        f"But the {F['revolve_acct']}% of accounts that carried a balance every single month for a year hold about "
        "two-thirds of all the balances that roll over and pay interest.",
        "So when Alex takes a free flight on points, that trip comes out of the same pot that every store's swipe "
        "fees and Jamie's interest pour into. If you're an Alex, other people help pay for your rewards. If you're "
        "a Jamie, you might be paying for someone else's.",
        "That's the whole business in one picture. A few people pay a lot. Many people pay almost nothing, and some "
        "of them even come out ahead.",
    ], punch=lambda L: [L[2] + 3.6, L[4] + 1.0],
        sfx=lambda L: [(0.3, 'whoosh'), (0.6, 'pop'), (1.8, 'pop'), (3.0, 'pop'), (4.2, 'ding'), (L[1] + 0.4, 'whoosh'),
                       (L[1] + 1.2, 'pop'), (L[2] + 0.4, 'pop'), (L[2] + 3.6, 'hit'), (L[3] + 0.4, 'whoosh'),
                       (L[3] + 1.2, 'riser'), (L[4] + 1.0, 'hit')]),
    dict(gap=0.5, draw=s_profit, bg=BG2, chapter='Is it a good business?', lines=[
        "So, is it a good business? You can probably guess. The Federal Reserve reports to Congress on exactly that, every year.",
        f"In 2024, banks that mostly issue credit cards earned {F['roa_card']:.2f}% before taxes on everything they "
        f"own. All banks together earned {F['roa_all']:.2f}%.",
        f"That makes card banks about {ROA_X:.1f} times as profitable as banking in general.",
        "And it's not a one-year fluke. The Fed says card earnings have almost always been higher than returns on "
        "all bank activities.",
        f"The one big exception in its table is 2009, in the financial crisis, when card banks lost "
        f"{-F['roa_2009']:.2f}%.",
        f"Because the risk is real. In 2024, card banks set aside about {F['prov']:.2f} cents for every dollar they "
        "own, to cover loans that may never be paid back. That's part of why your card's rate is so high.",
        f"And a small group runs most of it. The ten biggest card issuers hold {F['top10']}% of all card balances. So "
        "the card in your wallet most likely comes from one of a handful of very large banks, all running the same "
        "four machines.",
    ], punch=lambda L: [L[2] + 0.8, L[4] + 2.6],
        sfx=lambda L: [(0.3, 'whoosh'), (L[1] + 0.6, 'riser'), (L[1] + 2.0, 'ding'), (L[1] + 4.0, 'pop'),
                       (L[2] + 0.3, 'hit'), (L[3] + 0.5, 'tick'), (L[3] + 2.0, 'tick'), (L[3] + 3.5, 'tick'),
                       (L[4] + 0.5, 'down'), (L[5] + 0.6, 'pop'), (L[6] + 0.5, 'whoosh'), (L[6] + 1.6, 'pop')]),
    dict(gap=0.5, draw=s_switches, bg=BG, chapter='Your side of the machine', lines=[
        "Now flip it around to your side. Four machines. Which ones touch you, and which can you switch off?",
        "Machine one, swipe fees. They never show up on your bill. Stores pay them, and they're spread across "
        "everyone's prices.",
        "Machine two, interest. This is the big switch. On most cards, if you pay your statement balance in full "
        "every month, the grace period means you pay no interest on your purchases at all. That one habit switches "
        "off the biggest machine.",
        "Pay even a dollar less than the full balance, and you typically lose that grace period. Then interest can "
        "start on what's left.",
        "Machine three, late fees. The CFPB calls automatic payments an effective tool to avoid them. Autopay for at "
        "least the minimum means a payment never misses its due date, as long as the money is in your account.",
        "Machine four, the annual fee. It's a price like any other. A card with a fee only comes out ahead if the "
        "rewards you actually use are worth more than what you pay for it. Only you know your own spending.",
    ], punch=lambda L: [L[2] + 2.0],
        sfx=lambda L: [(0.3, 'whoosh'), (0.5, 'pop'), (0.8, 'pop'), (1.1, 'pop'), (1.4, 'pop'), (L[1] + 1.0, 'tick'),
                       (L[2] + 2.0, 'hit'), (L[3] + 0.4, 'down'), (L[4] + 0.6, 'pop'), (L[4] + 2.2, 'tick'),
                       (L[5] + 1.4, 'tick')]),
    dict(gap=0.5, draw=s_switches2, bg=BG2, lines=[
        "And that zero percent intro offer? About one third of all card spending in 2024 was on cards with an "
        "introductory promo rate. When the promo ends, the regular rate applies to whatever balance is left.",
        f"The slowest switch of all is the minimum payment. In one of our Shorts, we worked out that paying only the "
        f"minimum on a $5,000 balance takes about {MIN_YEARS:.0f} years.",
        "None of this means cards are bad. Used one way, a card is a short, free loan that pays you back. Used the "
        "other way, it's one of the priciest ways to borrow.",
        f"Right now, the average card rate on accounts that pay interest is {RNOW:.2f}%. A two-year personal loan "
        f"from a bank averages {PERS:.2f}%. A five-year new car loan, {CAR:.2f}%.",
        "Same bank, same you. The card rate is almost double the personal loan, and about three times the car loan. "
        "That gap is the whole reason the interest machine earns so much.",
    ], punch=lambda L: [L[1] + 3.0, L[4] + 1.0],
        sfx=lambda L: [(0.3, 'whoosh'), (0.8, 'riser'), (2.0, 'pop'), (4.6, 'pop'), (6.6, 'down'), (L[1] + 0.4, 'whoosh'),
                       (L[1] + 3.0, 'hit'), (L[2] + 0.4, 'pop'), (L[3] + 0.6, 'pop'), (L[3] + 2.0, 'pop'),
                       (L[3] + 3.4, 'pop'), (L[4] + 1.0, 'ding')]),
    dict(gap=0.5, draw=s_recap, bg=BG, chapter='Recap', tail=1.4, lines=[
        f"Quick recap. Your $100 dinner sends about ${PREM:.2f} to your card's bank if you pay with a premium card, and about "
        f"{DEBIT * 100:.0f} cents on a big-bank debit card. Interest is the giant: {C['interest']} billion dollars in "
        f"2024, at rates near {RNOW:.2f}%. Fees added {C['fees']} billion. Rewards gave back {C['rewards']} billion.",
        "!Your turn. Do you pay your card in full every month, or carry a balance? No judgment. Tell me in the "
        "comments.",
        "If this changed how you see the card in your wallet, subscribe. Next time, we follow another dollar. This "
        "is education only, not financial advice.",
    ], punch=lambda L: [L[1] + 0.3],
        sfx=lambda L: [(0.8, 'pop'), (5.0, 'pop'), (9.0, 'pop'), (12.0, 'pop'), (L[1] + 0.2, 'hit'),
                       (L[2] + 0.3, 'ding')]),
]


def check_numbers():
    script = ' '.join(l for sc in SCENES for l in sc['lines'])
    words = len(script.split())
    assert D['fetched'] == '2026-12-20'
    # Fed G.19 (Dec 7, 2026), columns 2021 ... 2026Q3
    assert G['cols'][0] == '2021' and G['cols'][-1] == '2026Q3'
    assert (R21, RNOW, RALL, PERS, CAR) == (16.45, 22.36, 21.19, 11.90, 7.54)
    assert REV == 1361.3 and f'{REV / 1000:.2f}' == '1.36'
    assert REC_D == '2024-08-01' and REC == 23.37 and RNOW < REC and D['rate_series'][0][0] == '1994-11-01'
    assert D['rate_series'][-1] == ['2026-08-01', 22.36]
    # CFPB 2025 report (2024 data); phrases asserted against the source text in fetch_ep22.py
    assert (C['interest'], C['interest22'], C['int_growth'], C['card_growth']) == (160, 105, 52, 9)
    assert round((C['interest'] / C['interest22'] - 1) * 100) == 52
    assert (C['fees'], C['fees22'], C['fee_growth'], C['late'], C['annual']) == (31.3, 25.4, 23, 17.0, 8.7)
    assert round((C['fees'] / C['fees22'] - 1) * 100) == 23 and f'{OTHER_FEES:.1f}' == '5.6'
    assert (C['rewards'], C['points'], C['cashback'], C['miles']) == (47.5, 23.9, 16.6, 6.6)
    assert abs(C['points'] + C['cashback'] + C['miles'] - C['rewards']) < 0.5
    assert f'{PER_REWARD:.2f}' == '3.37' and (round(C['rewards'] / COIN), round(C['interest'] / COIN)) == (12, 40)
    assert (C['apr_gp'], C['apr_pl'], C['subprime_acct'], C['subprime_late'], C['rewards_share']) == (25.2, 31.3, 14, 40, 92)
    assert (C['apr_new'], C['apr_new14'], C['min_only'], C['revolve_share']) == (27.5, 19.8, 15, 50)
    assert BAL == 5300 and usd(INT_M) == '$99' and usd(INT_Y) == '$1,185'
    # Fed profitability report (Nov 2025)
    assert (F['roa_card'], F['roa_all'], F['int_inc'], F['nonint_inc'], F['prov']) == (3.87, 1.38, 13.94, 6.34, 3.62)
    assert f'{ROA_X:.1f}' == '2.8' and 0.66 < INC_SHARE < 0.70 and f'{F["int_inc"]:.0f}' == '14'
    assert f'{F["nonint_inc"]:.0f}' == '6' and F['roa_2009'] == -5.33 and min(v for _, v in ROA) == -5.33
    assert ROA[-1] == (2024, 3.87) and len(ROA) == 24
    assert all(v > 1.38 for y, v in ROA if y != 2009)  # "almost always higher" (all-bank 2024 line drawn for scale)
    assert (F['top10'], F['txns'], F['volume'], F['pay_full'], F['revolve_acct']) == (83, 64.5, 6.2, 60, 20)
    # Visa USA interchange sheet (Oct 24, 2026)
    assert (PREM, BASIC) == (2.60, 2.10) and f'{DEBIT:.2f}' == '0.27' and round(DEBIT * 100) == 27
    assert 9 < PREM / DEBIT < 10                                        # "almost ten times"
    assert (f'{GROC_B:.2f}', f'{GROC_P:.2f}') == ('1.23', '1.70')
    # rate comparisons
    assert 1.8 < RNOW / PERS < 2.0 and 2.8 < RNOW / CAR < 3.1          # "almost double", "about three times"
    # minimum-payment Short (sx02: $5,000 at 21.19%, interest + 1%, $25 floor) = ~19 years
    assert round(MIN_YEARS) == 19
    assert '19 Years' in json.load(open(os.path.join(OUT, 'sx02_short_cards.upload.json')))['title']
    # title
    assert '$160 Billion' in TITLE and len(TITLE) < 50
    # script hygiene
    for s_ in ('not financial advice', 'made up', 'By the end', 'in the comments', 'subscribe', 'grace period',
               'interchange', 'Federal Reserve', 'CFPB'):
        assert s_.lower() in script.lower(), s_
    assert script.count('not financial advice') == 1
    assert len(SCENES[0]['lines'][0].lstrip('!').split()) < 8 and 'By the end' in SCENES[0]['lines'][2]
    for banned in ('you should', 'should you', 'guarantee', 'will rise', 'will fall', 'predict', '401(k)',
                   'you need to', 'make sure', 'best card', '$0.27'):
        assert banned not in script.lower(), banned
    toks = [w.strip('.,?!:;').lower() for w in script.split()]
    you = sum(toks.count(w) for w in ('you', 'your', "you're", "you'll", "you'd", "you've", 'yours'))
    print(f'card money math verified: {words} words / {len(script)} chars / {you / words * 100:.1f} you-words per 100 | '
          f'swipe ${PREM:.2f} vs {DEBIT * 100:.0f}c, interest $160B, rewards $47.5B, {usd(INT_M)}/mo on {usd(BAL)}')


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
    """Contact sheet: ends and middles of lines, plus every second of the first 15 s."""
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
    with open(os.path.join(OUT, 'ep22_chapters.txt'), 'w') as f:
        for a, name in chapters:
            f.write(f'{fmt_time(a)} {name}\n')
    print(f'total {total / 60:.2f} min')
