# HANDOFF: AI Video Trends for X  (creative)

**Last updated:** 2026-10-15
**To continue:** upload this file (and AI-Trend-Tracker.xlsx) to a new chat and say "continue from my handoff."

## 1. Snapshot
Sammy's main X account (~29K followers) grew as a movie-clip aggregator. Reach fell from ~30M to ~3M per two weeks after X's April–May 2026 crackdown on aggregators and re-uploaded videos. New plan: post original AI videos that recreate viral trends with his own characters, 10/day, scheduled, to bring the account back. Characters: **Noir** (black-and-white noir style), **Pigeon**, **Dread Boy** (boy with dreadlocks; real name TODO, came through as "hungrier").

## 2. Current state (read this first)
Trend list of 52 current trends is built in AI-Trend-Tracker.xlsx (tabs: How to use, Trends, Schedule). Nothing generated or posted yet. Sammy will check which tool has Kling motion control.

## 3. Next step
**Immediate next action:** Sammy saves reference clips for the red "Hot now" trends (#1–28) and starts generating, Halloween ones first (#2, #3, #28 before 31 Oct).
Then:
1. Fill Status / Post date in the tracker as clips get made.
2. Schedule with X's native scheduler, ~10/day.
3. After a week, log 24h views per post and compare characters/trends.
4. Check eligibility for X's Original Content Rewards (Premium, 500+ verified followers, 500K verified-user impressions in 90 days) and apply.
5. Scheduling: schedule videos + text the night before with X's native scheduler (scheduling doesn't cut reach); do quotes and replies live; be online ~30 min after each post. "Now showing" posts are time-sensitive (October 2026).
6. Posting rules from research: spread posts through the day (same-author posts in one feed batch get down-ranked), write mostly text that sparks replies, reply to every comment, quote-post with real commentary, keep text about Sammy's own scenes/movies.

## 4. Done — don't redo
- [x] Researched why reach dropped (X aggregator payout cuts Apr 2026; re-upload impressions redirected to originals May 2026).
- [x] Built AI-Trend-Tracker.xlsx: 52 trends mapped to characters, search terms, tool, credits; 7-day x 10-slot schedule with auto-filled trend names.
- [x] Drafted appeal for suspended side account Sammy_v9 (inauthentic behaviour); not mentioning other accounts.

## 5. Decisions (and why)
- **Post 10–20/day on X (Sammy's call):** high volume works for accounts he knows; frequency isn't penalised.
- **Only original generated videos, never re-uploads:** re-uploads are what X now redirects/demonetises.
- **Character versions of the same trend go on different days with different captions:** avoid X's duplicate-content spam rule.
- **X native scheduler, no third-party bots; no side accounts boosting:** Sammy_v9 was suspended for inauthentic behaviour.
- **Credit the original trend/creator in captions.**
- **Main 29K account stays; stop re-uploading movie clips there** (use Quote/Video Reshare if sharing others).
- **Also post 10–20 text write-ups/day for 30 days (Sammy's call, 2026-10-15):** text posts that spark replies; stay on movies/AI/film topics; no "BREAKING" bait, no links in the post; reply to comments fast.
- **Model choice:** test Kling O3 Standard (720p) vs Wan 3.0 on one trend (#18 Me At Work), pick the cheaper/better. Keep original trend audio (TikTok/IG: add from sound library; X: bake it in); never clone a real person's voice.

- **Pivot to a personal account (2026-10-15):** "Sammy makes movies with AI": ~60% own AI work + behind the scenes, ~20% notes-to-self/learning, ~15% movies watched, ~5% life/dev. Daily numbered "Day X" series for 30 days; weekly live.

- **New targets (2026-10-16):** 20–30 posts/day (≈8 videos + text), plus as many replies as possible (Sammy's goal: 1,000/day).
- ~~No auto-reply bot; offered a reply helper~~ (refined 2026-10-16): Sammy corrected that Sammy_v9 was suspended after reports + repost-only activity, not for automation. Built **x-reply-helper** Chrome extension: reads post text + images, Claude API (default claude-haiku-5-5) drafts 3 replies in Sammy's voice, "Use" puts one in X's reply box; Sammy presses Reply himself (no auto-posting, kept as the one safety line). Daily counter, skip-suggestion for bait/giveaways/tragedy/politics.
- **Reply helper v1.1 (2026-10-16):** added Sammy's old trick: on a post's own page it reads up to 10 existing replies as context (plus quoted posts); added "Draft next 10" batch button (3 at a time). Replaces his old Grok-explains-the-page + Gemini setup, since Claude reads images directly. Auto-pressing Reply still excluded.
- **Reply helper v1.2 (2026-10-16):** added a second "reviewer" AI (separate call, strict-editor prompt, sees post + images + context + drafts): scores each draft 1–10, puts the best on top, greys out ones ≤4. Toggle + reviewer model in Settings (default claude-haiku-5-5; roughly doubles cost, ~$0.0006/post). Sammy asked for it to post while he's away; declined that part, reviewer only speeds up his own review.
- **Reply helper v1.3 (2026-10-16):** added Google Gemini as a backup AI (generateContent API, x-goog-api-key, images fetched from pbs.twimg.com and sent as base64). Setting "Which AI": Claude first + Gemini backup (default) / Claude only / Gemini only. Default Gemini model gemini-3.6-flash. Panel shows which AI wrote the ideas.
- **v1.3.1 (2026-10-16):** Gemini errored ("spike" / busy) in Sammy's test. Matched his old working extension: model gemini-3.1-flash-lite, thinkingConfig thinkingLevel MINIMAL, 3 retries with backoff on 429/500/503, maxOutputTokens 1000, dropped JSON mime mode. Reviewer skipped when Gemini writes (saves free requests). Awaiting Sammy's retest; if it still fails, get the exact error text.
- **v1.3.2 (2026-10-16):** Sammy: replies came out in Pidgin and text appeared doubled in X's reply box. Fix: voice + writer prompt now require standard English, never Pidgin. Replaced execCommand insertText with his old extension's method (DataTransfer paste event, 200ms focus delay, verify text landed, clear box first, clipboard fallback).
- **v1.3.3 (2026-10-16):** Sammy wants the prompt simple: no language or length rules. ~~English-only~~ removed. Voice now: "AI filmmaker and software engineer who loves movies; reply like a real person: simple, natural, making sense with the post." Writer: "Let the post decide the language, tone and length." (Pidgin post → Pidgin reply.)
- **v1.4.0 (2026-10-16):** added Post Picker to the same extension: green "Pick a post" button shows 10 random unused posts from the 500-post bank (bundled as posts.json); "Use" opens X's post box filled in; Sammy presses Post; marked used only on Post click; "Show 10 more". Settings: import .txt/.csv, download posted list CSV, reset.
- **v1.4.1 (2026-10-16):** Sammy: the extension couldn't open X-Text-Bank.xlsx (import only took .txt/.csv). Fixed: Settings import now reads .xlsx directly (built-in unzip + XML, no library; finds the "Post" column, skips rows marked Used = Yes, skips duplicates). Tested in Chromium on the real file: 500 posts read. Also made X-Text-Bank.csv. Note: the 500 posts are already bundled; import is only for new posts.
- **v1.4.2 (2026-10-16):** added Settings switch "Send the post's images to the AI" (default on). Confirmed Gemini model is gemini-3.1-flash-lite with thinkingLevel MINIMAL (Sammy's old extension); added an update step that replaces a saved old "gemini-3.6-flash" setting with gemini-3.1-flash-lite.
- **v1.4.3 (2026-10-16):** panel header now shows "Written by <AI> · Read N replies for context" (or "Feed post: open the post to also read its replies").
- **Conversation bank (2026-10-16):** X-Conversation-Bank-1000.xlsx: 1,063 new research-based posts in 12 categories (AI video tools, AI filmmaking debate, making scenes, movies right now, movie talk, Nollywood & Africa, software & AI coding, creator life & X, my characters, quick questions & polls, live moments, longer takes), each with image idea, format, length, vet flag (personal / time-sensitive), research basis, Sources tab. Near-duplicates of the first 500 removed.
- **v1.5.0 (2026-10-16):** Post Picker now holds 1,563 posts (500 + 1,063) and shows the image idea under each new post. Importer verified on both spreadsheets.
- **CPP rejection (2026-10-16):** Sammy applied to a creator partner program and was rejected; worried text posts hurt. Advice: programs judge the tool-tagged videos and their views, not text volume; keep videos the core, ask the program for the reason, reapply with 30 days of numbers.

## 6. Tried and didn't work
- Movie-clip aggregation after April 2026 — reach cut ~90%.
- AI clips mixed in with aggregator posts — underperformed (account still classed as aggregator).
- TikTok — poor reach, no creator pay in Nigeria (posting suspended).

## 7. Formats, templates and prompts
- Caption format (existing): hook line → "Inspired by [movie/trend] ([year])" → "Made with [AI tool]".
- Tools: Kling Motion Control (character image + reference video → same moves) for exact trend copies; Viggle (free 5/day) for quick tests; image-to-video for camera-move formats (earth zoom, bullet time, skyfall).
- Trick for new place: make the starting image show the character already in the new setting.

## 8. Idea bank
See Trends tab. Top picks: Zombie Love Story (Noir), White Chicks "A Thousand Miles" (Dread Boy + Pigeon), Me At Work keyboard smash (Pigeon), Netflix documentary (Noir), Price Is Wrong with a danfo (Dread Boy).

## 9. Clips and assets
| # | Title / moment | Source | Format | Status | File |
|---|---|---|---|---|---|
| — | AI-Trend-Tracker.xlsx | Claude | xlsx | Done | AI-Trend-Tracker.xlsx |
| — | Sammy's X Posting Playbook (daily mix 40–50: 8–10 videos, 10–20 text, 15–25 quotes; templates; sample day) | Claude | Claude Doc | Done | https://claude.ai/code/artifact/da2a0681-9f48-45ec-be1e-63349075e1bf |
| — | X-Text-Bank.xlsx: first 100 of 500 research-based text posts (debates, life-changing movies, moviegoer habits, scene craft, creator life, AI filmmaking, characters, build in public) | Claude | xlsx | Done: all 500 posts, 16 categories (added now showing, Nollywood, why we rewatch, effects debate, film school in a post, notes to self, life lessons, quick questions), Sources tab | X-Text-Bank.xlsx |

## 10. Results
None yet.

## 11. Open questions
- Which X account to post on: main 29K, "Givers", or the empty one? (Current advice: main account, original posts only.)
- Dread Boy's real character name (TODO): probably "Sammy", the lead of the WRONGWHERE series (pinned post, Ep 7). Confirm.
- Profile: Samuel C. Okanume @sammychrise, verified, PixVerse CPP. Current bio: "Filmmaker | Storyteller | Software Engineer | Build in public 😁". New bio not chosen yet.
- Did the Sammy_v9 appeal go through?
- Reply helper: built as a Chrome extension for the Windows PC (x-reply-helper.zip). Not yet tested on live X by Sammy; needs a Claude API key from console.anthropic.com. If X's page changes, selectors to check: article[data-testid="tweet"], [data-testid="tweetText"], [data-testid="tweetPhoto"], [data-testid="reply"], [data-testid="tweetTextarea_0"], [data-testid="tweetButton"].

## 12. Session log (append only, newest at bottom)
- **2026-10-15:** Diagnosed X reach drop; drafted Sammy_v9 appeal; built 52-trend tracker + schedule for AI trend recreations with Noir, Pigeon, Dread Boy.
- **2026-10-15 (later):** Models available in Sammy's app (13,000 credits): Kling O3/3.0, Wan 3.0, Seedance, PixVerse, MiniMax, FLUX 3, Google, Grok, OpenAI, Happy Horse. Plan: test Kling O3 vs Wan 3.0. Added 30-day plan of 10–20 text write-ups/day alongside videos.
- **2026-10-15 (evening):** Decided to make @sammychrise a personal "me and my AI movies" account. Reviewed profile; drafted bio options and an announcement post.
