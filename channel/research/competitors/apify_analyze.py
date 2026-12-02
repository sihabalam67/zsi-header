#!/usr/bin/env python3
"""Merge the owner's Apify scrape (apify/all_unique_videos.csv: 4,889 videos from big US money channels, Dec 2026)
with our free-API collection (videos.csv/channels.csv) and rank outliers two ways:
  1. outlier score = views / channel subscribers (the owner's definition)
  2. channel multiple = views / that channel's median views (beats its own normal; fair for big channels)
Writes apify_report.md. Real numbers only; missing fields are reported as missing."""
import csv, datetime as dt, os, re, statistics as st, sys
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import analyze as A
csv.field_size_limit(10**9)


def n(x):
    try: return float(x)
    except (TypeError, ValueError): return None


rows = {}
for r in csv.DictReader(open(os.path.join(HERE, 'apify', 'all_unique_videos.csv'), encoding='utf-8', errors='replace')):
    if r['_source'] == 'cointheoryhq' or not r['publishedAt']: continue
    v, s, d = n(r['viewCount']), n(r['channelSubscribers']), n(r['durationSeconds'])
    if not v or not s or s < 1000 or v < 10000: continue
    if A.KIDS.search(r['title']) or not A.MONEY.search(r['title'] + ' ' + r['tags'][:300]) and r['_source'] == 'competitors_run2' and False: continue
    rows[r['videoId']] = dict(id=r['videoId'], title=r['title'], ch=r['channelTitle'], subs=s, views=v, dur=d or 0,
                              pub=r['publishedAt'], tags=r['tags'], src='apify')
chans = {c['channel_id']: c for c in csv.DictReader(open(os.path.join(HERE, 'channels.csv'), encoding='utf-8'))}
for r in csv.DictReader(open(os.path.join(HERE, 'videos.csv'), encoding='utf-8')):
    c = chans.get(r['channel_id'], {}); v, s = n(r['views']), n(c.get('subs'))
    if r['video_id'] in rows or not v or not s or s < 1000 or v < 10000: continue
    if c.get('country', '') not in ('US', '') or A.NONLATIN.search(r['title']) or A.KIDS.search(r['title'] + ' ' + r['tags'][:200]) \
            or not A.MONEY.search(r['title'] + ' ' + r['tags']): continue
    rows[r['video_id']] = dict(id=r['video_id'], title=r['title'], ch=r['channel_title'], subs=s, views=v,
                               dur=n(r['duration_s']) or 0, pub=r['published_at'], tags=r['tags'], src='api')
R = [r for r in rows.values() if not A.NONLATIN.search(r['title'])]
bych = defaultdict(list)
for r in R: bych[r['ch']].append(r['views'])
for r in R:
    r['score'] = r['views'] / r['subs']
    med = st.median(bych[r['ch']]); r['mult'] = r['views'] / med if len(bych[r['ch']]) >= 10 and med else None
    t = dt.datetime.fromisoformat(r['pub'].replace('Z', '+00:00')).astimezone(A.ET)
    r['day'], r['hour'], r['short'], r['topic'] = t.strftime('%a'), t.hour, r['dur'] <= 180, A.topic(r['title'], r['tags'])
    r['year'] = t.year
out = [f"# Merged outliers: Apify (big US money channels) + free API (Dec 2, 2026)\n",
       f"Videos: {len(R)} ({sum(r['src']=='apify' for r in R)} Apify, {sum(r['src']=='api' for r in R)} API), "
       f"{len(bych)} channels. Long: {sum(not r['short'] for r in R)}, Shorts: {sum(r['short'] for r in R)}.\n"]


def block(title, group, key, fmt):
    group = sorted([r for r in group if r[key] is not None], key=lambda r: -r[key])
    if len(group) < 30:
        out.append(f'\n## {title}: missing (only {len(group)} videos)\n'); return
    top, rest = group[:50], group[50:]
    out.append(f'\n## {title}: top 50 of {len(group)}\n\n| # | Title | Channel | Views | Subs | Score | Length | Year | Topic |\n|---|---|---|---|---|---|---|---|---|')
    for i, r in enumerate(top, 1):
        out.append(f"| {i} | {r['title'][:78].replace('|','/')} | {r['ch'][:22]} | {int(r['views']):,} | {int(r['subs']):,} | {fmt(r)} | "
                   f"{int(r['dur']//60)}:{int(r['dur']%60):02d} | {r['year']} | {r['topic']} |")
    out.append('\n| Title feature | Top 50 | Rest | Lift |\n|---|---|---|---|')
    fs = []
    for name, rx in A.FEATS.items():
        fl = 0 if name == 'ALL-CAPS word' else re.I
        a = sum(bool(re.search(rx, r['title'], fl)) for r in top) / len(top); b = sum(bool(re.search(rx, r['title'], fl)) for r in rest) / max(1, len(rest))
        fs.append((a - b, name, a, b))
    for d, name, a, b in sorted(fs, reverse=True):
        out.append(f'| {name} | {a:.0%} | {b:.0%} | {"+" if d>=0 else ""}{d*100:.0f} pts |')
    d = sorted(r['dur'] for r in top)
    out.append(f"\nLength: top 50 median {st.median(d)/60:.1f} min (middle half {d[len(d)//4]/60:.1f}-{d[3*len(d)//4]/60:.1f}); rest median {st.median([r['dur'] for r in rest])/60:.1f} min.")
    bd = defaultdict(list)
    for r in group: bd[r['day']].append(r[key])
    out.append('Day (ET), median score: ' + ', '.join(f"{x} {st.median(bd[x]):.2f} (n={len(bd[x])})" for x in ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'] if bd[x]))
    out.append('Top-50 hours (ET): ' + ', '.join(f'{h}:00 x{c}' for h, c in Counter(r['hour'] for r in top).most_common(6)))
    bt = defaultdict(list)
    for r in group: bt[r['topic']].append(r[key])
    tt = Counter(r['topic'] for r in top)
    out.append('\n| Topic | Videos | In top 50 | Median score |\n|---|---|---|---|')
    for t, sc in sorted(bt.items(), key=lambda x: -st.median(x[1])):
        out.append(f'| {t} | {len(sc)} | {tt.get(t,0)} | {st.median(sc):.2f} |')


L = [r for r in R if not r['short']]; S = [r for r in R if r['short']]
block('LONG, outlier score (views / subs)', L, 'score', lambda r: f"{r['score']:.1f}x")
block('LONG, channel multiple (views / channel median), big channels only', [r for r in L if r['src']=='apify'], 'mult', lambda r: f"{r['mult']:.1f}x med")
block('SHORTS, outlier score (views / subs)', S, 'score', lambda r: f"{r['score']:.1f}x")
block('SHORTS, channel multiple, big channels only', [r for r in S if r['src']=='apify'], 'mult', lambda r: f"{r['mult']:.1f}x med")
open(os.path.join(HERE, 'apify_report.md'), 'w').write('\n'.join(out) + '\n')
print('ok', len(R))
