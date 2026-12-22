"""Episode 24: America Owes $40 Trillion. To Whom?  (calm "who holds the debt" explainer, Tue Dec 22 2026)

Angle: "national debt" is this week's top search topic (scout: 45,813 views/day median; an animated competitor's "Who Does
America Owe $40 Trillion? (Explained Like You're 5)" got 1.16M views on 14.8K subs). We cut the whole debt like a pie, using
only the Treasury's own tables: the part the government owes itself (trust funds such as Social Security), the Fed, other
countries (Japan, UK, China ...), and the biggest slice, investors at home (funds incl. money market funds, banks, pensions,
savings bonds, people). Then what the interest costs per day, how the pie grew, how big $40 trillion is in $100 bills, and
what it means for your money. Calm: no doom, no politics, no forecasts, no advice.

What this video does better than the last one (ep23 401(k) 2027, 12:29, 1,943 words):
1. The answer IS the opening picture and the first line: frame 0 is the finished pie (19c / 11c / 23c / 47c of every dollar)
   and the first words are "America owes $40 trillion. Mostly to Americans." (7 words), then a myth-flip in line 2 (China:
   less than two cents) - ep23 opened on a board that had to be explained before it paid off.
2. One physical metaphor carries the whole film (the pie on a bakery counter; every later device is a piece of it: jars,
   pie boxes, the sheet cake, the register, the layer cakes), plus a persistent mini-pie HUD that lights the slice we are
   inside, so a viewer who joins at minute 6 still knows where they are. ep23 switched metaphors chapter by chapter.
3. A two-stage back half: the midpoint re-hook is a live meter (the register counts $33,881 of interest per second while
   you watch, then the twist "every dollar of that interest is someone's income") and a second re-hook at ~8 min (true
   scale: 409 billion $100 bills, the ribbon to the Moon 166 times, 1.3 million years to count), so the 6-9 min stretch
   where ep21-ep23 sagged gets the two strongest surprises.

    python3 channel/ep24_debt_owners.py [--check] [--plan] [--pace] [--stills] [--only 3,5]

CREATIVE BRIEF
<inputs>    channel/data/ep24_numbers.json from channel/fetch_ep24.py (plain curl, official sources only). Debt to the Penny
            Dec 18 2026: total $40,858,694,366,824; held by the public $33.08T; intragovernmental $7.78T. Fed H.4.1 week
            ended Dec 16 2026: $4,606,635M Treasuries (Wednesday level), weekly average +$408B vs a year ago. TIC Table 5,
            Oct 2026: foreign total $9,326.0B (official $3,700.7B); Japan $1,094.0B, UK $944.9B, China $558.7B (Oct 2025
            $687.7B), Belgium $503.4B, Cayman $490.4B, Luxembourg $460.7B, Canada $429.9B. Pie (share of the total): owed to
            itself 19.0%, Fed 11.3%, foreign 22.8%, investors at home 46.9% ($19.14T = public - Fed - foreign). OFS-2 June 30
            2026 (latest full split): mutual funds $5,024.8B, banks $2,170.3B, state & local govts $1,737.0B, pensions
            $590.2B private + $561.6B state/local, insurance $609.4B, savings bonds $147.9B, other investors $7,049.5B.
            MTS Table 6D Nov 30 2026: Social Security OASI $2,113.3B + DI $263.5B, Military Retirement $2,191.1B, Civil
            Service Retirement $1,184.2B, grand total $7,798.4B. Interest expense on public issues FY2026 $1,068.5B (FY2021
            $389.0B), on government accounts $291.9B. Average rate, all interest-bearing debt: 1.556% Jan 2022 (low) ->
            3.627% Nov 2026; bills 4.101%. FY-end debt: first $1T FY1982; 2000 $5.67T; 2008 $10.02T; 2016 $19.57T; 2026
            $40.17T; Dec 18 2025 -> Dec 18 2026 +$2.48T. Census Vintage 2026 population 342,294,771 -> $119,367 per person.
            Note 6.14 x 2.61 in (uscurrency.gov), ~1 gram (BEP), Moon 238,855 mi (NASA) -> 408.6B notes, ~408,600 t, ribbon
            39.6M mi = 166 one-way trips, $1/s counting = 1.29M years ($1T = 31,688 yrs).
<direction> Family: Coins as Data (main: the debt as one countable object, a pie; 1 cent of the pie = 1 cent of every dollar
            owed) on a NEW "corner bakery" look (base STYLE=paper, own backgrounds): butter-cream plaster wall #FAF1E0 ->
            #F0E2CA, pale mint subway-tile band, red/cream striped awning with scalloped edge across the top and a string of
            10 bulbs under it lighting on the 0.5 s beat, oak counter from y=520, a slow window-light sweep. Slice colors =
            fillings: blueberry #4660B4 (owed to itself), lemon #E2AA28 (Fed), cherry #CC3C40 (other countries), pistachio
            #46966 0 (Americans); golden crust #DEAA5C; espresso ink #2C201C. Fonts: Big Shoulders (signage, numbers) +
            Manrope (labels): new pairing. Governing rule: every slice keeps its filling color everywhere (pie, HUD, jars,
            boxes, sheet cake, recap). Anchor: the mini-pie HUD top right (current slice lifts) + Penny as the baker (white
            toque + apron) riding a corner. Devices: The Debt Pie (hook + ch1, strongest), Trust-Fund Jars (ch2), Market
            Hand-off (ch3), Pie-Box Stack of countries with China's box shrinking (ch4), Sheet Cake of home investors (ch5),
            Interest Register + receipt + rate line + coin fan-out (midpoint re-hook), Layer Cakes by year (ch7), True-Scale
            Ribbon to the Moon + Counting Clock + per-person bill stack (ch8, second re-hook), Order Tickets (ch9).
            BANNED: purple/neon tech gradients, rockets, lens flares, particle spam, constant shake, plain crossfades,
            bouncy UI easing, fake HUD numbers, text over text, holds > 1 s without motion, made-up numbers, real people,
            politicians, party names, logos, flags, fund or brand names, "you should", any forecast, doom words (crisis,
            collapse, default, bankrupt).
<structure> 0:00 payoff picture (whole pie, 4 price cards, CHINA <2c sliver, promise chips) | Cutting the pie (Debt to the
            Penny total -> itself 7.78T -> public 33.08T -> Fed 4.61T -> foreign 9.33T -> home 19.1T; one-dollar strip;
            subscribe) | The slice it owes itself (two jars analogy, IOU slip, 4 trust-fund jars, $292B interest loop) | The
            Fed's slice (market hand-off, $4.61T, +$400B) | Other countries (pie-box stack, China 688 -> 559, custody note,
            official vs private, 1.4% / 2.7% / under 25%) | Americans (sheet cake cut into 7 pieces) | MIDPOINT: what the
            interest costs (register live meter, $1.07T, 2.9B/day, 122M/hour, 34K/second, 389B -> 1,068B, 1.56% -> 3.63%,
            twist: interest is someone's income, bills 4.1%) | How it grew (layer cakes 1982..2026, x2, +2.48T in 12 months)
            | How big is $40 trillion (10 kg per $1M, 409B bills, ribbon to the Moon, counting clock, $119,367 each) | What it
            means for your money (4 order tickets) | Recap + comment question + subscribe + disclaimer
<build>     PIL scenes via engine.build; critically damped springs; the pie turns slowly (never frozen), slices lift on
            springs; count-ups settle hard; the set changes on every beat (bulbs under the awning); slow push on every scene.
<gotchas>   caption band from ~620: content above y=600. Corner Penny hop window >= 0.3 of the 2.5 s cycle (pace sampler).
            Money with a scale word is written {$4.61 trillion|four point six one trillion dollars} (the engine would read
            "$40 trillion" as "forty dollars trillion"); $100 bills as {$100 bills|hundred-dollar bills}. "401(k)" only
            inside long lines. No "+" in spoken text. sfx kinds only: pop, ding, whoosh, down, tick, hit, riser. Hook line 2
            under ~9 s. Budget capped with ELEVENLABS_CHAR_BUDGET (16,000 for this episode).
<start>     --check -> --stills (estimated timing) -> contact sheet -> critique -> fix -> --plan (voice) -> --pace -> full render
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
from engine import (build, narrate, compose, font, clamp, lerp, mix, penny, pace_report, num_words)  # noqa: E402

TITLE = "America Owes $40 Trillion. To Whom?"
SLUG = 'ep24_debt_owners'
OUT = os.path.join(HERE, 'out')
BUILD = os.environ.get('EP_BUILD', os.path.join(HERE, 'build', SLUG))

# ------------------------------------------------------------------ data --
D = json.load(open(os.path.join(HERE, 'data', 'ep24_numbers.json')))
PEN = D['penny']
TOT, PUB, SELF = PEN['total'], PEN['public'], PEN['intragov']
FED = D['fed']['treasuries_wed']
FOR = D['tic']['holders']['Grand Total'][0] * 1e9
HOME = PUB - FED - FOR
SHARE = {k: v / TOT * 100 for k, v in (('self', SELF), ('fed', FED), ('for', FOR), ('home', HOME))}
CENTS = {k: round(v) for k, v in SHARE.items()}
TIC = D['tic']['holders']
OFS = D['ofs2']['billions']
TF = D['trust_funds_nov2026']
IE = D['interest']
AR = D['avg_rate']
FY = D['fy_debt']
SC = D['scale']
POP = D['population']['pop']
PP = D['per_person']
IPS = D['interest_per']['second']


def tn(v, d=2):
    return f'${v / 1e12:,.{d}f}T'


def bn(v, d=0):
    return f'${v / 1e9:,.{d}f}B'


def M(shown, spoken_num, unit):
    """Money with a scale word: shown '$4.61 trillion', spoken 'four point six one trillion dollars'."""
    return '{' + f'{shown}|{num_words(spoken_num)} {unit} dollars' + '}'


# ------------------------------------------------------------ palette --
WALL = ((250, 241, 224), (240, 226, 202))
WALL2 = ((248, 238, 218), (236, 220, 192))
NIGHT = ((16, 22, 46), (34, 40, 78))
INK = (44, 32, 28)
MUTE = (128, 104, 84)
CREAM = (255, 250, 240)
TILE = (204, 230, 216)
TILE_L = (226, 242, 232)
OAK, OAK_D, OAK_L = (176, 120, 72), (112, 72, 40), (214, 164, 112)
RED = (200, 52, 52)
CRUST, CRUST_D = (222, 170, 92), (170, 112, 50)
BLUE, LEMON, CHERRY, PIST = (70, 96, 180), (226, 170, 40), (204, 60, 64), (70, 150, 96)
SLICES = [('self', 'OWED TO ITSELF', BLUE), ('fed', 'THE FED', LEMON), ('for', 'OTHER COUNTRIES', CHERRY),
          ('home', 'AMERICANS', PIST)]
SCOL = {k: col for k, _, col in SLICES}
HEAD, LBL = 'BigShoulders', 'Manrope'
BILLG, BILLG_D = (150, 196, 132), (66, 120, 72)


# ------------------------------------------------------------ motion helpers --
def sp(u, w=14.0):
    """Spring-in 0..1, larger w lands sooner."""
    return 0.0 if u <= 0 else 1 - (1 + w * u) * math.exp(-w * u)


def at(x, i, f=0.0):
    if i >= len(x.L):
        return 1e9
    return x.L[i] + f * (x.E[i] - x.L[i])


def gone(t, t1, d=0.25):
    return 1.0 if t < t1 else clamp(1 - (t - t1) / d)


def count(t, t0, a, b, d=1.3):
    u = clamp((t - t0) / d)
    return lerp(a, b, 1 - (1 - u) ** 3)


def rise(c, x, y, s, size, col, t, t0, fam=LBL, wt=800, anchor='mm', t1=None, w=13):
    """Masked rise for labels; exits quickly once t1 passes."""
    k = sp(t - t0, w) * (gone(t, t1) if t1 is not None else 1)
    if k > 0.003:
        c.text(x, y + 12 * (1 - min(1, k)), s, size, col, wt, anchor, a=clamp(k), family=fam, shadow=False)
    return k


def sign(c, t, s, t0=0.15, y=82, size=46, t1=None, x=640, col=INK):
    rise(c, x, y, s, size, col, t, t0, fam=HEAD, wt=900, t1=t1)


def tag(c, x, y, s, bg, k, size=16, fg=CREAM):
    """Rounded price-tag chip that grows from 88% to full size."""
    if k <= 0.01:
        return
    s_ = 0.88 + 0.12 * clamp(k)
    w = font(int(size * s_), 800, LBL, 1).getlength(s) + 28
    c.rrect(x - w / 2, y - size * s_, x + w / 2, y + size * s_, size * s_ * 0.5, bg, a=clamp(k))
    c.circle(x - w / 2 + 9, y, 3, CREAM, a=clamp(k) * 0.9)
    c.text(x + 4, y + 1, s, int(size * s_), fg, 800, a=clamp(k), family=LBL, shadow=False)


def card(c, x, y, w, h, k, head=None, body=(), hcol=INK, size=17, bg=CREAM):
    """Bakery order card on a clip: drops 16 px into place."""
    if k <= 0.01:
        return
    yy = y - 16 * (1 - clamp(k))
    c.rrect(x - w / 2 + 4, yy - h / 2 + 5, x + w / 2 + 4, yy + h / 2 + 5, 8, (0, 0, 0, 36), a=k)
    c.rrect(x - w / 2, yy - h / 2, x + w / 2, yy + h / 2, 8, bg, (214, 196, 168), 2, a=k)
    c.rrect(x - 16, yy - h / 2 - 7, x + 16, yy - h / 2 + 7, 3, (150, 150, 158), (90, 90, 100), 1, a=k)
    ty = yy - h / 2 + 32
    if head:
        c.text(x, ty, head, size + 12, hcol, 900, a=k, family=HEAD, shadow=False)
        ty += size + 20
    for line in body:
        c.text(x, ty, line, size, INK, 700, a=k, family=LBL, shadow=False)
        ty += size + 9


def bignum(c, x, y, label, val, col, k, size=70, lab=MUTE):
    if k <= 0.01:
        return
    c.text(x, y - size * 0.68, label, 15, lab, 800, a=k, family=LBL, shadow=False)
    c.text(x, y + 6 * (1 - k), val, size, col, 900, a=k, family=HEAD, shadow=False)


def src(c, t, s, t0=0.6, col=MUTE):
    c.text(1256, 592, s, 11, col, 700, 'rm', a=0.95 * sp(t - t0, 10), family=LBL, shadow=False)


# ------------------------------------------------------------ the corner bakery --
def bakery(c, t, counter=True):
    """Butter-cream wall, mint subway tiles, striped awning with 10 bulbs stepping on the 0.5 s beat, oak counter."""
    beat = int(t * 2)
    c.rrect(0, 300, 1280, 520, 0, TILE)
    for row in range(10):
        y = 300 + row * 22
        c.line([(0, y), (1280, y)], TILE_L, 2)
        off = 0 if row % 2 else 30
        for j in range(22):
            x = off + j * 60
            c.line([(x, y), (x, y + 22)], TILE_L, 2)
    c.line([(0, 300), (1280, 300)], (180, 206, 192), 3)
    for i in range(16):                                   # awning stripes + scallops
        x0 = i * 80
        c.rrect(x0, 0, x0 + 80, 30, 0, RED if i % 2 == 0 else CREAM)
        c.circle(x0 + 40, 30, 40 * 0.5, RED if i % 2 == 0 else CREAM)
    c.line([(0, 2), (1280, 2)], (150, 30, 30), 3)
    for i in range(10):                                   # bulbs under the awning, stepping on the beat
        x = 64 + i * 128
        on = (beat + i * 3) % 5 < 2
        c.line([(x, 50), (x, 58)], (90, 70, 60), 2)
        if on:
            c.circle(x, 64, 14, (255, 230, 160, 70))
        c.circle(x, 64, 6, (255, 214, 120) if on else (200, 184, 160), (110, 90, 70), 1)
    sw = ((t % 9.0) / 9.0) * 1900 - 300                   # slow window-light sweep
    c.poly([(sw - 60, 70), (sw + 30, 70), (sw + 150, 520), (sw + 60, 520)], (255, 255, 255, 34))
    if counter:
        c.rrect(0, 520, 1280, 720, 0, OAK_D)
        c.rrect(0, 512, 1280, 532, 0, OAK, (90, 56, 30), 2)
        c.line([(0, 514), (1280, 514)], OAK_L, 2)
        for j in range(8):
            c.rrect(j * 160 + 14, 548, j * 160 + 146, 700, 6, None, (92, 58, 32), 2)


def baker(c, x, y, r, t, mood='happy', look=(0, 0), a=1.0, wave=False):
    """Penny as the baker: white puffy toque and apron strap."""
    penny(c, x, y, r, t, mood, look=look, a=a, wave=wave)
    by = y - abs(math.sin(t * 3.2)) * r * 0.06
    c.rrect(x - r * 0.62, by - r * 1.08, x + r * 0.62, by - r * 0.78, r * 0.08, CREAM, (200, 190, 176), 1.5, a=a)
    for dx in (-0.42, 0.0, 0.42):
        c.circle(x + dx * r, by - r * 1.25, r * 0.36, CREAM, (200, 190, 176), 1.5, a=a)
    c.rrect(x - r * 0.62, by - r * 1.08, x + r * 0.62, by - r * 0.86, r * 0.06, CREAM, a=a)
    c.line([(x - r * 0.5, by + r * 0.55), (x + r * 0.5, by + r * 0.55)], (240, 236, 228), max(2, r * 0.1), a=a)


def rider(c, t, x=86, y=470, mood='happy', look=None, a=1.0):
    """Corner baker: hops on a 2.5 s cycle with a 35% hop window so the pace sampler sees it."""
    ph = (t % 2.5) / 2.5
    hop = 16 * math.sin(math.pi * clamp(ph / 0.35)) if ph < 0.35 else 0
    looks = [(0.7, -0.3), (0.9, 0.1), (0.2, -0.8), (-0.5, -0.3)]
    baker(c, x, y - hop, 26, t, mood, look=look or looks[int(t / 2.5) % 4], a=a)


# ------------------------------------------------------------ the pie --
FR = 0.56   # perspective squash of the pie top


def _arc(cx, cy, R, a0, a1, n=24, dy=0.0):
    return [(cx + R * math.cos(math.radians(a)), cy + dy + R * FR * math.sin(math.radians(a)))
            for a in (a0 + (a1 - a0) * i / n for i in range(n + 1))]


def pie(c, cx, cy, R, t, lift=None, rot=0.0, a=1.0, glow=None, labels=None, dim=None, depth=18):
    """The Debt Pie, drawn in 3/4 view. Slice angles from the real shares. lift = {key: 0..1} pulls a slice out along
    its middle; dim = set of keys drawn faded; labels = {key: text} written on the slice."""
    lift, glow, dim = lift or {}, glow or {}, dim or set()
    c.ellipse(cx + 6, cy + depth + 14, R * 1.08, R * FR * 1.08, (0, 0, 0, 40), a=a)
    c.ellipse(cx, cy + depth + 4, R * 1.12, R * FR * 1.12, (252, 248, 240), (196, 184, 164), 2, a=a)   # plate
    c.ellipse(cx, cy + depth * 0.6, R * 0.98, R * FR * 0.98, (236, 200, 140), a=a)                 # crust bed under slices
    a0 = -90 + rot
    parts = []
    for key, _, col in SLICES:
        span = SHARE[key] * 3.6
        parts.append((key, col, a0, a0 + span))
        a0 += span
    parts.sort(key=lambda p: math.sin(math.radians((p[2] + p[3]) / 2)))   # back slices first
    for key, col, s0, s1 in parts:
        mid = math.radians((s0 + s1) / 2)
        L = sp(lift.get(key, 0), 1) if isinstance(lift.get(key, 0), bool) else lift.get(key, 0)
        ox, oy = math.cos(mid) * 42 * L, math.sin(mid) * FR * 42 * L - 22 * L
        aa = a * (0.3 if key in dim else 1.0)
        x0, y0 = cx + ox, cy + oy
        top = [(x0, y0)] + _arc(x0, y0, R, s0, s1)
        # side band (crust) where the arc faces the viewer
        f0, f1 = max(s0, 0), min(s1, 180)
        for lo, hi in ((s0, s1),):
            for base in (0, 360, -360):
                g0, g1 = max(lo, base), min(hi, base + 180)
                if g1 > g0:
                    up = _arc(x0, y0, R, g0, g1, 16)
                    dn = _arc(x0, y0, R, g1, g0, 16, dy=depth)
                    c.poly(up + dn, CRUST_D, a=aa)
        if glow.get(key, 0) > 0.01:
            c.poly([(x0, y0)] + _arc(x0, y0, R * 1.07, s0 - 2, s1 + 2), (255, 236, 170, 120), a=aa * glow[key])
        c.poly(top, col, mix(col, INK, 0.4), 2, a=aa)
        # filling texture: a few darker berries + a lattice strip
        for j in range(5):
            u = (j + 0.5) / 5
            ang = math.radians(s0 + (s1 - s0) * ((j * 0.37 + 0.2) % 1))
            rr = R * (0.35 + 0.45 * u)
            c.circle(x0 + rr * math.cos(ang), y0 + rr * FR * math.sin(ang), 4.5, mix(col, INK, 0.25), a=aa)
        c.line(_arc(x0, y0, R * 0.62, s0 + 4, s1 - 4, 12), mix(CRUST, CREAM, 0.2), 6, a=aa * 0.85)
        c.line(_arc(x0, y0, R, s0, s1, 24), CRUST, 11, a=aa)                   # crust rim
        c.line(_arc(x0, y0, R - 4, s0, s1, 24), mix(CRUST, CREAM, 0.35), 2, a=aa)
        if labels and key in labels:
            lx, ly = x0 + R * 0.62 * math.cos(mid), y0 + R * 0.62 * FR * math.sin(mid)
            c.text(lx, ly, labels[key], 30 if (s1 - s0) > 60 else 24, CREAM, 900, a=aa, family=HEAD, shadow=False,
                   stroke=3, stroke_fill=mix(col, INK, 0.55))
    return parts


def slice_mid(key, rot=0.0):
    a0 = -90 + rot
    for k, _, _ in SLICES:
        span = SHARE[k] * 3.6
        if k == key:
            return math.radians(a0 + span / 2)
        a0 += span


def hud(c, t, on=None, enter=0.2, a=1.0):
    """Persistent anchor: a mini pie, top right, with the current slice lifted and named."""
    k = sp(t - enter, 12) * a
    if k <= 0.01:
        return
    c.rrect(1084, 82, 1262, 168, 10, (255, 250, 240, 230), (214, 196, 168), 2, a=k)
    pie(c, 1130, 118, 34, t, lift={on: 0.6} if on else None, rot=0, a=k, depth=6)
    if on:
        name = dict((kk, n) for kk, n, _ in SLICES)[on]
        c.text(1214, 112, f'{CENTS[on]}¢', 26, SCOL[on], 900, a=k, family=HEAD, shadow=False)
        c.text(1214, 140, name, 9, MUTE, 800, a=k, family=LBL, shadow=False)
    else:
        c.text(1214, 112, '$40.86T', 22, INK, 900, a=k, family=HEAD, shadow=False)
        c.text(1214, 140, 'THE WHOLE PIE', 9, MUTE, 800, a=k, family=LBL, shadow=False)


def bill(c, x, y, w, a=1.0, rot=0.0):
    """A $100 note seen flat (generic, no portrait)."""
    h = w * 2.61 / 6.14
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 2, BILLG, BILLG_D, max(1, w * 0.03), a=a)
    if w > 30:
        c.ellipse(x, y, h * 0.3, h * 0.36, None, BILLG_D, max(1, w * 0.02), a=a)
        c.text(x - w * 0.36, y - h * 0.26, '100', max(6, int(h * 0.22)), BILLG_D, 900, a=a, family=HEAD, shadow=False)


def coin(c, x, y, r, a=1.0):
    c.circle(x, y, r, (240, 192, 70), (176, 120, 30), max(1, r * 0.16), a=a)
    c.circle(x - r * 0.3, y - r * 0.3, r * 0.25, (255, 255, 255, 120), a=a)


# --------------------------------------------------------------- scenes --
def s_hook(c, x):
    t = x.t
    L1, L2, L3 = (at(x, i) for i in range(1, 4))
    bakery(c, t)
    rot = -6 * math.sin(t * 0.25)
    glow = {}
    if t >= L1 + 4.2:
        glow['home'] = 0.6 + 0.4 * math.sin(t * 5)
    lift = {'for': 0.55 * sp(t - L1 - 0.4, 8) * gone(t, L1 + 4.0, 0.5)} if L1 <= t else {}
    labels = {k: f'{CENTS[k]}¢' for k, _, _ in SLICES}
    pie(c, 560, 372, 250, t, lift=lift, rot=rot, glow=glow, labels=labels)
    sign(c, t, 'AMERICA OWES $40.86 TRILLION', -1.0, y=104, size=54)
    names = [('self', 'OWED TO ITSELF', 172, 230), ('fed', 'THE FED', 172, 300), ('for', 'OTHER COUNTRIES', 172, 370),
             ('home', 'AMERICANS', 950, 300)]
    for j, (k, n, xx, yy) in enumerate(names):
        tag(c, xx, yy, f'{CENTS[k]}¢  {n}', SCOL[k], (1.0 if j == 3 else sp(t - 1.4 - 0.7 * j, 12)) * gone(t, L2 + 0.1), 15)
    if L1 <= t < L2 + 0.3:
        kk = gone(t, L2 + 0.1)
        china = TIC['China, Mainland'][0] * 1e9 / TOT * 100
        card(c, 1040, 430, 250, 96, sp(t - L1 - 0.5, 10) * kk, 'CHINA', (f'{china:.1f}¢ of every $1',), hcol=CHERRY, size=15)
        for j, s in enumerate(('FUNDS', 'BANKS', 'PENSIONS', 'PEOPLE')):
            tag(c, 970 + (j % 2) * 150, 196 + (j // 2) * 44, s, PIST, sp(t - L1 - 4.3 - 0.55 * j, 13) * kk, 14)
    if L2 <= t < L3 + 0.2:
        kk = gone(t, L3)
        for j, s in enumerate(('WHO HOLDS EACH SLICE', 'INTEREST PER DAY', 'WHAT IT MEANS FOR YOU')):
            tag(c, 1040, 210 + 50 * j, s, (BLUE, CHERRY, PIST)[j], sp(t - L2 - 0.5 - 1.5 * j, 13) * kk, 15)
    if t >= L3:
        card(c, 1040, 270, 290, 132, sp(t - L3 - 0.3, 10), "TREASURY'S OWN TABLES", ('no politics', 'no forecasts'),
             hcol=BLUE, size=16)
    rider(c, t, x=1190, y=470, a=sp(t - 0.3, 8))
    src(c, t, f'Debt to the Penny, {PEN["date"]}; Fed H.4.1 {D["fed"]["week_ended"]}; Treasury TIC Table 5, '
              f'{D["tic"]["month"]}', 1.0)


def s_cut(c, x):
    t = x.t
    L = [at(x, i) for i in range(8)]
    bakery(c, t)
    rot = -4 * math.sin(t * 0.2)
    lift, dim, labels = {}, set(), {}
    if t >= L[1]:
        lift['self'] = sp(t - L[1] - 0.6, 7)
        labels['self'] = f'{CENTS["self"]}¢'
    if L[2] <= t < L[3]:
        dim = {'self'}
    if t >= L[3]:
        lift['fed'] = sp(t - L[3] - 0.5, 7)
        labels['fed'] = f'{CENTS["fed"]}¢'
    if t >= L[4]:
        lift['for'] = sp(t - L[4] - 0.5, 7)
        labels['for'] = f'{CENTS["for"]}¢'
    if t >= L[5]:
        lift['home'] = sp(t - L[5] - 0.5, 7)
        labels['home'] = f'{CENTS["home"]}¢'
    glow = {'home': 0.5 + 0.5 * math.sin(t * 5)} if L[5] + 1 < t < L[6] else {}
    shrink = sp(t - L[6], 6)
    pr = 220 - 90 * shrink
    pcx, pcy = 440 + 200 * shrink, 350 - 105 * shrink
    pie(c, pcx, pcy, pr, t, lift=lift, rot=rot, dim=dim, glow=glow, labels=labels)
    sign(c, t, 'CUTTING THE PIE', 0.15, y=96, size=44, t1=L[6])
    # running ledger on the right
    rows = [(L[0], 'TOTAL OWED', tn(TOT), INK), (L[1], 'OWED TO ITSELF', tn(SELF), BLUE),
            (L[2], 'HELD BY THE PUBLIC', tn(PUB), MUTE), (L[3], 'THE FED', tn(FED), LEMON),
            (L[4], 'OTHER COUNTRIES', tn(FOR), CHERRY), (L[5], 'INVESTORS AT HOME', tn(HOME, 1), PIST)]
    for j, (t0, lab, val, col) in enumerate(rows):
        k = sp(t - t0 - 0.4, 11) * gone(t, L[6])
        if k > 0.01:
            y = 204 + j * 56
            c.rrect(840, y - 24, 1240, y + 24, 8, CREAM, (214, 196, 168), 2, a=k)
            c.rrect(840, y - 24, 852, y + 24, 4, col, a=k)
            c.text(866, y, lab, 15, MUTE, 800, 'lm', a=k, family=LBL, shadow=False)
            c.text(1226, y + 2, val, 30, col, 900, 'rm', a=k, family=HEAD, shadow=False)
    # one-dollar strip
    if t >= L[6]:
        k = sp(t - L[6] - 0.3, 9)
        x0, x1, y0 = 120, 1160, 470
        w = x1 - x0
        c.rrect(x0 - 10, y0 - 46, x1 + 10, y0 + 46, 8, BILLG, BILLG_D, 3, a=k)
        c.text(640, y0 - 60, 'ONE DOLLAR THE GOVERNMENT OWES', 16, INK, 800, a=k, family=LBL, shadow=False)
        xx = x0
        for j, (kk, n, col) in enumerate(SLICES):
            ww = w * SHARE[kk] / 100
            kj = sp(t - L[6] - 0.8 - 0.9 * j, 12)
            c.rrect(xx + 3, y0 - 36, xx + 3 + max(0, (ww - 6) * kj), y0 + 36, 6, col, a=k)
            if kj > 0.3:
                c.text(xx + ww / 2, y0 - 6, f'{CENTS[kk]}¢', 34, CREAM, 900, a=kj, family=HEAD, shadow=False)
                c.text(xx + ww / 2, y0 + 22, n, 11, CREAM, 800, a=kj, family=LBL, shadow=False)
            xx += ww
    if t >= L[7]:
        tag(c, 1000, 250, 'SUBSCRIBE FOR CALM MONEY MATH', RED, sp(t - L[7] - 0.3, 12) * gone(t, L[7] + 5.5), 15)
    hud(c, t, None, 0.6)
    rider(c, t, x=86, y=470)
    src(c, t, f'Treasury Debt to the Penny ({PEN["date"]}), Fed H.4.1 ({D["fed"]["week_ended"]}), TIC Table 5 '
              f'({D["tic"]["month"]}); home = public - Fed - foreign')


def jar(c, x, y, w, h, fill, col, k, label, val, lid=OAK):
    if k <= 0.01:
        return
    c.rrect(x - w / 2 + 5, y - h + 6, x + w / 2 + 5, y + 6, 14, (0, 0, 0, 30), a=k)
    c.rrect(x - w / 2, y - h, x + w / 2, y, 14, (236, 246, 250, 150), (150, 170, 180), 3, a=k)
    fh = (h - 16) * clamp(fill)
    if fh > 2:
        c.rrect(x - w / 2 + 6, y - 6 - fh, x + w / 2 - 6, y - 6, 9, col, a=k)
        for j in range(int(fh // 22)):
            c.rrect(x - w / 2 + 12, y - 16 - j * 22, x + w / 2 - 12, y - 10 - j * 22, 3, mix(col, CREAM, 0.25), a=k * 0.6)
    c.rrect(x - w / 2 - 6, y - h - 16, x + w / 2 + 6, y - h + 2, 5, lid, mix(lid, INK, 0.4), 2, a=k)
    c.rrect(x - w / 2 + 10, y - h * 0.62, x + w / 2 - 10, y - h * 0.62 + 46, 6, CREAM, (214, 196, 168), 1.5, a=k)
    c.text(x, y - h * 0.62 + 15, label, 11, MUTE, 800, a=k, family=LBL, shadow=False)
    c.text(x, y - h * 0.62 + 34, val, 20, col, 900, a=k, family=HEAD, shadow=False)


def s_self(c, x):
    t = x.t
    L = [at(x, i) for i in range(7)]
    bakery(c, t)
    sign(c, t, 'THE SLICE IT OWES ITSELF', 0.15, y=96, size=44)
    if t < L[2] + 0.2:            # the two-jar analogy
        kk = gone(t, L[2])
        jar(c, 380, 480, 170, 230, 0.75 * sp(t - 0.5, 4), PIST, sp(t - 0.3, 10) * kk, 'RETIREMENT JAR', 'EXTRA CASH')
        jar(c, 860, 480, 170, 230, 0.2 + 0.5 * sp(t - L[1] - 1.0, 4), BLUE, sp(t - 0.7, 10) * kk, 'BILLS JAR', 'TODAY')
        if t >= L[1]:
            u = clamp((t - L[1] - 0.6) / 1.6)
            for j in range(4):           # cash hops right
                uj = clamp(u * 1.4 - j * 0.12)
                if 0 < uj < 1:
                    bx = lerp(400, 840, uj)
                    by = 260 - 90 * math.sin(math.pi * uj)
                    bill(c, bx, by, 60, a=kk)
            v = clamp((t - L[1] - 2.6) / 1.4)
            if v > 0:                    # IOU slip flies back left
                ix, iy = lerp(840, 400, v), 300 - 110 * math.sin(math.pi * v)
                c.rrect(ix - 46, iy - 26, ix + 46, iy + 26, 4, CREAM, INK, 2, a=kk)
                c.text(ix, iy - 4, 'IOU', 22, BLUE, 900, a=kk, family=HEAD, shadow=False)
                c.text(ix, iy + 15, '+ INTEREST', 9, MUTE, 800, a=kk, family=LBL, shadow=False)
            card(c, 620, 200, 280, 96, sp(t - L[1] - 3.8, 10) * kk, 'SPECIAL TREASURY BOND', ('a promise that earns interest',),
                 hcol=BLUE, size=14)
    else:
        oth = TF['grand_total'] - TF['oasi'] - TF['di'] - TF['military'] - TF['civil_service']
        jars = [(L[2], 'SOCIAL SECURITY', TF['oasi'] + TF['di']), (L[3], 'MILITARY RETIREMENT', TF['military']),
                (L[3] + 3.0, 'FED. CIVILIAN RETIREMENT', TF['civil_service']), (L[3] + 6.0, 'DOZENS MORE FUNDS', oth)]
        mx = max(v for _, _, v in jars)
        for j, (t0, lab, v) in enumerate(jars):
            k = sp(t - t0 - 0.3, 10)
            fill = (v / mx) * sp(t - t0 - 0.6, 4)
            jar(c, 250 + j * 230, 505, 170, 240, fill, BLUE, k, lab, tn(v), lid=OAK)
        if t >= L[4]:              # interest loop between two pockets of one coat
            k = sp(t - L[4] - 0.3, 10) * gone(t, L[5] - 0.1)
            card(c, 640, 188, 420, 100, k, f'{bn(IE["2026"]["gov_accounts"])} OF INTEREST', ('paid by the Treasury to these funds,',
                 'fiscal year 2026'), hcol=BLUE, size=14)
            for j in range(6):
                u = ((t - L[4]) * 0.55 + j / 6) % 1
                coin(c, lerp(300, 980, u), 270 - 14 * math.sin(math.pi * u), 9, a=k)
        if L[5] <= t < L[6]:      # a fund cashes in: a bond goes back, cash must come from outside
            k = sp(t - L[5] - 0.3, 10) * gone(t, L[6] - 0.1)
            card(c, 640, 188, 470, 100, k, 'WHEN A FUND CASHES IN', ('the Treasury raises that cash', 'from investors outside'),
                 hcol=BLUE, size=14)
            u = clamp((t - L[5] - 1.0) / 1.6)
            if 0 < u < 1:
                certificate(c, lerp(250, 640, u), 300 - 60 * math.sin(math.pi * u), 56, a=k, col=BLUE)
        if t >= L[6]:
            card(c, 640, 188, 460, 100, sp(t - L[6] - 0.3, 10), f'THE PART TO WATCH: {tn(PUB)}',
                 ('held by the public = owed to someone outside',), hcol=INK, size=14)
    hud(c, t, 'self', 0.3)
    rider(c, t, x=86, y=470)
    src(c, t, 'Monthly Treasury Statement Table 6 Schedule D (Nov 30, 2026); Treasury interest expense, FY2026')


def building(c, x, y, s, k, label):
    """A generic columned bank building (no logo, no name on the frieze except the plain label)."""
    if k <= 0.01:
        return
    w, h = 230 * s, 170 * s
    c.poly([(x - w / 2 - 14, y - h), (x + w / 2 + 14, y - h), (x, y - h - 60 * s)], (232, 224, 208), INK, 2.5, a=k)
    c.rrect(x - w / 2 - 14, y - h, x + w / 2 + 14, y - h + 16 * s, 2, (222, 212, 194), INK, 2, a=k)
    for j in range(5):
        cx = x - w / 2 + 22 * s + j * (w - 44 * s) / 4
        c.rrect(cx - 10 * s, y - h + 16 * s, cx + 10 * s, y - 14 * s, 3, (240, 234, 222), (150, 140, 124), 1.5, a=k)
    c.rrect(x - w / 2 - 20, y - 14 * s, x + w / 2 + 20, y, 2, (222, 212, 194), INK, 2, a=k)
    c.text(x, y - h - 22 * s, label, int(17 * s), INK, 900, a=k, family=HEAD, shadow=False)


def certificate(c, x, y, w, a=1.0, col=LEMON):
    h = w * 0.62
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 3, CREAM, mix(col, INK, 0.3), 2, a=a)
    c.rrect(x - w / 2 + 5, y - h / 2 + 5, x + w / 2 - 5, y + h / 2 - 5, 2, None, col, 1.5, a=a)
    c.text(x, y - 2, 'T-BOND', max(7, int(w * 0.16)), mix(col, INK, 0.4), 900, a=a, family=HEAD, shadow=False)


def s_fed(c, x):
    t = x.t
    L = [at(x, i) for i in range(6)]
    bakery(c, t)
    sign(c, t, "THE FED'S SLICE", 0.15, y=96, size=44)
    building(c, 940, 470, 1.15, sp(t - 0.4, 9), 'THE FED')
    bignum(c, 940, 190, f'TREASURIES HELD, {D["fed"]["week_ended"].upper()}', tn(count(t, 0.8, 0, FED, 1.6)), LEMON,
           sp(t - 0.8, 10), 54)
    if t >= L[1]:            # market hand-off: certificates move from investors to the Fed (never from the Treasury)
        k = sp(t - L[1] - 0.2, 10)
        for j in range(3):
            c.rrect(150 + j * 70, 360, 200 + j * 70, 470, 8, mix(PIST, CREAM, 0.15 * j), mix(PIST, INK, 0.4), 2, a=k)
            c.circle(175 + j * 70, 340, 18, mix(PIST, CREAM, 0.15 * j), mix(PIST, INK, 0.4), 2, a=k)
        c.text(245, 500, 'BANKS & INVESTORS', 15, MUTE, 800, a=k, family=LBL, shadow=False)
        for j in range(5):
            u = ((t - L[1] - 0.8) * 0.4 + j / 5) % 1
            if t > L[1] + 0.8:
                certificate(c, lerp(330, 800, u), 380 - 70 * math.sin(math.pi * u), 50, a=k)
        tag(c, 560, 250, 'BOUGHT IN THE MARKET', LEMON, sp(t - L[1] - 1.5, 12) * gone(t, L[2]), 15, fg=INK)
    if t >= L[2]:
        k = sp(t - L[2] - 0.3, 11) * gone(t, L[3] + 0.1)
        tag(c, 500, 230, 'BUYS MORE  ->  RATES PUSHED DOWN', LEMON, k, 15, fg=INK)
        tag(c, 500, 280, 'LETS IT SHRINK  ->  THE OPPOSITE', MUTE, sp(t - L[2] - 2.4, 11) * gone(t, L[3] + 0.1), 15)
    if t >= L[3]:
        k = sp(t - L[3] - 0.3, 10)
        yo = D['fed']['week_avg_change_vs_year_ago']
        card(c, 470, 250, 330, 104, k, f'ABOUT {bn(round(yo, -11))} MORE', ('than a year earlier',), hcol=LEMON, size=15)
    if t >= L[4]:
        for j in range(5):
            u = ((t - L[4]) * 0.5 + j / 5) % 1
            coin(c, lerp(640, 900, u), 300 - 50 * math.sin(math.pi * u), 9, a=sp(t - L[4] - 0.3, 10))
        tag(c, 760, 360, 'INTEREST COMES IN LIKE ANY HOLDER', LEMON, sp(t - L[4] - 0.6, 12) * gone(t, L[5]), 13, fg=INK)
    if t >= L[5]:
        tag(c, 760, 360, 'PROFITS GO BACK TO THE TREASURY', LEMON, sp(t - L[5] - 0.3, 12), 13, fg=INK)
        tag(c, 760, 404, '(ONLY IN YEARS WITH A PROFIT)', MUTE, sp(t - L[5] - 2.6, 12), 12)
    hud(c, t, 'fed', 0.3)
    rider(c, t, x=86, y=470)
    src(c, t, f'Federal Reserve H.4.1, week ended {D["fed"]["week_ended"]} (Wednesday level; change vs a year ago '
              'is the weekly average)')


FOREIGN = ['Japan', 'United Kingdom', 'China, Mainland', 'Belgium', 'Cayman Islands', 'Luxembourg', 'Canada']
FNAME = {'China, Mainland': 'CHINA', 'United Kingdom': 'UNITED KINGDOM', 'Cayman Islands': 'CAYMAN ISLANDS'}


def piebox(c, x0, y, w, h, col, k, label, val):
    if k <= 0.01 or w < 2:
        return
    c.rrect(x0 + 4, y - h / 2 + 5, x0 + w + 4, y + h / 2 + 5, 4, (0, 0, 0, 30), a=k)
    c.rrect(x0, y - h / 2, x0 + w, y + h / 2, 4, mix(col, CREAM, 0.55), mix(col, INK, 0.3), 2, a=k)
    c.rrect(x0, y - h / 2, x0 + w, y - h / 2 + 8, 3, col, a=k)
    c.line([(x0 + w * 0.5 - 14, y - h / 2 + 2), (x0 + w * 0.5 + 14, y - h / 2 + 2)], mix(col, INK, 0.3), 3, a=k)
    c.text(x0 - 12, y + 2, label, 15, INK, 800, 'rm', a=k, family=LBL, shadow=False)
    c.text(x0 + w + 12, y + 2, val, 22, col, 900, 'lm', a=k, family=HEAD, shadow=False)


def s_world(c, x):
    t = x.t
    L = [at(x, i) for i in range(6)]
    bakery(c, t)
    sign(c, t, 'OTHER COUNTRIES', 0.15, y=96, size=44)
    bignum(c, 1080, 250, f'ALL FOREIGN, {D["tic"]["month"]}', tn(count(t, 0.6, 0, FOR, 1.5)), CHERRY, sp(t - 0.6, 10), 50)
    if t < L[1]:                       # the cherry slice alone, turning, until the countries arrive
        pie(c, 560, 360, 190, t, lift={'for': 0.8}, rot=20 * math.sin(t * 0.4), dim={'self', 'fed', 'home'},
            labels={'for': f'{CENTS["for"]}¢'}, a=gone(t, L[1] - 0.3, 0.3))
    scale = 520 / 1200
    show_rest = t >= L[3]
    for j, name in enumerate(FOREIGN):
        now, ago = TIC[name]
        t0 = L[1] + (0.0 if j < 3 else 2.2 + 0.3 * (j - 3))
        if j >= 3 and t < L[3] - 0.2:
            continue
        v = now
        if name == 'China, Mainland':
            v = ago if t < L[2] + 0.6 else lerp(ago, now, sp(t - L[2] - 0.6, 3))
        y = 168 + j * 52
        k = sp(t - (t0 if j < 3 else L[3] + 0.3 * (j - 3)) - 0.3, 11)
        col = CHERRY if j < 3 else mix(CHERRY, CREAM, 0.35)
        piebox(c, 300, y, v * scale * sp(t - t0 - 0.4, 6), 38, col, k, FNAME.get(name, name.upper()),
               f'${v:,.0f}B')
        if name == 'China, Mainland' and t >= L[2] + 0.6:
            kk = sp(t - L[2] - 0.6, 8)
            c.line([(300 + now * scale, y - 22), (300 + ago * scale, y - 22)], CHERRY, 2, a=kk)
            c.rrect(300 + now * scale, y - 19, 300 + ago * scale, y + 19, 4, None, (200, 160, 150), 2, a=kk * 0.8)
            tag(c, 300 + ago * scale + 120, y - 2, f'-${ago - now:,.0f}B IN 12 MONTHS', CHERRY, sp(t - L[2] - 1.8, 12), 13)
    if t >= L[3] + 3.5:
        card(c, 1060, 430, 330, 120, sp(t - L[3] - 3.8, 10) * gone(t, L[4]), 'COUNTED BY CUSTODY',
             ('where bonds are held,', 'not always who owns them'), hcol=CHERRY, size=14)
    if t >= L[4]:
        k = sp(t - L[4] - 0.3, 10) * gone(t, L[5])
        off = TIC['Of Which: Foreign Official'][0] * 1e9
        w = 360
        c.rrect(880, 420, 880 + w, 470, 6, mix(CHERRY, CREAM, 0.45), a=k)
        c.rrect(880, 420, 880 + w * off / FOR * sp(t - L[4] - 0.6, 6), 470, 6, CHERRY, a=k)
        c.text(890, 445, f'GOVERNMENTS {tn(off)}', 13, CREAM, 800, 'lm', a=k, family=LBL, shadow=False)
        c.text(1230, 445, 'PRIVATE', 13, INK, 800, 'rm', a=k, family=LBL, shadow=False)
    if t >= L[5]:
        for j, (lab, v) in enumerate((('CHINA', TIC['China, Mainland'][0] * 1e9), ('JAPAN', TIC['Japan'][0] * 1e9),
                                      ('ALL FOREIGN', FOR))):
            tag(c, 1060, 400 + 46 * j, f'{lab}: {v / TOT * 100:.1f}% OF ALL DEBT', CHERRY, sp(t - L[5] - 0.5 - 1.6 * j, 12), 14)
    hud(c, t, 'for', 0.3)
    rider(c, t, x=86, y=470)
    src(c, t, f'Treasury TIC Table 5, Major Foreign Holders ({D["tic"]["month"]} vs {D["tic"]["year_ago"]})')


HOMEP = [('Other Investors', 'PEOPLE, BUSINESSES, BROKERS', None), ('Mutual Funds', 'FUNDS (INCL. MONEY MARKET)', None),
         ('Depository Institutions', 'BANKS', None), ('State And Local Governments', 'STATES & CITIES', None),
         ('Pension Funds', 'PENSIONS', None), ('Insurance Companies', 'INSURERS', None),
         ('U.S. Savings Bonds', 'SAVINGS BONDS', None)]


def home_vals():
    v = dict(OFS)
    v['Pension Funds'] = OFS['Pension Funds - Private'] + OFS['Pension Funds - State And Local Governments']
    return [(k, lab, v[k]) for k, lab, _ in HOMEP]


def s_home(c, x):
    t = x.t
    L = [at(x, i) for i in range(7)]
    bakery(c, t)
    sign(c, t, 'THE BIGGEST SLICE: AMERICANS', 0.15, y=96, size=44)
    vals = home_vals()
    total = sum(v for _, _, v in vals)
    # which line reveals which piece (spoken order: funds, banks/states/pensions/insurers, savings bonds, other)
    when = {'Mutual Funds': L[1], 'Depository Institutions': L[2], 'State And Local Governments': L[2] + 2.0,
            'Pension Funds': L[2] + 4.0, 'Insurance Companies': L[2] + 7.0, 'U.S. Savings Bonds': L[3],
            'Other Investors': L[4]}
    x0, x1, y0, y1 = 110, 1170, 300, 420
    xx = x0
    k0 = sp(t - 0.4, 9)
    c.rrect(x0 - 14, y1 - 6, x1 + 14, y1 + 20, 6, (190, 190, 198), (130, 130, 140), 2, a=k0)    # tray
    for key, lab, v in vals:
        w = (x1 - x0) * v / total
        lit = t >= when[key]
        kl = sp(t - when[key] - 0.2, 9) if lit else 0
        hold = (key == 'Other Investors' and t < L[5]) or (key == 'Depository Institutions' and L[5] <= t < L[6])
        up = 30 * kl * (1 if t < when[key] + 4.5 or hold else 0.25)
        col = mix(PIST, CREAM, 0.0 if lit else 0.45)
        c.rrect(xx + 2, y0 - up, xx + w - 2, y1 - up, 6, col, mix(PIST, INK, 0.4), 2, a=k0)
        c.rrect(xx + 2, y0 - up, xx + w - 2, y0 - up + 16, 6, CREAM, a=k0)            # frosting
        if w > 70:
            c.text(xx + w / 2, (y0 + y1) / 2 - up + 8, f'${v / 1000:.2f}T' if v >= 1000 else f'${v:,.0f}B', 26 if w > 120 else 18,
                   CREAM, 900, a=k0 * (1 if lit else 0.6), family=HEAD, shadow=False)
        if lit:
            lx = xx + w / 2
            ly = y1 + 52 + (24 if key in ('Insurance Companies',) else 0)
            if key == 'U.S. Savings Bonds':
                tag(c, x1 - 80, 500, f'SAVINGS BONDS ${v:,.0f}B', PIST, kl, 13)
            else:
                c.text(lx, ly, lab, 12 if w > 120 else 10, INK, 800, a=kl, family=LBL, shadow=False)
        xx += w
    bignum(c, 640, 218, f'U.S. INVESTORS, {D["ofs2"]["end_of_month"]} (TREASURY OFS-2)', f'${total / 1000:.2f} TRILLION', PIST,
           sp(t - 0.6, 10), 46)
    if L[5] <= t < L[6]:
        tag(c, 640, 540, 'BANKS HOLD THEM: EASY TO SELL FOR CASH', PIST, sp(t - L[5] - 0.4, 12) * gone(t, L[6] - 0.1), 15)
    if t >= L[6]:
        card(c, 640, 520, 520, 70, sp(t - L[6] - 0.4, 10), None, ('owed to the savings of Americans. Maybe yours.',), size=18)
    hud(c, t, 'home', 0.3)
    src(c, t, f'Treasury Bulletin OFS-2, estimated ownership, {D["ofs2"]["end_of_month"]} (latest quarter with the full split)')


RATES = []


def _rates():
    import csv
    if not RATES:
        for r in csv.DictReader(open(os.path.join(HERE, 'data', 'ep24_avg_interest_rate.csv'))):
            RATES.append((int(r['record_date'][:4]) + (int(r['record_date'][5:7]) - 0.5) / 12,
                          float(r['avg_rate_total_interest_bearing_debt_pct'])))
    return RATES


def register(c, x, y, k, val, t):
    """A cream cash register with a green readout counting up."""
    if k <= 0.01:
        return
    c.rrect(x - 170, y - 40, x + 170, y + 120, 18, (232, 92, 84), (150, 40, 40), 3, a=k)
    c.rrect(x - 140, y - 120, x + 140, y - 40, 10, (250, 238, 220), (150, 40, 40), 3, a=k)
    c.rrect(x - 122, y - 106, x + 122, y - 56, 6, (24, 40, 30), a=k)
    c.text(x + 112, y - 80, f'${val:,.0f}', 30, (120, 240, 150), 900, 'rm', a=k, family=HEAD, shadow=False)
    for i in range(3):
        for j in range(5):
            on = int(t * 4 + i * 2 + j) % 9 == 0
            c.rrect(x - 140 + j * 56, y - 20 + i * 34, x - 96 + j * 56, y + 6 + i * 34, 5,
                    (255, 230, 160) if on else (250, 238, 220), (150, 40, 40), 1.5, a=k)
    c.rrect(x - 180, y + 120, x + 180, y + 140, 4, (150, 40, 40), a=k)


def s_interest(c, x):
    t = x.t
    L = [at(x, i) for i in range(8)]
    bakery(c, t)
    sign(c, t, 'WHAT THE INTEREST COSTS', 0.15, y=96, size=46)
    reg_a = gone(t, L[4] - 0.1)
    meter = max(0.0, t - 0.6) * IPS if t < L[2] + 9 else (L[2] + 8.4) * IPS
    register(c, 330, 380, sp(t - 0.3, 9) * reg_a, meter, t)
    if reg_a > 0:
        c.text(330, 250, 'INTEREST SINCE THIS CHAPTER STARTED', 11, MUTE, 800, a=sp(t - 0.6, 10) * reg_a, family=LBL,
               shadow=False)
    if L[1] <= t < L[4]:
        k = sp(t - L[1] - 0.3, 10) * gone(t, L[4] - 0.1)
        bignum(c, 860, 220, 'INTEREST ON DEBT HELD BY THE PUBLIC, FY2026', tn(IE['2026']['public']), CHERRY, k, 58)
    if L[2] <= t < L[4]:
        rows = [('PER DAY', f'${D["interest_per"]["day"] / 1e9:.1f} BILLION'),
                ('PER HOUR', f'${D["interest_per"]["hour"] / 1e6:,.0f} MILLION'),
                ('PER SECOND', f'${IPS:,.0f}')]
        for j, (a_, b_) in enumerate(rows):
            k = sp(t - L[2] - 0.5 - 2.0 * j, 11) * gone(t, L[3] - 0.1)
            if k > 0.01:
                y = 310 + j * 56
                c.rrect(660, y - 24, 1080, y + 24, 6, CREAM, (214, 196, 168), 1.5, a=k)
                c.text(680, y, a_, 14, MUTE, 800, 'lm', a=k, family=LBL, shadow=False)
                c.text(1066, y + 2, b_, 28, CHERRY, 900, 'rm', a=k, family=HEAD, shadow=False)
        if t >= L[3]:                 # five years earlier
            k = sp(t - L[3] - 0.3, 10) * gone(t, L[4] - 0.1)
            for j, (yr, v) in enumerate((('FY2021', IE['2021']['public']), ('FY2026', IE['2026']['public']))):
                h = 190 * v / IE['2026']['public'] * sp(t - L[3] - 0.5 - j * 0.8, 6)
                bx = 760 + j * 180
                c.rrect(bx - 50, 520 - h, bx + 50, 520, 6, CHERRY if j else mix(CHERRY, CREAM, 0.4), a=k)
                c.text(bx, 506 - h - 14, bn(v), 22, CHERRY, 900, a=k, family=HEAD, shadow=False)
                c.text(bx, 506 - h - 38, yr, 13, MUTE, 800, a=k, family=LBL, shadow=False)
            tag(c, 940, 300, f'{IE["2026"]["public"] / IE["2021"]["public"]:.1f}x BIGGER', CHERRY, sp(t - L[3] - 2.4, 12) * k, 16)
    if L[4] <= t < L[5] + 0.1:        # the rate line
        k = sp(t - L[4] - 0.2, 10) * gone(t, L[5])
        R = _rates()
        box = (170, 170, 1110, 470)
        x0, y0, x1, y1 = box
        c.rrect(x0 - 30, y0 - 30, x1 + 30, y1 + 50, 10, CREAM, (214, 196, 168), 2, a=k)
        for gv in (2, 4, 6):
            gy = lerp(y1, y0, gv / 7)
            c.line([(x0, gy), (x1, gy)], (226, 214, 194), 1, a=k)
            c.text(x0 - 10, gy, f'{gv}%', 12, MUTE, 700, 'rm', a=k, family=LBL, shadow=False)
        for yr in (2001, 2008, 2016, 2022, 2026):
            gx = lerp(x0, x1, (yr - 2001) / 26)
            c.text(gx, y1 + 22, str(yr), 12, MUTE, 700, a=k, family=LBL, shadow=False)
        pts = [(lerp(x0, x1, (a_ - 2001) / 26), lerp(y1, y0, b_ / 7)) for a_, b_ in R]
        n = max(2, int(len(pts) * clamp((t - L[4] - 0.4) / 2.6)))
        c.line(pts[:n], CHERRY, 4, a=k)
        lo = min(range(len(R)), key=lambda i: R[i][1])
        if n > lo:
            c.circle(*pts[lo], 8, BLUE, a=k)
            tag(c, pts[lo][0], pts[lo][1] + 34, f'JAN 2022: {AR["low"][1]:.2f}%', BLUE, sp(t - L[4] - 2.6, 12) * k, 13)
        if n >= len(pts):
            c.circle(*pts[-1], 8, CHERRY, a=k)
            tag(c, pts[-1][0] - 60, pts[-1][1] - 34, f'NOV 2026: {AR["latest"][1]:.2f}%', CHERRY, sp(t - L[4] - 3.6, 12) * k, 13)
        c.text(640, y0 - 12, 'AVERAGE INTEREST RATE ON ALL TREASURY DEBT', 13, MUTE, 800, a=k, family=LBL, shadow=False)
    if t >= L[5]:                     # the twist: coins fan out to holders
        k = sp(t - L[5] - 0.2, 10)
        register(c, 640, 300, k * 0.999, (L[2] + 8.4) * IPS, t)
        dests = [('FUNDS', 200, PIST), ('BANKS', 420, PIST), ('PENSIONS', 860, PIST), ('SAVINGS BONDS', 1080, PIST)]
        for j, (lab, dx, col) in enumerate(dests):
            c.rrect(dx - 70, 470, dx + 70, 512, 8, col, mix(col, INK, 0.4), 2, a=k)
            c.text(dx, 491, lab, 14, CREAM, 800, a=k, family=LBL, shadow=False)
            for q in range(3):
                u = ((t - L[5]) * 0.6 + q / 3 + j * 0.13) % 1
                coin(c, lerp(640, dx, u), lerp(300, 460, u) - 80 * math.sin(math.pi * u), 9, a=k)
        if t >= L[6]:
            card(c, 1030, 220, 330, 110, sp(t - L[6] - 0.3, 10), f'BILLS: {AR["bills_latest"][1]:.1f}%',
                 ('average rate, November 2026', 'flows to fund holders'), hcol=CHERRY, size=14)
        tag(c, 250, 220, "THE BILL IS SOMEONE'S INCOME", CHERRY, sp(t - L[5] - 1.2, 12), 15)
    hud(c, t, None, 0.3)
    rider(c, t, x=86, y=470) if t < L[4] or t >= L[5] else None
    src(c, t, 'Treasury Interest Expense on the Debt Outstanding (FY2021, FY2026); Average Interest Rates on U.S. '
              'Treasury Securities')


def layer_cake(c, x, base, h, w, k, year, val, col):
    if k <= 0.01:
        return
    c.ellipse(x, base + 6, w / 2 + 14, 10, (190, 190, 198), (130, 130, 140), 2, a=k)
    hh = max(4, h)
    c.rrect(x - w / 2, base - hh, x + w / 2, base, 6, col, mix(col, INK, 0.4), 2, a=k)
    for j in range(int(hh // 34)):
        yy = base - 30 - j * 34
        c.line([(x - w / 2 + 4, yy), (x + w / 2 - 4, yy)], CREAM, 4, a=k * 0.9)
    c.rrect(x - w / 2 - 3, base - hh - 10, x + w / 2 + 3, base - hh + 6, 6, CREAM, (214, 196, 168), 1.5, a=k)
    c.rrect(x - 3, base - hh - 40, x + 3, base - hh - 10, 2, (240, 120, 110), a=k)
    c.ellipse(x, base - hh - 46, 5, 8, (255, 200, 90), a=k)
    c.text(x, base - hh - 70, val, 24, INK, 900, a=k, family=HEAD, shadow=False)
    c.text(x, base + 30, year, 18, MUTE, 800, a=k, family=HEAD, shadow=False)


def s_grow(c, x):
    t = x.t
    L = [at(x, i) for i in range(7)]
    bakery(c, t)
    sign(c, t, 'HOW THE PIE GOT THIS BIG', 0.15, y=96, size=44)
    cakes = [('1982', FY['1982'], L[1]), ('2000', FY['2000'], L[2]), ('2008', FY['2008'], L[2] + 2.2),
             ('2016', FY['2016'], L[3]), ('2026', FY['2026'], L[3] + 2.4)]
    hmax = 250
    for j, (yr, v, t0) in enumerate(cakes):
        gx = 200 + j * 205
        gk = sp(t - 0.4 - 0.4 * j, 10) * (1 - sp(t - t0, 10))
        if gk > 0.01:                  # empty cake stands wait on the counter, one per year
            c.ellipse(gx, 476, 74, 10, (190, 190, 198), (130, 130, 140), 2, a=gk)
            c.text(gx, 500, f'FY{yr}', 18, MUTE, 800, a=gk, family=HEAD, shadow=False)
            c.text(gx, 430, '?', 40, (200, 186, 166), 900, a=gk, family=HEAD, shadow=False)
        k = sp(t - t0 - 0.2, 10)
        h = hmax * v / FY['2026'] * sp(t - t0 - 0.4, 5)
        layer_cake(c, 200 + j * 205, 470, h, 120, k, f'FY{yr}', f'${v / 1e12:.2f}T', PIST if yr != '2026' else CHERRY)
    if t >= L[4]:
        for j, (a_, b_) in enumerate(((2, 3), (3, 4))):
            k = sp(t - L[4] - 0.4 - 1.6 * j, 10)
            xa, xb = 200 + a_ * 205, 200 + b_ * 205
            yb = 470 - hmax * FY[('2008', '2016', '2026')[b_ - 2]] / FY['2026'] - 40 + (0 if j else 60)
            c.line([(xa + 20, yb), (xb - 20, yb)], INK, 2, a=k)
            tag(c, (xa + xb) / 2, yb, 'x2', INK, k, 15)
    if L[5] <= t < L[6]:
        jy, jv = D['biggest_fy_jump']
        card(c, 390, 220, 360, 112, sp(t - L[5] - 0.3, 10) * gone(t, L[6] - 0.1), f'FY{jy}: +${jv / 1e12:.2f}T',
             ('the biggest one-year jump', 'since 1790'), hcol=CHERRY, size=14)
    if t >= L[6]:
        yago = D['penny_year_ago']
        g = TOT - yago['total']
        card(c, 390, 220, 360, 112, sp(t - L[6] - 0.3, 10), f'+${g / 1e12:.2f}T IN 12 MONTHS',
             (f'about ${g / 365 / 1e9:.1f} billion a day', f'{yago["date"]} -> {PEN["date"]}'), hcol=CHERRY, size=14)
    hud(c, t, None, 0.3)
    rider(c, t, x=86, y=470)
    src(c, t, 'Treasury Historical Debt Outstanding (fiscal year ends, Sep 30); Debt to the Penny')


def s_scale(c, x):
    t = x.t
    L = [at(x, i) for i in range(5)]
    night = t >= L[3] - 0.3
    if not night:
        bakery(c, t)
        sign(c, t, 'HOW BIG IS $40 TRILLION?', 0.15, y=96, size=46)
        if t < L[1] + 0.3:             # one bill, then ten, fan in while the question is asked
            k0 = gone(t, L[1], 0.3)
            n = 1 + int(9 * sp(t - 2.0, 3))
            for j in range(n):
                bill(c, 640 + (j - (n - 1) / 2) * 46, 330 + 6 * math.sin(t * 2 + j), 150, a=k0 * sp(t - 0.4 - 0.15 * j, 10))
            tag(c, 640, 440, 'ONE NOTE = $100', PIST, sp(t - 1.0, 12) * k0, 15)
        # $1 million briefcase on a scale
        k = sp(t - L[1] - 0.2, 10) if t >= L[1] else 0
        if k > 0.01:
            c.rrect(260, 470, 520, 500, 6, (190, 190, 198), (120, 120, 130), 2, a=k)
            c.rrect(300, 500, 480, 512, 3, (150, 150, 158), a=k)
            for row in range(5):
                for col in range(4):
                    if row * 4 + col < int(20 * sp(t - L[1] - 0.6, 3)):
                        bill(c, 315 + col * 50, 455 - row * 22, 46, a=k)
            c.rrect(560, 400, 720, 460, 8, (24, 40, 30), a=k)
            c.text(640, 430, f'{SC["million_in_100s_kg"]:.0f} kg', 34, (120, 240, 150), 900, a=k, family=HEAD, shadow=False)
            tag(c, 390, 230, f'$1 MILLION = 10,000 BILLS', PIST, sp(t - L[1] - 1.0, 12), 15)
            tag(c, 640, 360, 'ABOUT 22 POUNDS', PIST, sp(t - L[1] - 3.0, 12), 13)
        if t >= L[2]:
            k = sp(t - L[2] - 0.2, 10)
            bignum(c, 980, 250, 'THE WHOLE DEBT IN $100 BILLS', f'{SC["notes_100"] / 1e9:.0f} BILLION BILLS', CHERRY, k, 44)
            bignum(c, 980, 380, 'WEIGHT (ABOUT 1 GRAM EACH)', f'{SC["tonnes"] / 1000:,.0f},000 TONNES', CHERRY,
                   sp(t - L[2] - 2.5, 10), 44)
        rider(c, t, x=86, y=470)
        src(c, t, 'Note size and weight: uscurrency.gov (6.14 x 2.61 in), BEP FAQ (about 1 gram)')
        return
    # night sky: the ribbon to the Moon
    c.rrect(0, 0, 1280, 720, 0, NIGHT[0])
    c.rrect(0, 360, 1280, 720, 0, NIGHT[1], a=0.6)
    for j in range(60):
        sx_, sy_ = (j * 211) % 1280, (j * 97) % 560
        tw = 0.5 + 0.5 * math.sin(t * 2 + j)
        c.circle(sx_, sy_, 1.6, (255, 255, 255, int(120 + 100 * tw)))
    k = sp(t - L[3] + 0.1, 8)
    c.circle(170, 380, 80, (60, 120, 200), (30, 60, 120), 3, a=k)
    c.poly([(130, 340), (180, 330), (200, 370), (150, 400)], (90, 160, 100), a=k)
    c.circle(1110, 220, 42, (226, 226, 214), (160, 160, 150), 2, a=k)
    for q in range(5):
        c.circle(1100 + (q * 13) % 30 - 10, 210 + (q * 17) % 26 - 8, 5, (196, 196, 186), a=k)
    u = clamp((t - L[3] - 0.3) / 3.0)
    n = 40
    pts = []
    for i in range(int(n * u) + 1):
        f = i / n
        pts.append((lerp(240, 1060, f), lerp(360, 240, f) - 70 * math.sin(math.pi * f)))
    if len(pts) > 1:
        c.line(pts, BILLG, 10, a=k)
        c.line(pts, BILLG_D, 2, a=k)
    trips = SC['moon_trips']
    shown = count(t, L[3] + 2.6, 1, trips, 2.4)
    c.text(640, 120, f'{SC["ribbon_miles"] / 1e6:.1f} MILLION MILES OF $100 BILLS', 30, CREAM, 900, a=k, family=HEAD,
           shadow=False)
    c.text(640, 470, f'EARTH TO MOON  x{shown:.0f}', 58, (255, 214, 120), 900, a=sp(t - L[3] - 2.6, 10), family=HEAD,
           shadow=False)
    c.text(640, 520, f'(about {trips / 2:.0f} round trips)', 18, (220, 220, 230), 700, a=sp(t - L[3] - 5.2, 10), family=LBL,
           shadow=False)
    src(c, t, 'Bills laid end to end, 6.14 in each; Moon 238,855 miles on average (NASA)', col=(200, 200, 214))


def s_count(c, x):
    t = x.t
    L = [at(x, i) for i in range(5)]
    bakery(c, t)
    sign(c, t, 'COUNT IT: $1 EVERY SECOND', 0.15, y=96, size=44, t1=L[2] - 0.2)
    if t < L[2]:
        # a clock face whose hand spins faster and faster, years counter beside it
        k = sp(t - 0.3, 10)
        cx_, cy_ = 360, 330
        c.circle(cx_, cy_, 130, CREAM, INK, 5, a=k)
        for j in range(12):
            a_ = math.radians(j * 30)
            c.line([(cx_ + 112 * math.cos(a_), cy_ + 112 * math.sin(a_)), (cx_ + 124 * math.cos(a_), cy_ + 124 * math.sin(a_))],
                   INK, 3, a=k)
        spin = (t ** 2) * 0.8
        c.line([(cx_, cy_), (cx_ + 100 * math.cos(spin), cy_ + 100 * math.sin(spin))], CHERRY, 5, a=k)
        c.circle(cx_, cy_, 8, INK, a=k)
        if t >= L[1]:
            bignum(c, 860, 250, '$1 TRILLION', f'{count(t, L[1] + 0.3, 0, SC["trillion_count_years"], 1.8):,.0f} YEARS',
                   BLUE, sp(t - L[1] - 0.2, 10), 52)
            bignum(c, 860, 420, 'THE WHOLE DEBT', f'{count(t, L[1] + 3.6, 0, SC["count_years_1_per_sec"] / 1e6, 1.8):.2f} MILLION YEARS',
                   CHERRY, sp(t - L[1] - 3.5, 10), 52)
    else:
        sign(c, t, 'YOUR SHARE, IF IT WERE SPLIT EVENLY', L[2], y=96, size=40)
        k = sp(t - L[2] - 0.2, 10)
        for j in range(60):               # crowd of tiny people
            px_, py_ = 140 + (j % 15) * 30, 250 + (j // 15) * 46
            c.circle(px_, py_, 8, mix(PIST, CREAM, (j % 3) * 0.2), a=k)
            c.rrect(px_ - 9, py_ + 10, px_ + 9, py_ + 30, 6, mix(PIST, CREAM, (j % 3) * 0.2), a=k)
        c.text(350, 470, f'{POP / 1e6:.0f} MILLION PEOPLE (CENSUS, JULY 2026)', 14, MUTE, 800, a=k, family=LBL, shadow=False)
        bignum(c, 880, 240, 'DEBT PER PERSON', f'${count(t, L[2] + 0.8, 0, PP["debt"], 1.4):,.0f}', CHERRY,
               sp(t - L[2] - 0.6, 10), 64)
        nb = int(min(PP['notes_100'], 1200) * sp(t - L[2] - 2.6, 3) / 60)
        for j in range(nb):
            bill(c, 880, 480 - j * 6, 120, a=1)
        if t > L[2] + 2.6:
            c.text(1040, 470, f'{PP["notes_100"]:,.0f} BILLS', 22, BILLG_D, 900, 'lm', a=sp(t - L[2] - 3.0, 10), family=HEAD,
                   shadow=False)
        if t >= L[3]:
            card(c, 880, 230, 440, 120, sp(t - L[3] - 0.3, 10), 'NO BILL IN YOUR MAILBOX',
                 ('old bonds are paid with new ones;', 'the interest is the yearly cost'), hcol=BLUE, size=15)
    rider(c, t, x=86, y=470)
    src(c, t, f'Census Vintage 2026 population ({POP:,}); Debt to the Penny {PEN["date"]}')


def ticket(c, x, y, w, h, k, num, head, sub, col, lit):
    if k <= 0.01:
        return
    yy = y - 14 * (1 - k)
    c.line([(x, 140), (x, yy - h / 2)], (150, 150, 158), 2, a=k)
    c.rrect(x - w / 2 + 4, yy - h / 2 + 5, x + w / 2 + 4, yy + h / 2 + 5, 4, (0, 0, 0, 30), a=k)
    c.rrect(x - w / 2, yy - h / 2, x + w / 2, yy + h / 2, 4, CREAM if lit else (240, 232, 218), (214, 196, 168), 2, a=k)
    c.rrect(x - w / 2, yy - h / 2, x + w / 2, yy - h / 2 + 40, 4, col if lit else mix(col, CREAM, 0.5), a=k)
    c.text(x, yy - h / 2 + 21, f'#{num}', 24, CREAM, 900, a=k, family=HEAD, shadow=False)
    for j, line in enumerate(head):
        c.text(x, yy - h / 2 + 72 + j * 28, line, 22, INK, 900, a=k * (1 if lit else 0.6), family=HEAD, shadow=False)
    for j, line in enumerate(sub):
        c.text(x, yy + h / 2 - 64 + j * 20, line, 12, MUTE, 700, a=k * (1 if lit else 0.6), family=LBL, shadow=False)


def s_you(c, x):
    t = x.t
    L = [at(x, i) for i in range(7)]
    bakery(c, t)
    sign(c, t, 'SO, WHERE DOES THAT LEAVE YOU?', 0.15, y=96, size=44)
    c.rrect(80, 132, 1200, 142, 4, (180, 180, 188), (120, 120, 130), 1.5, a=sp(t - 0.3, 10))
    tix = [(L[1], ('YOU MAY BE', 'A LENDER'), ('funds, pensions,', 'savings bonds'), PIST),
           (L[2], ('RATES START', 'HERE'), ('mortgages, car loans,', 'savings accounts'), LEMON),
           (L[3], ('DEBT UP AND', 'RATES UP'), ('both rose in the', 'last five years'), CHERRY),
           (L[5], ('SLICES SHIFT', 'SLOWLY'), ('China down, Fed up,', 'Americans biggest'), BLUE)]
    for j, (t0, head, sub, col) in enumerate(tix):
        k = sp(t - (0.6 + 0.3 * j) if j == 0 else t - 0.6 - 0.3 * j, 10)
        lit = t0 <= t < (tix[j + 1][0] if j + 1 < len(tix) else 1e9)
        ticket(c, 220 + j * 280, 330 + (6 * math.sin(t * 2.4) - 10 if lit else 0), 230, 300, k, j + 1, head, sub, col, lit)
    if L[4] <= t < L[5]:
        tag(c, 640, 540, 'A QUESTION FOR VOTERS, NOT THIS CHANNEL', INK, sp(t - L[4] - 0.3, 12), 15)
    if t >= L[6]:
        tag(c, 640, 540, 'NO ADVICE. JUST HOW IT WORKS.', INK, sp(t - L[6] - 0.3, 12), 15)
    hud(c, t, None, 0.3)
    src(c, t, f'Interest: FY2021 {bn(IE["2021"]["public"])} -> FY2026 {bn(IE["2026"]["public"])}; avg rate Nov 2021 '
              f'{AR["nov2021"][1]:.2f}% -> Nov 2026 {AR["latest"][1]:.2f}%')


def s_recap(c, x):
    t = x.t
    L = [at(x, i) for i in range(3)]
    bakery(c, t)
    rot = 10 * math.sin(t * 0.3)
    labels = {k: f'{CENTS[k]}¢' for k, _, _ in SLICES}
    lift = {k: 0.5 * sp(t - 1.0 - 2.0 * j, 8) * gone(t, 3.0 + 2.0 * j, 0.6) for j, (k, _, _) in enumerate(SLICES)}
    pie(c, 360, 320, 170, t, lift=lift, rot=rot, labels=labels)
    rows = [(0.4, 'TOTAL', tn(TOT), INK), (1.0, 'OWED TO ITSELF', f'{CENTS["self"]}¢ per $1', BLUE),
            (3.0, 'THE FED', f'{CENTS["fed"]}¢ per $1', LEMON), (5.0, 'OTHER COUNTRIES', f'{CENTS["for"]}¢ (China under 2¢)', CHERRY),
            (7.0, 'AMERICANS', f'{CENTS["home"]}¢ per $1', PIST), (10.5, 'INTEREST, FY2026', f'{tn(IE["2026"]["public"])}', CHERRY)]
    for j, (t0, a_, b_, col) in enumerate(rows):
        k = sp(t - t0, 11) * gone(t, L[1] - 0.1)
        if k > 0.01:
            y = 150 + j * 56
            c.rrect(640, y - 23, 1230, y + 23, 8, CREAM, (214, 196, 168), 2, a=k)
            c.rrect(640, y - 23, 652, y + 23, 4, col, a=k)
            c.text(664, y, a_, 14, MUTE, 800, 'lm', a=k, family=LBL, shadow=False)
            c.text(1216, y + 2, b_, 26, col, 900, 'rm', a=k, family=HEAD, shadow=False)
    if t >= L[1]:
        card(c, 930, 300, 520, 170, sp(t - L[1] - 0.2, 10), 'YOUR TURN',
             ('Which slice did you think', 'was the biggest?', 'Tell me in the comments.'), hcol=RED, size=19)
    if t >= L[2]:
        tag(c, 930, 470, 'SUBSCRIBE  ·  EDUCATION ONLY, NOT ADVICE', RED, sp(t - L[2] - 0.3, 12), 15)
    rider(c, t, x=86, y=470, mood='happy', look=(0.8, -0.2))


# ------------------------------------------------------------ the script --
T40 = M('$40 trillion', '40', 'trillion')
T4086 = M('$40.86 trillion', '40.86', 'trillion')
T778 = M('$7.78 trillion', '7.78', 'trillion')
T3308 = M('$33.08 trillion', '33.08', 'trillion')
T461 = M('$4.61 trillion', '4.61', 'trillion')
T933 = M('$9.33 trillion', '9.33', 'trillion')
T191 = M('$19.1 trillion', '19.1', 'trillion')
T107 = M('$1.07 trillion', '1.07', 'trillion')

SCENES = [
    dict(gap=0.45, draw=s_hook, bg=WALL, chapter='Who America owes', lines=[
        f"!America owes {T40}. Mostly to Americans.",
        "Not to China. China holds less than two cents of every dollar. The biggest slice belongs to funds, banks, "
        "pensions, and people.",
        "By the end, you'll know who holds every slice, what the interest costs each day, and what it means for your "
        "money.",
        "Every number comes from the Treasury's own tables. No politics, no forecasts.",
    ], punch=lambda L: [L[1] + 0.3],
        sfx=lambda L: [(0.2, 'hit'), (1.4, 'pop'), (2.1, 'pop'), (2.8, 'pop'), (3.5, 'pop'), (L[1] + 0.5, 'whoosh'),
                       (L[1] + 4.3, 'pop'), (L[1] + 4.9, 'pop'), (L[2] + 0.5, 'pop'), (L[2] + 2.0, 'pop'),
                       (L[2] + 3.5, 'pop'), (L[3] + 0.3, 'ding')]),
    dict(gap=0.5, draw=s_cut, bg=WALL, chapter='Cutting the $40 trillion pie', lines=[
        f"Here's the whole pie: {T4086}, as of December 18th, from the Treasury's daily report called Debt to the "
        "Penny.",
        f"The first cut is the strangest one. {T778}, about 19 cents of every dollar, is money the government owes to "
        "itself.",
        f"The other {T3308} is called debt held by the public. That's anyone outside the government who owns a "
        "Treasury bill, note, or bond.",
        f"From that part, cut out the Federal Reserve. It holds {T461}, about 11 cents of every dollar.",
        f"Next, other countries: {T933}, about 23 cents. Japan, the United Kingdom, China, and many more.",
        f"And what's left is the biggest slice by far: about {T191}, close to 47 cents of every dollar, owed to "
        "investors right here at home.",
        "So picture the debt as one dollar: 19 cents owed to itself, 11 to the Fed, 23 abroad, and 47 to Americans.",
        "If that already surprised you, subscribe. Now let's open each slice, starting with the strangest one.",
    ], punch=lambda L: [L[5] + 0.5],
        sfx=lambda L: [(0.4, 'whoosh'), (L[1] + 0.6, 'pop'), (L[2] + 0.4, 'pop'), (L[3] + 0.5, 'pop'),
                       (L[4] + 0.5, 'pop'), (L[5] + 0.5, 'hit'), (L[6] + 0.8, 'pop'), (L[6] + 1.7, 'pop'),
                       (L[6] + 2.6, 'pop'), (L[6] + 3.5, 'pop'), (L[7] + 0.3, 'ding')]),
    dict(gap=0.5, draw=s_self, bg=WALL2, chapter='The slice it owes itself', lines=[
        "How can a government owe money to itself? Picture a family with two jars. One is for retirement. One is for "
        "this month's bills.",
        "When the retirement jar has extra cash, it lends it to the bills jar and gets a written promise back. For the "
        "government, that promise is a special Treasury bond, and it earns interest.",
        f"The biggest jars belong to Social Security. Its two trust funds held "
        f"{M('$2.38 trillion', '2.38', 'trillion')} at the end of November.",
        f"The military retirement fund held {M('$2.19 trillion', '2.19', 'trillion')}. The fund for retired federal "
        f"civilian workers held {M('$1.18 trillion', '1.18', 'trillion')}. A Medicare fund, deposit insurance, and "
        "dozens of smaller funds hold the rest.",
        f"In fiscal year 2026, the Treasury paid these funds {M('$292 billion', '292', 'billion')} in interest. That's "
        "real money, but it moves from one government pocket to another.",
        "Social Security's jar is the one most people know. When a program like that pays out more than it collects, "
        "it cashes in some of its bonds, and the Treasury has to raise that cash from someone outside.",
        "That's why the public part is the one to watch. It's money owed to someone outside.",
    ], punch=lambda L: [L[2] + 0.5],
        sfx=lambda L: [(0.4, 'whoosh'), (0.7, 'pop'), (L[1] + 0.8, 'whoosh'), (L[1] + 2.8, 'pop'), (L[2] + 0.4, 'pop'),
                       (L[3] + 0.4, 'pop'), (L[3] + 3.3, 'pop'), (L[3] + 6.3, 'pop'), (L[4] + 0.4, 'ding'),
                       (L[5] + 0.4, 'pop'), (L[5] + 1.2, 'whoosh'), (L[6] + 0.4, 'pop')]),
    dict(gap=0.5, draw=s_fed, bg=WALL, chapter="The Fed's slice", lines=[
        f"The next slice belongs to the Federal Reserve, America's central bank. On December 16th, it held {T461} of "
        "Treasury securities.",
        "The Fed doesn't hand the government a loan across a desk. It buys Treasuries mostly from banks and investors, "
        "in the open market.",
        "It buys more when it wants to push interest rates down, and it lets its pile shrink when it wants the opposite.",
        f"Right now its pile is growing again: about {M('$400 billion', '400', 'billion')} more than a year earlier.",
        "And when the Treasury pays interest on those bonds, the Fed collects it, like any other holder.",
        "There's a loop here, too. When the Fed makes a profit, the law sends it back to the Treasury. In years when "
        "it doesn't, nothing goes back.",
    ], punch=lambda L: [L[3] + 0.5],
        sfx=lambda L: [(0.4, 'whoosh'), (0.9, 'pop'), (L[1] + 0.4, 'whoosh'), (L[1] + 1.6, 'pop'), (L[2] + 0.4, 'pop'),
                       (L[2] + 2.6, 'pop'), (L[3] + 0.4, 'ding'), (L[4] + 0.6, 'pop'),
                       (L[5] + 0.4, 'pop')]),
    dict(gap=0.5, draw=s_world, bg=WALL2, chapter='Other countries (Japan, UK, China)', lines=[
        f"Now the slice most people ask about: other countries. Together, foreign investors held {T933} in October, "
        "the latest month in the Treasury's count.",
        f"Japan is the biggest, at {M('$1.09 trillion', '1.09', 'trillion')}. The United Kingdom is second, at "
        f"{M('$945 billion', '945', 'billion')}. China is third, at {M('$559 billion', '559', 'billion')}.",
        f"And China's pile is shrinking. A year earlier, it held {M('$688 billion', '688', 'billion')}. That's "
        f"{M('$129 billion', '129', 'billion')} less in twelve months.",
        "Some names on the list look odd, like Belgium, the Cayman Islands, and Luxembourg. The Treasury's own note "
        "explains it: bonds are counted where they are held, not always where the real owner lives.",
        f"About {M('$3.70 trillion', '3.70', 'trillion')} of the foreign total belongs to governments and central "
        "banks. The rest belongs to private investors abroad.",
        "So China holds about 1.4% of the whole debt. Japan, about 2.7%. All foreign investors together, less than a "
        "quarter.",
    ], punch=lambda L: [L[2] + 0.6],
        sfx=lambda L: [(0.4, 'whoosh'), (0.7, 'pop'), (L[1] + 0.4, 'pop'), (L[1] + 2.2, 'pop'), (L[1] + 4.2, 'pop'),
                       (L[2] + 0.6, 'down'), (L[3] + 0.4, 'pop'), (L[3] + 3.8, 'pop'), (L[4] + 0.4, 'pop'),
                       (L[5] + 0.5, 'ding'), (L[5] + 2.1, 'pop'), (L[5] + 3.7, 'pop')]),
    dict(gap=0.5, draw=s_home, bg=WALL, chapter='The biggest slice: Americans', lines=[
        "Which brings us to the biggest slice: Americans. The Treasury's quarterly ownership table splits it up, and "
        "the latest full split is for June 2026.",
        f"Mutual funds, including money market funds, held {M('$5.02 trillion', '5.02', 'trillion')}. That's the kind "
        "of fund that can sit inside a 401(k) or a brokerage cash account.",
        f"Banks held {M('$2.17 trillion', '2.17', 'trillion')}. States and cities held "
        f"{M('$1.74 trillion', '1.74', 'trillion')}. Pension funds, private and public, held "
        f"{M('$1.15 trillion', '1.15', 'trillion')}. Insurance companies held {M('$609 billion', '609', 'billion')}.",
        f"Savings bonds, the kind some grandparents still give as birthday gifts, add {M('$148 billion', '148', 'billion')}.",
        f"And the largest group is simply labeled other investors: {M('$7.05 trillion', '7.05', 'trillion')}. That's "
        "individual people, businesses, brokers, and others.",
        "If you keep money at a bank, part of what stands behind your deposit can be Treasuries too. Banks like them "
        "because they're easy to sell when you want your cash back.",
        "So when someone asks who America owes, a fair answer is: a lot of it is owed to the savings of Americans. "
        "Maybe even yours.",
    ], punch=lambda L: [L[4] + 0.5],
        sfx=lambda L: [(0.4, 'whoosh'), (L[1] + 0.3, 'pop'), (L[2] + 0.3, 'pop'), (L[2] + 2.3, 'pop'),
                       (L[2] + 4.3, 'pop'), (L[2] + 7.3, 'pop'), (L[3] + 0.3, 'pop'), (L[4] + 0.3, 'hit'),
                       (L[5] + 0.5, 'pop'), (L[6] + 0.5, 'ding')]),
    dict(gap=0.5, draw=s_interest, bg=WALL2, chapter='What the interest costs', lines=[
        "!Here's the part almost nobody sees. Owing money costs money. So how much interest does the Treasury pay?",
        f"In fiscal year 2026, which ended in September, interest on the debt held by the public came to {T107}.",
        f"That's about {M('$2.9 billion', '2.9', 'billion')} a day. About {M('$122 million', '122', 'million')} an "
        "hour. Roughly $34,000 every second, while you watch this.",
        f"Five years earlier, in fiscal 2021, the same bill was {M('$389 billion', '389', 'billion')}. It's now about "
        "2.7 times bigger.",
        "The debt grew, but the rate changed even more. In January 2022, the average interest rate on all Treasury "
        "debt was 1.56%. In November 2026, it was 3.63%.",
        "And here's the twist. Every dollar of that interest lands somewhere: in a fund, a bank, a pension, a savings "
        "bond. For anyone who holds a Treasury, directly or inside a fund, the government's bill is part of their "
        "income.",
        "Treasury bills, the shortest kind, carried an average rate of 4.1% in November. When a money market fund holds "
        "those bills, that interest flows through to the people in the fund.",
    ], punch=lambda L: [L[2] + 0.5, L[5] + 0.5],
        sfx=lambda L: [(0.3, 'riser'), (0.6, 'tick'), (L[1] + 0.4, 'hit'), (L[2] + 0.6, 'pop'), (L[2] + 2.6, 'pop'),
                       (L[2] + 4.6, 'pop'), (L[3] + 0.4, 'pop'), (L[3] + 2.8, 'ding'), (L[4] + 0.3, 'whoosh'),
                       (L[4] + 2.8, 'pop'), (L[4] + 3.8, 'pop'), (L[5] + 0.3, 'hit'), (L[6] + 0.4, 'pop')]),
    dict(gap=0.5, draw=s_grow, bg=WALL, chapter='How it got to $40 trillion', lines=[
        "So how did the pie get this big? Let's stack it up, one fiscal year at a time.",
        f"The debt first passed {M('$1 trillion', '1', 'trillion')} in fiscal 1982.",
        f"By 2000, it was {M('$5.67 trillion', '5.67', 'trillion')}. By 2008, {M('$10.02 trillion', '10.02', 'trillion')}.",
        f"By 2016, {M('$19.57 trillion', '19.57', 'trillion')}. And by the end of fiscal 2026, "
        f"{M('$40.17 trillion', '40.17', 'trillion')}.",
        "From 2008 to 2016, it roughly doubled. From 2016 to 2026, it doubled again.",
        f"The biggest single jump on this chart was fiscal 2020, the pandemic year: {M('$4.23 trillion', '4.23', 'trillion')} "
        "in twelve months.",
        f"In the last twelve months alone, it grew by {M('$2.48 trillion', '2.48', 'trillion')}. That's about "
        f"{M('$6.8 billion', '6.8', 'billion')} a day.",
    ], punch=lambda L: [L[3] + 2.6],
        sfx=lambda L: [(0.4, 'whoosh'), (L[1] + 0.3, 'pop'), (L[2] + 0.3, 'pop'), (L[2] + 2.5, 'pop'),
                       (L[3] + 0.3, 'pop'), (L[3] + 2.7, 'hit'), (L[4] + 0.5, 'pop'), (L[4] + 2.1, 'pop'),
                       (L[5] + 0.4, 'hit'), (L[6] + 0.4, 'ding')]),
    dict(gap=0.5, draw=s_scale, bg=WALL2, chapter='How big is $40 trillion, really?', lines=[
        f"Numbers this big stop meaning anything. So let's make it physical, with {{$100 bills|hundred-dollar bills}}.",
        f"A {{$100 bill|hundred-dollar bill}} weighs about one gram. So {M('$1 million', '1', 'million')} in hundreds "
        "is ten thousand bills, about ten kilograms. You could carry that.",
        "The whole debt would be 409 billion of those bills. That's roughly 409,000 metric tons of paper money.",
        "Now lay those bills end to end. The ribbon would run about 39.6 million miles. That's enough to reach the "
        "Moon 166 times.",
    ], punch=lambda L: [L[3] + 2.8],
        sfx=lambda L: [(0.4, 'whoosh'), (L[1] + 0.3, 'pop'), (L[1] + 1.5, 'tick'), (L[1] + 3.2, 'ding'),
                       (L[2] + 0.3, 'pop'), (L[2] + 2.8, 'pop'), (L[3] - 0.2, 'whoosh'), (L[3] + 2.8, 'riser'),
                       (L[3] + 5.0, 'hit')]),
    dict(gap=0.5, draw=s_count, bg=WALL, chapter='Count it, split it', lines=[
        "Or count it, one dollar every second, day and night, with no breaks.",
        f"Just {M('$1 trillion', '1', 'trillion')} would take about 31,700 years. The whole debt would take about 1.3 "
        "million years.",
        "Split evenly across 342 million Americans, it's about $119,000 per person. In hundreds, that's a stack of "
        "about 1,200 bills each.",
        "But nobody gets that bill in the mail. The Treasury pays old bonds with money from new ones, and keeps paying "
        "interest. So the yearly interest bill is the part that costs real money each year.",
    ], punch=lambda L: [L[2] + 1.0],
        sfx=lambda L: [(0.4, 'tick'), (1.4, 'tick'), (L[1] + 0.3, 'pop'), (L[1] + 3.6, 'hit'), (L[2] + 0.3, 'whoosh'),
                       (L[2] + 1.0, 'pop'), (L[2] + 2.8, 'pop'), (L[3] + 0.4, 'ding')]),
    dict(gap=0.5, draw=s_you, bg=WALL2, chapter='Where this leaves your money', lines=[
        "So what does all this mean for your money? Four quiet points, and no advice.",
        f"One. If you have a money market fund, a bond fund, a pension, or a savings bond, you may already be one of "
        f"America's lenders. Some of that {T107} in interest may be flowing to you.",
        "Two. Treasury rates are a starting point for many other rates. When lenders price mortgages, car loans, and "
        "savings accounts, Treasury yields are part of what they look at.",
        "Three. Interest is a bill that grows when either the debt or the rate goes up. In the last five years, both "
        "did.",
        "What to do about that is a question for voters and Congress. This channel stays out of politics.",
        "Four. Who holds the debt changes slowly. This year, China's slice got smaller, the Fed's got bigger, and "
        "Americans still hold the biggest slice of all.",
        "None of this says what to do with your money. It just shows how the machine works.",
    ], punch=lambda L: [L[1] + 0.4],
        sfx=lambda L: [(0.4, 'whoosh'), (0.7, 'pop'), (L[1] + 0.3, 'pop'), (L[2] + 0.3, 'pop'), (L[3] + 0.3, 'pop'),
                       (L[4] + 0.4, 'tick'), (L[5] + 0.3, 'pop'), (L[6] + 0.4, 'ding')]),
    dict(gap=0.5, draw=s_recap, bg=WALL, chapter='Recap', tail=1.4, lines=[
        f"Quick recap. America owes {T4086}. About 19 cents of each dollar it owes to itself, 11 cents to the Fed, 23 "
        f"cents to other countries, and 47 cents to investors at home. China holds less than two cents. And the "
        f"interest on the public part was {T107} last year.",
        "!Your turn. Before this video, which slice did you think was the biggest? Tell me in the comments.",
        "If the pie makes more sense now than it did ten minutes ago, hit subscribe. Calm money math, every day. "
        "This is education only, not financial advice.",
    ], punch=lambda L: [L[1] + 0.3],
        sfx=lambda L: [(0.4, 'pop'), (1.0, 'pop'), (3.0, 'pop'), (5.0, 'pop'), (7.0, 'pop'), (10.5, 'ding'),
                       (L[1] + 0.2, 'hit'), (L[2] + 0.3, 'ding')]),
]


def check_numbers():
    script = ' '.join(l for sc in SCENES for l in sc['lines'])
    import re
    spoken = re.sub(r'\{([^}|]*)\|[^}]*\}', r'\1', script)          # what is shown in captions
    words = len(spoken.split())
    assert D['fetched'] == '2026-12-22'
    assert PEN['date'] >= '2026-12-18', PEN
    assert f'{TOT / 1e12:.2f}' == '40.86' and f'{SELF / 1e12:.2f}' == '7.78' and f'{PUB / 1e12:.2f}' == '33.08'
    assert abs(SELF + PUB - TOT) < 1
    assert f'{FED / 1e12:.2f}' == '4.61' and D['fed']['week_ended'] == 'Dec 16, 2026'
    assert round(D['fed']['week_avg_change_vs_year_ago'], -11) == 4e11
    assert D['tic']['month'] == '2026-10' and D['tic']['year_ago'] == '2025-10'
    assert f'{FOR / 1e12:.2f}' == '9.33' and f'{HOME / 1e12:.1f}' == '19.1'
    assert CENTS == {'self': 19, 'fed': 11, 'for': 23, 'home': 47} and sum(CENTS.values()) == 100
    jp, uk, cn = TIC['Japan'], TIC['United Kingdom'], TIC['China, Mainland']
    assert (jp[0], uk[0], cn[0], cn[1]) == (1094.0, 944.9, 558.7, 687.7)
    assert sorted(TIC, key=lambda k: -TIC[k][0] if k not in ('Grand Total', 'All Other') and not k.startswith('Of Which')
                  else 0)[:3] == ['Japan', 'United Kingdom', 'China, Mainland']
    assert f'{cn[1] - cn[0]:.0f}' == '129' and round(cn[1]) == 688 and round(cn[0]) == 559 and round(uk[0]) == 945
    assert f'{cn[0] * 1e9 / TOT * 100:.1f}' == '1.4' and cn[0] * 1e9 / TOT < 0.02
    assert f'{jp[0] * 1e9 / TOT * 100:.1f}' == '2.7' and FOR / TOT < 0.25
    assert f"{TIC['Of Which: Foreign Official'][0] / 1000:.2f}" == '3.70'
    for c_ in ('Belgium', 'Cayman Islands', 'Luxembourg'):
        assert TIC[c_][0] > 400
    assert f"{(TF['oasi'] + TF['di']) / 1e12:.2f}" == '2.38' and f"{TF['military'] / 1e12:.2f}" == '2.19'
    assert f"{TF['civil_service'] / 1e12:.2f}" == '1.18'
    assert f"{IE['2026']['gov_accounts'] / 1e9:.0f}" == '292'
    assert D['ofs2']['end_of_month'] == '2026-06-30'
    hv = dict((k, v) for k, _, v in home_vals())
    assert (f"{hv['Mutual Funds'] / 1000:.2f}", f"{hv['Depository Institutions'] / 1000:.2f}",
            f"{hv['State And Local Governments'] / 1000:.2f}", f"{hv['Pension Funds'] / 1000:.2f}",
            f"{hv['Insurance Companies']:.0f}", f"{hv['U.S. Savings Bonds']:.0f}", f"{hv['Other Investors'] / 1000:.2f}") == \
        ('5.02', '2.17', '1.74', '1.15', '609', '148', '7.05')
    assert max(hv, key=hv.get) == 'Other Investors'
    assert f"{IE['2026']['public'] / 1e12:.2f}" == '1.07' and f"{IE['2021']['public'] / 1e9:.0f}" == '389'
    assert f"{IE['2026']['public'] / IE['2021']['public']:.1f}" == '2.7'
    assert f"{D['interest_per']['day'] / 1e9:.1f}" == '2.9' and f"{D['interest_per']['hour'] / 1e6:.0f}" == '122'
    assert round(IPS, -3) == 34000
    assert AR['low'][0] == '2022-01-31' and f"{AR['low'][1]:.2f}" == '1.56' and AR['latest'][0] == '2026-11-30'
    assert f"{AR['latest'][1]:.2f}" == '3.63' and f"{AR['bills_latest'][1]:.1f}" == '4.1'
    assert AR['nov2021'][1] < AR['latest'][1] and FY['2026'] > D['fy_debt']['2020']
    assert D['first_trillion_fy'] == 1982
    assert [f'{FY[y] / 1e12:.2f}' for y in ('2000', '2008', '2016', '2026')] == ['5.67', '10.02', '19.57', '40.17']
    assert 1.9 < FY['2016'] / FY['2008'] < 2.0 and 2.0 < FY['2026'] / FY['2016'] < 2.1
    assert D['biggest_fy_jump'][0] == 2020 and f"{D['biggest_fy_jump'][1] / 1e12:.2f}" == '4.23'
    g = TOT - D['penny_year_ago']['total']
    assert D['penny_year_ago']['date'] == '2025-12-18' and f'{g / 1e12:.2f}' == '2.48' and f'{g / 365 / 1e9:.1f}' == '6.8'
    assert SC['million_in_100s_kg'] == 10 and f"{SC['notes_100'] / 1e9:.0f}" == '409'
    assert round(SC['tonnes'], -3) == 409000 and f"{SC['ribbon_miles'] / 1e6:.1f}" == '39.6'
    assert round(SC['moon_trips']) == 166 and round(SC['trillion_count_years'], -2) == 31700
    assert f"{SC['count_years_1_per_sec'] / 1e6:.1f}" == '1.3'
    assert D['population']['vintage'] == 2026 and round(POP / 1e6) == 342
    assert round(PP['debt'], -3) == 119000 and round(PP['notes_100'], -2) == 1200
    assert 21 < 10 * 2.20462 < 23   # 10 kg ~ 22 pounds
    assert len(TITLE) < 50 and '40' in TITLE
    for s_ in ('not financial advice', 'By the end', 'in the comments', 'subscribe', 'No politics', 'Debt to the Penny'):
        assert s_.lower() in script.lower(), s_
    assert script.count('not financial advice') == 1
    assert len(re.sub(r'\{([^}|]*)\|[^}]*\}', r'\1', SCENES[0]['lines'][0]).lstrip('!').split()) < 8 and 'By the end' in SCENES[0]['lines'][2]
    for banned in ('you should', 'should you', 'will rise', 'will fall', 'predict', 'you need to', 'make sure', '+',
                   'crisis', 'collapse', 'default', 'bankrupt', 'democrat', 'republican', 'president'):
        assert banned not in spoken.lower(), banned
    for sc in SCENES:
        for l_ in sc['lines']:
            assert '401(k)' not in l_ or len(l_.split()) >= 14, l_
            assert not re.search(r'\$\d[\d.,]*\s+(trillion|billion|million)', re.sub(r'\{[^}]*\}', '', l_)), l_
    kinds = {k for sc in SCENES for _, k in sc['sfx']([0.0] * 10)}
    assert kinds <= {'pop', 'ding', 'whoosh', 'down', 'tick', 'hit', 'riser'}, kinds
    toks = [w.strip('.,?!:;').lower() for w in spoken.split()]
    you = sum(toks.count(w) for w in ('you', 'your', "you're", "you'll", "you'd", "you've", 'yours'))
    from engine import parse_line
    chars = sum(len(' '.join(sp_ for _, sp_ in parse_line(l_.lstrip('!').lstrip()))) for sc in SCENES for l_ in sc['lines'])
    print(f'debt math verified: {words} words / {chars} spoken chars / {you / words * 100:.1f} you-words per 100 | '
          f'pie {CENTS} | interest {tn(IE["2026"]["public"])} | per person ${PP["debt"]:,.0f}')
    return chars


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


def est_plan():
    """Timing estimate without the voice (Brian at 1.0 ~ 2.6 words/s) for stills before voicing."""
    out_ = []
    for sc in SCENES:
        starts, ends, tt = [], [], sc.get('lead', 0.55)
        for l_ in sc['lines']:
            import re
            n = len(re.sub(r'\{([^}|]*)\|([^}]*)\}', r'\2', l_).split())
            starts.append(tt)
            ends.append(tt + n / 2.6)
            tt += n / 2.6 + sc.get('gap', 0.5)
        out_.append((tt + sc.get('tail', 0.6), starts, ends))
    return out_


def stills():
    """Contact sheet: two frames per spoken line and every second of the opening, six per row."""
    from PIL import Image, ImageDraw
    pj = os.path.join(BUILD, 'plan.json')
    plan = json.load(open(pj)) if os.path.exists(pj) else est_plan()
    folder = os.path.join(BUILD, 'stills')
    os.makedirs(folder, exist_ok=True)
    only = [int(a) for a in sys.argv[sys.argv.index('--only') + 1].split(',')] if '--only' in sys.argv else None
    tiles = []
    for i, sc in enumerate(SCENES):
        if only is not None and i not in only:
            continue
        dur, starts, ends = plan[i]
        ts = [min(dur - 0.05, e - 0.1) for e in ends] + [min(dur - 0.05, (s + e) / 2) for s, e in zip(starts, ends)]
        if i == 0:
            ts += [float(k) for k in range(0, int(min(dur, 16)) + 1)]
        for tt in sorted(set(round(v, 2) for v in ts)):
            img = compose(dict(sc, captions=False), tt, starts, ends, dur, None, [], 'long')
            tiles.append((i, tt, img.resize((480, 270))))
            if '--full' in sys.argv:
                img.resize((1280, 720)).save(os.path.join(folder, f's{i:02d}_{tt:05.1f}.png'))
    cols = 6
    rows_ = (len(tiles) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 484, rows_ * 290), (40, 40, 40))
    d = ImageDraw.Draw(sheet)
    for j, (i, tt, img) in enumerate(tiles):
        x, y = (j % cols) * 484, (j // cols) * 290
        sheet.paste(img, (x + 2, y + 2))
        d.text((x + 6, y + 274), f's{i} t={tt:.1f}', fill=(255, 255, 0))
    path = os.path.join(folder, 'sheet.jpg' if only is None else 'sheet_only.jpg')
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
    with open(os.path.join(OUT, 'ep24_chapters.txt'), 'w') as f:
        for a, name in chapters:
            f.write(f'{fmt_time(a)} {name}\n')
    print(f'total {total / 60:.2f} min')
