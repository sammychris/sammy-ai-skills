# HANDOFF: Sammy's X Reply Helper  (coding)

**Last updated:** 2026-11-02 (export test)
**To continue:** in Claude Code on Sammy's PC, say "continue from HANDOFF-x-reply-helper.md". In a Claude chat, upload this file.

## 1. Snapshot
- Chrome extension (Manifest V3) for Sammy's X account @sammychrise. It runs on x.com on his Windows PC.
- **THE REAL FOLDER IS ON THE DESKTOP OF SAMMY'S PC, in a folder called `x-reply-helper`.** Work there and nowhere else. TODO: confirm the exact path, probably `C:\Users\<name>\Desktop\x-reply-helper`.
- The chat Claude only saw a zipped copy so it could review it. Make every change in the Desktop folder.
- Current version: 2.3.2. It has git history, so commit before and after the rework.
- **Goal:** make it simple, reliable and friendly. It should do three things well (instant reply, batch replies through the Claude chat, and the post picker) and nothing else.

## 2. Current state (read this first)
- **It works, but Sammy rarely uses it.** It feels heavy, it sometimes fails, and its replies can sound harsh.
- **Why the replies are harsh.** In `prompts.js`, the "OPINION" style asks for a "bold stance", a "sarcastic punchline", "commit to it" and "never back down", with a target of 60–70% opinion replies. The example teaches a joke about a woman's body. The banned-words list in `ap-defaults.js` also blocks friendly words: "so true", "great point", "love this", "spot on", "well said".
- **Why it fails:**
  - The Gemini free tier returns "high demand" and 429 errors.
  - It makes up to 3 AI calls per post (reader → writer → reviewer).
  - It needs two API keys.
  - The working window must stay visible.
- **Why it feels heavy:** three tools in one, plus Grok, group-chat link grabbing, filter menus, topic lists, video-frame capture, scores and warnings. About 120 KB of code.
- **v3.0.0 built by the PC Claude** on branch `rework-v3` (tag `before-rework` = old v2.3.2; `main` still v2.3.2). README rewritten.
- **First real export tested in chat (2026-11-02, `x-batch-2026-11-02-1121.zip`, 100 posts):** zip opens, `posts.json` reads fine, images are sharp and match their posts. 3 bugs found (see §10 Open questions → "Export bugs").

## 3. Next step
**Immediate next action:** open the Desktop `x-reply-helper` folder, `git commit` the current state as "before rework", then read sections 5–8.
Then:
1. Rewrite the prompts (tone rules in §7).
2. Make ✨ Reply a single Gemini call.
3. Add **Export for Claude** (§8a) and **Import replies** (§8b).
4. Delete everything on the remove list.
5. Test (§9) and bump the version to 3.0.0.

## 4. Done (don't redo)
- [x] 2026-11-02: full code review in a Claude chat (findings in §2)
- [x] 2026-11-02: new design agreed with Sammy (§5)
- [x] 2026-11-02: PC Claude built v3.0.0 on `rework-v3`
- [x] 2026-11-02: first export checked in chat; test replies file `replies-2026-11-02-1121.json` made for 2 posts (#87 @emmywayne64 Fantastic Four, #78 @kexy_payn green flag)

## 5. Decisions (and why)
- **Three features only:**
  1. ✨ Reply (instant, one post)
  2. 🤖 Batch: collect → export → Claude chat writes → import → post
  3. Post Picker, unchanged
- **No Claude API in the extension.** Batch replies are written by Sammy's Claude chat from an exported file. Reasons: no API keys, no API errors, no API bills.
- **✨ Reply uses Gemini with ONE call** that sees the post text and its images directly. It retries once, only if the call fails, so it makes 2 calls at most. There is no reader step, no reviewer, and no second AI.
- **The post decides the tone, not a fixed style.** Support posts get support. Debates get an opinion, never rude or harsh. Funny posts get funny replies. Remove the sarcasm push, "never back down", and the opinion target.
- **Collecting reads the page as Sammy scrolls (DOM), not screenshots.** It's faster, and the text is exact.
- **Picking posts:** grab every post scrolled past. Junk is dropped automatically (ads, own posts, giveaways, politics, RIP posts). Everything comes in ticked, and Sammy unticks what he doesn't want. Keep the ➕ button for adding a single post by hand.
- **Images go into the export as small copies,** so the chat Claude can see memes. No Grok for images.
- **Videos are not downloaded.** The export includes the preview picture, the caption, the replies, and Grok's explanation if one already appears in the replies. Unclear videos get marked "not sure"; Sammy skips them or uses ✨ Reply.
- **Grok auto-ask and Sammy's video handoff tool (on his PC) are optional.** The PC Claude decides whether to plug either in later, for video posts only. Both are off in v3.0.
- **Tick list kept before posting** (everything ticked, one press of Continue). Sammy confirmed 2026-11-02.
- **Reading comments on video posts stays, but must show progress** ("Reading comments on video posts: 4 of 12 (@user)… ~40s left"), with a "Skip this step" button and a setting to turn it off. Sammy didn't know it was running, so it looked stuck.
- **Sammy presses nothing per post in batch mode.** He has run this for a long time, 200–1,500 replies a day, with no issues. Keep the existing pacing ("finish in X minutes", random gaps, rests), the X error and rate-limit pauses, and the never-reply-twice check.

## 6. Tried and didn't work
- Gemini free tier as the main batch writer: frequent "high demand" and 429 pauses.
- Reader + writer + reviewer (2–3 AI calls per post): slow, fragile and costly.
- The "Opinion" style with sarcasm and "never back down": replies Sammy was scared to post.
- Grok auto-ask on videos: slow and labelled experimental.

## 7. Files: keep / change / remove

**KEEP (it works):**
- `ap-content.js`:
  - `collect()` / `articleInfo()`: scroll and grab
  - the ➕ add button
  - `nav()`, `like()`, `repost()`, `reply()`, `alreadyReplied()`, `act()`, `xError()`
  - the rate-limit and login detection
- `engine.js`:
  - `addItems()` and the `apDone` list (posts done are never repeated)
  - `openPost()` (in-app navigation with reload fallback)
  - `postApproved()` with both pace modes and the rest and error logic
  - `stopFor()`
- `content.js`: the ✨ Reply ideas button and panel, and the Post Picker
- `background.js`: the post picker (`getBatch`, `markPosted`, `posts.json`)

**CHANGE:**
- `prompts.js`: replace the OPINION/REACTION system with the single tone prompt below. Keep `styleProblems()`, but remove "hedging" as a problem and allow friendly words.
- `ap-defaults.js`:
  - remove "so true, great point, love this, spot on, well said, couldn't agree more" from `bannedWords` (keep the real AI words: delve, tapestry, testament, …)
  - remove the topics and grok settings
- `background.js`: ✨ Reply makes one Gemini call (images inline). Retry once only on error or 429/500/503. No Claude path, no reviewer.
- Settings page: only the Gemini key, Gemini model, "your voice", the daily goal, and images on/off.
- Control center:
  - buttons: **Export for Claude**, **Import replies**, **Continue / Pause**
  - tabs: queue/review list, Done, Log
  - pacing settings

**REMOVE:**
- `ai.js`: the reader, reviewer and Claude calls. Delete the file if nothing else needs it.
- `engine.js`: `writeBatch`, `think`, `writeAndPick`, `review`, the grok functions, keep-going and `collectMore` auto-rounds
- `ap-content.js`: group-chat start point and link grabbing, `askGrok`, `grabFrames`
- `content.js`: "Draft next 10" (it makes many Gemini calls)
- Topic filters, filter menus, the "Filtered out" tab, scores, the reply-style switch and the "rewrite as opinion/reaction" buttons
- `host_permissions` for `api.anthropic.com`

**New tone prompt (for Gemini ✨ Reply; the chat Claude follows the same rules):**
```
You write X replies for Sammy (@sammychrise), an AI filmmaker who loves movies.
Read the post (and its picture) and reply like a real person typing fast on their phone.
Let the post decide the tone:
- Someone sharing a win, work, struggle or news → be supportive and warm.
- A question, debate or hot take → give a clear opinion, friendly, never rude.
- Funny post or meme → be funny back about one specific detail.
Rules: short (usually under 20 words). Mention something specific from the post.
Casual is fine: lowercase, fragments, an emoji sometimes. No hashtags, no dashes,
no semicolons. Never insult, mock the person, or start a fight. No preaching.
If it's politics, a tragedy, a scam or a giveaway, or you can't tell what it is, set skip to true.
Write 3 different replies. Answer with JSON only:
{"skip": false, "reason": "", "replies": ["...", "...", "..."]}
```

## 8. File formats

**8a. Export for Claude:** the control center button downloads `x-batch-YYYY-MM-DD-HHMM.zip`. It contains:
- `posts.json`, in this shape:
```json
[{"n": 1, "id": "2116926992264081641", "url": "https://x.com/user/status/2116926992264081641",
  "handle": "user", "text": "post text", "quoted": "",
  "type": "text|image|video", "images": ["images/1-1.jpg"],
  "replies": ["up to 6 replies, 200 chars each"], "grokReply": ""}]
```
- `images/`: each picture (or video preview) shrunk to about 512 px wide as a JPEG, named `<n>-<k>.jpg`. Fetch from `pbs.twimg.com`; the permission already exists.
- Build the zip with a small local zip writer, or a bundled copy of JSZip. Don't load it from a CDN, because MV3 blocks remote code.
- Add a toggle "Include images" (default on), so Sammy can send text only to save chat credits.
- Replies under a post: only open the post to read them for **video** posts, or when the text is under ~40 characters. Feed text is enough for the rest, and skipping them keeps exporting fast.

**8b. Import replies:** the chat Claude returns `replies-YYYY-MM-DD-HHMM.json`:
```json
[{"id": "2116926992264081641", "url": "https://x.com/user/status/2116926992264081641",
  "reply": "lol even my phone knows you don't mess with michael caine"}]
```
- Import matches each reply by `id`.
- Each matched post becomes `status: "ready"`, `include: true`, `actions.reply: true` in the queue.
- Posts missing from the file are skipped, because Sammy skipped them in chat.
- Then **Continue** runs the existing `postApproved()`.
- TODO (open question below): whether a tick list is still shown before posting.

**How the chat Claude writes a batch:**
1. Unzip.
2. Read `posts.json` and view the images.
3. Write one reply per post using the tone prompt in §7.
4. Show Sammy a numbered list.
5. Apply his skips and edits.
6. Send back the replies JSON.

## 9. How to run and test
1. In Chrome, go to `chrome://extensions`, then **Reload** the extension (it is loaded unpacked from the Desktop folder).
2. On x.com, test ✨ Reply on a text post, an image post and a video post. Each should give 3 options, with exactly 1 Gemini request in the "AI calls today" counter (2 if it failed once).
3. Scroll about 30 posts, then press Export. Check that the zip opens and that `posts.json` and the images match the posts.
4. Write a fake `replies.json` with 2 posts, import it, and press Continue. Both should get replies, with paced gaps.
5. Import the same file again. Nothing should post twice.

Expected result: the replies are friendly and match each post, with no harsh lines, no 3-call chains and no Claude API key needed.

## 10. Open questions
- ~~Tick list or post straight from file?~~ (answered 2026-11-02: keep tick list)
- The exact Desktop path of the `x-reply-helper` folder (TODO: confirm). The handoff file should live in that folder.
- **Export bugs found in `x-batch-2026-11-02-1121.zip`:**
  1. Every post has `"type": "text"`, even picture and video posts (e.g. #87 and #26 are videos). Type detection is broken, so video posts are never treated as videos.
  2. Every post has `"replies": []` and an empty `grokReply`. Comment reading returned nothing, probably because of bug 1 (it only reads comments for videos/short posts).
  3. Long posts are cut where X shows "Show more" (e.g. #9 ends at "cham"). Expand the post or read the full text from the post page.
- Should the video handoff tool or Grok be added later for unclear videos? (The PC Claude should look at the handoff tool and advise.)

## 11. Session log (append only, newest at bottom)
- **2026-11-02:** Claude chat reviewed v2.3.2 from a zip. Diagnosed the harsh tone (prompts), the failures (Gemini free tier, 3 AI calls) and the bloat. Agreed the v3.0 design above. No code changed.
- **2026-11-02:** PC Claude built v3.0.0 (`rework-v3`). Sammy sent the first export (100 posts) to chat. Images good. Found bugs: all types "text", no replies read, long posts cut. Made 2-post test replies file. Sammy confirmed: keep tick list; show progress when reading video comments.
