# What works on Coin Theory (updated Nov 21, 2026 from `python3 youtube/learn.py`)

Every new video must beat the previous ones. Before writing a script, run `python3 youtube/learn.py`, read this
file, and write down in the episode docstring the 3 specific things this video does better than the last one.
After each video's first 3 days, add its numbers to the table below and update the rules.

## Scorecard (long videos, lifetime; API has no impressions/CTR, so "first 3 days" stands in for click pull)
| Video | Views | First 3 days | Watch min | Avg view | Kept at 30 s / 1 min / 2 min | Main traffic |
|---|---|---|---|---|---|---|
| Gold Fell 23% From Its Record. What Happened? | 1,545 | 1,359 | 2,113 | 2.8 min (35%) | 66% / 51% / 43% | suggested 1,423 min, browse/home 626 min |
| Microsoft Just Offered 60,000 Buyouts... | 132 | 93 | 67 | 1.9 min | 74% / 53% / 38% | browse |
| The Fed Just Raised Rates... | 29 | 18 | 36 | 1.8 min | 50% / 35% / 25% | suggested |
| Stocks Rose 18 Times Out of 18 After Midterms... | 112 | 77 | 30 | 0.9 min | 48% / 31% / 17% | browse |
| Why Is Gas So Expensive Right Now? | 21 | 10 | 15 | 1.2 min | 46% / 31% / 15% | search |
| Only 1 Dollar in 10 Is Cash (Banks) | 21 | 2 | 1 | 0.3 min | - | search |
| Stocks Fell 6 Days in a Row. Is a Crash Coming? | 218 | 167 | 209 | 3.1 min (38%) | 68% / 57% / 45% | browse |
| Fear Index Hits 37. What Happens Next? | 71 | 46 | 115 | 4.0 min (49%) | 73% / 64% / 55% | search, browse |
| The Nasdaq's Worst Week Since 2020. Now What? | 288 | 221 | 551 | 3.6 min (44%) | 75% / 61% / 53% | suggested 127, browse 83 |
Long-video watch hours, all time: ~59 of 4,000 (Nov 23).

## Progress check (Nov 23)
- Retention got much better with the daily format: the last 3 videos hold 68-75% at 30 s and 3.1-4.0 min on
  average (gold: 65% and 2.8 min). Pass mark "over 3 min average" met by all three.
- Clicks are still the weak spot: 71-288 views vs gold's 1,357 in 3 days. Thumbnails were changed to bright
  photos on Nov 21; titles shortened. Next: broader, everyday topics (see topic lesson) to raise clicks.
- Missed Nov 22 and Nov 23 videos: the session was down and the daily run didn't fire on time.

## What the winner did that the others didn't
1. **Thumbnail: bright, real photo of one recognizable thing (gold bars) + 2 huge words with one number
   ("GOLD -23%").** Our Nov 19-21 thumbnails were dark abstract chart lines: much less to click on.
2. **Title: short (45 characters), [thing] + [dramatic number] + "What happened?"** Longer titles (55-74 chars)
   did worse.
3. **Topic with a huge audience** (gold in 2026), not a niche policy topic (Fed mechanics, bank reserves).
4. **Hook held people:** 66% still watching at 30 s vs 46-50% for the weak ones.
5. **YouTube pushed it through suggested videos and the home feed**, not search and not our Shorts. That only
   happens when people click and keep watching.

## Topic lesson from the scout (Nov 21)
- "Your 401(k) Is Down 10%. Here's What History Says Comes Next." from a channel with 279 subscribers: ~52,000
  views/day. Same data story as our Nov 21 video, framed around the viewer's own money. Frame topics as "your
  401(k) / paycheck / rent / groceries", never index jargon ("S&P 500 correction", "VIX").
- Highest demand this week (English, views/day of recent videos): stock market crash ~255k, gold price ~137k,
  AI bubble ~78k, Black Friday ~59k, recession ~48k, car prices ~38k, bitcoin crash ~36k, Social Security ~30k.
  Big channels own the top of "stock market crash" and "gold price"; small channels are winning car prices,
  housing, grocery prices, credit card debt, rent and 401(k) angles.

## Ideas taken from the awesome-opus5-5-videos prompt library (703 code-animation prompts, Nov 24)
- "Something happens on every beat": top motion pieces change the frame on a fixed rhythm (often a 120 BPM grid,
  i.e. every 0.5 s). Our pace check allows 6 s; aim for a visible change every 2-3 s in the intro and every 4-5 s
  after.
- Real data, real objects, no placeholders: the best explainers show the actual thing (a receipt, a store shelf,
  a phone app) rather than abstract boxes. Our Thanksgiving receipt scene is this idea.
- Distinct visual identity per piece (hand-drawn pencil, storybook character, black-stage product film): we now
  A/B test templates (newsroom / paper / bold) instead of one fixed look.

## Where every video loses people
- The biggest drops are in the first 10-30 seconds, on every video. The intro is the weakest part.
- Second drop: the first chapter change (~1 min) when the video switches from the hook to background.

## Rules for the next video (apply every one, every day)
1. **Thumbnail (v4, Nov 24, owner: "the thumbnail is the main part"):** made with `channel/thumbs4/` (specs.json +
   `node channel/thumbs4/render.js channel/thumbs4/specs.json <name>`). Learned from the 30 most-viewed money videos of
   the last 4 months: (a) a BIG emotional face, 30-50% of the frame: for us Penny, shocked, hands up, sweat, shock
   lines, white sticker outline; (b) a mini-story in the picture: old price tag crossed out → red arrow → new price,
   red candles stepping down, a fear gauge in the red, a crashing chart; (c) 2-5 words, one in a red box, yellow/white
   with thick black outline; (d) high contrast, saturated, sunburst or photo background, dark vignette; (e) never reuse
   the same background on two videos; (f) the viewer must understand the topic from the picture alone. Check the
   thumbnail at 320x180 (phone size) before shipping. Nov 24: new v4 thumbnails set on ep10-ep13; compare their
   views/day before vs after on Nov 27.
   Old rule (still true for the background): bright photo-real background (Canva AI image: one object or scene, no text, no logos, no real
   people) + max 3 words incl. one number, high contrast, warm colors. Never a dark abstract chart again.
1b. **Thumbnails = 3 bets, one title (Nov 24, owner: "almost looking same and not good").** The two-worlds split
   (crying loser vs cheering winner) was used 3 times in a row and is RETIRED as a default. Every long video now
   follows the `youtube-packaging` skill (.claude/skills/youtube-packaging) + `.claude/references/thumbnail-principles.md`:
   one locked title x 3 thumbnail bets, each a DIFFERENT lever (number lead / object-curiosity / face-reaction) and a
   DIFFERENT background color. Each bet: ONE big positive face (head fills ~60% of the height, no tears/no sad
   faces), ONE hook, max 3 words that never repeat the title, bright saturated `rays` background, must read at
   120 px wide. Upload bet A by API; B and C go to the owner for Studio Test & Compare. Log the winner per lever
   here. Example: out/thumbs/s03_janitor_A/B/C.jpg (specs s03_janitor_A/B/C).
   CHANNEL GRID RULE (owner's screenshot, Nov 24: "why all 4 look same"): viewers see thumbnails as a stack on the
   channel page, so the LIVE bet is chosen to differ from the 3 newer/older neighbours in lever, background color
   AND face side (alternate left/right). Never make the same letter (A) live for every video. Before uploading, stack
   the last 4 live thumbnails vertically at 480 px wide and look at it like the channel page.
   PRE-CLICK PSYCHOLOGY (Nov 24, thumbnail-expert agent briefs from the installed skills): every live thumbnail
   opens ONE gap only the video closes, each with a different trigger: hidden item ("ONE ITEM DOUBLED" + ? tag),
   dramatic irony (happy kid, mouse eating his "TOTALLY SAFE" jar), identity reversal ("BORING" crossed out, "WON"),
   forbidden secret (glowing open vault, "BOX 467"). Live set = <name>_X specs. Log which trigger wins.
   OWNER STANDING ORDER (Nov 24): ALWAYS follow and take suggestions from the two installed repos (youtube-skills,
   youtube-packaging) via the thumbnail-expert agent (.claude/agents/thumbnail-expert.md), and every thumbnail must
   pass the CHILD TEST: a small child can say what it's about in one second = one big face + one object everyone
   knows + money VISIBLE (coins/cash) + max 3 everyday words. No codes ("BOX 467"), jargon (401k) or word games.
   KEEP THE BOTTOM-RIGHT CORNER EMPTY (x > 1450, y > 850 on 1920x1080): YouTube's duration badge covers it (owner's
   phone screenshot, Nov 24: the $126,766 / $16,368 / $132.50 tags were hidden). Titles: checked with yt-title-optimizer
   (40-60 chars, one number, positive outcome framing, no words shared with the thumbnail).
2. **Title:** under 50 characters; one big number; curiosity ("What happened?", "Why?", "Now what?").
3. **First 15 seconds:** say the most surprising fact in the first sentence, show a new visual every 2-3 s, no
   long first sentence, and promise the payoff ("by the end, you'll know ..."). Keep the full intro under 25 s.
4. **First minute:** go straight to the most interesting part (the crash day, the big chart), not definitions.
   Definitions come later, in one line.
5. **Open loops:** tease the best stat early ("and one number from 1987 that surprised me, in a minute").
6. **Topic choice:** the biggest money story that a general audience is searching today; prefer famous assets
   and household money (stocks crash, gold, housing, gas, paychecks) over policy mechanics.
7. **Length:** 8-10 min (mid-roll ads need 8:00+), but never pad: if retention data shows a dull section, cut it.
8. **Every 3 days:** re-run learn.py on the newest videos; if a title or thumbnail underperforms its peers in the
   first 3 days, change it (titles and thumbnails can be changed after upload).

- 2026-11-24 daily check: no new long video today (ep13 Groceries 12 PM + Coffee Short 2 PM were already scheduled).
  Every long video still loses its biggest share at 0:05-0:15 (the intro line), even the best one (Gold, 1,602 views,
  65% at 30 s). Next videos: open on the picture of the payoff, not on the number read aloud; first line under 8 words.
  Best traffic = SUBSCRIBER + RELATED_VIDEO (Gold 926 + 602): topics next to big news videos win.

0. **ORIGINALITY FIRST (Nov 24, TubeLab audit-channel-risk, free mode): demonetization risk 60/100.** YouTube's
   "inauthentic content" policy blocks channels whose videos feel interchangeable. Our two problems: (a) stories 1-3
   share one plot (same money, saver wins); (b) market videos ep10-ep12 were written by copying the previous file
   (same chapters, copied passages, same thumbnail layout). Rules from now on: every script from a blank outline,
   `channel/tools/originality.py` must PASS before render, stories follow stories/STORY_BIBLE.md (new plot type,
   setting and ending vs the last 3), title shapes rotate (no shape on >= 40% of videos; "[number]. [question]?" is
   at 46% overall, 69% of long videos: use other shapes next), thumbnail layouts rotate. Re-run the audit monthly.

0b. **What wins in our niche (Nov 24 trend report, channel/research/trend-report-2026-11-24.md; free mode, 108
   channels, outlier = views / channel median).** Winners open on a SCENE or a personal dollar number ("You hand the
   cashier $100..."), state the promise + "explained simply" by 0:20, use named mini-chapters every 60-120 s with a
   re-hook question in the back half, and end at the kitchen table with a small challenge + comment prompt. Length:
   winning explainers 8.5-11 min (ours ~8: go 10-12), winning stories 16-19 min. Proven title shapes beyond ours:
   "Why [everyday thing] Costs $N Now", "[Headline] Explained Like You're Five", "Once You Understand X, You'll Stop
   Y", "What If You Could See Everyone's [money secret]?". Topic bank = its 10 ideas; ideas 1, 7, 9 are "saver
   wins" stories, so only use them with a NEW plot type per stories/STORY_BIBLE.md. Re-run monthly.

- 2026-11-25 daily check: Groceries (ep13, live Nov 24 noon) has only 2 views after 24 h (status public, no
  restrictions) vs 70-310 for ep10-ep12 at the same age; its thumbnail was swapped 4 times on launch day. Judge it
  on day 3 (Thursday report) before changing anything; avoid repeated thumbnail swaps in a video's first hours.
- 2026-11-25 evening: Grandpa story (s01, live noon) has 2 views after ~9 h, the same pattern as Groceries (2 views
  in 24 h), while the cookie-jar Short got 82 views in 6 h. Long-form reach collapsed after Nov 23 (ep12: 310).
  Thursday report must dig in: traffic sources of s01/ep13 (learn.py), impressions/CTR in Analytics if available,
  any policy/limited-ads flags, and whether the Nov 24-25 bulk edits (thumbnails x4, 33 descriptions) correlate.

0c. **WHY LONG VIDEOS GET VIEWS (Thursday report Nov 26, YouTube Analytics daily views Nov 5-23).** Every long video
   lives or dies in ONE burst in its first 1-2 days (Gold: ~1,400 views Nov 16-17; Nasdaq: ~400 Nov 21); between
   bursts the channel gets 30-100 views/day. The burst comes from the home feed ("SUBSCRIBER" = browse features, 44% of
   views) and RELATED_VIDEO (next to big finance-news videos, 29%), i.e. YouTube tests us with the audience it
   learned from our market-news hits. Groceries (ep13) and the Grandpa story (s01) got NO burst (2 views each in
   24-30 h, zero traffic in any source) - a new topic type gets no browse test yet. Shorts are unaffected (cookie-jar
   Short: 82 views in 6 h). Strategy: (1) keep the market/money-news lane alive (1 in 2 long videos) so the channel
   keeps its browse audience, and bridge new formats from it (a story whose topic rides a market headline); (2)
   promote every story/explainer with 2-3 Shorts that link it (Shorts reach is independent); (3) don't judge stories
   by day-1 views: they need search/related traffic over weeks (Grandpa now leads with "what if you invested $1,000").

### Nov 28 daily note
- LONG-VIDEO DISTRIBUTION HAS STOPPED. Day-1 views: ep12 Nasdaq (Nov 21) 309 -> ep13 Groceries 1 (in 4 days) -> s01 Grandpa 12 -> ep14 Nvidia 5 (a market-news topic, so rule 0c's market-news burst did NOT repeat). Channel status is clean (public, long uploads allowed, not made for kids, no restrictions). 11 subscribers.
- Shorts still travel: cookie-jar 134, Thanksgiving 52, own-Nvidia 22 in its first 18 h.
- Decision: Saturday = Short-only day ("Lose 50%? You Need 100% to Get Back", from ep14's comeback-math fact). Long videos: keep the scheduled ones (s03 Sun), but stop producing a new long video every day until one gets a burst again. Spend the effort on 1-2 Shorts per day that point at the long videos, and on search-phrased titles for long videos (ep13 retitled to a question people type).
- Watch: does ep13's search title pick up YT_SEARCH views within 7 days? Does s03 (Sun) get any browse burst?

### Nov 30: what actually got views (Nov 5-29 traffic by source) — RULE 0d
- Long-video views came ONLY in bursts right after fast videos on a big, fresh market move: gold crash (ep09, 1,657), Nasdaq worst week (ep12, 309), 6 down days (ep10, 223). Bursts were SUBSCRIBER/home-feed + RELATED_VIDEO on day 1-2.
- Everything evergreen got ~0 in its first week: Groceries 1, Grandpa 12, story #3 2, and Nvidia 14 (published on Black Friday about a 7-week-old drop: not fresh).
- Shorts: one history-number Short hit 1,204 ("$100 in 1962 = $1,112 Today"); most get 30-250. The story Short (cookie jar) has the best rewatch (152% average view) but few views.
- RULE 0d: the daily long video is a FAST money-news video on a move that happened in the last 1-3 days (same day if possible), framed for 401(k)/everyday owners. Evergreen and story long videos only once a week at most until the channel has a bigger audience; their job is search, judged after 4 weeks. Shorts: copy the "$X in YEAR = $Y today" history-number format more often.

### Nov 30 daily note (ep15 + Short)
- Same-week sequel to the crash we covered Nov 20-21: "Who Lost Money When the 6% Crash Vanished?" (single-question title
  shape, 0% of our titles; newsroom look with new devices: odometer wallets, sell receipt, stopwatch dot strip, recap morph).
  Short: "Sold Friday? You Missed 75% of the Comeback" (Comeback Jar device). Judge both on their first 3 days vs ep12/ep14.
- DATA: Yahoo's settled VIX close for Nov 20 is 35.89; our old data/VIX_max.csv snapshot (and the ep11 title "Fear Index Hits 37")
  used an earlier 37.37 print. Always re-fetch closes the next day before reusing a number.
- Thumbnails: the live bet must also avoid reusing the SAME CAST character as a recent live thumbnail (Ben was on s01 X).
- Voice: Chatterbox needs ~4 min to load before the first line, then ~30 s per line (62 lines ~ 30 min); start --plan first.

### Rule 0e (Dec 2, 2026): script playbook from the transcripts of the top outlier videos
Source: 100 transcripts of the merged top outliers (owner's Apify scrape), 84 usable English (59 long, 25 Shorts);
files in channel/research/competitors/transcripts/.
- **Long-video opening, most common winning form among faceless channels: a 2-4 sentence micro-scene with a named
  (made-up or historical) person, a time, a place and one exact money number, then a pivot line.** 16 of the 54 clean long
  hooks open this way, median outlier ~42x (e.g. "At 7:14 on a Friday morning in Toledo, Ohio … a pharmacy technician
  … moves exactly $50" — The $50 Rule, 40x; "Bill and Susan are both 62…" — Social Security 62 vs 70, 191x; "Jake signs a
  lease … Marcus signs a mortgage…" — Rent vs Buy, 33x). Pivot lines: "And here's the part that should get your
  attention", "That is not even the worst part of this story", "Here is the problem with every … debate you have ever heard".
  Other winning hooks: urgent news + "your 401(k)" (6, median ~50x); a direct question or promise (15, ~34x).
  Personal "I did this" hooks (6, ~36x) need a real creator: we don't use them (AI narrator can't claim experiences).
- **State the promise early:** 39 of 59 long scripts say it outright ("By the end of this video you'll know…", "Here's
  how…") at a median of word 105 (~40 s).
- **Pace:** long videos 163 words/min (middle half 143-181) = our pace; median script 2,133 words (~13 min). Shorts
  201 words/min (151-225): our Shorts read slower (~145-190), so tighten them.
- **Voice:** "you/your" 3.8 per 100 words vs "I/my/me" 0.5 in long videos: talk to the viewer. 2.1 numbers per 100 words.
- **Subscribe ask:** 31 of 59 long videos ask; most at the very end (median 96% of the script). Shorts: 0 of 25 ask.
- **Shorts formats that win** (outlier): step-by-step money instructions with exact math (100 envelopes 924x, paycheck
  split ×0.55/×0.05/×0.10 468x); two-character dialogue skits (dad/son "How the rich transfer houses" 731x, "I'm 18 and
  want to buy a car" 234x); an animated parable with simple characters ("Ducky explains taxes" 251x). All three are
  things we can make: our cloned character voices can do the dialogue skits.

### Rule 0f (Dec 2, 2026): Facebook + Instagram (owner's Apify account 2, Sep-Dec 2026; small samples)
Facebook: 678 posts from 33 US money Pages (Dave Ramsey, Penny Hoarder, Money Guy, Clever Girl Finance, NerdWallet...).
- **Reels beat everything else:** engagement per 1,000 followers: Reels **0.31**, photo/text 0.13, regular video 0.07,
  link posts 0.05. Median views: Reels **12,302** vs regular videos 1,072. Keep posting Reels only; never link posts.
- Top Facebook Reels (views ÷ the page's median): generational / "X vs Y" comparison ("Boomer vs GenZ" 475,528 views, 22.8x),
  call-in moments with one shocking number (Ramsey "This caller just won the lottery" 669,747, 25.2x; "1 million in
  checking??" 15.4x), and relatable feelings about money (Clever Girl Finance, 1.4-2.1x).
- Days are nearly flat (Sat 1.18 best, Tue 0.70 worst). Hours of the top 50 (ET): **9 PM (8)**, 12 PM (5), 3 PM (5).
Instagram: 179 Reels from 8 accounts (mostly Humphrey Yang, Minority Mindset, The Financial Diet). No follower counts,
so score = plays ÷ the account's median.
- **"Milestones / tiers of wealth" is the repeat winner:** "Once you hit 250k…" 579,236 (7.6x), "After you hit $100,000…
  the Crossover point" 491,835 (6.4x), "The 4 Tiers of Wealth in 2026" 2.3x, "$5M milestone" 2.3x.
- Top 40 length **68 s** vs 60 s for the rest; best hours (ET) **2 PM (9 of 40)**, 7 PM (6); days flat.
- Captions end with a question ("Do you agree or disagree? Let me know"), so meta_post.py now adds the launch question.
Action: make "levels / tiers / milestones of wealth" and "X vs Y generation" Shorts; allow 60-80 s versions for Reels.

### Dec 5 daily note (Shorts feed)
- Shorts after 1-2 days: sx15 dollar-per-second A 90, sx16 envelopes 30, sx17 jobs-report 2 views in 21 h
  (processed, public, not made for kids, 53 s: nothing technical). The Shorts feed did not test sx17 at all.
  Likely causes: a dry news-number hook ("27 weeks") with no visual surprise in frame 1, a 52 s length, and the first
  Short on the slower clone voice. Next Shorts: hook frame must show a surprising picture, not a label; keep 25-40 s;
  the v2/v3 voice test (DAILY_PRODUCTION VOICE) starts with the next Short.
- No production today: ep16 long (12 PM ET) and its Short (3 PM ET) were already scheduled.

### Dec 7 daily note (channel-wide drop)
- stats.py 3: the whole channel is near zero for 3 days, old videos too (Gold long 19 views, 1962 Short 2), not only the
  clone-voice uploads. API status is clean (public, not made for kids, long uploads allowed). Owner asked to check
  YouTube Studio for notices. Today's Short sx19 (eggs/bread/gas in minutes of work, 28 s, visual hook frame: a
  stopwatch over an egg carton) follows the Dec 5 rules; compare its 48 h views with sx17/sx18 on Thursday.

### Dec 8 daily note
- sx19 (eggs in minutes of work, picture hook frame, 28 s) = 26 views in ~21 h, best Short since sx16 and 3-26x sx17/sx18.
  The "minutes of work, then vs now" frame + an object in frame 1 works better than a news number. Today's sx20 is its
  sequel twist (the one grocery that got pricier: ground beef 9.2 -> 12.4 min/lb), new butcher-shop look, v3 voice.
  No long video (rule 0d: no fresh news today).

### Dec 9 daily note
- Day-2 views: sx19 (v2) 32, sx20 (v3) 18 after ~21 h. Object-in-frame-1 everyday Shorts keep beating news-number Shorts.
- Today's sx21 tests rule 0f's other format (one shocking split + "which seat are you?"): 100 households sharing $100,
  Fed DFA shares, new town-hall look, 100-Seat Grid device, v2 voice. Tomorrow: November CPI (Dec 10) + Thursday report.

### Dec 10 weekly lesson (overrides rule 0d's "Shorts first" for subscriber growth)
- 28 days: long market videos earned 12 of 13 new subscribers and all of the RELATED_VIDEO watch time; Shorts earned 1.
  Shorts stay daily for reach tests, but the next fresh market move gets a long video in the gold/Nasdaq format again.

### Dec 11 daily note (ep17, back to the market-move lane)
- ep17 "Stocks Are 9 Points From a Correction. Again." (Dec 10 = CPI day: S&P -2.91%, 9.53 pts above the 10% line; it
  already closed 11.62% under its record on Nov 20). New title shape "[statement]. [one word]." (S2 | S0, 0 of 73), new
  main family Crash Quake on a seismograph-lab skin of `bold`; evergreen core from FRED SP500 (5 healed 10%+ falls since
  Dec 2016, 4.2-24.5 months record to record). Live thumbnail B (face reaction, red, face right).
- Voice gotcha: a SHORT line containing {401(k)|four-oh-one-k} failed Whisper coverage 3 times (the 4 spoken tokens
  don't match "401k"), wasting ~225 characters. Use "401(k)" only inside long lines, or say "retirement account".
- Hook ran 87 s with the promise at 1:10 in the first draft; moved the promise to line 5 (~0:38) by reordering cached
  lines (no re-voice). Check hook line timings in plan.json before the full render.

## Dec 12 (Sat) note
- Day-1 of the correction pair: ep17 (long) 8 views in ~24 h, sx23 (Short) 11. Market-news Shorts stay weak (sx22 1, sx23 11) vs picture-first everyday Shorts (sx19 32, sx20 18). Keep Shorts on everyday prices; save market angles for long videos.
- Today: no fresh news -> Short only (Dec 10 rule). Topic from topic-scout: toy prices +8.7% y/y (FRED CUUR0000SERE01), biggest since Feb 1981; seasonal (13 days to Christmas); 14/15 small channels in "toy prices" search = open space.
- Voice test continues: sx24 = v3 (tempo 1.06). Judge v2 vs v3 at day 3 on views and % kept.

## Dec 13 (Sun) note
- Short history check: our top Shorts are "$X then = $Y today" (sx03 $100 in 1962 = $1,112, 1,207 views; ep01_short_prices 1980 vs today, 233) and "Your ___" money facts (ep04_short_savings 265, ep04_short_cards 168). Recent news-number Shorts are 1-28 views. Rule: Short titles use the then=now equation or a direct "Your" fact on an everyday bill.
- sx24 toys: 3 views at ~24 h (weak; seasonal angle alone didn't pull). sx23 correction reached 28.
- Today: Short only (no fresh news). Topic from yesterday's topic-scout list (#2, electricity bill: 13,456 median views/day, new for us), reused to save scout quota. Title in the sx03 shape.

## Dec 14 (Mon) note
- Early reads: sx25 power bill 5 views at ~20 h, sx24 toys 3 at ~2 days. Shorts reach stays near zero across topics and shapes since ~Dec 1; the format alone isn't the fix. Keep daily Shorts as tests but the channel-level reach drop is the main problem (owner asked to check Studio for warnings).
- Today: Short only (no fresh news). Car insurance (CPI motor vehicle insurance) was the first pick but BLS API hit its daily limit and FRED doesn't carry it; switched to eating out (FRED CUUR0000SEFV). Second test of the "$X then = $Y today" title shape.
- Next long video: Fed decision Wed Dec 16 (fresh news day).

## Dec 15 (Tue) note
- sx26 dinner out reached 17 views in ~21 h: best Short since sx23 and the best "everyday" Short since sx19. 2nd test of the "$X then = $Y today" shape is ahead of sx24/sx25. Third test today (airfares).
- Data access: BLS API (api.bls.gov) refuses this network ("daily threshold reached") two days running and download.bls.gov returns Access Denied. Only use series FRED carries (car insurance CPI is not on FRED -> parked).
- Plan for Wed Dec 16 (Fed decision 2 PM ET): the long video must be built before the decision. At the 11 AM ET run, pre-build everything that doesn't depend on the outcome (intro, what the Fed controls, rate history from FRED DFEDTARU/DFEDTARL, mortgage/card-rate pass-through), with the decision lines as a short slot; voice + render the decision chapter after 2 PM and publish by ~5 PM ET. Short 2 h later.

## Dec 16 (Wed) correction
- WRONG in the Dec 14/15 notes: there is no Fed decision on Dec 16. The 2026 FOMC calendar (federalreserve.gov/monetarypolicy/fomccalendars.htm) lists the last 2026 meeting as Dec 8-9, and we didn't cover it. Rule: check the official calendar before planning around any scheduled release (FOMC, CPI, jobs); never assume the usual mid-December date.
- Today's long video instead: an evergreen everyday cost-of-living round-up built only from FRED series already verified this week (electricity, eating out, airfares, toys) plus new FRED pulls.
- ep18 "Your Bills Went Up 31%. Did Your Pay?" (long, 4 PM ET): 8 monthly bills, $100 in Nov 2019 -> Nov 2026, all from FRED NSA November values (rent CUUR0000SEHA $134.77, electricity SEHF01 $145.44, heating gas SEHF02 $155.36 = biggest, groceries SAF11 $133.86, eating out SEFV $140.00, gasoline SETB01 $145.13, used cars SETA02 $128.95, phone SEED $107.92 = smallest; toys SERE01 $99.82 = cheaper; all items CPIAUCNS $130.65; avg hourly pay CEU0500000003 +35.2%). New title shape "S1 | Q1", new main family Receipt & Recipe on a new "mail day" kitchen look; live thumbnail B (hidden item "ONE GOT CHEAPER", green, Penny left). Judge on day 3 vs ep17 (8 views day 1): does the everyday "$X then = $Y now" frame that carries our Shorts also pull a long video?
- Data gotchas: CES0500000003 is seasonally adjusted; the NSA pay series is CEU0500000003. CUUR0000SAM (medical care) returned HTML from FRED's CSV endpoint (skip it). FRED CPI series have NO October 2025 value (no CPI that month): monthly lines must skip that gap.
- Pace: the first full render printed 41 pace warnings because a small corner Penny (r=30) and static wall don't register as change. Fixed with a Penny hop every 2.5 s + a soft window-light sweep every 6 s (0 warnings). Run engine.pace_report BEFORE the full render (scratch script with narrate + pace_report takes ~1 min with cached voice).
- Hook: the first draft had the promise at 0:35 (line 5); moved to line 3 (~0:13) before rendering, costing one re-voiced line (~210 chars). Write the promise as hook line 3 from the start.

- Dec 17 (weekly): all 9 subscribers in 28 days came from long videos; Shorts 0. Voice A/B after 5 pairs: v2 avg 19.6 vs v3 13.8
  views, but topic/title spread (1-32) dwarfs it -> v2 native is the Shorts default from Dec 17. The bill-price Short shape
  ("$X then = $Y today": sx26 22, sx27 17, sx28 29) is our best Short shape this month. ep18 long showed 0 views after 19 h
  while its Short had 29: check for a Studio restriction before blaming topic; don't swap its thumbnail before Dec 19.

## Dec 17 (Thu) note (ep19)
- ep19 "Bitcoin Fell 64%. What Happened?" (long, 4:30 PM ET, https://youtu.be/RT7acFPbaaA): the gold-video shape again on a fresh
  big fall (FRED CBBTCUSD: record close $124,720.09 Oct 5 2025 -> $44,591.69 Dec 16 = -64.2%; $1,000 -> $358; Dec 4 -18.7% in a
  day, worst since Mar 2020; low $43,023.47 = lowest since Feb 2024). New night-fairground look, Coins as Data, real-data coaster
  in chapter 1; live thumb A (number lead, orange, Penny right). Judge on day 3 against gold (1,359 in 3 days) and ep18.
- Pace check BEFORE the render worked: --pace (cached voice, ~1.5 min) gave 0 warnings because the background itself moves on the
  beat (string-light bulbs every 0.5 s, turning Ferris wheel). Build the motion into the set, not into patches afterwards.
- Writing the promise as hook line 3 from the start put it at 0:13.7 with no re-voicing. Total ElevenLabs ~7k characters for
  952 words (8:17). Rule of thumb from ep18/ep19: ~115 words per finished minute with our visual pauses; 950 words = 8:15.
- Whisper writes money as digits ("$43,023"), so a line full of dollar amounts aligns at ~57% even when the audio is right:
  check it by transcribing the cached line, don't re-voice. Dates on screen: check weekday with datetime (Dec 4 2026 = Friday).
- publish_batch appends "Watch next"/"Full series" AFTER the disclaimer; to keep the description ending on the disclaimer,
  put both lines in the kit above it (link_up skips a description that already has "Full series:").
- Unverified press reasons (quantum-encryption fears) left out; the Fed's Dec 9 raise (verified on federalreserve.gov + FRED
  DFEDTARU) shown only as "context, not the cause".
- Dec 17: publish_batch.py appends "Watch next"/"Full series" AFTER the AI/education disclaimer when the kit doesn't already
  contain them (ep18 went out that way; fixed by API the next day). Rule: put those lines above the disclaimer in every kit.

- Dec 18 OWNER DECISION: stop using the owner's cloned voice. All new narration uses the stock ElevenLabs narrator
  "Brian - Deep, Resonant and Comforting" (channel/voice.json, read by engine.py). New descriptions end
  "Original script and animation. Narrated with an AI voice." (syntheticMedia stays true). Old videos keep their line.
- Competitor outliers Dec 18 (catch-up collection: 4,833 videos / 2,998 channels; the Dec 3-17 nightly runs never saved their
  data, only the Dec 17 summary survives: "Why So Many Americans REGRET Buying Tiny Homes" 2.43M views on 8.9K subs, 274x;
  "Amendment 3 & Your Florida Property Taxes" 105K on 1.1K subs, 94x). Patterns to use:
  1. Long: evergreen, searchable how-it-works money questions beat news: Social Security 62 vs 70 (2.6M / 13.7K subs),
     credit score explained, 401(k) down 10% + history, Rule of 55, $50,000 in a high-yield savings account, property taxes.
  2. Shorts: "How I split every paycheck (5 percentages)" 819K on 1.75K subs; savings challenges; "how the rich buy cars/houses";
     cost-of-living comparisons. Concrete personal-money rules, not headlines.
  3. Title shapes that win small channels: "X vs Y. The math will surprise you.", "What I learned after...", "<thing> explained".
- Dec 18 OWNER: competitor research = channels that make videos LIKE OURS (faceless, animated / cartoon / infographic /
  data-viz, made with code or animation tools), not talking heads. collect.py now searches animated-explainer queries;
  analyze.py puts a "STYLE MATCH" section first, built from channels confirmed by eye in style_channels.json.
  First 10 confirmed (of 40 reviewed): Dark Ledger, Finance Simplified, Fred - Money Historian, irza Life, Josh Invests,
  EDuckation, Mindception, ArvoAnimatics, DiEM ARCHiVE, Trust Issues. What wins for them:
  - "How Banks Treat You at Every Level of Wealth - $0 to $25M" (Dark Ledger, 1.37M views on 32K subs): tiered "every level" ladder.
  - "Dividend vs Growth: The Math Most Investors Ignore" / "Explained in 20 Minutes" (Finance Simplified, 48x): X vs Y + the math.
  - "The 2008 Financial Crisis Explained Like You're 5" (Fred, 49x, 36 min): money history, simple words, long.
  - "Credit Score Explained / Complete Beginner's Guide" (irza, 180x, 22 min): evergreen beginner guide, infographic slides.
  - Shorts: a cartoon character explains one money rule ("Ducky explains Taxes", 5.4M on 21.6K subs).
  These animated winners run 14-36 min (longer than our 8-10). No real-brand logos for us (Josh Invests uses Fidelity's).
- Animated competitor outliers 2026-12-18 (nightly; 38 confirmed animated channels of 80 reviewed by thumbnail):
  1. "How Binance Lost $6,300,000,000 in One Night" (Gloam, 2.6M views on 8.7K subs, 300x, 15 min) and "Who Does America Owe
     $40 Trillion? (Explained Like You're 5)" (PENNY, 1.16M on 14.7K, 79x, 15 min): one giant dollar number + "how/who" question,
     cartoon money-history explainer ~15 min. Our ep19 bitcoin and debt/deficit topics fit this; use "Explained Like You're 5".
  2. "Your Life at Every Level of a Reverse Mortgage" (Life in Levels, 73x) + Dark Ledger "Every Level of Wealth" (1.44M): the
     LEVELS ladder format is repeatable on any money topic (credit score, salary, net worth, retirement savings).
  3. Shorts: a cartoon character explains ONE money rule or story ("Roth IRA explained for beginners" 172x on 1.3K subs; "Who
     gets your Social Security after you die? (6 people)" 95x; "How $100 became $204,984" 113x). Note: a competitor named
     "PENNY" exists (14.7K subs); keep our Penny visually distinct and never use their name in titles.

## Dec 18 (Fri) note (ep20, first "at every level" ladder + first Brian video)
- ep20 "Your Car Loan at Every Level. $20K to $60K" (long, evergreen search explainer, 8:06): the competitor STYLE MATCH
  ladder format (Dark Ledger / Life in Levels) on "car loan interest" (~9,000 views/day median top videos, 12/15 small
  channels). Each price level = one floor of a parking garage (new look, Money Machine family, Anton + Nunito); payment
  splitter in chapter 1; floor HUD shows level + total interest. All rates FRED (Fed G.19): 5-yr finance-company 7.54%
  (Aug 2026), 6-yr 7.17%, banks 4-yr 7.47%; ladder $401/$4,068 ... $1,203/$12,205 recomputed with the amortization
  formula and asserted. Live thumb A ("$12,205 IN INTEREST", pink, Penny left). Judge it on SEARCH traffic over 4 weeks,
  not day-1 browse (rule 0d), and compare with ep18/ep19.
- BRIAN PACE: at the old EL_SPEED default 1.12 Brian reads ~190 words/min inside sentences (1,040 words = 6.9 min,
  clearly too fast for an explainer; the clone needed 1.12 because it was slow). At EL_SPEED 1.0 + EL_MAXPAUSE 0.45 the
  same script runs 7.85 min (~160 wpm incl. pauses), close to the top explainers' 163 wpm. Use EL_SPEED=1.0 for Brian
  (set in the episode file before importing engine) and plan ~135 words per finished minute: 8:00+ needs ~1,100 words.
  Re-voicing the whole script cost a second ~6k characters: decide speed on 2-3 test lines BEFORE voicing everything.
- Whisper retries on money-heavy lines burned ~1,000 extra characters (the engine retries up to 3x when coverage < 0.9);
  ELEVENLABS_CHAR_BUDGET caps a run safely: set it on every --plan.
- Title shape: "X at Every Level: $A to $B" is S2 (43% of our titles, originality FAIL); "X at Every Level. $A to $B"
  (S2 | S1, 6%) passes.
- Grid: the newest 4 live thumbnails used orange, green, red and blue; pink was the free color (Penny left after ep19's right).

### Animated competitor outliers 2026-12-19 (19 new animated channels confirmed by eye; 57 total)
- "Every Level" keeps winning across new channels: Psycho Bro "What Every Level of Wealth ACTUALLY Feels like" 575K on 8.45K subs (68x, 7:39, homeless-vs-trillionaire cartoon split thumb); Bille Finance "Your Life at Every Level of Credit Score (300 to 850)" 259K on 27.8K (9.3x, 18:29); Frank Unseen "How Dirty Money Becomes Clean at Every Level" 387K (13x, 23:00). Copy in spirit: our own ladders with a clear range in the title ("300 to 850", "$0 to $25M") - next candidates: credit score levels, rent levels, salary levels. ep20 used this shape.
- "X vs Y - The Real Math" confirmed again: Mark Invests "Renting Vs Buying a Home - The Real Math" 498K on 20.1K (24.8x, 19:18) and "Roth IRA vs 401(k) - The Real Math" (flat cartoon, two jars/vaults side by side). Copy: a renting-vs-buying video with real FRED rent/price/mortgage data and our own side-by-side device.
- "How X Actually Makes Money" business breakdowns: Marcus Explains "How Pawn Shops Actually Make Money" 525K (14.2x, 25:47) and "The Economics of Music Labels" 481K - flat infographic with percentage splits on the thumbnail. Long lengths (18-26 min) dominate these winners; our 8 min is short.

### Animated competitor outliers 2027-01-02 (2 candidates, both animated; 164 animated channels total)
- Britishist "How your nan giving you money works" = 27.6x its channel's usual views (3D cartoon grandparents, UK
  "How it works" comedy Short). Copy in spirit: a warm family money moment everyone has lived (a gift, pocket money),
  explained as a tiny "how it works" flow. US version idea: "How a $20 birthday card from Grandma really works"
  (gift tax annual exclusion is $20,000 for 2027 per IRS, so no tax form for normal gifts).
- Tera.Animation "You paid the mortgage for 6 years. They gave the house to your brother" 18,318 views in 1 day
  (132 s stick-figure story, "Part 1" series). Family-money-fairness drama with a cliffhanger keeps working for story
  Shorts; a narrated Penny story Short in parts is worth testing once voice is back (no legal advice; general facts only).

### Animated competitor outliers 2027-01-01 (4 candidates, 1 animated; 162 animated channels total; a quiet holiday week)
- Doki Doki Study Club "Taxes Explained in 3 Cups of Tea" 10,669 views in 3 days (60 s anime-style character Short): a
  weekly payslip card ($400 gross, minus tax, "you get") explained with a 3-cups metaphor. The everyday-object metaphor
  (cups of tea = tax pieces) is the reusable idea; our sx06 already covered the payslip, so only the metaphor is new.
- No new big outliers from animated channels since Dec 28; "How Billionaires Avoid Paying Taxes!" (The Next Level
  Explained) kept climbing to 116,709. Holiday weeks are slow for this niche; expect the Jan 1 rule changes to drive
  searches (new limits, new year's budget) next week.

### Animated competitor outliers 2026-12-31 (2 new candidates, both animated; 161 animated channels total)
- The Next Level Explained "How Billionaires Avoid Paying Taxes!" 103,376 views in 3 days (75 s 3D cartoon skit, 82x):
  two characters, one asks "why don't you sell?", the other borrows against shares instead. Copy in spirit: a two-
  character dialogue Short explaining a legal money mechanic, with on-screen speech bubbles (works silent); only rules we
  can source (IRS: loans are not income; capital gains are taxed when you sell).
- Ray vs Grey "He saved $5, His coworker spent $5. Look what happened" 386,969 views (29 s cartoon Short, from the Dec 28
  list, still climbing): two side-by-side characters, same small daily choice, years fast-forward. A split-screen
  "same $5 a day" Short with real numbers (e.g. $5/day = $1,825/yr; growth only with a stated, sourced rate) fits us.
- Benistash "Got a $14,500 Hospital Bill? Do NOT Touch Your Wallet Yet" 128,347 views (64 s): a scary bill + "wait" hook.
  Possible US angle with sourced rules (No Surprises Act, CMS; itemized-bill rights) — check facts carefully first.

### Animated competitor outliers 2026-12-30 (only 2 new candidates, both animated; 159 animated channels total)
- tetomiku "You're Taxing Me AGAIN?!" 360,035 views in 6 days (66 s anime-style cartoon Short, 17x): a receipt that keeps
  adding tax lines until "YOU KEEP $0". Copy in spirit: a real US paycheck receipt Short (gross pay, then federal income
  tax, Social Security 6.2%, Medicare 1.45%, state tax) built only on IRS/SSA rates; receipt look like our sx39.
- Tyler "He Bricked Up One Window to Dodge the Tax on All Ten" 11,631 views (68 s 3D cartoon history): odd historical
  taxes are a cheap, evergreen hook (window tax). Only with a solid historical source.
- Reminder (from Dec 13 note): PENNY's "Who Does America Owe $40 Trillion?" (1.16M) is still in the top 5 of our style
  list. Our built ep24 shares the topic; its title "America Owes $40 Trillion. To Whom?" is close to theirs, so before
  publishing ep24 recheck the title (different shape, e.g. "Who Lent America $40 Trillion?"... must not echo theirs).

### Animated competitor outliers 2026-12-29 (8 candidates, 6 animated; 157 animated channels total)
- GLOBEAT "Countries And Their Money, But In 3D" 1,487,558 views in 4 days (27 s 3D map Short, 605x). Each country rises
  as a 3D block sized by a money number, with a "where is your country?" ending. Copy in spirit for the US: "States and
  their ___ in 3D" (median household income, Census ACS; or minimum wage, DOL) as extruded state blocks; 25-30 s, silent,
  ending question about the viewer's own state. Fits our silent-Short pipeline.
- Knox Clips "The Difference Between Rich And Poor" 17.0M views (74 s 2D cartoon Short); the same title shape copied by
  smaller cartoon channels gets 1K-30K. The original wins, copies don't: never reuse a viral title verbatim.
- Worth Race "Debt Was Nice At First" 26,499 views in 4 days (38 s stick-figure Short): debt feels good then crushes
  (house lifted, then falls). A visual metaphor of compounding card debt, built on Fed G.19 / card APR data, could work.

### Animated competitor outliers 2026-12-28 (13 candidates, all animated; 151 animated channels total)
- Itera Explains "The tiny rings in money that make some copiers refuse" 824,228 views in 5 days (2:14 3D cartoon, 155x).
  A hidden design detail on everyday cash. Copy in spirit: "secret features on a $20 bill" (color-shifting ink, security
  thread, watermark, microprint) sourced ONLY from the U.S. Currency Education Program (uscurrency.gov); close-up bill
  zooms as the device. Fits a silent Short too.
- Prybit "Why Can't You Spend $500,000 You Found?" 598,432 views in 4 days (1:57 cartoon, 146x). A "what happens if"
  money-rules question with a big number. Copy in spirit: found-money / unclaimed-property angle (unclaimed.org, state
  treasurer data), question title with one number.
- Willpower Animated "He Took The Money. Watch What He Did With It." 11.9M views in 3 days (38 s stick-figure Short):
  a choice + consequence with no words needed. Supports our silent Shorts: one decision, show the result.

### Animated competitor outliers 2026-12-27 (only 20 candidates today, 3 animated; 138 total)
- Nick Films "Online Payment Unsuccessful, But Money Debited" 1,598,792 views in 8 days (128 s cartoon Short, 46x, Hindi).
  An everyday money panic moment (the app says "failed" but the bank took the money) and what happens next. Copy in spirit
  for the US: "Card declined but the charge shows up?" (pending authorization holds, how long they last), only with rules
  we can source from the CFPB / card networks; a panicked cartoon face with a phone as the first frame.
- Data Is Beautiful "Where Does Our Money Go? Data from 1925 to 2026" 17,810 views in 7 days (6:13 bar-chart race of
  household spending shares). Copy in spirit: a long video or Short on how the US household budget changed (food vs housing
  vs health care shares), built on BLS Consumer Expenditure / BEA PCE data, as an animated bar race.
- Odity "Every company's budget logic explained" 36,468 views as a 9-second flat-cartoon joke Short: very short relatable
  gags travel; supports testing a sub-15-second silent Short.

### Animated competitor outliers 2026-12-26 (3 new animated channels confirmed by eye; 135 total; a thin day, most candidates were talking heads and news)
- TED-Ed "Which is better: Buying or renting a home?" 828,416 views (6:04, flat illustration, Oct 2026). Same question as our
  ep21 (5 views): the title is a plain everyday question with no number, and the thumbnail is two identical houses tagged
  FOR SALE / FOR RENT. Evidence for the ep21 day-7 check: try a simpler "Buy or Rent?" style package with two houses.
- Simply Animated "Money or Time?" 21,307 views as a 17-second stick-figure Short: one balance scale tipping between a
  clock and a dollar. Copy in spirit: ultra-short (15-20 s) one-metaphor silent Shorts with a choice in the title, close to
  our Pick One format.

### Animated competitor outliers 2026-12-25 (10 new animated channels confirmed by eye; 132 total)
- Cupid_animations "You finally realize how taxes actually work" 527,063 views (73-second stick-figure Short, 161.7x its
  channel); the same joke from another cartoon channel has 1,088,763. A relatable "you finally realize..." moment told as a
  tiny cartoon scene wins. Copy in spirit: a 30-60 s Penny scene where an everyday person sees where one paycheck goes
  (federal tax, FICA 7.65%, state), every number from IRS/SSA rules; our own characters and gag.
- Microburbs Australia "What if the minimum wage was $100 an hour?" 41,318 views (90 s data-viz Short, 4.5x): a "What if X?"
  question answered with one real chart (wage histogram). Copy in spirit: "What if minimum wage was $25?" on BLS wage data,
  one histogram that fills in, no voice needed (fits silent Shorts).
- Geo Explain "Socialism, Capitalism, Communism and Fascism Explained With 2 Chickens" (25.8x, animated map + character):
  explaining a big abstract idea through one tiny everyday object. Copy in spirit for us: "How a loan works, explained
  with one pizza" style object metaphors in Shorts (no politics).

### Animated competitor outliers 2026-12-24 (9 new animated channels confirmed by eye; 122 total)
- Mr. Finance "The Economics of Owning a Gym" 326,313 views (22:38, 3.9x). Infographic thumbnail: one storefront in the
  middle, money-flow labels around it (revenue, rent, equipment, profit). Copy in spirit: an "economics of owning a <everyday
  business>" episode (laundromat, car wash, food truck) built from official/public cost data, with our own coin-flow diagram
  around one cartoon storefront. Title shape "The Economics of Owning a X".
- Extra History "War Time Inflation" 1,953,955 views as an 84-second cartoon Short. A history-money Short told like a
  story clip can travel far. Copy in spirit: a Short "the year prices doubled" built on BLS CPI history (e.g. 1946-47).
- Branch Education "How Does Tap to Pay Work? The Hidden Circuit in Your Credit Card" 801,032 views (30:18, 3D cutaway
  animation). Curiosity about an object in your pocket works. Copy in spirit: "what happens to your $5 when you tap"
  (the money path card -> network -> bank, fees from our ep22 CFPB data), with a cutaway device.

### Animated competitor outliers 2026-12-23 (9 new animated channels confirmed by eye; 113 total)
- How Money Works "How Is Everything Outpacing Inflation At The Same Time?" 1,568,778 views (13:32, Apr 2026; at 0.9x it is
  normal for that big channel). Thumbnail: a multi-line chart (RAM, PS5, gas, rent, food rising above an "INFLATION" line) and
  "THE MATH IS NOT MATHING". Copy in spirit for our CPI episode: put one chart of everyday items vs official CPI, each line
  labeled with a plain word, on the thumbnail; the title asks the viewer's own question ("why does everything...").
- PragerU "Who Caused the 2008 Great Recession?" 2.53M views at 6:01 (an illustrated city with a falling red arrow). The
  political framing is not for us, but it proves a 5-6 minute illustrated "Who caused X?" history explainer can reach millions.
  Note it as a possible shorter long-form length to test (6-8 min) after the "Who does America owe" episode.
- Nick Invests "The 6 Wealth Levels Where Compounding Gets Insane" 136,302 views (25:09; cartoon character next to cash stacks
  at $50K/$100K/$250K/$500K/$1M/$2M). This is the "levels" shape again, applied to compounding. Copy in spirit: a "levels"
  ladder thumbnail with circled milestones for any growth topic.

### Animated competitor outliers 2026-12-22 (15 new animated channels confirmed by eye; 104 total)
- Billionaire Files "How the Economy Actually Works (And Why Nobody Understands It)" 215,837 views / 4,900 subs (44.0x, 19:14). With The Wealth Engine (97x) and Who Gets Paid "The Economy of the United States Explained" (33K / 1,950 subs, 17.0x, 23:07), this makes three small animated channels winning the big "how the economy works" explainer. Copy in spirit: one plain-words whole-system episode (money -> jobs -> prices -> rates) built on our own coin-flow devices, with a title shaped "How X Actually Works".
- Big Data Factor "How Big is a Trillion in True Scale" 894,890 views (8.5x, 3:48). This confirms yeti dynamics' (Dec 21) scale-simulation format. Copy in spirit: a short (3-5 min) pure-visual scale piece (e.g. the national debt, from Treasury data, as stacked $100 bills next to things people know), with almost no narration and every number sourced.
- How Business Worked "Inflation Used To Be MUCH Higher... Why Does It Feel Worse Today?" (1.3x): a red line chart with "1980" vs "NOW" arrows on the thumbnail. Copy in spirit: a "then vs now, why does it feel worse" title shape plus a two-point chart thumbnail, for a CPI episode.

### Animated competitor outliers 2026-12-21 (14 new animated channels confirmed by eye; 89 total)
- EverythingProfessor "Simply Explaining Financial Questions EVERYONE Has" 1.57M views (15:16): a compilation of 10 plain questions (why is $1 worth $1, why can't we print money, what is inflation), with an icon-grid thumbnail. Copy in spirit: a "money questions everyone has" episode built from our own explainers and sourced numbers, with a grid of 6-10 simple icons as the thumbnail.
- yeti dynamics "US National Debt Visualized ($36 Trillion Dollars)" 486K (4:29): a 3D scale simulation, a pile of cash growing next to tiny people, almost no talking. Copy in spirit: a short "$X visualized" scale device (e.g. card interest of $160B as stacked pallets beside a house) for a Short.
- The Wealth Engine "How Economy Actually Work?" 495K on 5.1K subs (96.8x, 13:48), plus How Money Works Uncut "How Inflation Actually Works" 245K: "How X Actually Works" is still the strongest title shape for small animated channels. Our ep22 uses the same shape ("How Credit Cards Make Money").

### Animated competitor outliers 2026-12-20 (18 new animated channels confirmed by eye; 75 total)
- "X vs Y - The Real Math" is now our strongest proven shape: Wealth Logic (new, animated: cartoon presenter + icon infographic) "Real Estate Vs Stocks - The Real Math (Which One Will Make You More Money?)" 1.62M on 103K (15.7x, 15:16); Finance Simplified "Dividend Stocks vs. Growth Stocks: The Math Most Investors Ignore" 208K on 4.3K (48x, 20:10). Copy in spirit: next X-vs-Y candidates "Real Estate vs Stocks" and "Dividend vs Growth", same Twin Sheets-style split device, 15-20 min. Wealth Logic's "If You Don't Understand Bonds, You Don't Understand Money" (7.4x, cartoon presenter at a giant certificate) = a "one big object" explainer thumb.
- Beginner mega-guides on tiny channels: irza Life "Credit Score Explained / Complete Beginner's Guide" 811K on 4.5K (180x, 21:46); No Fluff Finance "Basic Financial Concepts YOU Should Understand - Simply Explained" 620K on 19K (33x, 18:11). Copy: a 18-22 min evergreen "Complete Beginner's Guide" (credit score first), chaptered, searchable title, no news hook.
- Andy Explains Money also made "Renting vs Buying a Home? - The Real Math" (3.2x, cartoon "HOUSE TRAP" thumb with rent/buy arrows) - ep21 is in a crowded, proven lane; judge it at day 7 on search traffic.

### Dec 19 notes
- FRED blocked this machine (403 / Access Denied for curl and urllib, all fredgraph.csv URLs). Fallbacks: mortgage rates from the original source, Freddie Mac PMMS (https://www.freddiemac.com/pmms/docs/PMMS_history.csv, works); cached FRED files in channel/data/*.csv (check their last date and say it). Retry FRED with pauses; don't hammer it.
- learn.py: ep20 (car loans, first Brian video) 7 views in day 1 vs ep18 0 and ep19 2 - still tiny. Every recent long video gets almost no browse/suggested traffic; with 13 subscribers the SUBSCRIBER source that fed ep09-ep12 is gone. Evergreen searchable "every level" / "X vs Y real math" topics (research Dec 18-19) are the bet; judge them at day 7 on YT_SEARCH views, not day 1.

## Dec 19 (Sat) note (ep21, first "X vs Y, the real math" + first 10-minute video)
- ep21 "Rent or Buy a Home? The $2,360 Rent Line" (long, 4:30 PM ET, https://youtu.be/wiAsOHeaiBs, 10:10, 1,510 words): the
  Mark Invests "Renting Vs Buying a Home - The Real Math" format with our own Twin Sheets device (one house drawn twice on an
  architect's blueprint; rent teal left, buy amber right). Data: MSPUS Q3 2026 $393,300 (cached FRED file), Freddie Mac PMMS
  7.15% (12/17/2026) and 2.65% record low (1/7/2021), Case-Shiller +3.06%/yr and CPI rent +3.47%/yr over 20 years, DGS10 4.92%.
  20% down / 30 yrs = $2,125 (2021: $1,144, same as sx31). Owning $2,944/mo with 1% tax + 0.5% insurance + 1% upkeep (stated
  assumptions); year-one money gone $36,099 = $3,008/mo; monthly race model -> tie rent 2/5/7/10/15 yrs = $3,510/$2,560/
  $2,360/$2,190/$2,030. Title shape Q1 | S1 (4%). Live thumb A (choice gap "WHICH WINS?", yellow, Penny right).
- Length: 1,510 words at Brian 1.0 = 10:10 (~149 words per finished minute with 0.5 s gaps; ep20's 135 included longer
  visual pauses). For 10:00+ plan ~1,500 words; check with --plan before adding more lines (only new lines get voiced).
- You-rate: 4.0 per 100 words (ep20 1.7) by making the renter in the race "you" - no line felt forced.
- Pace detector samples every 0.5 s: a Penny hop shorter than 0.25 s (ph < 0.2 of a 2.5 s cycle) is never sampled, so
  scenes looked frozen to pace_report though they moved. Make the hop window >= 0.3 of the cycle; every phase of a scene
  (assumption chips, chart, recap cards) needs the corner rider, not only the main phase.
- FRED stayed 403 all day; urllib also gets 403 from freddiemac.com while curl works: download PMMS with curl, parse locally.

## Dec 20 (Sun) note (ep22, first "How X actually makes money" business breakdown + first 12-minute video)
- ep22 "How Credit Cards Make Money. $160 Billion a Year" (long, 4:30 PM ET, https://youtu.be/jV7Ze5Z9sE0, 12:03, 1,914
  words): the Marcus Explains "How Pawn Shops Actually Make Money" format with our own Tube Splitter (one $100 dinner shot
  through brass pneumatic tubes to the bank vault) + a Money Map HUD that lights SWIPE / INTEREST / FEES / REWARDS as each
  is explained. Midpoint re-hook = "Who pays for your rewards?" (coin columns $47.5B vs $160B = $3.37 per $1).
- Sources that work with plain curl and need no FRED: CFPB "Consumer Credit Card Market" report (Dec 2025 PDF), Fed
  "Profitability of Credit Card Operations" (ccprofit2025.pdf), Fed G.19 HTML, Visa USA interchange rate sheet PDF. Read
  PDFs with pdftotext: raw mode for the CFPB/Fed reports (layout mode breaks sentences across columns, so exact-phrase
  asserts fail), -layout for the Visa rate tables. fetch_ep22.py asserts every quoted phrase so a revised PDF fails loudly.
- Length: 1,914 words at Brian 1.0 = 12:03 (~159 words per finished minute; ep21 149). For 12:00+ plan ~1,900 words.
- A bad sfx name ('upgrade') only crashes AFTER all scene segments render (audio mix runs last). Valid kinds: pop, ding,
  whoosh, down, tick, hit, riser. If it happens, fix and rerun with RESUME=1: finished long_XX.mp4 segments are reused
  (saved ~45 min). Better: grep the sfx names before the full render.
- New fonts: Big Shoulders + Work Sans static weights made from the Google Fonts variable TTFs with fontTools instancer
  (studio/assets/fonts/, OFL).
- No agent-spawn tool was available in this run, so the script-doctor and thumbnail-expert checklists were applied by hand.

## Dec 21 (Mon) note (ep23, first year-ahead "what history says" video, museum exhibit-hall look)
- ep23 "Your 401(k) in 2027? What 98 Years Say" (long, 4:30 PM ET, https://youtu.be/Ddn8-meTbzI, 12:29, 1,943 words): topic-scout demand
  "stock market 2027" (70,814 views/day). Calm, no-forecast year-ahead: all 98 calendar years of the S&P 500 (1928-2025)
  as balls on a museum Galton board (the Year Board, full at frame 0 and refilled ball by ball in chapter 1). 66 up / 31
  down / 1947 exactly flat (15.30 -> 15.30); median +11.6%, mean +8.1% but only 6 years within 2 pts of it; 6 years
  below -20%; 31 of 66 up years had a 10%+ dip inside (2025: -18.9% then +16.4%); Maya's real-index 401(k) through 2008
  ($9,214 vs $17,000 put in at the Mar 9 2009 low, back above Mar 11 2010, $559,226 vs $123,000 by Nov 23 2026).
  Midpoint re-hook = "what the yearly board hides" (the dip inside the year) handing off to the 2008 account.
- DATA: Yahoo chart API answered 429 to plain curl (both query1/query2) and FRED is blocked, but fetch_ep17.py had already
  saved FRED SP500 to Dec 10 2026 (channel/data/ep17_raw/SP500.csv). fetch_ep23.py READS that file and checks it against
  the Yahoo closes day by day (all 2026 days identical; 6 old days differ by cents = later revisions), so the video says
  "through December 10, 2026". Check the ep*_raw folders for a newer saved copy before falling back to an older date.
- GOTCHA: rounding yearly returns to 2 decimals in the numbers JSON turned 2011 (-0.003%) into -0.0, which compares as
  "not down" and would have drawn it gray. Store returns with 4 decimals and classify from the stored value; assert the
  up/down/flat counts after loading.
- Title shape: "Your 401(k) in 2027: What 98 Years Say" is one S2 sentence (43%+ of titles = originality FAIL); the
  question-mark split "Your 401(k) in 2027? What 98 Years Say" is Q1 | S1 (4%) and passes.
- ElevenLabs: the account counter rose ~25k characters during this run while ep23's own run was capped at 15.5k (12.2k of
  spoken text + Whisper retries + one 140-char re-voice); something else was using the account at the same time. Read
  the usage right before and right after the voice step and attribute only the capped amount to the episode.
- Hook timing: hook line 2 ran 10.8 s and pushed the promise to 15.2 s; cutting one sentence (re-voice ~140 chars) moved
  it to 13.1 s. Keep hook line 2 under ~9 s of audio (~25 words).
- Render speed: 22,455 frames at 1440p on 4 cores took ~71 min wall clock (16:50 -> 18:01 UTC), about 2x the
  per-frame estimate from timing single frames; the museum lamps + light cones + gradient wall are costly per frame.
  Start the full render at least 90 min before you need the file.
- qa.py still flags any long not at 2 PM ET; kits for the 4:30 PM slot set "custom_time": true (ep23_kit.py does).
- No agent-spawn tool in this session, so the script-doctor and thumbnail-expert checklists were applied by hand.

## Dec 22 (Tue) learn check
- learn.py: watch hours 74.5 of 4,000. Long videos live 3+ days: ep20 car loan "at Every Level" leads the recent run
  (28 views, 3.4 min avg view, mostly SUBSCRIBER traffic); ep21 rent vs buy has only 5 views but the best retention
  on the channel (6.6 min avg view, 65% avg viewed), so the problem is reach (impressions), not the video. Keep the
  day-7 judgement for ep21's title/thumb (no swap yet). ep18 "Your Bills Went Up 31%" still 0 views after 4 days:
  waiting on the owner's Studio check for restrictions.
- The 1-decimal rounding trap hit again (2011 = -0.003% showed as 0.0 in sx33's data): store yearly returns with
  4 decimals and count up/down/flat from the raw numbers.

## Dec 22 (Tue) note (ep24)
- ep24 "America Owes $40 Trillion. To Whom?" is built render-ready (data, script, stills, thumbs A/B/C, kit draft,
  plan) but NOT voiced, rendered or published: the ElevenLabs account read 528,340 / 610,000 (86.6%) at 16:20 UTC and
  533,264 (87.4%) at 16:45 UTC, above the 80% stop rule, before any ep24 character was spent (the counter rose ~5k
  while this run spent nothing, so something else is using the account). Quota resets Jan 2 2027 18:51 UTC. To finish:
  `python3 channel/ep24_debt_owners.py` (cap ELEVENLABS_CHAR_BUDGET=16000; ~10.2k spoken chars), then
  `python3 channel/tools/ep24_kit.py` (rewrites the estimated chapters from out/ep24_chapters.txt and drops
  "chapters_estimated"), then publish with channel/plans/ep24.json (change the date first) and qa.py.
- DATA: Treasury Bulletin PDFs/old URLs are dead or stale; the OFS-2 ownership table is on Fiscal Data
  (v1/accounting/tb/ofs2_estimated_ownership_treasury_securities, latest full split June 30 2026). Census API needs a
  key (302 missing_key); use the www2.census.gov NST-EST<vintage>-ALLDATA.csv file. TIC: slt_table5.txt. Fed H.4.1:
  the "U.S. Treasury securities" row gives week-avg change vs year ago AND the Wednesday level; take the Wednesday level
  and cross-check it with the maturity table.
- The pie shares mix dates (Debt to the Penny Dec 18, H.4.1 Dec 16, TIC October); say "about" and state the dates in
  the description. "Investors at home" = public minus Fed minus foreign, cross-checked with OFS-2 (June) shares.
- Unverifiable fact = no device: bill thickness had no official page we could reach, so no stack-height/pallet visual;
  the true-scale device uses only the verified note length (uscurrency.gov), weight (BEP FAQ) and Moon distance (NASA).
- Money with a scale word needs the spoken override ({$40 trillion|forty trillion dollars}); check_numbers() rejects
  any un-overridden "$N trillion/billion" in spoken text.
- Stills critique fixed: hook frame 0 now shows the finished picture (title + all four labels at t=0, bigger pie);
  ledger rows moved below the HUD; night-sky phase got its own navy background (it was drawn on the cream wall);
  empty first 8-15 s of three scenes filled (ghost cake stands, turning cherry slice, fanned $100 notes).
- Thumbs: thumbs4 has no pie element, so ep24_thumbs.py draws the 3/4 pie as raw SVG (generator script, rerunnable).
  A bigger "$40 TRILLION" in thumb A repeated the title, so A says WHO GETS PAID? instead.
- Dec 22 ops: ElevenLabs was at 86.6% of 610k by 16:20 UTC (69.4% at Dec 21 ~18:00 UTC) - ~105k characters used in a day
  by something outside the video pipeline. Per the 80% stop rule ep24 was NOT voiced (script, data, thumbs and kit are
  ready: see the ep24 note). sx34 Short (~600 chars) was voiced before the usage check - from now on read the
  account usage BEFORE any voice call, Shorts included.

## Dec 23 (Wed) note
- ElevenLabs at 90.8% (553,997 of 610,000) at 16:20 UTC, up ~20k since yesterday with no voicing by this channel. Still no
  long video (owner asked: allow 95% or wait for the Jan 2 reset). ep24 stays ready to voice.
- First NO-NARRATION Short (sx35): on-screen text + music only, beats every 2.6-5 s, built from ep24's verified facts.
  Compare its 3-day views and swipe-away against the narrated Shorts: if it holds up, silent text Shorts are a free fallback
  whenever the voice budget is tight.
- Its description still ends with the standard "Narrated with an AI voice." line (owner's fixed ending), although this
  Short has no voice; fix the ending rule for silent videos if the owner agrees.
- learn.py: watch hours 75.0. ep21 rent vs buy now 7.0 min avg view (69%) on 20 views; ep23 401(k) 23 views day 2.

## Dec 24 owner tip: "pick a pod" choice format (owner shared a viral 3D series, 10.4M views on 9 videos)
- The series: 3D characters in glowing glass pods side by side, "WHICH ONE?" / "ONE OF THESE", the viewer picks before the
  reveal. The hook is the decision: viewers commit to a choice, then stay to see what it costs them, and argue in comments.
- Ours, in spirit only (no real or famous people, no politics, no copying their pods or characters): "PICK ONE" money Shorts
  with 2-3 original Penny-world characters or offers in our own glass pods, a 2-second "pick now" beat, then the reveal
  with real numbers. Ideas: $1M today vs a penny doubled for 30 days vs $1,000 a day for a year (pure math); which job
  pays more per hour (BLS OES wages); same $10,000 in 1996 in a savings account vs an S&P 500 index fund vs a mattress
  (our cached SP500TR + FDIC national rate data; history only, not advice); which grocery item rose most since 2020 (BLS CPI).
- It works with no narration (big text + a ticking choice timer), so it fits the silent-Short fallback while voice is tight.

## Dec 24 production note
- First "Pick One" Short (sx36 jobs): 3 pods, a 3-second countdown, then the reveal one pod at a time with the surprise last
  (tech lost jobs; health care took 47% of all new jobs). No narration. Judge on day 3 against sx35 (silent, 1 view day 1)
  and sx33 (11): if Pick One beats both, it becomes the default silent Short shape while voice is capped.
- Dropped two ideas before building: a grocery pick (coffee +124% since 2020) repeats ep13_short_coffee's exact fact, and a
  coin-cost pick could not be sourced (usmint.gov refuses automated fetches). Always grep our old titles/descriptions for
  the fact before building a Short.
- learn.py: ep23 (401k 2027) 26 views by day 3, best long-video start since ep20; ep21/ep22 still under 6. ep21 package
  judged Dec 26 as planned.

## Dec 25 production note
- Pick One #2 (sx37 prices since 2000, toy-shop jars). Dropped a tax-bracket "raise" pick before building: sx06 already made the
  "you pay less than your bracket" point. IRS 2026 brackets now verified from irs.gov (single: 10% to $12,400, 12% to $50,400,
  22% to $105,700; standard deduction $16,100) for a later video that needs them.
- ElevenLabs unchanged at 90.8% since Dec 23: the outside use stopped. Still above 80%, so no voiced work.

## Dec 26 production note (ep21 day-7 check)
- ep21 rent vs buy at day 7: 5 views but 6.2 min average (61% viewed), the best retention per view we have. Reach is the
  problem, not the video. The live thumbnail (A, two houses + "WHICH WINS?") already matches TED-Ed's 828K "Buying vs
  Renting" package, so ONE change only: the title, from "Rent or Buy a Home? The $2,360 Rent Line" (jargon) to
  "Rent or Buy a Home in 2026? The Real Math" (plain question). Thumbnail unchanged so the result reads cleanly. Check
  impressions/CTR on Jan 2.
- Short sx38 (saving rate) is deliberately not a Pick One (2 in a row is enough; vary the format). First title tried had
  the "S2" shape on 43% of titles and failed originality.py; switched to a question.

## Dec 27 production note
- sx39 receipt bar race (idea from Data Is Beautiful's bar race). Rule learned while building: in a "from year A to year B"
  race, never show in-between numbers or years unless they are real data points. The first cut showed "1993" and dollar
  values that were only interpolation; now the header reads "1959 -> 2026" during the move and amounts appear only at
  the two real dates.
- Title shape "S2" (one plain sentence) is still at 43% of all titles and blocks new titles; question titles pass.

## Dec 28 production note
- sx40 is our first non-statistics Short: a "hidden features" object close-up (from Itera Explains' 824K outlier). Facts
  only from uscurrency.gov, quoted in raw/source_notes.txt and asserted in build_timeline.py. Drawing rule for money
  objects: cartoon bill only, no portrait or real design, labelled "cartoon bill, not a real note design" on screen.

## Dec 29 production note
- sx41 3D tile-grid state map (from GLOBEAT's 1.5M "countries in 3D"). Build notes: extruded tiles over ~190 px tall
  hide the row behind; keep the max extrusion near 3 row-heights. publish_batch rejects "<" and ">" in descriptions
  (wrote "MEHOINUS<state>A646N" once; spell it out instead).
- New container check: if text renders in a serif font, the Poppins files are missing from /root/.fonts; copy
  studio/assets/fonts/*.ttf there (setup.sh does this, but check before rendering).

## Dec 30 production note
- Dropped the paycheck-receipt idea (Dec 30 research): sx06 "$64,428 Salary: You Keep $53,948" already did it. Before
  building, search all upload kits' titles AND descriptions for the topic words (done here; also found card and minimum
  wage topics taken). Built sx42 "How long to earn $1 million" instead (new Lifetime Ruler device).

## Dec 31 production note + weekly finding
- Silent Shorts get ~5-10x fewer views than voiced ones (see WEEKLY_REPORT Dec 31). Rule: when voice is available, Shorts
  are narrated; silent text Shorts are a fallback only while ElevenLabs is capped.
- sx43 (IRS Saver's Match, starts 2027) = a timely "new rule" Short from an official IRS page; check the IRS newsroom
  for dated changes near Jan 1 and tax season.

## Jan 1, 2027 production note
- sx44 = the IRS 2027 inflation-adjustment numbers (irs.gov newsroom list pages fetch fine with curl; the current-month
  list is https://www.irs.gov/newsroom/news-releases-for-current-month). Silent again (ElevenLabs resets Jan 2 18:51 UTC,
  so tomorrow's 16:12 run is still before the reset: build visuals first, voice after 18:52 UTC).
