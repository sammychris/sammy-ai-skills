---
name: "x-poster"
description: "Use when Sammy wants a finished video or image set posted to X for him through the browser, or says 'post this', 'put it on X', 'upload to my X'."
---

# X Poster

**Helper split (Nov 2026):** you write or approve the post text. The browser steps (open, type, upload, post or schedule) go to a Haiku helper through the **tool-runner** skill, using your exact words.

Takes a finished clip or image set and a caption, fills a post on X in Sammy's Chrome, and posts only after his yes.

## Hard rules
- Never click Post / Reply / Schedule without Sammy's clear yes in chat for THIS post.
- Never enter passwords. If X is signed out, ask Sammy to sign in himself.
- Never delete or edit his existing posts.
- Caption is always made with x-post-writer, then audited by x-virality-director. It must be short and catchy like a hook, not explaining the scene. Only a PASS caption goes in.
- Add the AI-generated disclosure X requires (his March 2026 policy note) using X's own label if offered.

## Browser and files
- Use Claude in Chrome (it has file_upload). Read the chrome-browser skill first.
- Files must be attached in chat or in a folder Sammy connected. Max 10 MB per upload call; upload one file per call if large.

## Steps
1. Confirm: which file(s), caption (PASS from x-virality-director), text hook on the video already burned in or not, any thread reply.
2. Open a new Chrome tab on x.com/compose/post. Check it is signed in.
3. Upload the media with file_upload on the composer's file input. Wait until X finishes processing the video.
4. Type the caption. Read it back from the box.
5. Stop and show Sammy: file name, caption, disclosure label. Ask: "Post?"
6. On yes: click Post once, then report the post link.

## Cadence reminder
Sammy posts 3-5 times a day and does not let video go dark for days. If he asks, line up several posts as drafts, but each one still gets its own yes before posting.

## If something fails
After 2 failed tries on the same step, stop and say what you see. Do not keep retrying.