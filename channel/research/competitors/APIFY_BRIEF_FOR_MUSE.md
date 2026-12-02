# Apify data brief for Muse: Coin Theory (money education, USA)

**Goal:** give Claude the data it can't get for free, to make better faceless videos (animated, AI voice, no presenter)
for YouTube, Instagram and Facebook. No TikTok, no Reddit.

**Claude already gets these free every night (do NOT pay Apify for them):** YouTube video lists, views, likes,
comments, subscribers, length, tags, thumbnails and channel stats (about 3,000 new videos/day). Also do not re-scrape the 22
channels from account 1 (Graham Stephan, Andrei Jikh, The Plain Bagel, WhiteBoard Finance, Humphrey Yang, The Money Guy
Show, Caleb Hammer, Minority Mindset, Meet Kevin, The Financial Diet, Ramsey Solutions, Nate O'Brien, Two Cents,
The Budgetnista, Earn Your Leisure, Our Rich Journey, Investing With Rose, Ramit Sethi, Mark Tilbury, Ali Abdaal,
Financial Education, How Money Works, Joseph Carlson, The Swedish Investor, New Money, Ben Felix, The Stock Guy,
Investing Simplified, HerFirst100K, Clever Girl Finance).

**Rules:**
- Public data only.
- Never log in with the Coin Theory accounts or anyone's personal account.
- No private groups.
- Don't collect commenters' names or profile details; comment text is enough.
- Stop at the free credits: no card, no payment.

---

## Priority order (do them in this order until credits run out)

### 1. YouTube transcripts, batch 2 (highest value)
- **Input:** the 200 links in `transcripts_batch2_urls.txt` (130 long + 70 Shorts, outlier ranks 101-300, already
  filtered to US English money videos).
- **Settings:** English; **with timestamps** (start time of each line); allow auto-generated captions.
- **Output:** one file per video named `<videoId>.txt` (plain text) **and** `<videoId>.json` (with timestamps), zipped.
- **Why:** batch 1 showed which openings win. Timestamps let Claude see *when* the turns, pivots and payoffs happen.

### 2. YouTube transcripts of faceless money channels (our exact format)
- **Input:** search each channel by name, then take its **20 most-viewed videos from the last 12 months**:
  Money Mechanics, The Lost Ledger, Will & Wisdom, Sight of Fortitude, Dark Ledger, POV Finance (Money Freedom POV),
  William Explains Money, Fred - Money Historian, Forgotten Ways to Save, EDuckation, Wealth Rebuilds,
  The Financial Archives, Real Math Money, Finance Simplified.
- **Settings and output:** same as #1, plus a CSV with videoId, title, channel, views, published date and duration.
- **Why:** these channels are faceless like ours and have 40-250x outliers. We need their full scripts and pacing.

### 3. YouTube "Most replayed" heatmap (only if the actor offers it)
- **Input:** the 100 links in `transcripts_top100_urls.txt`, plus the 200 in batch 2.
- **Fields:** videoId, the heatmap points (time → replay intensity), chapters if present.
- **Why:** the free API has no retention data for other channels. This shows the exact seconds people rewatch or skip.

### 4. Instagram Reels by hashtag (US, English, last 90 days)
- **Hashtags:** #personalfinance #moneytips #savingmoney #budgeting #financialliteracy #investingforbeginners
  #retirementplanning #socialsecurity #frugalliving #sidehustle #401k #creditscore #moneymindset #savingschallenge
- **Amount:** top 100 Reels per hashtag by plays (about 1,400).
- **Fields:** reel URL/ID, caption, hashtags, plays/views, likes, comments count, posted date and time, duration, audio
  name (original or trending track), account username, account follower count, whether the account is verified.
  If the actor can, add the **on-screen text or transcript**.
- **Output:** one CSV.

### 5. Instagram money accounts (US)
- **Input:** about 25 US money-education Reels accounts with 10K–2M followers, found from the hashtag results in #4
  (pick accounts that show up most often). Prefer faceless or animated accounts if possible.
- **Amount:** the last 50 Reels from each (about 1,250).
- **Fields:** same as #4.
- **Why:** outlier score on Instagram = plays ÷ followers, the same idea as YouTube.

### 6. Facebook Pages: money videos and Reels (public Pages only)
- **Input:** public Facebook Pages of US money creators and brands. Search terms: personal finance, money tips,
  budgeting, retirement, Social Security, saving money. Take about 25 Pages with 10K–5M followers.
- **Amount:** posts/Reels from the last 90 days, about 1,000 videos in total.
- **Fields:** post URL/ID, text/caption, video views (or plays), reactions, comments count, shares, posted date and time,
  video duration, Page name, Page follower count.
- **Output:** one CSV.
- **Not:** private groups, people's personal profiles, commenter details.

---

## How to deliver
Make one zip per item, e.g. `1_transcripts_batch2.zip`, `4_instagram_hashtags.csv.zip`. Add a short `README.txt`
listing the actor used, the date, the number of items, the credits used, and any item that failed.
Upload each zip to the Coin Theory Claude chat. Claude merges them, removes duplicates by ID and reports back.
