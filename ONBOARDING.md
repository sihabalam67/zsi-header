# Coin Theory — team onboarding

Welcome. This repo runs **Coin Theory**, a faceless money-explainer channel: YouTube @cointheoryhq, Instagram
@cointheoryhq, Facebook Page "Coin Theory", TikTok @coin.theory. Claude Code makes the videos (scripts, animation,
AI voice, thumbnails), uploads them, cross-posts Reels and runs the website. You work with your **own** Claude
account; nobody shares a login.

## 1. Get access (once)
1. **GitHub:** ask the owner to add you as a collaborator on `sihabalam67/zsi-header`. Work on branch
   `claude/remake-video-claude-code-ds9btu` (the live branch) or your own branch for experiments.
2. **Claude Code:** open claude.ai/code with your org account, start a session on this repo and that branch.
3. **Environment:** pick the shared org environment **"Coin Theory (team)"**. It holds the YouTube and Meta keys
   so you never see or handle them. Never paste a key into chat, code, commits or screenshots.
4. First thing in a new session: `bash studio/setup.sh` (installs voice, video and font tools; ~10 min).
   Check with `python3 youtube/daily.py` (lists videos and comments; read-only except due launch comments).

## 2. Read before you make anything
- `channel/LEARNINGS.md` — what got views and what didn't; numbered rules (0, 0b, 0c, 0d, 1b...). Rule 0d is the
  current strategy: Shorts first; long videos only on fresh money news.
- `channel/DAILY_PRODUCTION.md` — the full daily routine, step by step, including cross-posting.
- `channel/STYLE_PLAYBOOK.md` — looks and animation devices; `channel/FORMATS.md` — formats under test.
- `channel/CLAUDE_PROJECT.md` — one-page summary of the channel, current state and owner to-dos.

## 3. Rules that never bend
- Every number from real data, with its source in the description. Never invent facts. Education only, never
  personal financial advice.
- No real or famous people and no logos in images. No misleading clickbait. No bought views or followers.
- Never spend money (ads, paid tools) without the owner's OK. Free tools only.
- Every video clearly different from the last ones (`python3 channel/tools/originality.py <script>` must PASS).
- Thumbnails pass the child test: one big face, one known object, money visible, max 3 everyday words.
- Don't delete published videos. Don't change channel settings, playlists or the website without telling the owner.

## 4. How the work is shared (avoid double posting)
- An **automatic daily run at 11:07 AM ET** (owner's scheduled task) makes and publishes that day's video and Short,
  and an **8:43 PM ET** run answers comments. Don't publish in those slots without checking.
- Before you upload, `git pull` and read `channel/SCHEDULE.md` and `channel/out/video_ids.json`; add your video to
  `channel/SCHEDULE.md` and `channel/out/LOG.md` in the same commit as its upload kit.
- Uploads go through `python3 youtube/publish_batch.py channel/plans/<name>.json` then `python3 youtube/qa.py`
  (private + scheduled, not made for kids). Reels: `python3 channel/social/meta_post.py <short_name>`
  (logged in `channel/out/social_posts.json`, never posts twice). TikTok is posted by hand from the phone.
- Commit and push small and often; never commit render chunks, `.npy` voice caches or anything with a key.

## 5. Good first tasks
- Make the ready-to-go viral Short **"$1 Every Second"** (script and sourced numbers in the owner's notes:
  million = 11.6 days, billion = 31.7 years, trillion = 31,700 years, U.S. debt $40.9T = 1.3 million years).
- A daily Short from the newest long video (copy the structure of `channel/shorts/ep15_short_one_monday/`).
- Reply to real comments: `python3 youtube/daily.py`, then `--reply THREAD_ID "text"`.

Questions: ask the owner, or ask Claude in your session to read `channel/HANDOVER.md`.
