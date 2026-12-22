#!/usr/bin/env python3
"""Add the ep24 thumbnail specs (A/B/C) to channel/thumbs4/specs.json, then render with
    node channel/thumbs4/render.js channel/thumbs4/specs.json ep24_debt_owners_A ep24_debt_owners_B ep24_debt_owners_C
and convert *_full.png -> 1280x720 JPG with this script's --jpg flag.

Every bet = one big Penny + one everyday object (a pie made of cash) + money visible + max 3 everyday words,
bottom-right corner (x > 1450, y > 850) kept empty for the duration badge.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPECS = os.path.join(HERE, 'thumbs4', 'specs.json')
SHARES = [('home', 46.86, '#2FA35A'), ('self', 19.04, '#3E5FC4'), ('fed', 11.27, '#F2B630'), ('for', 22.83, '#E0383E')]
# B splits 'other countries' so China's real 1.4% sliver can be pulled out (TIC Oct 2026: $558.7B of $40.86T)
SHARES_CN = SHARES[:3] + [('for', 21.46, '#E0383E'), ('china', 1.37, '#8E1016')]


def bill(x, y, w, rot=0):
    h = w * 0.425
    return (f"<g transform='translate({x:.0f} {y:.0f}) rotate({rot})'><rect x='{-w / 2:.0f}' y='{-h / 2:.0f}' width='{w:.0f}' "
            f"height='{h:.0f}' rx='6' fill='#9BD08A' stroke='#1F5E2C' stroke-width='6'/><ellipse rx='{h * 0.28:.0f}' "
            f"ry='{h * 0.34:.0f}' fill='none' stroke='#1F5E2C' stroke-width='5'/><text x='0' y='{h * 0.15:.0f}' "
            f"font-size='{h * 0.42:.0f}' text-anchor='middle' fill='#1F5E2C' font-family='P'>$</text></g>")


def pie(cx, cy, rx, ry, pull=None, pull_d=80, labels=True, cash_slice=None, depth=46, shares=None):
    """3/4-view pie; pull = key of the slice lifted out; cash_slice = key whose filling is stacked bills."""
    out = [f"<ellipse cx='{cx}' cy='{cy + depth + 26}' rx='{rx * 1.1:.0f}' ry='{ry * 1.1:.0f}' fill='#000' opacity='.28'/>",
           f"<ellipse cx='{cx}' cy='{cy + depth + 8}' rx='{rx * 1.08:.0f}' ry='{ry * 1.08:.0f}' fill='#FFF8EC' stroke='#111' stroke-width='10'/>"]
    a0 = -90.0
    parts = []
    for key, sh, col in (shares or SHARES):
        span = sh * 3.6
        parts.append((key, col, a0, a0 + span, sh))
        a0 += span
    parts.sort(key=lambda p: math.sin(math.radians((p[2] + p[3]) / 2)))
    for key, col, s0, s1, sh in parts:
        mid = math.radians((s0 + s1) / 2)
        d = pull_d if key == pull else 0
        ox, oy = math.cos(mid) * d, math.sin(mid) * d * ry / rx - (60 if key == pull else 0)
        x0, y0 = cx + ox, cy + oy

        def P(a, dy=0.0, r=1.0):
            return (x0 + rx * r * math.cos(math.radians(a)), y0 + dy + ry * r * math.sin(math.radians(a)))
        # crust side
        for base in (0, 360, -360):
            g0, g1 = max(s0, base), min(s1, base + 180)
            if g1 > g0:
                pts = [P(g0 + (g1 - g0) * i / 20) for i in range(21)] + [P(g1 - (g1 - g0) * i / 20, depth) for i in range(21)]
                out.append("<path d='M" + ' L'.join(f'{a:.0f} {b:.0f}' for a, b in pts) + "Z' fill='#B9772F' stroke='#111' stroke-width='8'/>")
        top = [(x0, y0)] + [P(s0 + (s1 - s0) * i / 30) for i in range(31)]
        out.append("<path d='M" + ' L'.join(f'{a:.0f} {b:.0f}' for a, b in top) + f"Z' fill='{col}' stroke='#111' stroke-width='10'/>")
        if key == cash_slice:
            for j in range(9):
                u = (j % 3 + 0.5) / 3
                v = (j // 3 + 0.8) / 3.4
                a = s0 + (s1 - s0) * u
                bx, by = P(a, 0, 0.25 + 0.6 * v)
                out.append(bill(bx, by, 120, rot=(j * 23) % 40 - 20))
        rim = [P(s0 + (s1 - s0) * i / 30) for i in range(31)]
        out.append("<path d='M" + ' L'.join(f'{a:.0f} {b:.0f}' for a, b in rim) + "' fill='none' stroke='#E9B060' stroke-width='26' stroke-linecap='round'/>")
        if labels and key != 'china':
            lx, ly = P((s0 + s1) / 2, 0, 0.6)
            out.append(f"<text x='{lx:.0f}' y='{ly + 22:.0f}' font-size='{70 if sh > 20 else 52}' text-anchor='middle' fill='#fff' "
                       f"stroke='#111' stroke-width='12' paint-order='stroke' font-family='P'>{round(sh)}¢</text>")
    return "<g filter='url(#sh)'>" + ''.join(out) + "</g>"


def coins(xs):
    g = ''
    for x, y, r in xs:
        g += (f"<g transform='translate({x} {y}) scale(1 .6)'><circle r='{r}' fill='#FFC83D' stroke='#8A5A00' stroke-width='8'/>"
              f"<circle r='{r * 0.68:.0f}' fill='none' stroke='#FFE9A8' stroke-width='6'/></g>")
    return g


VIG = {"type": "raw", "svg": "<rect width='1920' height='1080' fill='url(#vig)'/>"}
SPECS_NEW = {
    # A: question lead (curiosity gap; the $40 trillion number stays in the title, not repeated), orange, Penny LEFT (ep23 live was green / Penny right)
    'ep24_debt_owners_A': {"bgcolor": "#000", "els": [
        {"type": "rays", "x": 1150, "y": 600, "c1": "#FFA64D", "c2": "#E8641B"}, VIG,
        {"type": "raw", "svg": pie(1150, 540, 410, 235, pull='home', cash_slice='home')},
        {"type": "penny", "x": 360, "y": 1110, "r": 300, "mood": "shocked", "armL": -150, "armR": -30, "sweat": 0,
         "lines": True, "look": [0.9, -0.2]},
        {"type": "text", "x": 1060, "y": 200, "size": 165, "lines": [[["WHO", "w"], ["GETS", "w"], ["PAID?", "r"]]], "gap": 1.05},
    ]},
    # B: myth flip ("not China"), red-cherry background, Penny RIGHT pointing at the tiny red slice
    'ep24_debt_owners_B': {"bgcolor": "#000", "els": [
        {"type": "rays", "x": 760, "y": 560, "c1": "#FF5A5A", "c2": "#B8141C"}, VIG,
        {"type": "raw", "svg": pie(660, 690, 420, 230, pull='china', pull_d=200, cash_slice='home', shares=SHARES_CN)},
        {"type": "tag", "x": 390, "y": 330, "label": "1¢", "color": "#8E1016", "rot": -6, "s": 0.8},
        {"type": "penny", "x": 1330, "y": 1070, "r": 265, "mood": "happy", "armL": -160, "armR": -30, "sweat": 0,
         "lines": False, "look": [-0.9, -0.3]},
        {"type": "text", "x": 760, "y": 200, "size": 170, "lines": [[["NOT", "w"], ["CHINA?", "k"]]], "gap": 1.05},
    ]},
    # C: self-relevance ("owed to you"), teal background, Penny LEFT holding cash, coins pouring from the pie
    'ep24_debt_owners_C': {"bgcolor": "#000", "els": [
        {"type": "rays", "x": 1200, "y": 560, "c1": "#3FD6C6", "c2": "#0E8C83"}, VIG,
        {"type": "raw", "svg": pie(1180, 560, 390, 225, pull='home', cash_slice='home', labels=False)},
        {"type": "raw", "svg": "<g filter='url(#sh)'>" + coins([(700, 760, 56), (790, 820, 56), (640, 860, 56), (760, 900, 56)])
                + bill(600, 640, 230, -14) + bill(820, 600, 230, 10) + "</g>"},
        {"type": "penny", "x": 380, "y": 1110, "r": 300, "mood": "happy", "armL": -150, "armR": -20, "sweat": 0,
         "lines": False, "look": [0.9, -0.4]},
        {"type": "text", "x": 1180, "y": 210, "size": 160, "lines": [[["OWED", "w"], ["TO", "w"], ["YOU?", "g"]]], "gap": 1.05},
    ]},
}

if __name__ == '__main__':
    if '--jpg' in sys.argv:
        from PIL import Image
        for k in 'ABC':
            src = os.path.join(HERE, 'out', 'thumbs', f'ep24_debt_owners_{k}_full.png')
            Image.open(src).convert('RGB').resize((1280, 720), Image.LANCZOS).save(src.replace('_full.png', '.jpg'), quality=90)
        print('jpgs written')
        sys.exit()
    d = json.load(open(SPECS))
    d.update(SPECS_NEW)
    json.dump(d, open(SPECS, 'w'), indent=1)
    print('specs added:', list(SPECS_NEW))
