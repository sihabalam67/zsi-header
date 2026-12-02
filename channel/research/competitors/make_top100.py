"""Top-100 outlier links (60 long + 40 Shorts) from the merged data, for the transcript scrape."""
import csv, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
src = open(os.path.join(HERE, 'apify_analyze.py')).read().split('out = [f"# Merged')[0]
ns = {'__file__': os.path.join(HERE, 'apify_analyze.py'), '__name__': 'x'}
exec(src, ns)
R = ns['R']
NOISE = re.compile(r'jewell|kannada|rachel zane|wimbledon|vietnam|navy seal|napoleon hill|audiobook|prayer|cruise|gta|bhopal|'
                   r'teenager 🌷|money vs knowledge|#july|lakshmi|ugc|\bemi\b|chintu|month end|wiki|biography|e-bike|gaming setup|gold bars|gold trend|jio|groww|zerodha|babyface|canada|official video|sports bike|how much time did you save', re.I)
ok = [r for r in sorted(R, key=lambda r: -r['score']) if not NOISE.search(r['title'] + ' ' + r['ch'])]
long, short = [r for r in ok if not r['short']][:60], [r for r in ok if r['short']][:40]
with open(os.path.join(HERE, 'transcripts_top100.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['rank', 'type', 'url', 'title', 'channel', 'views', 'subs', 'outlier'])
    for i, r in enumerate(long + short, 1):
        w.writerow([i, 'short' if r['short'] else 'long', f"https://www.youtube.com/watch?v={r['id']}", r['title'], r['ch'],
                    int(r['views']), int(r['subs']), f"{r['score']:.1f}"])
open(os.path.join(HERE, 'transcripts_top100_urls.txt'), 'w').write(
    '\n'.join(f"https://www.youtube.com/watch?v={r['id']}" for r in long + short) + '\n')
for i, r in enumerate(long + short, 1):
    print(i, 'S' if r['short'] else 'L', f"{r['score']:.0f}x", r['title'][:68], '|', r['ch'][:18])
