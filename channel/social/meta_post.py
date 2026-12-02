#!/usr/bin/env python3
"""Post a finished Coin Theory Short as a Reel to Instagram (@cointheoryhq) and the Coin Theory Facebook Page.

    python3 channel/social/meta_post.py ep15_short_one_monday            # post to Instagram + Facebook
    python3 channel/social/meta_post.py ep15_short_one_monday --dry-run  # show what would be posted
    python3 channel/social/meta_post.py --whoami                         # check the key: Page + Instagram ids

The video must be reachable at a public https URL, because Instagram fetches it from there. stage() copies the mp4
into the website (channel/site/dist/reels/) so it is served at SITE_URL/reels/<name>.mp4 after the next deploy.

Key: META_PAGE_TOKEN = the owner's never-expiring user token from the Coin Theory Publisher app (swapped at run time
for the Coin Theory Page token) or a Page access token for the Coin Theory Page, with pages_manage_posts,
pages_read_engagement, instagram_basic and instagram_content_publish. It is read from the environment only and is
never printed or logged. Optional: META_GRAPH_VERSION (default v23.0). Posts are recorded in
channel/out/social_posts.json so nothing is posted twice.
"""
import json
import re
import os
import shutil
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'channel', 'out')
REELS = os.path.join(ROOT, 'channel', 'site', 'dist', 'reels')
SITE_URL = 'https://coin-theory-money.vercel.app'
GRAPH = 'https://graph.facebook.com/' + os.environ.get('META_GRAPH_VERSION', 'v23.0')
LOG = os.path.join(OUT, 'social_posts.json')


def token():
    t = os.environ.get('META_PAGE_TOKEN', '').strip()
    if not t:
        sys.exit('META_PAGE_TOKEN is not set. Add it in the cloud environment settings (never paste it in chat).')
    return page_token(t)


def call(method, path, params=None, base=GRAPH, headers=None):
    params = dict(params or {})
    url = path if path.startswith('http') else f'{base}/{path}'
    data = None
    if method == 'GET':
        url += '?' + urllib.parse.urlencode(params)
    else:
        data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read().decode() or '{}')
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors='replace')
        # never echo the request URL: it can carry the token
        sys.exit(f'Meta API error {e.code} on {path.split("?")[0]}: {body[:400]}')


def page_token(tok):
    """META_PAGE_TOKEN may hold the Page token itself or the owner's (never-expiring) user token; for a user token,
    swap it for the Coin Theory Page's token."""
    url = f'{GRAPH}/me/accounts?' + urllib.parse.urlencode({'fields': 'name,access_token', 'access_token': tok})
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            accts = json.loads(r.read().decode())
    except urllib.error.HTTPError:  # a Page token has no /me/accounts: it already is the Page token
        return tok
    for a in accts.get('data', []):
        if a.get('name') == 'Coin Theory':
            return a['access_token']
    return tok


def ids(tok):
    me = call('GET', 'me', {'fields': 'id,name,instagram_business_account{id,username}', 'access_token': tok})
    ig = me.get('instagram_business_account') or {}
    return me['id'], me.get('name'), ig.get('id'), ig.get('username')


def caption(name):
    kit = json.load(open(os.path.join(OUT, f'{name}.upload.json')))
    title = kit['title'].replace(' #shorts', '').strip()
    desc = kit['description'].split('\n\nThis video is for education only')[0]
    # Meta shows posts that send people to YouTube to fewer people: point to the bio link instead of pasting it
    desc = desc.replace('Full video on the Coin Theory channel.', 'Full video: link in bio.')
    desc = re.sub(r'\s*:?\s*https?://\S+', '', desc)  # keep the source names, drop the links
    tags = '#money #personalfinance #investing #stockmarket #moneytips'
    # Reels that end the caption with a question get more comments (LEARNINGS 0f): reuse the YouTube launch question
    q = json.load(open(os.path.join(OUT, 'launch_comments.json'))).get(name) or 'Agree or disagree? Tell me below.'
    return f"{title}\n\n{desc}\n\n{q}\n\nEducation only, not financial advice. AI voice clone of the creator.\n{tags}"[:2150]


def stage(name):
    """Copy the Short into the website so Instagram can fetch it (deploy the site afterwards)."""
    os.makedirs(REELS, exist_ok=True)
    shutil.copy2(os.path.join(OUT, f'{name}.mp4'), os.path.join(REELS, f'{name}.mp4'))
    return f'{SITE_URL}/reels/{name}.mp4'


def post_instagram(tok, ig_id, url, cap):
    c = call('POST', f'{ig_id}/media', {'media_type': 'REELS', 'video_url': url, 'caption': cap,
                                        'share_to_feed': 'true', 'access_token': tok})
    for _ in range(60):  # Instagram processes the video before it can be published (up to ~5 min)
        st = call('GET', c['id'], {'fields': 'status_code,status', 'access_token': tok})
        if st.get('status_code') == 'FINISHED':
            break
        if st.get('status_code') == 'ERROR':
            sys.exit(f"Instagram could not process the video: {st.get('status')}")
        time.sleep(5)
    else:
        sys.exit('Instagram processing timed out; run again later.')
    return call('POST', f'{ig_id}/media_publish', {'creation_id': c['id'], 'access_token': tok})['id']


def post_facebook(tok, page_id, url, cap):
    start = call('POST', f'{page_id}/video_reels', {'upload_phase': 'start', 'access_token': tok})
    call('POST', start['upload_url'], headers={'Authorization': f'OAuth {tok}', 'file_url': url})
    call('POST', f'{page_id}/video_reels', {'upload_phase': 'finish', 'video_id': start['video_id'],
                                            'video_state': 'PUBLISHED', 'description': cap, 'access_token': tok})
    return start['video_id']


def main():
    args = sys.argv[1:]
    if '--whoami' in args:
        page_id, page, ig_id, ig_user = ids(token())
        print(f'Page: {page} ({page_id}) | Instagram: @{ig_user} ({ig_id})' if ig_id else
              f'Page: {page} ({page_id}) | Instagram NOT linked to this Page')
        return
    name = next(a for a in args if not a.startswith('--'))
    cap, dry = caption(name), '--dry-run' in args
    log = json.load(open(LOG)) if os.path.exists(LOG) else {}
    done = log.get(name, {})
    url = f'{SITE_URL}/reels/{name}.mp4'
    print(f'{name}\nvideo: {url}\ncaption:\n{cap}\n')
    if dry:
        return
    if urllib.request.urlopen(urllib.request.Request(url, method='HEAD'), timeout=30).status != 200:
        sys.exit(f'{url} is not live yet: run stage, commit, push and redeploy the site first.')
    tok = token()
    page_id, _, ig_id, _ = ids(tok)
    if 'instagram' not in done and ig_id:
        done['instagram'] = post_instagram(tok, ig_id, url, cap)
        print('Instagram Reel posted:', done['instagram'])
    if 'facebook' not in done:
        done['facebook'] = post_facebook(tok, page_id, url, cap)
        print('Facebook Reel posted:', done['facebook'])
    log[name] = done
    json.dump(log, open(LOG, 'w'), indent=1)


if __name__ == '__main__':
    if sys.argv[1:2] == ['stage']:
        print(stage(sys.argv[2]))
    else:
        main()
