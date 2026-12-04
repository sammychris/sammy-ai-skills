---
name: "post-desk"
description: "Use when Sammy says post this video, upload my video, post it on X / YouTube / Instagram, or schedule a finished video with its caption. Posts finished videos from his Ready to post folder to X, regular YouTube and Instagram."
---

# Post Desk

**Helper split (Nov 2026):** you pick the video and write or approve the caption. The browser clicking, typing and uploading goes to a Haiku helper through the **tool-runner** skill, using your exact caption.

Posts Sammy's finished videos from his PC to his platforms, each with its own caption. Replaces x-poster (his older X-only skill), which is not installed on this account.

**Platforms this skill posts to:** X, regular YouTube (wide / long videos), Instagram.
**Not this skill:** YouTube Shorts and TikTok. Sammy posts those himself. If he asks for them, prepare the caption only and say he'll post it.

**Default folder:** `Desktop\Curve Studios\Ready to post`. Look there first. If he names another folder or file for this job, use that instead (it changes per project). Ask for access to the folder if it isn't connected yet.

## Before posting (every platform)
1. **Find the file.** List `Ready to post` as text. If there's one video, use it. If there are several, list them and ask which, and for which platforms. Probe the chosen file once (length, size, shape) as text. No screenshots.
2. **Caption.** Write it with x-post-writer, then check it with x-virality-director. Only a PASS goes in.
   - Short hook, not a scene summary.
   - Line breaks: each thought on its own line, a blank line between.
   - Trend posts follow the trend's exact pattern.
   - Emojis go in the caption, not burned into the video.
3. **Show and wait.** One message: file name, length, size, caption per platform, and when it goes out (now or a set time, Lagos time). Wait for "go". Nothing posts before that.

## X
Use the built-in browser (already signed in). If it's signed out, ask him to sign in himself. Never type passwords.

**X changed (Nov 2026):** most `data-testid`s are gone and plain `.click()` is ignored. Find things by aria-label or visible text, and click with `__tap` (full mouse events) from x-reply-desk's Fast method script. Load that script once on x.com before these steps.

**Fill the post**
1. Open `x.com/compose/post`. The composer is a `[role="dialog"]` with a plain `<textarea aria-label="What's happening?">`.
2. Fill the caption with line breaks: native value setter on that textarea + an `input` event (same as x-reply-desk's `__type`), or `computer type` line by line with `key shift+Enter` twice between lines.
3. Check with JS that the textarea's `value` equals the caption exactly once, not doubled.

**Attach the video**
- The media button is `button[aria-label="Add media"]`.
- **10 MB or less:** if Claude in Chrome is available, use its `file_upload` on the composer's file input (`input[type="file"]`).
- **Over 10 MB (most finished videos):** do every step except picking the file:
  1. Put the file's full Windows path on his clipboard (computer-use `write_clipboard` if present; otherwise show the path in chat).
  2. Tell him: "Click the picture icon, press Ctrl+V, then Enter." Check first that the browser pane is showing.
  3. When he says done, watch with JS until the upload bar is gone and the Post button is enabled.
- If X offers an AI-generated label, switch it on (his account policy).

**Send**
- **Now:** `__tap` the composer's button whose text is exactly "Post", once. Check for "Your post was sent".
- **Later:** `__tap` `button[aria-label="Schedule post"]`. The schedule screen is a separate dialog: a calendar (day buttons like `aria-label="Monday, November 30, 2026"`, use "Next month" until the day is enabled) and a time box `input[type=time]` (value `HH:MM`, 24 h, Lagos time, any minute). Set the time with the native value setter, then dispatch `focusout` and `blur` events on it (X reads it only on blur). Then `__tap` the dialog's black **Schedule** (or **Update**) button. The composer must then read "Will send on <Day, Mon D, YYYY> at <h:mm AM/PM>" with the exact date and time; if not, stop. The main button now reads "Schedule": `__tap` it and check for "Your post will be sent on ...". Never schedule from an empty composer (X drops the time).
- These selectors come from the X Scheduler Operator handoff (`Desktop\x-scheduler-operator\content.js`, working Nov 30 2026). If X changes again, read that file's `setSchedule` before guessing.
- **Report:** one line with the post link (from his profile's latest post) or the scheduled time.

**Rules**
- Never delete or edit his existing posts without asking.
- Never post twice. If unsure whether it went, check his profile before trying again.
- After 2 failures on the same step, stop and say what you see.

## Regular YouTube (to set up together)
- For wide / long videos only. Vertical clips of 3 minutes or less would turn into Shorts, and Sammy posts Shorts himself, so stop and ask.
- Uses YouTube's own free upload connection. One-time setup with Sammy (he approves the sign-in in his browser). After that, uploads run from his PC with no clicks, and even large files are fine.
- Title: the hook, under 70 characters. Description: the caption with line breaks. Also set: not made for kids, and the altered/AI content box ticked. Visibility is Public unless he says Unlisted or gives a time to schedule.
- Until the setup is done: fill YouTube Studio's upload form in the browser and ask him to pick the file (same one-click way as X).

## Instagram (to set up together)
- Posts through instagram.com in the browser (Instagram's own upload needs app approval).
- Instagram suits vertical or square. A wide video posts fine but shows small: say so before posting.
- Caption with line breaks. Up to 5 relevant hashtags at the end is fine here (unlike X). Turn on the AI label if offered.
- Picking the file is the same one-click way as on X. Plan the exact steps with Sammy on the first run, then write them into this skill.

## Credits
- Text reads only. A screenshot only when something fails.
- One video per run unless he lists several.
- Use Claude Code on his PC when available: it reaches his files directly. A cloud chat needs the folder connected first.