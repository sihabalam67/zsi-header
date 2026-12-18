#!/usr/bin/env python3
"""Outlier analysis of collected US money-education videos (videos.csv + channels.csv from collect.py).

    python3 channel/research/competitors/analyze.py      # writes report.md + top50.csv next to this file

Outlier score = views / channel subscribers. Only real collected numbers are used; anything not in the data is
reported as "missing". Filters: English or unknown audio language, money topic in the title or tags, not a kids/toy
video, channel with >= 1,000 subscribers (tiny channels make the ratio meaningless) and >= 10,000 views.
"""
import csv
import json
import datetime as dt
import os
import re
import statistics as stats
from collections import Counter, defaultdict
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
ET = ZoneInfo('America/New_York')
MONEY = re.compile(r'money|sav(e|ing)|budget|credit|debt|invest|stock|401|ira\b|retire|tax|income|side hustle|rich|'
                   r'millionaire|billionaire|salary|paycheck|bank|loan|mortgage|house|rent|inflation|price|\$|dollar|'
                   r'wealth|financ|fund|etf|dividend|crypto|bitcoin|gold|econom|recession|net worth|frugal|cost of',
                   re.I)
KIDS = re.compile(r'\bkids?\b|toy|cartoon|nursery|song for|#shorts? ?#funny|piggy|roblox|minecraft|prank|gta|makeup|biography|wiki|\bage\b|height|'
                  r'celebrity|lakh|rupay|rupee|crore|\bpost office\b|raj shamani|navy seal|bhoot|#fyp|meme|lifestyle and|partner, family', re.I)
NONLATIN = re.compile(r'[\u0900-\u0DFF\u0600-\u06FF\u0400-\u04FF\u4E00-\u9FFF\u3040-\u30FF\uAC00-\uD7AF]')
TOPICS = [  # first match wins
    ('economy / prices / recession', r'inflation|recession|econom|price|crash|cost of living|tariff|crisis|bubble|dollar|\bfed\b|government|america|china|elite|collapse|debt spiral'),
    ('credit cards / credit score', r'credit card|credit score|build credit|\bcredit\b'),
    ('debt / loans', r'debt|loan|student loan|mortgage|car payment'),
    ('retirement (401k/IRA/Social Security)', r'401|\bira\b|roth|retire|social security|pension'),
    ('investing / stocks / index funds', r'invest|stock|index fund|etf|s&p|dividend|portfolio|compound'),
    ('crypto / gold', r'crypto|bitcoin|gold|silver'),
    ('side hustle / make money', r'side hustle|make money|passive income|online business|earn \$|per day|per month'),
    ('saving / budgeting / frugal', r'sav(e|ing)|budget|frugal|emergency fund|paycheck|spend'),
    ('housing / rent', r'house|home|rent|real estate|apartment'),
    ('rich mindset / habits / net worth', r'rich|millionaire|billionaire|wealth|net worth|habit|mindset|poor'),
    ('taxes', r'tax'),
    ('jobs / salary', r'salary|job|career|raise|paid'),
]


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def topic(title, tags):
    for s in (title.lower(), f'{title} {tags}'.lower()):  # title first: big channels reuse the same tags everywhere
        for name, rx in TOPICS:
            if re.search(rx, s):
                return name
    return 'other money'


FEATS = {
    'has a number': r'\d',
    'has $': r'\$',
    'has %': r'%',
    'is a question (?)': r'\?',
    'has brackets ( ) or [ ]': r'[\(\[]',
    '"How" / "How to"': r'\bhow\b',
    '"Why"': r'\bwhy\b',
    '"You/Your"': r'\byou(r)?\b',
    'first person "I/My"': r'\b(i|my|i\'m)\b',
    'negative / warning (never, stop, don\'t, mistake, wrong)': r'never|stop|don\'?t|mistake|wrong|avoid|worst|trap',
    'year in title (2025/2026)': r'202[5-7]',
    'ALL-CAPS word': r'\b[A-Z]{3,}\b',
    'emoji': r'[\U0001F300-\U0001FAFF☀-➿]',
    'list ("N ways/things/tips")': r'\b\d+\s+(ways|things|tips|habits|rules|steps|mistakes|reasons|signs)',
    '"vs"': r'\bvs\.?\b',
    '#shorts': r'#shorts?',
}


STYLE_RX = re.compile(r'animat|cartoon|infograph|visuali[sz]|motion graphic|whiteboard|stick ?figure|explained|explainer|in \\d+ (?:seconds|minutes)|then vs now|then and now', re.I)
FACE_RX = re.compile(r"\\b(?:I|I'm|I've|my|me|we|our)\\b|vlog|reacts?|podcast|interview|day in (?:the|my) life", re.I)


def style_review():
    p = os.path.join(HERE, 'style_channels.json')  # channel_id -> {"style": "animated"|"face"|"other", "title":..., "note":...}
    return json.load(open(p)) if os.path.exists(p) else {}


def main():
    vids = list(csv.DictReader(open(os.path.join(HERE, 'videos.csv'), encoding='utf-8')))
    chans = {r['channel_id']: r for r in csv.DictReader(open(os.path.join(HERE, 'channels.csv'), encoding='utf-8'))}
    rows = []
    for v in vids:
        c = chans.get(v['channel_id'], {})
        subs, views = num(c.get('subs')), num(v['views'])
        lang = (v['language'] or '').lower()
        if not subs or not views or subs < 1000 or views < 10000:
            continue
        if lang and not lang.startswith('en'):
            continue
        if not MONEY.search(v['title'] + ' ' + v['tags']) or KIDS.search(v['title'] + ' ' + v['tags'][:200]) or NONLATIN.search(v['title']):
            continue
        if c.get('country', '') not in ('US', ''):
            continue
        dur = num(v['duration_s']) or 0
        t = dt.datetime.fromisoformat(v['published_at'].replace('Z', '+00:00')).astimezone(ET)
        rows.append(dict(v, subs=int(subs), views=int(views), score=views / subs, dur=dur, short=dur <= 180,
                         country=c.get('country', ''), day=t.strftime('%a'), hour=t.hour, topic=topic(v['title'], v['tags'])))
    rows.sort(key=lambda r: -r['score'])
    out = [f'# US money-education outliers (free YouTube Data API)\n',
           f'Collected: {len(vids)} videos; usable after filters: {len(rows)} '
           f'({sum(r["short"] for r in rows)} Shorts <=3 min, {sum(not r["short"] for r in rows)} long). '
           f'Channels: {len(chans)}. Outlier score = views / subscribers.\n']
    for label, group in (('ALL', rows), ('LONG (>3 min)', [r for r in rows if not r['short']]),
                         ('SHORTS (<=3 min)', [r for r in rows if r['short']])):
        if len(group) < 20:
            out.append(f'\n## {label}: only {len(group)} videos, too few to analyze (missing data)\n')
            continue
        top = group[:50]
        rest = group[len(top):] or group
        out.append(f'\n## {label}: top {len(top)} of {len(group)} by outlier score\n')
        out.append('| # | Title | Channel | Views | Subs | Outlier | Length | Topic |\n|---|---|---|---|---|---|---|---|')
        for i, r in enumerate(top, 1):
            out.append(f'| {i} | {r["title"][:80].replace("|", "/")} | {r["channel_title"][:25]} | {r["views"]:,} | {r["subs"]:,} '
                       f'| {r["score"]:.1f}x | {int(r["dur"]//60)}:{int(r["dur"]%60):02d} | {r["topic"]} |')
        out.append('\n**Title features (top 50 vs the rest):**\n\n| Feature | Top 50 | Rest | Lift |\n|---|---|---|---|')
        feats = []
        for name, rx in FEATS.items():
            a = sum(bool(re.search(rx, r['title'], re.I if name != 'ALL-CAPS word' else 0)) for r in top) / len(top)
            b = sum(bool(re.search(rx, r['title'], re.I if name != 'ALL-CAPS word' else 0)) for r in rest) / len(rest)
            feats.append((a - b, name, a, b))
        for d, name, a, b in sorted(feats, reverse=True):
            out.append(f'| {name} | {a:.0%} | {b:.0%} | {"+" if d >= 0 else ""}{d*100:.0f} pts |')
        dur_top = [r['dur'] for r in top]
        out.append(f'\n**Length:** top 50 median {stats.median(dur_top)/60:.1f} min '
                   f'(middle half {sorted(dur_top)[len(dur_top)//4]/60:.1f}-{sorted(dur_top)[3*len(dur_top)//4]/60:.1f} min); '
                   f'rest median {stats.median([r["dur"] for r in rest])/60:.1f} min.')
        byday = defaultdict(list)
        for r in group:
            byday[r['day']].append(r['score'])
        out.append('\n**Upload day (US Eastern), median outlier score and count:** ' + ', '.join(
            f'{d} {stats.median(byday[d]):.2f}x (n={len(byday[d])})' for d in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'] if byday[d]))
        hours = Counter(r['hour'] for r in top)
        out.append('\n**Upload hour (ET) of the top 50:** ' + ', '.join(f'{h}:00 x{n}' for h, n in sorted(hours.items(), key=lambda x: -x[1])[:6]))
        bytopic = defaultdict(list)
        for r in group:
            bytopic[r['topic']].append(r['score'])
        tops = Counter(r['topic'] for r in top)
        out.append('\n**Topics:**\n\n| Topic | Videos | In top 50 | Median outlier |\n|---|---|---|---|')
        for tname, sc in sorted(bytopic.items(), key=lambda x: -stats.median(x[1])):
            out.append(f'| {tname} | {len(sc)} | {tops.get(tname, 0)} | {stats.median(sc):.2f}x |')
        tagc = Counter(t.strip().lower() for r in top for t in r['tags'].split('|') if t.strip())
        out.append('\n**Most used tags in the top 50:** ' + ', '.join(f'{t} ({n})' for t, n in tagc.most_common(30)))
    # STYLE MATCH (owner, Dec 18): channels that make videos like ours - faceless animated / data-viz explainers.
    rev = style_review()
    matched = [r for r in rows if rev.get(r['channel_id'], {}).get('style') == 'animated']
    cand = {}
    for r in rows:
        if r['channel_id'] in rev:
            continue
        txt = r['title'] + ' ' + r['tags'] + ' ' + r['channel_title'] + ' ' + r.get('query', '')
        if STYLE_RX.search(txt) and not FACE_RX.search(r['title']):
            cand.setdefault(r['channel_id'], r)
    style_out = ['\n## STYLE MATCH: faceless animated / data-viz money explainers (our format)\n',
                 f'Channels reviewed as animated (style_channels.json, thumbnails checked by eye): '
                 f'{sum(1 for v in rev.values() if v.get("style") == "animated")}; reviewed as other: '
                 f'{sum(1 for v in rev.values() if v.get("style") != "animated")}; unreviewed candidates: {len(cand)}.\n']
    for label, grp in (('Long', [r for r in matched if not r['short']]), ('Shorts', [r for r in matched if r['short']])):
        style_out.append(f'\n### {label}: top {min(30, len(grp))} of {len(grp)} from confirmed animated channels\n')
        style_out.append('| # | Title | Channel | Views | Subs | Outlier | Length | Topic |\n|---|---|---|---|---|---|---|---|')
        for i, r in enumerate(grp[:30], 1):
            style_out.append(f'| {i} | {r["title"][:80].replace("|", "/")} | {r["channel_title"][:25]} | {r["views"]:,} | {r["subs"]:,} '
                             f'| {r["score"]:.1f}x | {int(r["dur"]//60)}:{int(r["dur"]%60):02d} | {r["topic"]} |')
    style_out.append('\n### Candidates to review next (best outlier per unreviewed channel; check the thumbnail, then add to style_channels.json)\n')
    style_out.append('| Channel id | Channel | Best title | Outlier | Thumbnail |\n|---|---|---|---|---|')
    for cid, r in sorted(cand.items(), key=lambda x: -x[1]['score'])[:40]:
        style_out.append(f'| {cid} | {r["channel_title"][:25]} | {r["title"][:70].replace("|", "/")} | {r["score"]:.1f}x | {r["thumb_url"]} |')
    out[2:2] = style_out  # put our-format section first, right after the header
    open(os.path.join(HERE, 'report.md'), 'w').write('\n'.join(out) + '\n')
    with open(os.path.join(HERE, 'top50.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['rank', 'video_id', 'title', 'channel', 'views', 'subs', 'outlier', 'duration_s', 'published_et_day', 'hour_et', 'topic', 'thumb_url'])
        for i, r in enumerate(rows[:200], 1):
            w.writerow([i, r['video_id'], r['title'], r['channel_title'], r['views'], r['subs'], f'{r["score"]:.2f}', int(r['dur']), r['day'], r['hour'], r['topic'], r['thumb_url']])
    print(f'usable={len(rows)} report.md written')


if __name__ == '__main__':
    main()
