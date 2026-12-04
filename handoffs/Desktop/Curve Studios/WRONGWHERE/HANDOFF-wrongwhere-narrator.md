# HANDOFF: WRONGWHERE narrator (Season 1, Episodes 1–20)  (creative)

**Last updated:** 2026-11-13
**To continue:** in Claude Code, open the folder `C:\Users\SAMMY\Desktop\Curve Studios\WRONGWHERE` and say "continue from HANDOFF-wrongwhere-narrator.md". The helper script `make_narration.py` is in the same folder.

## 1. Snapshot
Adding a narrator to the finished WRONGWHERE Season 1 (Episodes 1–20) before posting on TikTok, YouTube Shorts, Instagram Reels (tall) and YouTube/X (wide).
- Series folder: `Desktop\Curve Studios\WRONGWHERE`. Each episode: `Scenes\EPxx\videos\EPxx_master.mp4` (plain video) and `EPxx_subs.srt` (dialogue timings).
- Story intention lives in: `READ - Episodes 1-3.md`, `Full Episodes\EP001-005 Five Realities (re-check).md` (and the other `Full Episodes\*.md`), `STORY BIBLE.md`, the `PLAN EPxx.md` files.
- Shot timing per episode: `Scenes\EPxx\EPxx - notes.txt` (pieces in the master) + each part's `ready\prompt.txt` (shot list) + `review.txt` (what the film changed).
- Earlier narrator work (older style, past tense, CapCut "Narrative Male"): `Scenes\EP09\EP09_narrator.md` + `.srt`, `Scenes\EP10\videos\EP10_narrated.mp4`.

## 2. Current state (read this first)
- **Episodes 1–10 scripts written** (2026-11-13) under the minimal rule (1–3 lines each), waiting for Sammy's OK and answers to the questions in Section 11.
- EP01 is now 3 lines (`EP01_narrator.srt`; old Style A kept as `EP01_narrator_STYLE A (old).srt`). EP01 still needs the remake + the music decision.
- EP09's old past-tense script is kept as `EP09_narrator_OLD (past tense).md` / `.srt`.

## 3. Next step
**Immediate next action:** Sammy reviews EP01–15 scripts, watches the four new EP12–15 masters, and answers Section 11.
**EP12–15 masters joined by Claude (2026-11-13)** with Clip Desk `render-edl` from each `EPxx cut list.md` (EDL in `Scenes\EPxx\checks\EPxx_edl.json`, joins checked in `checks\seams\`, bt709 colour tags added). EP12 has a 1 s "That morning..." card (`EP12\checks\card_that_morning.mp4`). EP14 piece 1 ends at 4.163 s (not 4.23) to remove a 3-frame flash. The cut lists' sound notes ("sound gets replaced afterwards") are NOT done. No `EPxx_subs.srt` yet: dialogue times came from Whisper, unchecked.
Then:
1. EP16–20: join from their cut lists if they exist (same way), then write lines.
2. Flag every place where story intention and video don't match. Ask Sammy, don't choose.
3. After he approves the scripts: make the audio in MiniMax (Movie Narrator) and build test videos with `make_narration.py` (each sheet has its MiniMax box text and plan string).
4. Music: not decided yet (see Open questions).
5. Then update the `narrator-director` skill and build the new `Narration Audio Maker` skill together (see Section 7).

## 4. Done — don't redo
- [x] Research: narration timing (~2.3–2.5 words/sec), recap-channel structure, teaser/trailer 3-act structure, TikTok 3-second hook, recap copyright risk (2026 US ruling against anime recap channels narrating over clips), CapCut TTS voices, GitHub recap/narration skills (video-recap-skills, movie-narrator, awesome-short-drama-skills).
- [x] Saved 3 skills: `narrator-director`, `movie-recap-director`, `teaser-director`. (A proposed edit to narrator-director was NOT saved on purpose. Update the skill only after decisions are final.)
- [x] EP01 tests in `Scenes\EP01\` (6 test videos + 6 narration MP3s): Style A & B × Expressive Narrator, Movie Narrator, CapCut Narrative Male. Note: the two Expressive Narrator tests still have the old light ducking (70%).
- [x] EP01 files: `EP01_narrator.md` (final 4 lines at the top + history), `EP01_narrator.srt` (final 4 lines), `EP01_narrator_STYLE A (old).srt`, `EP01_narrator_NEW STYLE.srt` (old 6-line Style B).
- [x] EP02–EP05: `Scenes\EPxx\EPxx_narrator.md` + `EPxx_narrator.srt` (drafts, 2026-11-13).
- [x] Deleted (with Sammy's approval): `Scenes\EP01\narration\` (picture sheet) and two `_tmp_*.mp4` files.

## 5. Decisions (and why)
- **Voice: MiniMax "Movie Narrator - Deep, Steady, Reassuring"** (in Sammy's Collected Voices on minimax.io/audio/text-to-speech), speed 1.0, model speech-2.8-hd. Sammy chose it. Measured on EP01: about 3.5 words/sec (faster than the 2.3–2.5 rule), used for SRT end times.
- **Style B** (present tense, hooks at second 0) for the episodes.
- **The story is the truth, the video is only the clock.** Lines say what the story intends; the video only decides where lines go. Never guess meaning from how a shot looks. If story and video disagree, ask Sammy.
- ~~Few lines: 3–5 per episode~~ (changed 2026-11-13 by Sammy). **Minimal narration: as few lines as possible, usually 1–2 per episode, 3 at most.** A line is there only to give meaning or explain (something unclear, a hidden intention, a rule). No hook-only or recap lines, no lines a character already says, never describe what the picture shows.
- **Silence:** never over dialogue (0.3 s gap each side); the big moment plays silent.
- **Ducking:** episode sound drops to **30%** under the narrator, 0.2 s fade in/out, full volume otherwise.
- **Music (direction agreed, track not chosen):** narrator gives meaning, music gives energy. Music low (~15–20%), dips under the narrator, can cut to silence on a punch moment.
- **EP01 final lines:** 0.1 He has ten seconds. / 9.0 Sammy can open a door to anywhere. / 13.0 This morning, he's just testing it. / 23.2 But this time, he's in a hurry. (Wedding reveal at 27.0 s in silence; music cuts out there.)
- **Brother's count is never narrated over:** each episode ends on his number, so the narrator's last line comes just before it.

## 6. Tried and didn't work
- MiniMax **API key** → "insufficient balance" (API credit is separate from app credits). Use the **website** instead: type lines with `<#1.5#>` pauses, Generate, then take `audio_url` from the page's network request `/v1/api/audio/details?audio_id=…`. (Never store the API key; Sammy should delete the one he pasted.)
- Microsoft Edge voices: free "Edge-TTS" route is unofficial, so it was rejected.
- CapCut "Narrative Male" is too slow for Style B. Fine for calm long YouTube.
- Cloning a MiniMax voice into CapCut: lower quality and a rights grey area. Not used.

## 7. Formats, templates and prompts
**Narrator sheet (`EPxx_narrator.md`):** table with # | Start | On screen | Narrator line | From the story. Mark "keep clear" for every dialogue block and "silent" for the big moment. Ends with the MiniMax box text and the `make_narration.py` plan string.
**Audio workflow (for the future Narration Audio Maker skill):**
1. MiniMax website, voice Movie Narrator, all lines in one box separated by `<#1.5#>`, Generate (~170–210 credits per episode). A full stop inside a line is fine; only `<#1.5#>` splits lines.
2. Get the audio URL from the network request above; download.
3. Run `make_narration.py`: it splits the audio at the pauses, places each line at its start time (shifting earlier only if it would run past its limit), ducks the episode to 30%, and writes the test video + narration-only MP3.
**CapCut route (if needed):** import `EPxx_narrator.srt` as captions → select all → Text to speech.
**TikTok look:** top title "[hook] — Part N", Sammy's yellow-orange subtitles with a thick black border, ends "Part N+1 on my page" (screen text, not spoken). Wide versions drop the "on my page" line.

## 8. Idea bank
- Movie recaps of other people's films (safest: retold with his own AI scenes; heavy commentary). Later.
- Teaser/trailer for Season 1 (teaser-director skill). Later.
- Fish Audio as an alternative voice source. Not needed now.

## 9. Clips and assets
| # | Episode | Status | Files |
|---|---|---|---|
| 1 | EP01 Five Realities Before Breakfast (30.8 s) | 3 lines; needs remake + music decision | Scenes\EP01\ |
| 2 | EP02 Wrong Ship, Wrong Sea (46.4 s) | Draft, 2 lines | Scenes\EP02\EP02_narrator.* |
| 3 | EP03 The Stranger in the Trench (50.3 s) | Draft, 2 lines | Scenes\EP03\EP03_narrator.* |
| 4 | EP04 The Nest (48.4 s) | Draft, 2 lines | Scenes\EP04\EP04_narrator.* |
| 5 | EP05 One Last Try (39.0 s) | Draft, 2 lines | Scenes\EP05\EP05_narrator.* |
| 6 | EP06 Home (37.0 s) | Draft, 1 line | Scenes\EP06\EP06_narrator.* |
| 7 | EP07 What's in Your Pocket? (60.1 s) | Draft, 2 lines | Scenes\EP07\EP07_narrator.* |
| 8 | EP08 It Hatched (81.8 s) | Draft, 2 lines | Scenes\EP08\EP08_narrator.* |
| 9 | EP09 Three Knocks (62.1 s) | Draft, 2 lines | Scenes\EP09\EP09_narrator.* |
| 10 | EP10 Grandpa's Iron Box (64.7 s) | Draft, 2 lines | Scenes\EP10\EP10_narrator.* |
| 11 | EP11 It Wasn't Hunting (84.8 s) | Draft, 2 lines | Scenes\EP11\EP11_narrator.* |
| 12 | EP12 The Remote (78.4 s) | Draft, 1 line; master joined by Claude | Scenes\EP12\EP12_narrator.* |
| 13 | EP13 Grandpa Doesn't Lie (78.5 s) | Draft, 1 line; master joined by Claude | Scenes\EP13\EP13_narrator.* |
| 14 | EP14 The Mark (65.65 s) | Draft, 1 line; master joined by Claude | Scenes\EP14\EP14_narrator.* |
| 15 | EP15 The Slap (72.5 s) | Draft, 1 line; master joined by Claude | Scenes\EP15\EP15_narrator.* |
| 16–20 | EP16–EP20 | Not started (no master/subs yet) | scene clips only |

## 10. Results
None yet.

## 11. Open questions
- Music: Sammy wants **one theme for the whole season**. Prompt + usage rules written: `WRONGWHERE/MUSIC - season theme.md` (2026-11-13). Waiting for Sammy to generate or pick it and save it as `WRONGWHERE/Music/WRONGWHERE theme.mp3`; then Claude tests it on EP01.
- Spoken hooks dropped (Sammy asked if that's right; Claude: yes, the hook is the top title text). Waiting for his final word.
- Expressive Narrator tests still use the old 70% ducking; remake at 30% only if Sammy wants a fair comparison.
- **EP03:** `EP03_subs.srt` has "Let go!" / "Let go of me!" at 9.0–13.2 s, but the story and `EP03 - notes.txt` say nobody speaks in the battle (the soldier only grunts). Is that line really in the video, and who says it?
- **EP04:** on film the "stone" turns pale and glows like the nest eggs when he touches it, so viewers see an egg. Line 3 ("He thinks it's a stone to throw.") follows the story. Keep it?
- ~~EP04 "she" vs "it"~~ (that line was cut under the minimal rule).
- **EP08:** the story has the mother land softly on the roof; the film shows a crack tearing open in the sky and her head forcing through. The line "Something has followed its scent." works with both. OK?
- **EP10:** the film is set in the bedroom (story: kitchen); no line depends on it. Line 1 ("It's the same metal as the Latch.") is there because EP10A's PASS says the metal match doesn't read on film. If that was fixed, the line can go.

## 12. Session log (append only, newest at bottom)
- **2026-11-11:** Research + 3 skills saved. EP01 narration written in old style (A) and new style (B). Found EP09/EP10 already narrated with CapCut Narrative Male.
- **2026-11-11/12:** MiniMax tests (Expressive Narrator, Movie Narrator), CapCut Narrative Male test, ducking set to 30%.
- **2026-11-13:** Sammy chose Movie Narrator + Style B. Story check rewrote EP01 lines (testing, not failing). Agreed fewer lines (3–5) + music. Next: scripts for all 20, story first. Moving to Claude Code.
- **2026-11-13 (Claude Code):** EP01 trimmed to 4 lines. EP02–EP05 scripts written (4 lines each) from the story file, placed using shot cuts found in each master + the parts' shot lists. 3 questions flagged (Section 11).
- **2026-11-13 (later):** Sammy: narration must be minimal (1–3 lines per episode, meaning/explanation only). EP01–05 cut down; EP06–10 written under the new rule (old EP09 script backed up). 2 more questions (EP08, EP10).
- **2026-11-13 (later):** EP11 written (2 lines). Found EP12–EP20 have no joined masters or subtitles; EP12–15 lines written as text only, timing pending.
- **2026-11-13 (later):** Sammy: "join them". EP12–15 masters joined from the cut lists (all checks pass, one flash fixed in EP14), lines timed: 1 line each (two text-draft lines dropped because a character already says them; EP15's Latch line dropped to keep "You're early" a mystery). Sammy asked whether dropping spoken hooks is right: Claude recommends yes, the hook lives in the top title text. Sammy wants ONE music theme for the whole season (not chosen yet).
