"""Our channel per video from the free YouTube Analytics API (CTR/impressions are not in the API: 'missing')."""
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'youtube'))
from upload import client
from googleapiclient.discovery import build
yt = client(); ya = build('youtubeAnalytics', 'v2', credentials=yt._http.credentials, cache_discovery=False)
ids = json.load(open(os.path.join(ROOT, 'channel', 'out', 'video_ids.json'))); name = {v: k for k, v in ids.items()}
r = ya.reports().query(ids='channel==MINE', startDate='2026-10-01', endDate='2026-12-01', dimensions='video',
                       metrics='views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,likes,comments',
                       sort='-views', maxResults=200).execute()
meta = {}
vl = list(name)
for i in range(0, len(vl), 50):
    for v in yt.videos().list(part='snippet,contentDetails', id=','.join(vl[i:i+50])).execute()['items']:
        meta[v['id']] = (v['snippet']['title'], v['snippet']['publishedAt'][:10])
with open(os.path.join(HERE, 'my_channel.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['name', 'title', 'published', 'views', 'watch_min', 'avg_view_s', 'avg_view_pct', 'subs_gained', 'likes', 'comments', 'ctr'])
    for vid, views, mins, avd, avp, subs, likes, com in r.get('rows', []):
        t, p = meta.get(vid, ('?', '?'))
        w.writerow([name.get(vid, vid), t, p, views, mins, avd, round(avp, 1), subs, likes, com, 'missing'])
print('rows', len(r.get('rows', [])))
