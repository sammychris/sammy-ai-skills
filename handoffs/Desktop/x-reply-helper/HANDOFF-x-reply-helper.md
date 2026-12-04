# HANDOFF: Sammy's X Reply Helper  (coding)

**Last updated:** 2026-11-02 (export bugs fixed)
**To continue:** in Claude Code on Sammy's PC, say "continue from HANDOFF-x-reply-helper.md". In a Claude chat, upload this file.

## 1. Snapshot
- Chrome extension (Manifest V3) for Sammy's X account @sammychrise. It runs on x.com on his Windows PC.
- **The real folder is `C:\Users\SAMMY\Desktop\x-reply-helper`.** Work there and nowhere else. This handoff file lives in that folder.
- The chat Claude only sees zipped copies or exports. Make every change in the Desktop folder.
- Current version: 3.0.0 on branch `rework-v3`. `main` is still 2.3.2. Tag `before-rework` = old 2.3.2.
- **Goal:** make it simple, reliable and friendly. It should do three things well (instant reply, batch replies through the Claude chat, and the post picker) and nothing else.

## 2. Current state (read this first)
- **v3.0.0 is built** on `rework-v3`, and the README is rewritten.
- **First real export tested (2026-11-02, `x-batch-2026-11-02-1121.zip`, 100 posts):** the zip opens, `posts.json` reads fine, and the images are sharp and match their posts.
- **3 export bugs were found and fixed** (commit c4aac33):
  1. Every post had type "text". Cause: Export re-read each post in the working window before X had drawn the picture or video, and that read overwrote the type. Fixes:
     - the read now waits up to 4 s for the media;
     - a re-read can't downgrade what the feed saw;
     - `video_thumb` previews count as video.
  2. Replies were empty. Cause: the same early read; it gave up after 3 × 1.2 s. Fix: it now keeps looking for up to ~9 s while X's reply count says there are some.
  3. Long posts were cut. In that zip #9 was actually complete (575 chars). But long text-only posts were never opened, so their text stopped at "Show more". Fix: posts with a "Show more" link are now opened for the full text.
- **Also changed:** picture posts are no longer opened during Export. The feed text and picture are enough, as §8a says. That export took 12 min because all 100 posts were opened.
- **Not tested in real Chrome yet:** these fixes. Re-collect and re-export to check them.

## 3. Next step
**Immediate next action:** Sammy tests Import with `replies-2026-11-02-1121.json` (2 posts) and presses Continue (§9 steps 4–5).
Then:
1. Re-collect and re-export to check the 3 fixes:
   - the types are video/image/text;
   - video posts have replies;
   - long posts are complete.
2. If it all works, merge `rework-v3` into `main`.

## 4. Done (don't redo)
- [x] 2026-11-02: full code review in a Claude chat (findings in §6)
- [x] 2026-11-02: new design agreed with Sammy (§5)
- [x] 2026-11-02: PC Claude built v3.0.0 on `rework-v3` (steps 1–5: prompts, one Gemini call, Export/Import, removals, version + README)
- [x] 2026-11-02: first export checked in chat; test replies file `replies-2026-11-02-1121.json` made for 2 posts (#87 @emmywayne64 Fantastic Four, #78 @kexy_payn green flag)
- [x] 2026-11-02: the 3 export bugs fixed (commit c4aac33)

## 5. Decisions (and why)
- **Three features only:**
  1. ✨ Reply (instant, one post)
  2. 🤖 Batch: collect → export → Claude chat writes → import → post
  3. Post Picker, unchanged
- **No Claude API in the extension.** Batch replies are written by Sammy's Claude chat from an exported file. Reasons: no API keys, no API errors, no API bills.
- **✨ Reply uses Gemini with ONE call** that sees the post text and its images directly. It retries once, only if the call fails, so it makes 2 calls at most.
- **The post decides the tone, not a fixed style.** Support posts get support. Debates get an opinion, never rude or harsh. Funny posts get funny replies.
- **Collecting reads the page as Sammy scrolls (DOM), not screenshots.** It's faster, and the text is exact.
- **Picking posts:** grab every post scrolled past. Junk is dropped automatically (ads, own posts, giveaways, politics, RIP posts). Everything comes in ticked. Keep the ➕ button for adding a single post by hand.
- **Images go into the export as small copies,** so the chat Claude can see memes. No Grok for images.
- **Videos are not downloaded.** The export includes the preview picture, the caption, the replies, and Grok's explanation if one already appears in the replies. Unclear videos get marked "not sure".
- **Grok auto-ask and Sammy's video handoff tool are optional,** for video posts only, and both are off in v3.0.
- **Tick list kept before posting** (everything ticked, one press of Continue). Sammy confirmed 2026-11-02.
- **Reading comments on video posts stays, but must show progress** ("Reading comments on video posts: 4 of 12 (@user)… ~40s left"), with a "Skip this step" button and a setting to turn it off. **Built 2026-11-02:**
  - the status reads "Reading comments: 4 of 12 (@user)… ~40s left";
  - **Skip this step** (shown only while it reads) exports right away;
  - **Read comments** (next to Include images) turns it off.
  
  Long posts and pasted links are still opened for their full text.
- **Sammy presses nothing per post in batch mode.** Keep the existing pacing, the X error and rate-limit pauses, and the never-reply-twice check.

## 6. Tried and didn't work
- Gemini free tier as the main batch writer: frequent "high demand" and 429 pauses.
- Reader + writer + reviewer (2–3 AI calls per post): slow, fragile and costly.
- The "Opinion" style with sarcasm and "never back down": replies Sammy was scared to post.
- Grok auto-ask on videos: slow and labelled experimental.
- Reading a post the moment it appears in the working window: the media and replies aren't drawn yet (export bugs 1–2).

## 7. Files
- `prompts.js`: the tone rules (`TONE`), ✨ Reply prompt, `chatRules()` (HOW-TO-REPLY.txt), `styleProblems()`
- `background.js`: ✨ Reply (one Gemini call, one retry), post picker
- `engine.js`: queue, working window, `exportBatch()`, `importReplies()`, `postApproved()` (pacing)
- `ap-content.js`: on x.com: collect as I scroll, ➕, reading posts and replies, like/repost/reply
- `autopilot.html/js/css`: Control center (Export, Import, Continue/Pause, Review/Queue/Done/Log)
- `zip.js`: small zip writer (no CDN)
- `content.js`: ✨ Reply button and panel, Post Picker
- `ai.js`: deleted

## 8. File formats

**8a. Export for Claude:** downloads `x-batch-YYYY-MM-DD-HHMM.zip` with:
- `posts.json`:
```json
[{"n": 1, "id": "2116926992264081641", "url": "https://x.com/user/status/2116926992264081641",
  "handle": "user", "text": "post text", "quoted": "",
  "type": "text|image|video", "images": ["images/1-1.jpg"],
  "replies": ["up to 6 replies, 200 chars each"], "grokReply": ""}]
```
- `images/`: each picture (or video preview), about 512 px JPEG, named `<n>-<k>.jpg`
- `HOW-TO-REPLY.txt`: the rules for the chat Claude
- The "Include images" toggle (default on).
- Posts opened in the working window during Export: video posts, posts under 40 characters, long posts cut by "Show more", and pasted links. Every other post uses the feed text.

**8b. Import replies:** the chat Claude returns `replies-YYYY-MM-DD-HHMM.json`:
```json
[{"id": "2116926992264081641", "url": "https://x.com/user/status/2116926992264081641",
  "reply": "lol even my phone knows you don't mess with michael caine"}]
```
- Import matches each reply by `id`.
- Matched posts become ready and ticked on the Review tab.
- Posts from the same export that are missing from the file become skipped.
- Then **Continue** runs `postApproved()`.

**How the chat Claude writes a batch:**
1. Unzip.
2. Read `posts.json` and view the images.
3. Write one reply per post using HOW-TO-REPLY.txt.
4. Show Sammy a numbered list.
5. Apply his skips and edits.
6. Send back the replies JSON.

## 9. How to run and test
1. In Chrome, go to `chrome://extensions`, then **Reload** the extension (it is loaded unpacked from the Desktop folder). Refresh x.com.
2. On x.com, test ✨ Reply on a text post, an image post and a video post. Each should give 3 options, with 1 Gemini call each in the "AI calls today" counter (2 if it failed once).
3. Scroll about 30 posts, then press Export. Check that:
   - the zip opens;
   - the images match the posts;
   - the types are right;
   - video posts have replies;
   - long posts are complete.
4. Import `replies-2026-11-02-1121.json` (2 posts), then press Continue. Both should get replies, with paced gaps.
5. Import the same file again. Nothing should post twice.

## 10. Open questions
- ~~Tick list or post straight from file?~~ (answered 2026-11-02: keep tick list)
- ~~Exact Desktop path~~ (`C:\Users\SAMMY\Desktop\x-reply-helper`)
- ~~Export bugs in `x-batch-2026-11-02-1121.zip`~~ (fixed 2026-11-02, see §2; needs a re-export to confirm)
- Should the video handoff tool or Grok be added later for unclear videos? (The PC Claude should look at the handoff tool and advise.)

## 11. Session log (append only, newest at bottom)
- **2026-11-02:** Claude chat reviewed v2.3.2 from a zip. Diagnosed the harsh tone (prompts), the failures (Gemini free tier, 3 AI calls) and the bloat. Agreed the v3.0 design. No code changed.
- **2026-11-02:** PC Claude built v3.0.0 (`rework-v3`). Sammy sent the first export (100 posts) to chat. Images good. Found bugs: all types "text", no replies read, long posts cut. Made 2-post test replies file. Sammy confirmed: keep tick list; show progress when reading video comments.
- **2026-11-02:** PC Claude fixed the 3 export bugs (c4aac33). The cause of bugs 1–2 was reading each post before X had drawn its media and replies. Picture posts are no longer opened during Export. Saved this handoff into the extension folder. Next: Sammy tests Import, then re-exports.
- **2026-11-02:** Added the comment-reading progress to Export: "n of total (@user)… ~time left", Skip this step, Read comments on/off. Tested with a fake working window, not yet in Chrome.
- **2026-11-02:** Folder setup:
  - `HOW-TO-USE.md` (daily steps);
  - `REPLY-RULES.md` (tone rules);
  - `batches\<date-time>\` (one per export, gitignored).
  
  Batch replies are now written in Claude Code. "Write replies for the latest batch" → unzip the newest export into `batches\`, show the numbered list, apply edits, save `replies.json` there, then Sammy imports it.
