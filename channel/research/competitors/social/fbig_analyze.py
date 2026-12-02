"""Facebook + Instagram analysis of the owner's Apify downloads (account 2, Sep-Dec 2026).
Usage: python3 -I fbig_analyze.py <folder with facebook-posts1.json, facebook-posts2.json, facebook-pages.csv, instagram-reels.json>
Writes fb_videos.csv, ig_reels.csv and report.md next to this script. Real numbers only."""
import csv, json, os, re, statistics as st, sys, datetime as dt
from collections import Counter, defaultdict
from zoneinfo import ZoneInfo
ET = ZoneInfo('America/New_York'); SRC = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
pages = {p['pageName'].lower(): float(p['followers']) for p in csv.DictReader(open(os.path.join(SRC, 'facebook-pages.csv'))) if p['followers']}
posts = {}
for f in ('facebook-posts1.json', 'facebook-posts2.json'):
    for r in json.load(open(os.path.join(SRC, f))):
        if r.get('error') or not r.get('postId'): continue
        posts[r['postId']] = r
def n(x):
    try: return float(x)
    except (TypeError, ValueError): return 0.0
def when(ts): return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).astimezone(ET)
fb = []
for r in posts.values():
    t = when(r['timestamp'])
    if t.year < 2026: continue
    fol = pages.get(r['pageName'].lower())
    eng = n(r.get('likes')) + n(r.get('comments')) + n(r.get('shares'))
    kind = 'reel' if '/reel/' in r.get('url', '') else ('video' if str(r.get('isVideo')) == 'True' else ('link' if r.get('link') else 'photo/text'))
    fb.append(dict(page=r['pageName'], url=r.get('url'), kind=kind, views=n(r.get('viewsCount')), eng=eng, shares=n(r.get('shares')),
                   followers=fol, day=t.strftime('%a'), hour=t.hour, text=(r.get('text') or '').replace('\n', ' ')[:200]))
ig = []
for r in json.load(open(os.path.join(SRC, 'instagram-reels.json'))):
    t = when(r['taken_at'])
    ig.append(dict(acct=r['owner_username'], url=r['post_url'], plays=n(r['play_count']), likes=n(r['like_count']), comments=n(r['comment_count']),
                   dur=n(r['duration']), day=t.strftime('%a'), hour=t.hour, cap=(r.get('caption') or '').replace('\n', ' ')[:200]))
out = ['# Facebook + Instagram (owner Apify account 2, Sep-Dec 2026)\n']
# --- Facebook
med = defaultdict(list)
for p in fb:
    if p['views']: med[p['page']].append(p['views'])
for p in fb:
    m = st.median(med[p['page']]) if len(med[p['page']]) >= 5 else None
    p['mult'] = p['views'] / m if m and p['views'] else None
    p['vpf'] = p['views'] / p['followers'] if p['followers'] and p['views'] else None
    p['epf'] = p['eng'] / p['followers'] * 1000 if p['followers'] else None
kinds = Counter(p['kind'] for p in fb)
out.append(f"## Facebook: {len(fb)} posts from 2026, {len(pages)} pages with follower counts. Types: {dict(kinds)}\n")
out.append('| Type | Posts | Median engagement per 1,000 followers | Median views |\n|---|---|---|---|')
for k in kinds:
    g = [p for p in fb if p['kind'] == k]
    e = [p['epf'] for p in g if p['epf'] is not None]; v = [p['views'] for p in g if p['views']]
    out.append(f"| {k} | {len(g)} | {st.median(e):.2f} | {f'{st.median(v):,.0f}' if v else 'missing'} |")
vids = sorted([p for p in fb if p['vpf']], key=lambda p: -p['vpf'])
out.append(f"\n**Top 25 Facebook videos/Reels by views ÷ page followers ({len(vids)} with views):**\n\n| # | Page | Views | Followers | Views/followers | x page median | Type | First words |\n|---|---|---|---|---|---|---|---|")
for i, p in enumerate(vids[:25], 1):
    out.append(f"| {i} | {p['page']} | {p['views']:,.0f} | {p['followers']:,.0f} | {p['vpf']:.2f} | {p['mult'] and f'{p[chr(109)+chr(117)+chr(108)+chr(116)]:.1f}x' or '-'} | {p['kind']} | {p['text'][:90].replace('|','/')} |")
bd = defaultdict(list)
for p in vids: bd[p['day']].append(p['mult'] or 0)
out.append('\nFacebook video day (ET), median x page median: ' + ', '.join(f"{d} {st.median(bd[d]):.2f} (n={len(bd[d])})" for d in ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'] if bd[d]))
top = [p for p in vids[:50]]
out.append('Top-50 video hours (ET): ' + ', '.join(f'{h}:00 x{c}' for h, c in Counter(p['hour'] for p in top).most_common(6)))
# --- Instagram
imed = defaultdict(list)
for r in ig: imed[r['acct']].append(r['plays'])
for r in ig: r['mult'] = r['plays'] / st.median(imed[r['acct']]) if st.median(imed[r['acct']]) else None
out.append(f"\n## Instagram Reels: {len(ig)} from {dict(Counter(r['acct'] for r in ig))} (no follower counts: score = plays ÷ that account's median plays)\n")
ig.sort(key=lambda r: -(r['mult'] or 0))
out.append('| # | Account | Plays | x account median | Length | First words |\n|---|---|---|---|---|---|')
for i, r in enumerate(ig[:25], 1):
    out.append(f"| {i} | {r['acct']} | {r['plays']:,.0f} | {r['mult']:.1f}x | {r['dur']:.0f}s | {r['cap'][:90].replace('|','/')} |")
top, rest = ig[:40], ig[40:]
out.append(f"\nInstagram length: top 40 median {st.median(r['dur'] for r in top):.0f}s vs rest {st.median(r['dur'] for r in rest):.0f}s.")
bd = defaultdict(list)
for r in ig: bd[r['day']].append(r['mult'])
out.append('Instagram day (ET), median x account median: ' + ', '.join(f"{d} {st.median(bd[d]):.2f} (n={len(bd[d])})" for d in ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'] if bd[d]))
out.append('Top-40 hours (ET): ' + ', '.join(f'{h}:00 x{c}' for h, c in Counter(r['hour'] for r in top).most_common(6)))
for name, rows, cols in (('fb_videos.csv', fb, ['page','kind','views','eng','shares','followers','vpf','mult','day','hour','url','text']),
                         ('ig_reels.csv', ig, ['acct','plays','likes','comments','dur','mult','day','hour','url','cap'])):
    with open(os.path.join(HERE, name), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore'); w.writeheader(); w.writerows(rows)
open(os.path.join(HERE, 'report.md'), 'w').write('\n'.join(out) + '\n')
print('fb', len(fb), 'ig', len(ig))
