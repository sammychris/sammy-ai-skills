# HANDOFF: WRONGWHERE narrator (Season 1, Episodes 1–20)  (creative)

**Last updated:** 2026-11-13
**To continue:** in Claude Code, open the folder `C:\Users\SAMMY\Desktop\Curve Studios\WRONGWHERE`, put this file there, and say "continue from HANDOFF-wrongwhere-narrator.md". The helper script `make_narration.py` (sent with this file) goes in the same folder.

## 1. Snapshot
Adding a narrator to the finished WRONGWHERE Season 1 (Episodes 1–20) before posting on TikTok, YouTube Shorts, Instagram Reels (tall) and YouTube/X (wide).
- Series folder: `Desktop\Curve Studios\WRONGWHERE`. Each episode: `Scenes\EPxx\videos\EPxx_master.mp4` (plain video) and `EPxx_subs.srt` (dialogue timings).
- Story intention lives in: `READ - Episodes 1-3.md`, `Full Episodes\EP001-005 Five Realities (re-check).md` (and the other `Full Episodes\*.md`), `STORY BIBLE.md`, the `PLAN EPxx.md` files.
- Earlier narrator work (older style, past tense, CapCut "Narrative Male"): `Scenes\EP09\EP09_narrator.md` + `.srt`, `Scenes\EP10\videos\EP10_narrated.mp4`.

## 2. Current state (read this first)
- **Episode 1 is done as the model** (Movie Narrator + Style B, story-checked), but Sammy then asked for **fewer lines + music** (see Decisions). EP01 needs one last remake with 4 lines and the music cut.
- **Next job agreed:** write narrator scripts (text + timings only, NO audio yet) for all 20 episodes.
- Blocked at the moment of handoff only because the Claude chat lost its connection to Sammy's PC.

## 3. Next step
**Immediate next action:** Episodes 1–5 narrator scripts (EP01 = trim to the 4 lines below), saved as `Scenes\EPxx\EPxx_narrator.md` + `EPxx_narrator.srt`. Show Sammy the batch before continuing.
Then:
1. Episodes 6–10, 11–15, 16–20 in batches of 5 (about 10 min per episode, 3–4 h total).
2. Flag every place where story intention and video don't match. Ask Sammy, don't choose.
3. After he approves the scripts: make the audio in MiniMax (Movie Narrator) and build test videos with `make_narration.py`.
4. Music: not decided yet (see Open questions).
5. Then update the `narrator-director` skill and build the new `Narration Audio Maker` skill together (see Section 7).

## 4. Done — don't redo
- [x] Research: narration timing (~2.3–2.5 words/sec), recap-channel structure, teaser/trailer 3-act structure, TikTok 3-second hook, recap copyright risk (2026 US ruling against anime recap channels narrating over clips), CapCut TTS voices, GitHub recap/narration skills (video-recap-skills, movie-narrator, awesome-short-drama-skills).
- [x] Saved 3 skills: `narrator-director`, `movie-recap-director`, `teaser-director`. (A proposed edit to narrator-director was NOT saved on purpose. Update the skill only after decisions are final.)
- [x] EP01 tests in `Scenes\EP01\` (6 test videos + 6 narration MP3s): Style A & B × Expressive Narrator, Movie Narrator, CapCut Narrative Male. Note: the two Expressive Narrator tests still have the old light ducking (70%).
- [x] EP01 files: `EP01_narrator.md` (records the choice + story source per line), `EP01_narrator.srt` (Style A), `EP01_narrator_NEW STYLE.srt` (Style B, story-checked 6 lines).
- [x] Deleted (with Sammy's approval): `Scenes\EP01\narration\` (picture sheet) and two `_tmp_*.mp4` files.

## 5. Decisions (and why)
- **Voice: MiniMax "Movie Narrator - Deep, Steady, Reassuring"** (in Sammy's Collected Voices on minimax.io/audio/text-to-speech), speed 1.0, model speech-2.8-hd. Sammy chose it.
- **Style B** (present tense, hooks at second 0) for the episodes.
- **The story is the truth, the video is only the clock.** Lines say what the story intends; the video (2 pictures/second + dialogue subs) only decides where lines go. Never guess meaning from how a shot looks. If story and video disagree, ask Sammy.
- **Few lines:** 3–5 short lines per episode (sometimes 2). A line must Hook, Explain something unclear, Give a hidden intention, or Pull to the next episode. Never describe what the picture already shows.
- **Silence:** never over dialogue (0.3 s gap each side); the big moment plays silent.
- **Ducking:** episode sound drops to **30%** under the narrator, 0.2 s fade in/out, full volume otherwise.
- **Music (direction agreed, track not chosen):** narrator gives meaning, music gives energy. Music low (~15–20%), dips under the narrator, can cut to silence on a punch moment.
- ~~EP01 Style B 6 lines incl. "Every jump lands him somewhere wrong / it's getting worse / he pushes it harder / Now everyone's staring"~~ (changed 2026-11-13: wrong intention. Sammy was **testing** the Latch room to room on purpose; only the hurried kitchen jump went wrong, by accident.)
- ~~EP01 6 lines with "Room to room" and "Wrong door"~~ (changed 2026-11-13: too much talking.) **EP01 final lines:**
  1. 0.1 s: He has ten seconds.
  2. 9.0 s: Sammy can open a door to anywhere.
  3. 13.0 s: This morning, he's just testing it.
  4. 23.2 s: But this time, he's in a hurry.
  (Then the wedding reveal at 27.0 s in silence; music should cut out there.)

## 6. Tried and didn't work
- MiniMax **API key** → "insufficient balance" (API credit is separate from app credits). Use the **website** instead: type lines with `<#1.5#>` pauses, Generate, then take `audio_url` from the page's network request `/v1/api/audio/details?audio_id=…`. (Never store the API key; Sammy should delete the one he pasted.)
- Microsoft Edge voices: free "Edge-TTS" route is unofficial, so it was rejected. Sammy dropped Microsoft.
- CapCut "Narrative Male" is too slow for Style B (last line had to start early, over the reveal). It's fine for calm long YouTube.
- Cloning a MiniMax voice into CapCut (custom voice): possible but lower quality and a rights grey area. Not used.

## 7. Formats, templates and prompts
**Narrator sheet (`EPxx_narrator.md`):** table with # | Start | On screen | Narrator line | From the story (which part of the story file). Mark "keep clear" for every dialogue block and "silent" for the big moment.
**Audio workflow (for the future Narration Audio Maker skill):**
1. MiniMax website, voice Movie Narrator, all lines in one box separated by `<#1.5#>`, Generate (~170–210 credits per episode).
2. Get the audio URL from the network request above; download.
3. Run `make_narration.py`: it splits the audio at the pauses, places each line at its start time (shifting earlier only if it would run past its limit), ducks the episode to 30%, and writes `EPxx TEST … .mp4` + `EPxx_narration_StyleB_MovieNarrator.mp3` (narration only, drop at 0:00 in CapCut).
**CapCut route (if needed):** import `EPxx_narrator.srt` as captions → select all → Text to speech; CapCut saves the voice files in `AppData\Local\CapCut\User Data\Projects\com.lveditor.draft\<project>\textReading\`.
**TikTok look:** top title "[hook] — Part N", Sammy's yellow-orange subtitles with a thick black border, ends "Part N+1 on my page". Wide versions drop the "on my page" line.

## 8. Idea bank
- Movie recaps of other people's films (safest: retold with his own AI scenes; heavy commentary). Later.
- Teaser/trailer for Season 1 (teaser-director skill). Later.
- Fish Audio as an alternative voice source. Not needed now.

## 9. Clips and assets
| # | Episode | Status | Files |
|---|---|---|---|
| 1 | EP01 Five Realities Before Breakfast (30.8 s) | Lines final (4); needs remake with 4 lines + music decision | Scenes\EP01\ (see Done) |
| 2–20 | EP02–EP20 | Not started | Masters in Scenes\EPxx\videos\ |
Episode lengths: EP02 46.4 s, EP03 50.3 s, EP04 48.4 s, EP05 39.0 s.

## 10. Results
None yet.

## 11. Open questions
- Music: "for the music, we haven't decided yet." Trending sound added in-app for TikTok/IG vs. a track Claude adds for YouTube/X?
- Expressive Narrator tests still use the old 70% ducking; remake at 30% only if Sammy wants a fair comparison.

## 12. Session log (append only, newest at bottom)
- **2026-11-11:** Research + 3 skills saved. EP01 narration written in old style (A) and new style (B). Found EP09/EP10 already narrated with CapCut Narrative Male.
- **2026-11-11/12:** MiniMax tests (Expressive Narrator, Movie Narrator), CapCut Narrative Male test, ducking set to 30%.
- **2026-11-13:** Sammy chose Movie Narrator + Style B. Story check rewrote EP01 lines (testing, not failing). Agreed fewer lines (3–5) + music. Next: scripts for all 20, story first. Moving to Claude Code.
