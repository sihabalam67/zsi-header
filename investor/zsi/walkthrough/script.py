"""ZSI.Ai calculator walkthrough: narration lines + the page actions that land on them.

Every number in the narration comes from numbers.json (scraped from the live calculator by scrape.js) through the
helpers below. check() fails the build if a line contains a digit that did not come from a helper.

Line fields: ch (chapter), text, act (actions), pre (silence before the voice, s), post (hold after, s).
Action timing `at`: seconds from the voice start (negative = during `pre`), 'w:word' (that word's start; 'w:word#2'
for the second one), or 'p:0.5' (fraction of the line's voice).
Frames: 'top' = the main page, or 'saas' / 'goldenmark' / 'zsipay' / 'misc' = that tab's calculator.
Selectors: CSS, plus '@@text' (element whose text contains it) and '>>n' (nth match, 0-based).
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'channel'))
from engine import say, int_words  # noqa: E402

N = json.load(open(os.path.join(HERE, 'numbers.json')))
USED = {}  # path -> raw value, for the report


# ------------------------------------------------------------- numbers ---
def raw(*path):
    v = N
    for p in path:
        v = v[p]
    USED['/'.join(map(str, path))] = v
    return v


def _tok(shown, spoken):
    return '{' + shown + '|' + spoken + '}'


def _num(s):
    return float(re.sub(r'[^\d.]', '', s))


def X(s):
    """Exact value as shown on the page: '$7,724,004', '96.9%', '3,319', '1250' -> '1,250'."""
    s = s.strip()
    m = re.fullmatch(r'(\$?)(\d{4,})', s)
    if m:
        s = m.group(1) + f'{int(m.group(2)):,}'
    return _tok(s, say(s))


def M(s):
    """Millions, one decimal, derived from the page's exact value: '$52,383,004' -> '$52.4 million'."""
    v = _num(s) / 1e6
    r = f'{v:.1f}'
    if abs(round(v, 1) - v) > 1e-9 and abs(round(v, 2) - v) < 1e-9:
        r = f'{v:.2f}'  # exact at two decimals: '$9,750,000' -> '$9.75 million'
    a, b = r.split('.')
    spoken = int_words(int(a)) + (' point ' + ' '.join(int_words(int(d)) for d in b) if b != '0' else '') + ' million dollars'
    shown = '$' + (a if b == '0' else r) + ' million'
    return _tok(shown, spoken)


def P(s):
    """Percent; a trailing '.0' is dropped ('96.0%' -> '96%')."""
    s = s.strip().replace('.0%', '%')
    return _tok(s, say(s))


def D(s):
    """Dollars with cents dropped when zero: '$160.00' -> '$160'."""
    s = s.strip().replace('.00', '')
    return _tok(s, say(s))


def W(s):
    """Small whole number from the page, spoken as a word: '5' -> 'five'."""
    return _tok(s, int_words(int(s)))


def find(text, pattern, i=0):
    m = re.findall(pattern, text)
    return m[i]


def money_in(text, i=0):
    return find(text, r'\$[\d,]+(?:\.\d\d)?', i)


def pct_in(text, i=0):
    return find(text, r'[\d.]+%', i)


def first(cell):
    return cell.split('\n')[0].strip()


OV = lambda k: raw('ov', 'kpi', k, 'v')                         # noqa: E731
OVS = lambda k: raw('ov', 'kpi', k, 's')                        # noqa: E731
BIZ = lambda b, k: raw('ov', 'biz', b, k)                       # noqa: E731
TB = lambda c, t, r, i: first(raw(c, 'tables', t, r)[i])        # noqa: E731
KV = lambda c, k: raw(c, 'kpi', k, 'v')                         # noqa: E731
KS = lambda c, k: raw(c, 'kpi', k, 's')                         # noqa: E731
IN = lambda c, k: raw(c, 'inputs', k)                           # noqa: E731
TX = lambda c, k: raw(c, 'text', k)                             # noqa: E731
DK = lambda d, k: raw('demo', d, 'kpi', k, 'v')                 # noqa: E731


# ------------------------------------------------------------- actions ---
def A(kind, at=0.0, **kw):
    return dict(kind=kind, at=at, **kw)


def tab(name, at=0.0):
    return A('click', at, f='top', sel=f'#tab-{name}')


def hover(f, sel, at=0.0, dur=0.9):
    return A('move', at, f=f, sel=sel, dur=dur)


def click(f, sel, at=0.0):
    return A('click', at, f=f, sel=sel)


def typ(f, sel, value, at=0.0):
    return A('type', at, f=f, sel=sel, value=str(value))


def scr(f, sel=None, at=0.0, dur=1.8, off=90, y=None):
    return A('scroll', at, f=f, sel=sel, dur=dur, off=off, y=y)


def hl(f=None, *sels, at=0.0):
    return A('hl', at, f=f, sels=list(sels))


def zm(f=None, sel=None, at=0.0, dur=1.6, maxs=1.3, pad=60):
    return A('zoom', at, f=f, sel=sel, dur=dur, maxs=maxs, pad=pad)


def L(ch, text, act=(), pre=0.0, post=0.0, nocheck=False):
    text = ' '.join(text.split())
    # pronounce the brand as letters; only outside {shown|spoken} tokens
    parts = re.split(r'(\{[^}]*\})', text)
    brand = {'ZSI.Ai': '{ZSI.Ai|Z.S.I. A.I.}', 'ZSI': '{ZSI|Z.S.I.}', 'ZSI PAY': '{ZSI PAY|Z.S.I. Pay}'}
    parts = [p if p.startswith('{') else re.sub(r'\bZSI(?:\.Ai| PAY)?\b', lambda m: brand[m.group(0)], p) for p in parts]
    return dict(ch=ch, text=''.join(parts), act=list(act), pre=pre, post=post, nocheck=nocheck)


# ------------------------------------------------------------ chapters ---
CHAPTERS = {
    1: 'Cold open',
    2: 'How the calculator works',
    3: 'The Overview, card by card',
    4: 'SaaS Platforms',
    5: 'GoldenMark Money',
    6: 'ZSI PAY',
    7: 'Miscellaneous',
    8: 'The big picture, risks and next steps',
}
# state each chapter starts from (its first frame); chapters render independently
SETUP = {
    1: dict(tab='overview', cursor=(1500, 760)),
    2: dict(tab='overview', cursor=(1060, 480)),
    3: dict(tab='overview', cursor=(1300, 340)),
    4: dict(tab='overview', scroll={'top': 99999}, cursor=(1000, 600)),
    5: dict(tab='saas', cursor=(980, 300)),
    6: dict(tab='goldenmark', cursor=(1440, 380)),
    7: dict(tab='zsipay', cursor=(1440, 380)),
    8: dict(tab='misc', cursor=(1300, 220)),
}

ov_kpi = lambda i: f'#kpis .kpi>>{i}'      # noqa: E731
bcard = lambda i: f'#biz .bcard>>{i}'      # noqa: E731

c5y, y5, bot = OV('Combined five-year revenue'), OV('Combined Year 5 revenue'), OV('Combined bottom line, five years')
per_month = money_in(OVS('Combined Year 5 revenue'))
largest, largest_pct = OV('Largest revenue source'), pct_in(OVS('Largest revenue source'))
assert largest == 'GoldenMark Money', 'script assumes GoldenMark Money is the largest stream; re-read the page'

S = 'saas'
s_notes = TX(S, '#notes')
s_first_year = money_in(find(s_notes, r'first full 12 months are worth \$[\d,]+'))
s_cons_x, s_cons_churn = find(s_notes, r'×([\d.]+) with (\d+)%')
s_grow_x, s_grow_churn = find(s_notes, r'×([\d.]+) with (\d+)% cancellations\)')
s_sm = raw(S, 'tables', 'tSM', 'Per new subscription')

G = 'goldenmark'
g_unit = TX(G, '.check .unit')
g_keep, g_margin = money_in(g_unit), pct_in(g_unit)
g_cust = [IN(G, f'in-cust-{i}') for i in range(5)]
g_cpm = [IN(G, f'in-cpm-{i}') for i in range(5)]
g_mkt = [IN(G, f'in-mkt-{i}') for i in range(5)]
g_rev_row = [k for k in raw(G, 'tables', 'tProj') if k.startswith('Revenue at')][0]
g_cust_tbl = raw(G, 'tables', 'tCustomer')

Z = 'zsipay'
z_rest, z_ecom = TX(Z, '#der-rest'), TX(Z, '#der-ecom')
z_merch = KS(Z, 'Merchants at end of Year 5')
z_full = KS(Z, 'Monthly revenue at full capacity')

MI = 'misc'
ov_notes = raw('ov', 'text', 'notes')
misc_dev = pct_in(find(ov_notes, r'minus the [\d.]+% development cost'))
s_dev = pct_in(find(s_notes, r'set at [\d.]+% of setup-fee'))
s_host = pct_in(find(s_notes, r'[\d.]+% of subscription revenue'))
s_tot = raw(S, 'tables', 'tTotals')
z_tot = raw(Z, 'tables', 'tTotals')
z_big = [k for k in raw(Z, 'tables', 'tMerchant') if k.startswith('$')][-1]
g_need = raw(G, 'tables', 'tProj', 'Customers needed to cover marketing')

LINES = [
    # ---------------------------------------------------------------- 1 cold open
    L(2, "This is the ZSI.Ai Proposal Calculator, live in a web browser, exactly as an investor sees it.",
      [hl(None), zm(None, dur=1.4), hover('top', '#tab-overview', at=0.6, dur=1.4)], pre=0.8),
    L(1, "Assalamu alaikum, and welcome. Thank you for taking the time to look at this with me.",
      [hover('top', '.brand', at=0.4, dur=1.6)], pre=0.8, post=0.4, nocheck=True),
    L(1, f"Let's begin with the headline. Across four revenue streams and five years, the plan projects {M(c5y)} in combined revenue.",
      [zm('top', '#kpis', at=-0.3, maxs=1.45, dur=2.2), hl('top', ov_kpi(0), at='w:projects'), hover('top', ov_kpi(0) + ' .v', at='w:projects')],
      post=0.5),
    L(1, f"In Year 5 alone, {M(y5)}, about {M(per_month)} a month.",
      [hl('top', ov_kpi(1)), hover('top', ov_kpi(1) + ' .v')], post=0.5),
    L(1, f"And a combined bottom line of {M(bot)}, as a best case.",
      [hl('top', ov_kpi(2)), hover('top', ov_kpi(2) + ' .v')], post=0.8),
    L(2, "Let me walk you through every part of it, and show you exactly where each number comes from.",
      []),

    # ---------------------------------------------------------------- 2 how it works
    L(2, "First, how to find your way around. Across the top are five tabs.",
      [hover('top', '.brand', dur=1.2), hl('top', 'nav.tabs', at='w:Across'), zm('top', 'nav.tabs', at='w:Across', maxs=1.8, pad=60), hover('top', '#tab-overview', at='w:Across')], pre=0.8),
    L(2, "Overview brings everything together. The other four are the revenue streams: SaaS Platforms, GoldenMark Money, ZSI PAY, and Miscellaneous.",
      [hl('top', '#tab-overview'), hl('top', '#tab-saas', at='w:SaaS'), hover('top', '#tab-saas', at='w:SaaS', dur=0.5),
       hl('top', '#tab-goldenmark', at='w:GoldenMark'), hover('top', '#tab-goldenmark', at='w:GoldenMark', dur=0.5),
       hl('top', '#tab-zsipay', at='w:ZSI'), hover('top', '#tab-zsipay', at='w:ZSI', dur=0.5),
       hl('top', '#tab-misc', at='w:Miscellaneous.'), hover('top', '#tab-misc', at='w:Miscellaneous.', dur=0.5)]),
    L(2, "Each of those tabs is a full calculator. Change an assumption, and every number that depends on it updates instantly. "
         "Changes stay in your own browser only, and a Reset to proposal button brings the defaults back.",
      [hl(None), zm(None, dur=1.2), hover('top', '#kpis .kpi>>3', dur=1.2)]),
    L(2, "Before any numbers, the page explains four words in plain English.",
      [zm('top', '.explain', maxs=1.5), hl('top', '.explain h2')]),
    L(2, "Revenue: all the money customers pay us.", [hl('top', '.defs > div>>0'), hover('top', '.defs > div>>0')]),
    L(2, "Expenses: what we spend to run each project. Staff, marketing, development, hosting, and so on.",
      [hl('top', '.defs > div>>1'), hover('top', '.defs > div>>1')]),
    L(2, "Bottom line, or profit: revenue minus expenses. The money we keep.",
      [hl('top', '.defs > div>>2'), hover('top', '.defs > div>>2')]),
    L(2, "And a revenue stream is one way the company makes money. Here, there are four.",
      [hl('top', '.defs > div>>3'), hover('top', '.defs > div>>3')]),
    L(2, "Everything you'll see is a projection from the proposal's assumptions: a plan, not a guarantee.",
      [hl(None), zm(None)], post=0.6),

    # ---------------------------------------------------------------- 3 overview
    L(3, "Let's start with the Overview, card by card.", [zm('top', '#kpis', maxs=1.45)], pre=0.8),
    L(3, f"First, combined five-year revenue: {X(c5y)}. All the money customers pay, from all four streams.",
      [hl('top', ov_kpi(0)), hover('top', ov_kpi(0) + ' .v')]),
    L(3, f"Second, combined Year 5 revenue: {X(y5)}. That's the yearly level the plan reaches by the end.",
      [hl('top', ov_kpi(1)), hover('top', ov_kpi(1) + ' .v')]),
    L(3, f"Third, the combined bottom line over five years: {X(bot)}. Note the words best case. I'll come back to them.",
      [hl('top', ov_kpi(2)), hover('top', ov_kpi(2) + ' .s')]),
    L(3, f"And fourth, the largest revenue source: GoldenMark Money, with {P(largest_pct)} of the total. That shapes the whole proposal.",
      [hl('top', ov_kpi(3)), hover('top', ov_kpi(3) + ' .v')]),
    L(3, "Below are four cards, one for each revenue stream, each in its own colour.",
      [zm('top', '#biz', maxs=1.4), hl('top', '#biz')]),
    L(3, f"SaaS Platforms, in blue: software subscriptions. "
         f"{M(BIZ('SaaS Platforms', 'Five-year revenue'))} over five years, growing from {X(BIZ('SaaS Platforms', 'Year 1 revenue'))} in Year 1 "
         f"to {M(BIZ('SaaS Platforms', 'Year 5 revenue'))} in Year 5.",
      [hl('top', bcard(0)), hover('top', bcard(0) + ' .bstats')]),
    L(3, f"GoldenMark Money, in gold: a fee on every digital check. "
         f"{M(BIZ('GoldenMark Money', 'Five-year revenue'))} over five years, from {X(BIZ('GoldenMark Money', 'Year 1 revenue'))} in Year 1 "
         f"to {M(BIZ('GoldenMark Money', 'Year 5 revenue'))} in Year 5.",
      [hl('top', bcard(1)), hover('top', bcard(1) + ' .bstats')]),
    L(3, f"ZSI PAY, in red-orange: a percentage of online sales. "
         f"{M(BIZ('ZSI PAY', 'Five-year revenue'))} over five years, from {X(BIZ('ZSI PAY', 'Year 1 revenue'))} in Year 1 "
         f"to {M(BIZ('ZSI PAY', 'Year 5 revenue'))} in Year 5.",
      [hl('top', bcard(2)), hover('top', bcard(2) + ' .bstats')]),
    L(3, f"And Miscellaneous, in purple: outside projects, a steady "
         f"{X(BIZ('Miscellaneous', 'Year 1 revenue'))} a year.",
      [hl('top', bcard(3)), hover('top', bcard(3) + ' .bstats')]),
    L(3, "Each card's Open calculator button jumps to that stream's tab.",
      [hl('top', '#biz button.open>>0', '#biz button.open>>3'), hover('top', '#biz button.open>>0', dur=0.8),
       hover('top', '#biz button.open>>3', at='p:0.5', dur=1.2)]),
    L(3, "Further down, this chart shows combined revenue for each year, with one colour per stream, stacked.",
      [hl(None), zm(None, dur=1.0), scr('top', 'section.card.chart', at=0.3, off=20), zm('top', 'section.card.chart', at=2.4, maxs=1.2),
       hl('top', 'section.card.chart .legend', at='w:colour')]),
    L(3, f"Year 1 starts at {X(TB('ov', 'tRev', 'Combined revenue (total money in)', 0))}, and the total grows to "
         f"{M(TB('ov', 'tRev', 'Combined revenue (total money in)', 4))} by Year 5. You can see the gold band, GoldenMark Money, take over from Year 3.",
      [hl('top', '#chart'), hover('top', '#chart', dur=1.0)]),
    L(3, "The table below gives the exact figures for each business, year by year, and its share of that year's total.",
      [hl(None), zm(None, dur=1.0), scr('top', '#tRev', at=0.2, off=140), zm('top', '#tRev', at=2.2, maxs=1.3),
       hl('top', '#tRev', at=2.2)]),
    L(3, f"Combined revenue grows {P(TB('ov', 'tRev', 'Annual growth (increase from last year)', 1))} in Year 2, "
         f"{P(TB('ov', 'tRev', 'Annual growth (increase from last year)', 2))} in Year 3, and still "
         f"{P(TB('ov', 'tRev', 'Annual growth (increase from last year)', 4))} in Year 5.",
      [hl('top', '#tRev tr@@Combined revenue', '#tRev tr@@Annual growth'), hover('top', '#tRev tr@@Annual growth')]),
    L(3, "Why such big jumps in the middle years? Look at the GoldenMark Money row: it starts small and then grows very fast. We'll see exactly why on its own tab.",
      [hl('top', '#tRev tr@@GoldenMark Money'), hover('top', '#tRev tr@@GoldenMark Money')]),
    L(3, f"The next table is the bottom line: the money each business keeps after its expenses. Combined, it rises from "
         f"{X(TB('ov', 'tBottom', 'Combined bottom line (total money left)', 0))} in Year 1 to "
         f"{M(TB('ov', 'tBottom', 'Combined bottom line (total money left)', 4))} in Year 5, and the profit margin climbs from "
         f"{P(TB('ov', 'tBottom', 'Profit margin (% of revenue we keep)', 0))} to "
         f"{P(TB('ov', 'tBottom', 'Profit margin (% of revenue we keep)', 4))}.",
      [hl(None), zm(None, dur=1.0), scr('top', '#tBottom', at=0.2, off=140), zm('top', '#tBottom', at=2.2, maxs=1.3),
       hl('top', '#tBottom', at=2.2), hl('top', '#tBottom tr@@Combined bottom line', '#tBottom tr@@Profit margin', at='w:Combined'),
       hover('top', '#tBottom tr@@Profit margin', at='w:margin')]),
    L(3, "Margins that high need a closer look, and the notes underneath explain why. We'll come back to them at the end.",
      [hl(None), zm(None, dur=1.0), scr('top', 'section.notes', at=0.3, off=200), hl('top', 'section.notes', at=2.3)], post=0.6),

    # ---------------------------------------------------------------- 4 SaaS
    L(4, "Now the first revenue stream: SaaS Platforms.", [hl(None), tab('saas', at=0.2)], pre=0.8, post=0.3),
    L(4, f"SaaS means software as a service: businesses pay a monthly subscription to use our software. "
         f"There are {W(IN(S, 'in-platforms'))} platforms here, sold by one shared team.",
      [hl(S, 'main > header h1'), hover(S, 'main > header h1')]),
        L(4, f"On the left are the inputs; everything else is calculated from them. Pricing: {X('$' + IN(S, 'in-price'))} a month per subscription, plus a one-time setup fee of {X('$' + IN(S, 'in-setup'))}. "
         f"So a new subscription's first full year is worth {X(s_first_year)}.",
      [hl(S, 'aside.panel'), hover(S, '.panel-head h2'), zm(S, '#grp-0', at='w:Pricing:', maxs=1.8, pad=40), hl(S, '#grp-0', at='w:Pricing:'), hover(S, '#in-price', at='w:Pricing:'), hover(S, '#in-setup', at='w:setup')]),
    L(4, f"Customer growth: {P(IN(S, 'in-churn') + '%')} of subscriptions are cancelled each year, and new paid subscriptions rise from "
         f"{X(IN(S, 'in-newSubs-0'))} in Year 1 to {X(IN(S, 'in-newSubs-4'))} in Year 5.",
      [zm(S, '#grp-1', maxs=1.8, pad=40), hl(S, '#grp-1'), hover(S, '#in-churn'), hover(S, '#in-newSubs-0', at='w:rise'), hover(S, '#in-newSubs-4', at='w:Year#2', dur=1.2)]),
    L(4, f"Two more groups fold open. Sales and marketing: each salesperson costs {X('$' + IN(S, 'in-staffCost'))} a year, "
         f"plus a digital marketing budget and travel.",
      [hl(None), click(S, '#grp-2 > summary', at=0.0), hl(S, '#grp-2', at=1.4), zm(S, '#grp-2', at=1.0, maxs=1.6, pad=40), hover(S, '#in-staffCost', at='w:salesperson')]),
    L(4, f"Operations: hosting and support at {X('$' + IN(S, 'in-host'))} per subscription per month, card processing at "
         f"{P(IN(S, 'in-proc') + '%')} of revenue, development, and administration.",
      [click(S, '#grp-2 > summary', at=0.0), click(S, '#grp-3 > summary', at=1.0), hl(S, '#grp-3', at=2.2), zm(S, '#grp-3', at=1.8, maxs=1.6, pad=40),
       hover(S, '#in-host', at='w:hosting'), hover(S, '#in-proc', at='w:card')]),
    L(4, f"Development and maintenance is set at {P(s_dev)} of setup-fee revenue, and the initial build and launch cost is set at zero in this proposal.",
      [hover(S, '#in-devPct'), hover(S, '#in-build', at='w:initial')]),
    L(4, f"Now the results. Five-year revenue: {M(KV(S, 'Five-year revenue'))}, from {X(find(KS(S, 'Five-year revenue'), r'[\d,]+'))} new subscriptions.",
      [click(S, '#grp-3 > summary', at=0.0), zm(None, at=0.3), zm(S, '#kpis', at=1.2, maxs=1.4), hl(S, '#kpis .kpi>>0', at=1.2),
       hover(S, '#kpis .kpi>>0 .v', at=1.2)]),
    L(4, f"Five-year profit before tax: {M(KV(S, 'Five-year profit before tax'))}. That's {P(pct_in(KS(S, 'Five-year profit before tax')))} of revenue.",
      [hl(S, '#kpis .kpi>>1'), hover(S, '#kpis .kpi>>1 .v')]),
    L(4, f"It's profitable from Year 1, with a small profit of {X(money_in(KS(S, 'First profitable year')))}, "
         f"so the peak cumulative shortfall, the deepest it would ever be in the red, is {X(KV(S, 'Peak cumulative shortfall'))}.",
      [hl(S, '#kpis .kpi>>2'), hover(S, '#kpis .kpi>>2 .v'), hl(S, '#kpis .kpi>>3', at='w:peak'), hover(S, '#kpis .kpi>>3 .v', at='w:peak')]),
    L(4, f"In the chart, blue bars are revenue, grey bars are expenses, and the green line is the profit margin. Year 1 is tight, a margin of just "
         f"{P(TB(S, 'tProfit', 'Profit margin', 0))}. By Year 5, revenue reaches {M(TB(S, 'tProfit', 'Total revenue', 4))} while expenses are "
         f"{M(TB(S, 'tProfit', 'Total expenses', 4))}, so the margin climbs to {P(TB(S, 'tProfit', 'Profit margin', 4))}.",
      [hl(None), zm(S, 'section.card.chart', maxs=1.25), hl(S, '.chart .legend', at=1.0), hover(S, '.chart .legend', at=1.0),
       hl(S, '#chart', at='w:Year'), hover(S, '#chart text@@' + TB(S, 'tProfit', 'Profit margin', 0), at='w:Year'),
       hover(S, '#chart text@@' + TB(S, 'tProfit', 'Profit margin', 4), at='w:Year#2', dur=1.4)]),
    L(4, f"Why so fast? The tables explain it. New subscriptions, minus cancellations, leave "
         f"{X(TB(S, 'tGrowth', 'Active subscriptions at year-end', 4))} active subscriptions by the end of Year 5, paying every month.",
      [hl(None), zm(None, dur=1.0), scr(S, '#tGrowth', at=0.4, off=150), zm(S, '#tGrowth', at=2.4, maxs=1.3),
       hl(S, '#tGrowth tr@@Active subscriptions', at='w:leave'), hover(S, '#tGrowth tr@@Active subscriptions', at='w:leave')]),
    L(4, f"Revenue has two parts: the monthly subscriptions, which repeat every year, and the one-time setup fees.",
      [hl(None), zm(None, dur=1.0), scr(S, '#tRevenue', at=0.2, off=150), zm(S, '#tRevenue', at=2.0, maxs=1.3), hl(S, '#tRevenue', at=2.0),
       hover(S, '#tRevenue tr@@Subscription revenue', at='w:monthly'), hover(S, '#tRevenue tr@@Setup fees', at='w:setup')]),
    L(4, "Expenses are listed line by line, from sales staff to card processing, each also as a share of revenue. A small switch, Show % of revenue, turns those shares on and off.",
      [hl(None), zm(None, dur=1.0), scr(S, '#expCard', at=0.2, off=40), hl(S, '#tExpenses', at=2.0), hover(S, '#tExpenses tr@@In-person', at=2.0, dur=1.0),
       hover(S, '#tExpenses tr@@Payment processing', at='w:card', dur=1.4), hl(S, 'label.toggle', at='w:switch'), hover(S, 'label.toggle', at='w:switch')]),
    L(4, f"A footnote adds that hosting works out to {P(s_host)} of subscription revenue, and that AI-heavy platforms may cost more.",
      [hl(S, '#tExpenses tr@@Hosting'), hover(S, '#tExpenses tr@@Hosting')]),
    L(4, f"Most of them grow slowly while subscriptions pile up, so profit before tax rises from "
         f"{X(TB(S, 'tProfit', 'Profit / (loss) before tax', 0))} in Year 1 to {M(TB(S, 'tProfit', 'Profit / (loss) before tax', 4))} in Year 5.",
      [hl(None), scr(S, '#tProfit', at=0.2, off=150), zm(S, '#tProfit', at=2.0, maxs=1.3), hl(S, '#tProfit tr@@Profit / (loss)', at=2.0),
       hover(S, '#tProfit tr@@Profit / (loss)', at=2.0)]),
    L(4, f"The five-year totals table sums it up: {M(s_tot['Subscription revenue'][0])} from subscriptions, {M(s_tot['Setup fees'][0])} from setup fees, "
         f"and {M(s_tot['Total expenses'][0])} in total expenses.",
      [hl(None), zm(None, dur=1.0), scr(S, '.two', at=0.2, off=150), zm(S, '.two', at=2.0, maxs=1.3), hl(S, '#tTotals', at=2.0),
       hover(S, '#tTotals tr@@Subscription revenue', at=2.0), hover(S, '#tTotals tr@@Total expenses', at='w:total')], post=0.3),
    L(4, f"The notes name the main assumption to check: sales and marketing cost per new subscription has to fall from "
         f"{X(s_sm[0])} in Year 1 to {X(s_sm[4])} in Year 5. Founder pay, commissions, financing and taxes are not included.",
      [hl(None), zm(None, dur=1.0), scr(S, '#notes', at=0.2, off=420), zm(S, '#notes', at=2.2, maxs=1.35),
       hl(S, '#notes p@@acquisition efficiency', at=2.2), hover(S, '#notes p@@acquisition efficiency', at=2.2),
       hl(S, '#notes p@@Excluded', at='w:Founder'), hover(S, '#notes p@@Excluded', at='w:Founder')], post=0.4),
    # demo 1: price
    L(4, f"So here's a question. What if each subscription cost {X('$100')} a month instead of {X('$' + IN(S, 'in-price'))}? Let's try it live.",
      [hl(None), zm(None, dur=1.0), scr(S, None, y=0, at=0.0, dur=1.6), zm(S, '#grp-0', at=1.8, maxs=1.8, pad=40),
       hl(S, '#in-price', at=1.8), typ(S, '#in-price', '100', at='w:try')], post=2.0),
    L(4, f"Watch the top cards. Five-year revenue jumps to {M(DK('saas_price100', 'Five-year revenue'))}, and profit before tax to "
         f"{M(DK('saas_price100', 'Five-year profit before tax'))}. Most costs don't depend on price, so nearly all the extra revenue becomes profit.",
      [zm(S, '#kpis', maxs=1.4), hl(S, '#kpis .kpi>>0', '#kpis .kpi>>1'), hover(S, '#kpis .kpi>>0 .v'),
       hover(S, '#kpis .kpi>>1 .v', at='w:profit')]),
    L(4, f"I'll reset to the proposal, and try the Conservative scenario: new subscriptions at {_tok(s_cons_x, 'zero point seven')} times the plan, "
         f"with {P(s_cons_churn + '%')} cancellations.",
      [hl(None), zm(None, dur=1.0), hl(S, '#resetBtn', at=0.0), click(S, '#resetBtn', at=0.0), hl(S, '.scen', at='w:Conservative'),
       click(S, '#scen-conservative', at='w:Conservative')], post=1.0),
    L(4, f"Five-year revenue falls to {M(DK('saas_conservative', 'Five-year revenue'))}, profit before tax to "
         f"{M(DK('saas_conservative', 'Five-year profit before tax'))}, and the first profitable year moves to {DK('saas_conservative', 'First profitable year')}.",
      [zm(S, '#kpis', maxs=1.4), hl(S, '#kpis .kpi>>0', '#kpis .kpi>>1', '#kpis .kpi>>2'), hover(S, '#kpis .kpi>>0 .v'),
       hover(S, '#kpis .kpi>>2 .v', at='w:first')]),
    L(4, f"Growth does the opposite: {_tok(s_grow_x, 'one point two five')} times the new subscriptions, and {P(s_grow_churn + '%')} cancellations. "
         f"Revenue rises to {M(DK('saas_growth', 'Five-year revenue'))}, and profit to {M(DK('saas_growth', 'Five-year profit before tax'))}.",
      [hl(None), zm(None, dur=1.0), hl(S, '#scen-growth', at=0.0), click(S, '#scen-growth', at=0.0), zm(S, '#kpis', at='w:Revenue', maxs=1.4),
       hl(S, '#kpis .kpi>>0', '#kpis .kpi>>1', at='w:Revenue'), hover(S, '#kpis .kpi>>0 .v', at='w:Revenue')]),
    L(4, "And Reset to proposal brings back the original numbers.",
      [hl(None), zm(None, dur=1.0), hl(S, '#resetBtn', at=0.6), click(S, '#resetBtn', at=0.6), hl(S, '#kpis', at='p:0.9')], post=0.6),
    L(4, f"Quick recap of SaaS: {M(KV(S, 'Five-year revenue'))} in revenue over five years, {M(KV(S, 'Five-year profit before tax'))} profit before tax, "
         f"profitable from Year 1. The thing to watch is the cost of winning each new subscription.",
      [zm(S, '#kpis', maxs=1.4), hl(S, '#kpis .kpi>>0', '#kpis .kpi>>1', '#kpis .kpi>>2'), hover(S, '#kpis .kpi>>1 .v')], post=1.0),

    # ---------------------------------------------------------------- 5 GoldenMark
    L(5, "Next: GoldenMark Money, the largest stream in the proposal.", [hl(None), zm(None, dur=0.6), tab('goldenmark', at=0.2)], pre=0.8, post=0.3),
    L(5, "Businesses use it to send digital checks. They pay per check, with no monthly fee and no setup fee.",
      [hl(G, 'p.lede'), hover(G, 'p.lede')]),
    L(5, f"This check-shaped card holds the two key prices. The customer pays {X('$' + IN(G, 'price'))} per check. Our cost is {X('$' + IN(G, 'cost'))}. "
         f"So we keep {X(g_keep)} on every check, a gross margin of {P(g_margin)}.",
      [zm(G, '.check', maxs=1.6, pad=40), hl(G, '.check'), hover(G, '#price', at='w:customer'), hl(G, '.check .cell>>0', at='w:customer'),
       hover(G, '#cost', at='w:Our'), hl(G, '.check .cell>>1', at='w:Our'),
       hl(G, '.check .cell>>2', '.check .cell>>3', at='w:keep'), hover(G, '.check .cell>>2', at='w:keep')], post=0.4),
    L(5, f"Put simply: out of every {X('$' + IN(G, 'price'))} a customer pays, {X(g_keep)} stays with us. The strip along the bottom of the check says the same thing.",
      [hl(G, '#micr'), hover(G, '#micr')]),
    L(5, f"Below is the growth plan. Average active business customers grow from {X(g_cust[0])} in Year 1 to {X(g_cust[1])} in Year 2, then "
         f"{X(g_cust[2])}, {X(g_cust[3])}, and {X(g_cust[4])} in Year 5.",
      [hl(None), zm(None, dur=1.0), zm(G, '#tInputs', at=0.8, maxs=1.5, pad=30), hl(G, '#tInputs tr@@Average active', at=0.8),
       hover(G, '#in-cust-0', at='w:from'), hover(G, '#in-cust-1', at='w:Year#2', dur=0.6),
       hover(G, '#in-cust-2', at='w:then', dur=0.5), hover(G, '#in-cust-3', at='p:0.8', dur=0.5), hover(G, '#in-cust-4', at='p:0.88', dur=0.5)]),
    L(5, f"Each customer sends {X(g_cpm[0])} checks a month at first, and {X(g_cpm[2])} from Year 3. Digital marketing grows from "
         f"{X('$' + g_mkt[0])} to {X('$' + g_mkt[4])} a month. Other operating expenses start at zero: that's where staff or hosting could be added.",
      [hl(G, '#tInputs tr@@checks per'), hover(G, '#in-cpm-0'), hl(G, '#tInputs tr@@Digital marketing', at='w:Digital'),
       hover(G, '#in-mkt-0', at='w:Digital'), hover(G, '#in-mkt-4', at='w:to'),
       hl(G, '#tInputs tr@@Other operating', at='w:Other'), hover(G, '#in-other-0', at='w:Other')]),
    L(5, f"The results: {M(KV(G, 'Five-year check revenue'))} in check revenue over five years, from about {_tok(f"{_num(find(KS(G, 'Five-year check revenue'), r'[\d,]+')) / 1e6:.1f} million", say(f"{_num(find(KS(G, 'Five-year check revenue'), r'[\d,]+')) / 1e6:.1f}") + ' million')} checks. "
         f"After check costs and marketing, {M(KV(G, 'Remaining before other costs'))} remains, before any other costs.",
      [hl(None), zm(None, dur=1.0), scr(G, '#kpis', at=0.2, off=200), zm(G, '#kpis', at=2.0, maxs=1.4), hl(G, '#kpis .kpi>>0', at=2.0),
       hover(G, '#kpis .kpi>>0 .v', at=2.0), hl(G, '#kpis .kpi>>3', at='w:After'), hover(G, '#kpis .kpi>>3 .v', at='w:After')]),
    L(5, f"The chart shows where each year's revenue goes. Green is what remains: from Year 3 on, about "
         f"{P(TB(G, 'tProj', 'Remaining as % of revenue', 2))} of revenue.",
      [hl(None), zm(None, dur=1.0), scr(G, 'section.card.chart', at=0.2, off=40), zm(G, 'section.card.chart', at=2.0, maxs=1.2),
       hl(G, '#chart', at='w:Green'), hover(G, '#chart', at='w:Green', dur=1.2)]),
    L(5, f"The table shows the engine behind it. Checks sold grow from {X(TB(G, 'tProj', 'Digital checks sold', 0))} in Year 1 to "
         f"{_tok(TB(G, 'tProj', 'Digital checks sold', 4), 'thirty million') if TB(G, 'tProj', 'Digital checks sold', 4) == '30,000,000' else X(TB(G, 'tProj', 'Digital checks sold', 4))} "
         f"in Year 5, which is {M(TB(G, 'tProj', g_rev_row, 4))} of revenue that year.",
      [hl(None), zm(None, dur=1.0), scr(G, '#tProj', at=0.2, off=120), zm(G, '#tProj', at=2.0, maxs=1.25),
       hl(G, '#tProj tr@@Digital checks sold', at=2.0), hover(G, '#tProj tr@@Digital checks sold', at=2.0),
       hl(G, '#tProj tr@@Revenue at', at='w:which'), hover(G, '#tProj tr@@Revenue at', at='w:which')]),
    L(5, f"That's about {X(TB(G, 'tProj', 'Average monthly revenue', 4))} a month by Year 5. And one row answers a practical question: how many customers are needed just to pay for "
         f"the marketing? Only {X(g_need[0])} in Year 1, and {X(g_need[4])} in Year 5.",
      [hl(G, '#tProj tr@@Average monthly revenue'), hover(G, '#tProj tr@@Average monthly revenue'),
       hl(G, '#tProj tr@@Customers needed', at='w:practical'), hover(G, '#tProj tr@@Customers needed', at='w:practical')]),
    L(5, f"Further down are a year-by-year marketing plan, and the value of one customer at different check volumes.",
      [hl(None), zm(None, dur=1.0), scr(G, '#tPlan', at=0.2, off=140), hl(G, '#tPlan', at=2.0), hover(G, '#tPlan tr@@Year 1', at=2.0),
       scr(G, '#tCustomer', at='w:value', off=200), hl(G, '#tCustomer', at='w:value'),
       hover(G, f'#tCustomer tr@@{g_cpm[0]}', at='w:check')]),
    L(5, f"The note is clear: this is not net profit. Staff, hosting, support and taxes still have to come out. And the biggest assumption is "
         f"customer growth, from {X(g_cust[0])} to {X(g_cust[4])} average active customers in five years.",
      [hl(None), scr(G, '#notes', at=0.2, off=420), zm(G, '#notes', at=2.0, maxs=1.35), hl(G, '#notes p@@Not net profit', at=2.0),
       hover(G, '#notes p@@Not net profit', at=2.0), hl(G, '#notes p@@Customers required', at='w:biggest'),
       hover(G, '#notes p@@Customers required', at='w:biggest')], post=0.4),
    # demo 2: Year 5 customers
    L(5, f"So what happens if we only reach half the customers in Year 5? Let's try it: {X(g_cust[4])} becomes {X('10000')}.",
      [hl(None), zm(None, dur=1.0), scr(G, None, y=0, at=0.0, dur=1.6), zm(G, '#tInputs', at=1.8, maxs=1.5, pad=30), hl(G, '#in-cust-4', at=1.8),
       typ(G, '#in-cust-4', '10000', at='w:becomes')], post=2.0),
    L(5, f"Five-year check revenue drops from {M(KV(G, 'Five-year check revenue'))} to {M(DK('gm_y5cust10000', 'Five-year check revenue'))}. "
         f"This one input moves the whole proposal, so it's the number to watch most closely.",
      [zm(None, dur=1.0), scr(G, '#kpis', at=0.2, off=420), zm(G, '#kpis', at=2.0, maxs=1.4), hl(G, '#kpis .kpi>>0', at=2.0),
       hover(G, '#kpis .kpi>>0 .v', at=2.0)]),
    L(5, "Reset to proposal puts it back.",
      [hl(G, '#resetBtn'), click(G, '#resetBtn', at=0.4), hl(G, '#kpis .kpi>>0', at='p:0.95')], post=0.6),
    L(5, f"Quick recap of GoldenMark Money: {X('$' + IN(G, 'price'))} a check, a {P(g_margin)} gross margin, {M(KV(G, 'Five-year check revenue'))} over five years, "
         f"and it all rests on growing to {X(g_cust[4])} active customers.",
      [zm(G, '#kpis', maxs=1.4), hl(G, '#kpis .kpi>>0'), hover(G, '#kpis .kpi>>0 .v')], post=1.0),

    # ---------------------------------------------------------------- 6 ZSI PAY
    L(6, "The third stream is ZSI PAY.", [hl(None), zm(None, dur=0.6), tab('zsipay', at=0.2)], pre=0.8, post=0.3),
    L(6, "It processes online payments for restaurants and online shops, and earns a percentage of every sale.",
      [hl(Z, 'p.lede'), hover(Z, 'p.lede')]),
    L(6, f"The fee is set here: {P(IN(Z, 'rate') + '%')} of online sales. That's {D(TX(Z, '.fee-per').split(chr(10))[0])} for every "
         f"{X(money_in(TX(Z, '.fee-per'), 1))} processed. Processor and card-network charges are paid separately.",
      [zm(Z, '.fee', maxs=1.6, pad=40), hl(Z, '.fee-rate'), hover(Z, '#rate'), hl(Z, '.fee-per', at='w:That'), hover(Z, '.fee-per', at='w:That'),
       hl(Z, '#feeLine', at='w:Processor'), hover(Z, '#feeLine', at='w:Processor')]),
    L(6, f"Restaurants process an average of {X('$' + IN(Z, 'in-restSales'))} online a month, which earns ZSI PAY {D(money_in(z_rest))} a month each. "
         f"Online shops process {X('$' + IN(Z, 'in-ecomSales'))}, worth {D(money_in(z_ecom))} a month.",
      [hl(None), zm(None, dur=1.0), zm(Z, '#segs', at=0.8, maxs=1.3), hl(Z, '.seg.rest', at=0.8), hover(Z, '#in-restSales', at=0.8),
       hover(Z, '#der-rest', at='w:earns'), hl(Z, '.seg.ecom', at='w:Online'), hover(Z, '#in-ecomSales', at='w:Online'),
       hover(Z, '#der-ecom', at='w:worth')]),
    L(6, f"The plan adds {X(IN(Z, 'in-restNew-0'))} restaurants and {X(IN(Z, 'in-ecomNew-0'))} online shops every year. "
         f"Two optional settings, merchants leaving and processor charges taken from the fee, are both left at zero: the best case.",
      [hl(Z, '.seg.rest .yr-grid', '.seg.ecom .yr-grid'), hover(Z, '#in-restNew-0'), hover(Z, '#in-ecomNew-0', at='w:restaurants'),
       zm(None, at='w:Two', dur=1.0), hl(Z, '.opts', at='w:Two'), hover(Z, '#churn', at='w:merchants'), hover(Z, '#passCost', at='w:processor')]),
    L(6, f"The results: {M(KV(Z, 'Five-year ZSI PAY fee revenue'))} in fee revenue over five years, before operating expenses, from "
         f"{_tok(KV(Z, 'Online payments processed').replace('.0M', ' million'), say(KV(Z, 'Online payments processed').replace('.0M', '').replace('$', '')) + ' million dollars')} "
         f"in payments processed, by {X(KV(Z, 'Merchants at end of Year 5'))} merchants at the end of Year 5.",
      [hl(None), scr(Z, '#kpis', at=0.2, off=200), zm(Z, '#kpis', at=2.0, maxs=1.4), hl(Z, '#kpis .kpi>>0', at=2.0), hover(Z, '#kpis .kpi>>0 .v', at=2.0),
       hl(Z, '#kpis .kpi>>1', at='w:from'), hover(Z, '#kpis .kpi>>1 .v', at='w:from'), hl(Z, '#kpis .kpi>>2', at='w:by'), hover(Z, '#kpis .kpi>>2 .v', at='w:by')]),
    L(6, f"Once all of them are active, ZSI PAY earns {X(KV(Z, 'Monthly revenue at full capacity'))} a month, or {X(money_in(z_full))} a year.",
      [hl(Z, '#kpis .kpi>>3'), hover(Z, '#kpis .kpi>>3 .v')]),
    L(6, f"In the chart, growth slows over time, from {P(TB(Z, 'tProj', 'Annual revenue growth', 1))} in Year 2 to "
         f"{P(TB(Z, 'tProj', 'Annual revenue growth', 4))} in Year 5, because the same number of merchants is added every year. "
         f"Online shops bring in {P(TB(Z, 'tProj', 'E-commerce share of revenue', 0))} of the revenue.",
      [hl(None), zm(None, dur=1.0), scr(Z, 'section.card.chart', at=0.2, off=40), zm(Z, 'section.card.chart', at=2.0, maxs=1.2),
       hl(Z, '#chart', at=2.0), hover(Z, '#chart', at='w:growth', dur=1.4), hl(Z, '.chart .legend', at='w:Online'), hover(Z, '.chart .legend', at='w:Online')]),
    L(6, f"Over five years, restaurants account for {M(z_tot['Restaurant payments'][0])} of payments, and online shops {M(z_tot['E-commerce payments'][0])}. "
         f"And the fee-per-merchant table shows what one business is worth: a shop selling {X(z_big)} a month online pays ZSI PAY "
         f"{D(raw(Z, 'tables', 'tMerchant', z_big)[0])} a month.",
      [hl(None), zm(None, dur=1.0), scr(Z, '.two', at=0.2, off=150), zm(Z, '.two', at=2.0, maxs=1.3), hl(Z, '#tTotals tr@@Restaurant payments', '#tTotals tr@@E-commerce payments', at=2.0),
       hover(Z, '#tTotals tr@@Restaurant payments', at=2.0), hl(Z, f'#tMerchant tr@@{z_big}', at='w:fee-per-merchant'), hover(Z, f'#tMerchant tr@@{z_big}', at='w:fee-per-merchant')]),
    # demo 3: fee
    L(6, f"Now a question every investor should ask. What if competition pushes the fee down from {P(IN(Z, 'rate') + '%')} to {P('0.5%')}? Let's see.",
      [hl(None), zm(None, dur=1.0), scr(Z, None, y=0, at=0.0, dur=1.6), zm(Z, '.fee', at=1.8, maxs=1.5, pad=40), hl(Z, '#rate', at=1.8),
       typ(Z, '#rate', '0.5', at='w:to')], post=2.0),
    L(6, f"Five-year fee revenue falls to {M(DK('zsi_fee05', 'Five-year ZSI PAY fee revenue'))}, and monthly revenue at full capacity to "
         f"{X(DK('zsi_fee05', 'Monthly revenue at full capacity'))}. The fee matters a great deal to this stream.",
      [zm(None, dur=1.0), scr(Z, '#kpis', at=0.2, off=420), zm(Z, '#kpis', at=2.0, maxs=1.4), hl(Z, '#kpis .kpi>>0', at=2.0),
       hover(Z, '#kpis .kpi>>0 .v', at=2.0), hl(Z, '#kpis .kpi>>3', at='w:monthly'), hover(Z, '#kpis .kpi>>3 .v', at='w:monthly')]),
    L(6, f"Reset to proposal brings back {P(IN(Z, 'rate') + '%')}.",
      [hl(Z, '#resetBtn'), click(Z, '#resetBtn', at=0.3), hl(Z, '#kpis .kpi>>0', at='p:0.95')], post=0.6),
    L(6, f"Quick recap of ZSI PAY: {P(IN(Z, 'rate') + '%')} of every online sale, {X(KV(Z, 'Merchants at end of Year 5'))} merchants by Year 5, "
         f"and {M(KV(Z, 'Five-year ZSI PAY fee revenue'))} in fee revenue over five years, before any operating costs.",
      [zm(Z, '#kpis', maxs=1.4), hl(Z, '#kpis .kpi>>0', '#kpis .kpi>>2'), hover(Z, '#kpis .kpi>>0 .v')], post=1.0),

    # ---------------------------------------------------------------- 7 Misc
    L(7, "The last stream is Miscellaneous.", [hl(None), zm(None, dur=0.6), tab('misc', at=0.2)], pre=0.8, post=0.3),
    L(7, f"While selling the main products, the sales team also wins outside projects. The proposal assumes {W(IN(MI, 'in-c-0'))} a year, "
         f"at {X('$' + IN(MI, 'in-value'))} each, with development costing {P(IN(MI, 'in-devPct') + '%')} of the value.",
      [zm(MI, 'section.card', maxs=1.3), hl(MI, '#tInputs', at='w:assumes'), hover(MI, '#in-c-0', at='w:assumes'),
       hl(MI, '.fields .field>>0', at='w:at'), hover(MI, '#in-value', at='w:at'), hl(MI, '.fields .field>>1', at='w:development'),
       hover(MI, '#in-devPct', at='w:development')]),
    L(7, f"So project income is {X(TB(MI, 'tProj', 'Project income', 0))} a year, {X(KV(MI, 'Five-year project income'))} over five years, and "
         f"{X(KV(MI, 'Five-year net revenue'))} net. A small stream, {P(TB('ov', 'tRev', 'Share of combined revenue (part of the year’s total) | Miscellaneous', 5))} "
         f"of combined revenue, but extra income beyond the core products.",
      [zm(MI, '#kpis', maxs=1.4), hl(MI, '#kpis .kpi>>0'), hover(MI, '#kpis .kpi>>0 .v'), hl(MI, '#kpis .kpi>>2', at='w:net'),
       hover(MI, '#kpis .kpi>>2 .v', at='w:net'), zm(None, at='w:small', dur=1.0), hl(MI, 'section.card.chart', at='w:small'),
       scr(MI, '#tProj', at='w:small', off=500, dur=2.4)], post=0.6),

    # ---------------------------------------------------------------- 8 big picture
    L(8, "Back to the Overview, to put it all together.", [hl(None), zm(None, dur=0.6), tab('overview', at=0.2)], pre=0.8, post=0.3),
    L(8, "Now the honest part. The notes at the bottom explain that each bottom line includes different costs.",
      [scr('top', 'section.notes', at=0.0, off=150, dur=2.2), zm('top', 'section.notes', at=2.4, maxs=1.45, pad=40),
       hl('top', 'section.notes p>>0', at=2.4)]),
    L(8, "SaaS takes out all of its expenses, except tax. GoldenMark Money only takes out the check cost and digital marketing. "
         "ZSI PAY has no expenses added yet. And Miscellaneous takes out its development cost.",
      [hl('top', 'section.notes p@@SaaS Platforms'), hover('top', 'section.notes p@@SaaS Platforms'),
       hl('top', 'section.notes p@@GoldenMark Money', at='w:GoldenMark'), hover('top', 'section.notes p@@GoldenMark Money', at='w:GoldenMark'),
       hl('top', 'section.notes p@@ZSI PAY', at='w:ZSI'), hover('top', 'section.notes p@@ZSI PAY', at='w:ZSI'),
       hl('top', 'section.notes p@@Miscellaneous', at='w:Miscellaneous'), hover('top', 'section.notes p@@Miscellaneous', at='w:Miscellaneous')]),
    L(8, "That's why the page calls the combined bottom line an upper bound, the best case. The real profit will be somewhat lower.",
      [hl('top', 'section.notes p@@upper bound'), hover('top', 'section.notes p@@upper bound')], post=0.4),
    L(8, f"So, three assumptions to watch. One: GoldenMark Money is {P(largest_pct)} of combined revenue, and depends on growing from "
         f"{X(g_cust[0])} to {X(g_cust[4])} active customers.",
      [hl(None), zm(None, dur=1.0), scr('top', '#tRev', at=0.2, off=140), zm('top', '#tRev', at=2.2, maxs=1.3),
       hl('top', '#tRev tr@@GoldenMark Money', at=2.2), hover('top', '#tRev tr@@GoldenMark Money', at=2.2)]),
    L(8, f"Two: SaaS needs its sales and marketing cost per new subscription to fall from {X(s_sm[0])} to {X(s_sm[4])}.",
      [hl('top', '#tRev tr@@SaaS Platforms'), hover('top', '#tRev tr@@SaaS Platforms')]),
    L(8, f"Three: ZSI PAY assumes no merchants leave and the full {P(IN(Z, 'rate') + '%')} fee is kept, with no operating costs yet.",
      [hl('top', '#tRev tr@@ZSI PAY'), hover('top', '#tRev tr@@ZSI PAY')]),
    L(8, "None of this is hidden. Each one is an input you can change, and you've just seen how the numbers respond.",
      [hl(None), zm(None, dur=1.2), scr('top', None, y=0, at=0.6, dur=2.4)], post=0.4),
    L(8, f"In summary: four revenue streams, {M(c5y)} in combined revenue over five years, {M(y5)} in Year 5, "
         f"and a best-case bottom line of {M(bot)}.",
      [zm('top', '#kpis', maxs=1.45), hl('top', ov_kpi(0)), hl('top', ov_kpi(1), at='w:Year'), hl('top', ov_kpi(2), at='w:best-case')]),
    L(8, "Scan the code to open the live calculator yourself, change any assumption, and test the numbers. Thank you for watching.",
      [hl(None), zm(None, dur=1.0), A('endcard', at=0.0)], post=5.0),
]


# ------------------------------------------------------------- checks ---
def display_text(text):
    """Subtitle text: {shown|spoken} -> shown."""
    return re.sub(r'\{([^}|]*)\|[^}]*\}', r'\1', text)


def check():
    """No number may reach the narration except through the helpers above."""
    bad = []
    for i, ln in enumerate(LINES):
        rest = re.sub(r'\{[^}|]*\|[^}]*\}', '', ln['text'])
        rest = re.sub(r'\bYear [1-5]\b', '', rest)
        if re.search(r'\d', rest):
            bad.append((i, rest))
    if bad:
        raise SystemExit('numbers not taken from numbers.json: ' + repr(bad))
    return True


if __name__ == '__main__':
    check()
    words = sum(len(display_text(ln['text']).split()) for ln in LINES)
    from engine import parse_line
    chars = sum(len(' '.join(sp for _, sp in parse_line(ln['text']))) for ln in LINES)
    print(f'{len(LINES)} lines, {words} words, {chars} spoken characters, numbers used: {len(USED)}')
    for ln in LINES[:3]:
        print(display_text(ln['text']))
