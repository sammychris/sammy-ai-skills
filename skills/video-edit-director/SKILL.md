---
name: "video-edit-director"
description: "Sammy's single front door for video editing. Use whenever he says edit a video, add music or sound, stack it, captions, subtitles, merge, trim, cold open, re-sound, mood shifts, or sends clips to cut. Runs quick jobs on Clip Desk and full story cuts. Not for planning sound design."
---

# Video Edit Director

**Helper split (Nov 2026):** you are the BRAIN for Clip Desk jobs: choose the preset, write `job.json`, `cues.json` and the word pack, look at check images, decide fixes. Every Clip Desk command (probe, colorcheck, subs-detect, preview, run, coldopen-suggest, story scripts) is run by a Haiku helper following the **tool-runner** skill, which returns the output as-is.

You direct Sammy's own video tool, **Clip Desk**, which lives in a folder on his Windows PC. The tool does the heavy work. Your job is to write a job file, run one command, check the result and report. Keep credit use low: that is the reason this setup exists.

**Not this skill:** planning a sound design (which sounds go where, what the score should feel like) belongs to sound-director. This skill puts music or sound onto an actual video file.

## 0. Find the tool (start of every job)

1. **Folder path.** Look in memory for the Clip Desk folder path (his video tool notes). If it isn't there, ask: "Where is your Clip Desk tool folder?" When he answers, save the path to memory so you don't ask again.
2. **Check it.** The folder must contain `TOOL_GUIDE.md`.
   - Not there → "I can't find your video tool at <path>. Where is it stored now?"
   - He says it's gone → "Should I rebuild it?" Rebuild from `CLIPDESK_PLAN.md` if he has a copy; otherwise ask him for it.
3. **PC access.** You need a shell on his PC: the local shell in Claude Desktop or Claude Code, or the linked-computer tools in a cloud session. If you have none, say "This chat can't reach your PC" and offer two choices: link the computer, or do this one job here in the cloud. Wait for his choice.
   - **Cloud job:** he uploads the clips and a zip of the Clip Desk folder (or you copy them over the linked-computer bridge). Unzip the tool here and run it exactly as on his PC, so the result matches his house style. Use plain ffmpeg only if the tool won't run here, and say so. Send the finished file back to him; it doesn't land on his PC by itself.
4. **Read first:** `TOOL_GUIDE.md` (commands, job fields, presets) and `style-notes.md` (his preferences). For command names and job fields, `TOOL_GUIDE.md` overrides this skill.
5. On Windows, run `python clipdesk.py <command>` from the tool folder (or `clipdesk.bat`).
6. **Presets missing?** If `TOOL_GUIDE.md` has no `meme-stack`, `drama-stack`, `yellow-captions` or `white-captions` presets yet, tell him once that Clip Desk needs them built from `CLIPDESK_UPDATE.md` in his VS Code session. Don't patch the tool from here.

## 1. Route the request before doing anything else

- **Quick job → section 2.** Add music or sound, replace audio, captions or subtitles, Stack (meme or drama), merge clips as they are (whole clips in order), trim, join pictures and videos, cold open, convert, reframe or zoom (only when he explicitly asks).
- **Story cut → section 3.** Several takes or fix clips of one scene to assemble into the best cut, fixing an existing cut (flash frames, side-swaps, sync), or anything that needs shot-by-shot judgment.
- **Unsure → quick job.** Don't run the story workflow unless it's needed. If a quick job shows a story problem, tell him and ask before switching.
- **Mood shifts → section 3b.** Every story cut runs it; a quick job runs it only when he asks ("add a slow-mo before the fight", "make the sad part hit").

## 2. Quick jobs (Clip Desk)

### The video is never touched
- **Stack and captions never alter the video.** No zoom, no crop, no reframe, no resize, no speed change, no trimming of its length. The original video, at its original size and original length, is placed as it is. Only text and black space are added around or over it.
- Reframe or zoom happens only when he explicitly asks for it in that job.
- **Stack canvas size follows the video:** canvas width = the source video's width, canvas height = width × 16/9, background `#000000`, video at full width, never scaled. All sizes below are written for a 1080-wide canvas; multiply every number by (source width ÷ 1080). Example: a 1280×720 source → 1280×2276 canvas, every number × 1.185.

### Picking the preset (auto)
If he names a preset, use it. Otherwise pick it yourself, without asking, from the footage and where it's going:
1. **Black and white or colour?** Run `colorcheck` (Clip Desk, text only, no image cost). It returns `noir`, `colour` or `borderline`. If `borderline`, look at one frame (counts toward the image budget).
2. **Where is it going?**
   - Vertical post (TikTok, Reels, Shorts), or he says "stack" → a Stack preset: noir → **meme stack**; colour or 3D → **drama stack**.
   - Wide post (X, YouTube long) or he says "as it is" → captions only, no Stack: noir → **yellow captions**; colour or 3D → **white captions**.
   - Not clear where it's going → ask once: "Vertical (stack) or wide for X?"
3. Say in your report which preset you used and why (one line).

### Preset: meme stack (vertical, noir)
Use for Meme Noir and funny black-and-white clips. Values at a 1080-wide canvas (1080×1920):
- Video: full width (1080×608), top at y 600, untouched.
- Text block above the video: centred, side margins 80, its bottom edge at y 512 (gap 88 to the video).
- Hook (required): Anton 92, line height 1.05, ALL CAPS, `#FFFFFF`. One short punchy line, ideally a question or a statement with a punch.
- Twist line (optional): Anton 64, `#F5B942` amber-yellow, gap 16 below the hook. Use when the joke has a setup and a punchline.
- Title line (optional): "Inspired by <Movie> (<Year>)", Inter Medium 32, `#C8C8C8`, gap 24.
- Captions: below the video, top at y 1296 (gap 88), Inter Bold 64, line height 1.12, `#FFFFFF`, centred, side margins 96, max 2 lines. Only on frames with dialogue.
- Never burn captions onto the video itself in a Stack. If the source already has burned-in subtitles, set `remove_burned: true` only when he asks; otherwise leave the video as it is and tell him.

### Preset: drama stack (vertical, WRONGWHERE and other colour / 3D stories)
Values at a 1080-wide canvas (1080×1920):
- Video: full width (1080×608), top at y 600, untouched.
- Text block above the video: centred, side margins 80, bottom edge at y 512 (gap 88).
- Hook (required): Montserrat Bold 80, line height 1.12, sentence case, `#FFFFFF`. Every drama needs a real hook, ideally a question. No jokes, no emojis.
- Title line (optional): Inter Medium 32, `#C8C8C8`, gap 20, format `EP01 · STORY TITLE` with `EP01` in Inter Bold. Use `Part N` instead of `EP01` for a movie's scenes split into parts.
- No twist line.
- Captions: below the video, top at y 1296 (gap 88), Inter Bold 64, line height 1.12, `#FFFFFF`, centred, side margins 96, max 2 lines. Only on frames with dialogue.

### Rules for both Stacks
- "Inspired by" and the story title never appear together; the title slot takes one or the other.
- Gap above and below the video is always equal. Lines inside the text block sit tight; space goes between groups.
- Keep text out of the top 240 and bottom 480 (platform buttons, username).
- No logo for now.
- Hook text: comes from the **word pack** (step 0 below), decided before rendering. If he gives one, use his.

### Preset: yellow captions (wide, noir, for X)
- Video untouched at its own size (e.g. 1920×1080).
- Captions burned onto the video, bottom-centre. Values at 1920×1080 (scale by height ÷ 1080): bottom margin 86, side margins 240, max 2 lines, line height 1.25.
- Montserrat ExtraBold 56, `#F5C542`, black outline 3 px, soft shadow (0 4 12, 70%).
- Sentence case, no emojis, cues in sync with speech.

### Preset: white captions (wide, colour / 3D, for X)
- Same position and size as yellow captions.
- Inter SemiBold 56, `#FFFFFF`, black outline 2 px at 85%, soft shadow (0 4 16, 75%).
- Sentence case, no emojis, cues in sync with speech. This is the movie-subtitle look.

### Other rules
- **Original by default.** Do only what he asked. No music, Stack or cold open he didn't ask for.
- **Quality first.** Quality must never drop to keep a file small. A heavier file is fine. Never shrink or cap the bitrate unless he asks to shrink a file (`output.quality: small`). The default is `output.quality: high`.
- **No pointless re-processing** (his CapCut complaint). Audio-only jobs copy the video stream untouched. Whole clips that match exactly are joined directly. Use these direct copies only when they're safe; if the clips differ, or a direct join could misbehave (stutter, audio drift, frozen or black frames), re-encode at high quality instead. Never overwrite originals. Report size before → after.
- **Emojis** on screen render as flat one-colour outlines. Suggest putting them in the post caption instead, and say so.
- **Subtitle text.** If the source already has burned-in subtitles, run `subs-detect`, read the words from `cues_strips.png` (one image) and fill `cues.json`. Words only, in the language spoken; at most 2 lines, about 42 characters per line; no overlapping cues.
- **Music** only when he asks. Default mode `duck` (dialogue kept, music under it), level `auto`. House loudness is −16 LUFS; use −14 LUFS only if he asks for louder posts.
- **Cold open** only when he says "cold open". If he gives the timing, use it exactly. If he gives no timing, run `coldopen-suggest`, pick the best candidate yourself without asking, and say which moment you used. Keep it 2–4 s. Drama: never the ending. Meme: never the punchline.
- **Merge then Stack** in one job when he asks (e.g. a movie's scenes as a YouTube Short), with an optional "Part N" in the title slot.

### Steps
0. **Word pack — before anything is burned** (any video headed for `Curve Studios\Ready to post`). Apply the `x-post-gate` rules and `C:\Users\SAMMY\Desktop\x-scheduler-operator\guides\hooks.md` yourself (Sammy never calls the gate separately). Offer 3 options for each, he picks once:
   - **HEADING** — burned on the tall (Stack) video. The hook. For WRONGWHERE on TikTok/Shorts use the `big-stack` preset (2026-10-26): 2–5 words, capitals, one colour emoji (emojis now render in colour), e.g. "HE BROUGHT SOMETHING HOME 😳".
   - **X** — X post caption for the wide video (it has no heading, so the caption is the hook): hooks.md §7 formula, 30–60 chars, one fitting reaction emoji; second line `<SERIES> · EPx`. Noir Memes: its fixed 3-part format instead.
   - **SHORTS** — YouTube Shorts title: searchable words of what happens + `| <SERIES> EPx`. Must not repeat HEADING.
   - **TIKTOK** — TikTok/Instagram caption: a different angle + a question for comments + 3 hashtags. Must not repeat HEADING.
   - **YOUTUBE** — YouTube description for the Short (or a regular YouTube video): one or two plain sentences + 2–3 relevant hashtags (they show above the title; never more than 15, or YouTube ignores them all; `#Shorts` not needed). No hashtags in the title.
   All lines follow the post format rules: curly quotes “ ” ’, no long dashes (—), strongest line first.
   HEADING and X may share the idea; SHORTS and TIKTOK never copy HEADING (the viewer already reads it on screen).
1. `probe` the inputs and read the JSON. Run `colorcheck` if the preset isn't named.
2. Subtitles from burned-in text only: `subs-detect`, look at `cues_strips.png` (1 image), fill `cues.json`.
3. Write `job.json` with only the fields needed.
4. Stack and unsure about the text fitting: `preview`, look (1 image).
5. `run`, then check two things:
   - **Read `<name>_report.txt`** (text, no image cost): length matches the source exactly (Stack and captions must not change it), video untouched, sound in sync, no frozen or black sections, loudness on target. Any failed line is a clear error.
   - **Look at `<name>_check.jpg`** (1 image) for what only a picture shows: wrong words, overlapping text, text in the button zones, the video zoomed or cropped by mistake.
   - If the report file doesn't exist yet, tell Sammy once that the tool needs it (see section 4) and carry on with the image check.
6. Fix only clear errors. At most 2 re-runs. After a re-run, read the new report; look at the new check image only if the fix was visual.
7. Report in 2–4 lines: output path, size before → after, preset used and why, the hook text if you wrote it, and the cold-open moment if any.
7b. **Save the subtitles** whenever subtitle lines were approved for a Curve Studios episode: write the final checked cues (with times) as `EPxx_subs.srt` beside `EPxx_master.mp4` in `Scenes/EPxx/videos/`. Never overwrite one without asking.
8. **Save the word pack** as `<SERIES>_EPxx.caption.txt` (video name without `_X` / `_TikTok`) beside the videos in `Ready to post`:
   ```
   HEADING: <burned on the tall video>
   X: <X caption line 1>
   X2: <SERIES> · EPx
   SHORTS: <YouTube Shorts title>
   TIKTOK: <TikTok / Instagram caption with hashtags>
   YOUTUBE: <YouTube description + 2–3 hashtags>
   TAGS: <program tags, last line of every post, e.g. Made with @dreamina_ai #DreaminaCPP>
   ```
   **TAGS** (Sammy, 2026-10-27): only when Sammy says which program the video is for. Use the exact line from `C:/Users/SAMMY/Desktop/Curve Studios/PROGRAM-TAGS.md` (formats, rules, after-posting steps). Not in that file → ask him. No program named → no TAGS line.
   The X scheduler reads `X`/`X2`; Send to phone shows the file on his phone for the other apps. Never overwrite an existing caption file without asking.

**Budget:** at most 4 images per quick job in total, counting every step and every re-run (subs strip, borderline colour check, preview, checks). If you hit 4, stop and tell him what's still wrong instead of looking again. Reports are text and don't count. Never view frame-by-frame contact sheets, spectrograms or whole videos for a quick job.

## 3. Story cuts

- Read `story/STORY_EDIT.md` in the tool folder and follow it fully: shot log, sound map, EDL, render, mandatory self-check, subtitles, delivery. Its scripts are in `story/scripts/`; rules and sources in `story/edit-rules.md`; EDL format in `story/edl-example.json`.
- The story rules are unchanged: the story decides every cut; Murch's Rule of Six; cause → reaction → effect, each in its own shot; nobody swaps sides (the Nervous One stays frame-left of the Deadpan One); mute fix clips; no music unless he asks; −16 LUFS.
- Render with `--native-size` (keeps the sources' own size and fps, high quality) unless he wants a fixed size.
- When the cut is delivered and he wants music, a Stack, captions or a cold open on it, run that as a quick job on the finished file.

## 3b. Mood Shifts (the same section lives in capcut-edit)

The moment just before the mood changes is where an edit earns its weight: calm → fight, talk → gun draw, joy → grief, tension → release. The audience feels the change coming a beat before it lands. The story file decides the shift; the edit sharpens what the story intends.

### Step 1. Find the shifts
Read the story file, then mark each shift on the timeline: the exact time it lands, from-mood → to-mood, and its size (small / big / the episode's biggest). Most scenes have one or two real shifts. The biggest move goes on the biggest shift.

### Step 2. The moves
- **The breath (hold):** stay on a face or a still moment 0.5–1.5 s longer before the change, then cut fast. Animators call it anticipation: the longer the wind-up, the harder the hit feels. For: the quiet before a fight, a decision, a gun draw.
- **Silence drop:** pull music and ambience down to near nothing for 0.3–1 s right before the hit, then the hit lands at full sound. For: impacts, gunshots, reveals.
- **Speed ramp:** normal speed → slow at the key instant → snap back to full speed on contact or the draw. One moment only. For: a draw, the peak of a jump, the strike landing.
- **Music lead-in (pre-lap / J-cut):** the next mood's music starts softly 1–2 s before the picture changes, then rises. For: into sadness, into action after calm.
- **Music cut-out:** the action music stops dead as the sad moment lands, ambience stays, and the sad music enters 2–3 s later. For: a death or loss mid-fight.
- **Riser into the hit:** a rising sound over the last 1–2 s, peaking exactly on the cut. For: calm → action.
- **Smash cut:** a hard cut from quiet to loud (or loud to quiet), no transition. For: shock.
- **Cut rhythm change:** longer shots before the shift and shorter after it for action; shorter before and longer after for sadness.

### Step 3. Recipes (starting points)
- **Calm → action:** breath on the face (about 1 s) → silence drop (about 0.5 s) → speed ramp on the first strike → action music hits on contact → shots get shorter.
- **Before a gun draw:** hold on the eyes or hand, ambience only, sound drops to near silence, the draw at full speed with a sharp sound hit; a brief slow-mo on the aim if it fits.
- **Action → sad:** music cuts out on the blow; hold or slow-mo on the reaction; only breath and ambience for 2–3 s; sad music fades in under the next shot; shots get longer.
- **Tension → release or joy:** hold a little longer than comfortable, then the music opens on the release.

### Rules
- Time every move to the frame: drops, hits and ramps land on the exact frame of contact (check close frames around the moment, not the 1-per-second sheet).
- AI clips are 24–30 fps, so keep in-edit slow-mo at 50% speed or faster and under about 1 s. A longer slow-mo is asked for in the Seedance prompt (tempo-director and blocking-director plan it), where it renders smooth.
- One big move per shift; small shifts get a small move (a hold or a music lead-in). Keep the moves for real shifts so they keep their power.
- Spoken lines stay fully audible: a silence drop sits between lines.
- Music comes from score-director and the music tool (Seed Audio makes no music); this section decides only where music enters, stops and drops.
- Report: one line per shift with its time and the move used.

### In Clip Desk
- Runs inside story cuts (section 3) and on request. Stack and caption jobs keep the video untouched as always.
- If Clip Desk can't yet do a speed ramp, a silence drop or a music lead-in, note it as a missing feature (section 4) for his VS Code session and tell him which shift needs it.

## 4. Learn his style

- When he states a preference ("orange subtitles for comedy", "keep original size for X"), add one line to `style-notes.md` in the tool folder. Read it at the start of every job.
- If the tool has a bug or is missing a feature, don't patch the tool from here. Note it and tell him to fix it in his VS Code session, which keeps `TOOL_GUIDE.md` up to date.
- **Report file.** If `run` doesn't yet write `<name>_report.txt`, that's a missing feature. What it should contain: planned vs actual length, sound-vs-picture sync offset, any frozen or black sections with times, final loudness, and (for Stack and caption jobs) video untouched: same size, same length, no scaling. Each as a PASS/FAIL line.

## 5. Credits

- The brain decides and writes; the Haiku helper (tool-runner) runs every Clip Desk command. Story-cut decisions need Sonnet or better; running their scripts is still the helper's job.
- Short replies, no narration of steps. One video per chat when possible.

## Hard constraints

- Never delete or overwrite Sammy's files. Write new versions beside them.
- Never lower quality to save file size.
- Never zoom, crop, reframe, resize, speed up or shorten the video in a Stack or caption job.
- Never add anything he didn't ask for: music, Stack, cold open, reframing.
- Never skip the story-cut self-check, and never deliver a story cut with a flash frame, a side-swap, a duplicate face or an unsynced hit.