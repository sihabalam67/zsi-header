# Daily production (owner's decision, Nov 19 2026)

The owner handed Coin Theory over completely: "the channel is yours, the one goal is monetization, don't ask me,
make same-day videos on what's live today, no week-ahead schedules." This file is the daily routine. It replaces the
"2 long videos a week" rule in RESET_PLAN.md (the English channel plan there still stands as a later option).

## VOICE (owner's order, Dec 2, 2026): every video and Short is narrated in the OWNER'S OWN cloned voice
- Dec 4 voice upgrade (owner: "use whatever is best"): the clone is an INSTANT clone from 1 sample. Engine now asks
  ElevenLabs for native speed (EL_SPEED, default 1.12) and no longer speeds audio up afterwards (EL_TEMPO default 1.0).
  VOICE TEST, next 6 Shorts: alternate eleven_multilingual_v2 (default) and eleven_v3 (run voice.py with
  ELEVENLABS_MODEL=eleven_v3); record "voice": "v2"/"v3" for each in channel/out/styles.json and compare swipe-away %,
  kept@30s and avg view % in the Thursday report; keep the winner. The real fix is a Professional Voice Clone
  (owner records 30+ min); when the owner swaps ELEVENLABS_VOICE_ID, the cache key changes automatically.
- ElevenLabs voice "Md Sihab" (cloned), Pro plan: 610,000 characters/month, resets on the 2nd. engine.py uses it
  automatically when ELEVENLABS_VOICE_ID is set (key: ELEVENLABS_API_KEY; both live in the Default environment, never print them).
  Check at the start of a run: `python3 -c "import os;print(bool(os.environ.get('ELEVENLABS_VOICE_ID')))"`. If False, this
  session started before the key was added: run the voice step in a fresh child session (create_session) instead.
- engine.speak stops rather than mixing voices if ElevenLabs fails. Never fall back to Chatterbox/Kokoro without telling the owner.
- Disclosure: a clone of a real person's voice counts as altered/synthetic content. Upload kits use "syntheticMedia": true and the
  description ends "Narrated with an AI clone of the creator's own voice." (not "an AI voice"). Meta captions: "AI voice clone of the creator."
- Budget: about 9,000 characters per long video, 700 per Short (x up to 3 retries). Stop and tell the owner above 80% of the month.

## Why this format (from our own data, Nov 19)
- Long video watch hours are the only path to the 4,000 hours. Shorts-feed views don't count, and our Shorts sent
  almost nobody to long videos (Banks: 5 views from ~200 Short views).
- The one long video that worked, "Gold Fell 23% From Its Record. What Happened?", was a timely question about a
  big money move: 1,343 views and 615 watch minutes in days, mostly from suggested videos and the home feed.
- So: one long video (8-10 min) every day about the biggest money story of that day, published the same day.

## Every day
0. **Learn first (mandatory).** `python3 youtube/learn.py`, then read channel/LEARNINGS.md. Compare the newest
   video with the best one (views in first 3 days, % still watching at 30 s / 1 min, average view, traffic).
   Write the 3 concrete improvements this video makes over the last one at the top of the new episode file, and
   update LEARNINGS.md with anything new. If a recent video's first 3 days are clearly below its peers, change its
   title or thumbnail (set_thumbs.py / the API) the same day.
1. **Pick the story with the topic-scout agent (by ~noon ET).** Spawn the `topic-scout` agent (.claude/agents/
   topic-scout.md); it measures demand with `youtube/scout.py` and returns the top 3 with titles. Pick the one with
   the widest everyday audience we can back with data. After drafting the script, spawn the `script-doctor` agent
   on it before the full render.
   (Old step, still valid:) WebSearch today's money news (markets, Fed, inflation, jobs, housing, gas,
   gold/crypto, a big IPO or layoff, a new law that changes paychecks or taxes). Check search demand with
   `python3 youtube/trends.py "<topic>" --days 3`. Choose the story most people are searching *today* that we can
   explain with real data. Title = the question people type ("Stocks Fell 6 Days in a Row. Is a Crash Coming?").
2. **Get the numbers.** Only from primary data we can download and recompute: Yahoo chart API (indexes, futures,
   stocks), FRED via `channel/fetch_data.py`, BLS/BEA/Treasury/Fed releases. If a fact can't be verified from a
   primary source or two major outlets, leave it out. Never invent; every number gets an assert in check_numbers.
3. **Pick the look and animation with channel/STYLE_PLAYBOOK.md** (built from all 703 prompts of the
   awesome-opus5-5-videos library): use the topic table to choose the main family + look and 2-4 devices (Crash
   Quake, Coins as Data, Receipt & Recipe, Loot Reveal, Money Machine, ...). Write the 6-part creative brief
   (inputs/direction/structure/build/gotchas/start, with the BANNED list) into the episode docstring. Device scenes
   can be HTML pages rendered with `window.frame(t)` + Playwright using `channel/motion/kit.js` (springs, beat grid,
   count-ups, coins-to-balance, shockwave, mask-rise text, grain); see `channel/demo_character/` for a full example
   with Penny. Record look, family and devices in channel/out/styles.json.
   **Then write `channel/epNN_<slug>.py`** FROM A BLANK OUTLINE written for today's topic (never copy the last episode file; reuse only the engine
   calls, see ep13_groceries.py for the API). Its chapters, examples, analogies and advice must be new: run
   `python3 channel/tools/originality.py <file>` and fix every COPY line before rendering (YouTube "inauthentic
   content" policy, risk audit Nov 24 = 60/100). Make a market update only when something genuinely new happened. 10-13 scenes,
   ~1,300-1,450 words (8-9 min). The answer in the first 30 s; a subscribe ask right after the hook's payoff and
   at the end; one question for the comments; "education only, not financial advice". Drawn charts are enough;
   no real people, no logos.
4. **Check and render.** `--check`, then `--stills` and look at every still (no overlaps; keep chips above y=600,
   the caption band starts at ~620). Then the full render (~30-40 min). Fix pace warnings with --only.
5. **Thumbnails (v4 system, mandatory; spawn the thumbnail-expert agent (follows the two repos + the CHILD TEST): 3 bets, one big positive
   face + one hook each, never the same layout as the last video, see LEARNINGS 1b):** add a spec to `channel/thumbs4/specs.json` and render with
   `node channel/thumbs4/render.js channel/thumbs4/specs.json <name>` (elements: penny, text with a red-box word, tag
   with strike, arrow, chart, candles, gauge, stamp, rays, bar, img). Rules in LEARNINGS.md rule 1. Export 1280x720
   JPG to out/thumbs/<name>_v4.jpg and use it as the upload thumbnail. Look at it at 320x180 next to
   out/thumbs/v4_sheet.jpg and only ship if it's at least as eye-catching.
   (Older step:) **Thumbnails.** Bright photo-real background (Canva generate-image: one object/scene, no text, no logos, no
   faces/real people; place it on a 1920x1080 page of design DAHZ5Imlf3g and export PNG), then a SPEC entry in
   thumbs_v3.py: max 3 words with one number. Never a dark abstract chart. Look at the sheet next to the gold
   thumbnail (our best) and only ship if it's as clickable.
6. **Publish the same day.** Write `channel/out/epNN_<slug>.upload.json` (title, description with chapters and
   sources, tags, thumbnail B for news, captions .srt, categoryId 27, not made for kids, language en) and a plan
   in `channel/plans/`, with the launch time in New York time: as soon as it's ready, at a whole hour, ideally
   12-7 PM ET. `python3 youtube/publish_batch.py channel/plans/<plan>.json`, then `python3 youtube/qa.py`.
   Add the other two thumbnails as Test & Compare options in Studio only if the API can't (it can't; skip).
7. **After it's live**: `python3 youtube/daily.py` posts the launch question; reply to every real comment
   (sourced facts only, never personal financial advice, skip abuse).
8. **Commit and push** everything except build files. Log the video in channel/out/LOG.md (date, title, id).

## Story videos (owner's request, Nov 24)
About half the long videos are family-friendly money STORIES (characters, twists, real numbers), the rest are
news/market updates. Plans and backlog: channel/stories/ (BACKLOG.md). Story #1 "Grandpa Gave 3 Kids $1,000. Who
Won?" is scheduled for Wed Nov 25 (the day before Thanksgiving): on that day the daily run makes NO other long video,
only the Short (cut from the story's reunion scene: Ben's jar worth $470).

## Daily Short (from Nov 24)
One native 9:16 Short a day (20-50 s), Penny Storybook style like channel/demo_character/, from the day's best fact,
published 2-3 h after the long video. Before making one, check channel/out/LOG.md and video_ids.json: if a Short
is already scheduled for today (e.g. Nov 24: ep13_short_coffee, 2 PM ET), don't make another.

## Template A/B test (owner's request, Nov 24)
Each video uses one visual template, set at the top of the episode file BEFORE importing the engine:
`os.environ.setdefault('STYLE', 'paper')`. Templates: `newsroom` (dark navy data desk, Nov 19-24), `paper` (light
notebook, ink-dark text), `bold` (near-black stage, saturated accents). Rotate so every template gets at least 3
videos (next order: paper, bold, newsroom, ...); record the choice in channel/out/styles.json ({"epNN_slug": style})
when publishing. `python3 youtube/learn.py` prints a "By template" comparison (first-3-day views, % kept at 30 s,
average view). After 3+ videos each, use the winner most days and keep testing a challenger 1 day in 3. New
templates are welcome (ideas: hand-drawn pencil, storybook mascot, receipt/real-object close-ups, from the prompt
library github.com/yihui-dev/awesome-opus5-5-videos): add them to engine.py the same way.

## Lessons so far
- The narration runs faster than word count suggests: ~1,450 words gave 5.5 min. Aim for ~2,000 words and check
  the length with a pre-render before the final numbers are in; YouTube needs 8:00+ for mid-roll ads.
- For market stories, pre-render during the day, then refresh the data after the 4 PM close, rerun --check and
  re-render (voice is cached per line, so only changed lines are re-voiced). Update the title, thumbnail text and
  launch question to the closing numbers too (Nov 20: the VIX moved from 30 to 37 at the close).
- Never `pkill -f`; stop a render by its PID.

## Weekly (Thursday)
`python3 youtube/stats.py 28` -> channel/WEEKLY_REPORT.md: watch hours, subscribers, and per video average view
time and subscribers per 100 views. Double down on topics and title styles that hold viewers longest.

## Hard rules (unchanged)
No bought views/subscribers, bots, sub-for-sub, comment spam or misleading titles. No real people or logos in
AI images. Every number sourced and recomputed. Never personal financial advice. No spending money. Keep secrets
out of logs and git. Don't delete published videos.


**Format test (Nov 24):** follow channel/FORMATS.md: set `format` in out/styles.json for every video, never run the same format twice in a row, and compare "By FORMAT" in learn.py every Thursday.

## Growth chores (Nov 25; all done through the API, no owner action needed)
- Channel home page has sections (Money Stories, Popular, Everyday Money, Money Basics, Stock Market, Recent) and a
  non-subscriber trailer (story #1, o0-ZXEnRyDg). Monthly (first Thursday): set the trailer to the best evergreen
  story by average view duration, and refresh the channel keywords with the yt-channel-optimizer skill.
- Every new long video goes into its playlist (publish_batch does it) and, once live, becomes the "Watch next"
  link in the descriptions of the 5 most-viewed related public videos (replace the old "Watch next" line).
- Every daily Short links its parent long video in the description and goes into the same playlist.
- Never swap a thumbnail more than once in a video's first 3 days (Groceries, Nov 24: 4 swaps, 2 views in 24 h).
- Not worth it yet: Spanish/other title localizations (our audio is English; foreign-language clicks bounce).

**Seasonal + search (Nov 25):** follow channel/GROWTH_IDEAS.md: make seasonal Shorts 1-3 days before the day (next: Black Friday Nov 27, Cyber Monday Dec 1) and put the exact autocomplete phrase in each description's first line and tags.

## Website (Nov 25): https://coin-theory-money.vercel.app (Vercel project coin-theory-money, team sihabs-projects)
Free calculators (inflation, S&P 500 "what if I invested"), one page per public long video (transcript, sources,
embedded video, VideoObject schema), sitemap.xml, robots.txt, llms.txt. After each new long video goes public:
`python3 channel/site/build.py`, commit + push, then redeploy with the Vercel MCP create_deployment (gitSource
github sihabalam67/zsi-header, ref = this branch, sha = new commit, project coin-theory-money, target production,
rootDirectory channel/site/dist, no build command). Link the matching calculator in the video's description.

## Social cross-posting (added Dec 1, 2026) — every Short goes to Instagram + Facebook + TikTok
Accounts: Instagram @cointheoryhq (Creator, linked to the Coin Theory Facebook Page), Facebook Page "Coin Theory"
(Creator), TikTok @coin.theory (Personal, so it can join Creator Rewards). Owner made all three on Dec 1.
1. After the Short is uploaded to YouTube: `python3 channel/social/meta_post.py stage <name>` (copies the mp4 into
   channel/site/dist/reels/), commit, push, redeploy the site with Vercel (as in the website routine), wait for
   https://coin-theory-money.vercel.app/reels/<name>.mp4 to return 200.
2. Post the same day as the YouTube Short goes public: `python3 channel/social/meta_post.py <name>` (needs the
   META_PAGE_TOKEN environment secret; `--whoami` checks it; `--dry-run` shows the caption). Logged in
   channel/out/social_posts.json so nothing posts twice. Never print the token.
3. TikTok has no unattended posting (TikTok requires a person to press Post): send the owner the mp4 with
   SendUserFile plus a ready caption (title + 3 hashtags + "Full video: YouTube @cointheoryhq").
4. Weekly (Thursday report): compare views per platform; keep the platform only if it brings views or subscribers.
