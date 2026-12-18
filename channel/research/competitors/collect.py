#!/usr/bin/env python3
"""Daily competitor collector for US money-education YouTube (free official YouTube Data API only).

    python3 channel/research/competitors/collect.py            # spend up to the daily research budget
    python3 channel/research/competitors/collect.py --budget 500

Budget: the API gives 10,000 units/day per project, shared with our uploads (~1,650 units per video). The owner
asked for 70% of the day on research, so the default budget is 7,000 units and the run stops early when the API
says the quota is used up. Run it late in the day (after uploads); the quota resets at midnight Pacific.
Costs: search.list = 100 units (50 results), videos.list = 1, channels.list = 1 (50 ids each).

Data piles up across days in videos.csv / channels.csv (one row per id, refreshed when seen again), so the
analysis gets better every day. Rotates through QUERIES so each day covers new searches (state in state.json).
"""
import csv
import datetime as dt
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'youtube'))
from upload import client  # noqa: E402
from googleapiclient.errors import HttpError  # noqa: E402

QUERIES = [  # Dec 18 (owner): research channels that make videos LIKE OURS - faceless, animated / motion-graphics /
    # data-viz money explainers made with code or animation tools - not talking-head channels.
    'money explained animation', 'personal finance animated', 'how money works animated', 'economics explained animation',
    'animated finance explainer', 'finance motion graphics', 'money infographic video', 'data visualization money',
    'stick figure finance', 'whiteboard animation money', 'cartoon money explained', 'inflation explained animation',
    'credit score explained animation', 'compound interest animation', 'how banks work animated', 'stock market explained animation',
    '401k explained animated', 'social security explained animation', 'taxes explained animated', 'how credit cards work animation',
    'why is everything so expensive explained', 'cost of living explained animation', 'housing crisis explained animation',
    'recession explained animation', 'how the rich avoid taxes explained', 'debt explained animation', 'budgeting animated',
    'how to save money animated', 'side hustle explained animation', 'faceless finance channel', 'money facts shorts animation',
    'price then vs now', 'what $100 buys then and now', 'inflation then vs now', 'how much things cost in 1970 vs today',
    'net worth explained animation', 'gold explained animation', 'bitcoin explained animation', 'interest rates explained animated',
    'how mortgages work animation', 'car loan explained animation', 'student loans explained animation', 'minimum wage explained',
    'why rent is so high explained', 'how billionaires make money explained', 'economy explained simply', 'money psychology animated',
    'financial literacy animation', 'money lessons animated story', 'animated money story',
]
FIELDS_V = ['video_id', 'channel_id', 'channel_title', 'title', 'published_at', 'duration_s', 'views', 'likes', 'comments',
            'tags', 'category_id', 'language', 'thumb_url', 'query', 'first_seen', 'last_seen']
FIELDS_C = ['channel_id', 'title', 'subs', 'videos', 'total_views', 'country', 'last_seen']
VCSV, CCSV, STATE, LOG = (os.path.join(HERE, n) for n in ('videos.csv', 'channels.csv', 'state.json', 'runs.log'))


def iso_dur(s):
    import re
    m = re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', s or '')
    if not m:
        return ''
    d, h, mi, se = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + se


def load(path, key):
    if not os.path.exists(path):
        return {}
    return {r[key]: r for r in csv.DictReader(open(path, newline='', encoding='utf-8'))}


def save(path, fields, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows.values())


def main():
    budget = int(sys.argv[sys.argv.index('--budget') + 1]) if '--budget' in sys.argv else 7000
    yt = client()
    videos, channels = load(VCSV, 'video_id'), load(CCSV, 'channel_id')
    state = json.load(open(STATE)) if os.path.exists(STATE) else {'next_query': 0, 'page_tokens': {}}
    today = dt.date.today().isoformat()
    since = (dt.datetime.utcnow() - dt.timedelta(days=365)).strftime('%Y-%m-%dT00:00:00Z')
    used, new_ids, stop = 0, [], ''
    try:
        while used + 100 + 4 <= budget:  # keep room for the cheap stats calls below
            qi = state['next_query'] % len(QUERIES)
            q = QUERIES[qi]
            tok = state['page_tokens'].get(q)
            r = yt.search().list(part='id', q=q, type='video', regionCode='US', relevanceLanguage='en', maxResults=50,
                                 order='viewCount', publishedAfter=since, pageToken=tok or None).execute()
            used += 100
            ids = [i['id']['videoId'] for i in r.get('items', [])]
            for vid_chunk in [ids[i:i + 50] for i in range(0, len(ids), 50)]:
                vr = yt.videos().list(part='snippet,statistics,contentDetails', id=','.join(vid_chunk)).execute()
                used += 1
                for v in vr.get('items', []):
                    sn, st = v['snippet'], v.get('statistics', {})
                    old = videos.get(v['id'], {})
                    videos[v['id']] = dict(
                        video_id=v['id'], channel_id=sn['channelId'], channel_title=sn.get('channelTitle', ''),
                        title=sn.get('title', ''), published_at=sn.get('publishedAt', ''),
                        duration_s=iso_dur(v.get('contentDetails', {}).get('duration')), views=st.get('viewCount', ''),
                        likes=st.get('likeCount', ''), comments=st.get('commentCount', ''),
                        tags='|'.join(sn.get('tags', [])[:30]), category_id=sn.get('categoryId', ''),
                        language=sn.get('defaultAudioLanguage') or sn.get('defaultLanguage') or '',
                        thumb_url=(sn.get('thumbnails', {}).get('high') or {}).get('url', ''),
                        query=old.get('query') or q, first_seen=old.get('first_seen') or today, last_seen=today)
                    if v['id'] not in old:
                        new_ids.append(v['id'])
            need = sorted({videos[i]['channel_id'] for i in ids if i in videos} - {c for c, r in channels.items() if r.get('last_seen') == today})
            for ch_chunk in [need[i:i + 50] for i in range(0, len(need), 50)]:
                cr = yt.channels().list(part='snippet,statistics', id=','.join(ch_chunk)).execute()
                used += 1
                for c in cr.get('items', []):
                    st = c.get('statistics', {})
                    channels[c['id']] = dict(channel_id=c['id'], title=c['snippet'].get('title', ''),
                                             subs='' if st.get('hiddenSubscriberCount') else st.get('subscriberCount', ''),
                                             videos=st.get('videoCount', ''), total_views=st.get('viewCount', ''),
                                             country=c['snippet'].get('country', ''), last_seen=today)
            nxt = r.get('nextPageToken')
            if nxt and len(state['page_tokens']) < 500:
                state['page_tokens'][q] = nxt     # next time this query comes round, go one page deeper
            else:
                state['page_tokens'].pop(q, None)
            state['next_query'] = qi + 1
    except HttpError as e:
        stop = 'quota exceeded' if 'quota' in str(e).lower() else f'API error {e.resp.status}'
    save(VCSV, FIELDS_V, videos)
    save(CCSV, FIELDS_C, channels)
    json.dump(state, open(STATE, 'w'), indent=1)
    line = f'{dt.datetime.utcnow():%Y-%m-%d %H:%M}Z units~{used} new_videos={len(new_ids)} total_videos={len(videos)} channels={len(channels)} {stop}'
    open(LOG, 'a').write(line + '\n')
    print(line)


if __name__ == '__main__':
    main()
