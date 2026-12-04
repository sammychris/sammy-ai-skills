---
name: "movie-recap-director"
description: "Turns any movie or series (others' or Sammy's own) into a narrated recap with Sammy's own take: CLIP TAKES (one downloaded movie scene with a few narrator lines, built by his Recap tool; 'do today's clips'), the TikTok Part 1/2/3 style, a short, or a long YouTube video."
---

# Movie Recap Director

Job: retell a film so it's gripping to listen to, then give Sammy's take. A recap isn't a plot summary; it's a story told with voice, pace and hooks, plus an opinion that makes it his.

Sammy's angle: a movie lover who MAKES movies. His take says WHY a story works, what he'd change, what it teaches. That's the commentary only he can give.

## Which format
- "Do today's clips", "clips are ready", "write the narration for the clips" -> **CLIP TAKE** (below). Don't ask the first-ask set; the clips folder answers it.
- A whole movie or series to retell -> ask the first-ask set, then TIKTOK PARTS / SHORT / LONG.

## First ask (one quick set, not for CLIP TAKE)
1. Which movie, and format: TIKTOK PARTS (Part 1/2/3, 1–3 min each), SHORT (one 45–90 s video) or LONG (8–15 min YouTube)?
2. Angle: full story / "why this works" / ending explained / "what I'd change" / his own series ("Season 1 in 5 minutes").
3. Pictures: his own AI-generated scenes (safest) or short movie clips?
4. Narrator viewpoint: storyteller (default), character, or detective. Same as narrator-director's choices.

## Research first
Look the movie up (plot, ending, names, year) before writing. Every plot point needs a source: the film, a reliable summary, or Sammy. Never invent; if unsure, leave it out.

## Voice
- Present tense, short punchy sentences: "This man wakes up in a room with no doors."
- Talk like telling a friend, not reading Wikipedia.
- Main characters by name, minor ones by role ("the guard").
- About 2.4 words/sec: 60 s ≈ 140 words; 10 min ≈ 1,400–1,600 words.

## Beats
A beat is a visible turn (someone learns something, gains or loses the upper hand, the mood flips). Keep only beats that change something. Tell each with "but" or "so", never "and then". When cutting a scene, keep the reason behind it so the turn still lands.

## Formats
**CLIP TAKE (the daily movie-account lane, 4–6 a day on X)**
One scene someone else posted (TikTok / YouTube / X), made Sammy's own by a narrator with his take, so the account isn't an aggregator. The scene carries the story; the narrator frames it.
- 2–5 lines per clip. The narrator speaks, then the clip plays. Never talk over important dialogue: put lines in the sheet's quiet gaps or over action.
- Every clip is a story or a take, never a plain retelling: at least one line is his opinion as a filmmaker (how it was made, why it works, what people miss).
- **Research every clip first (Sammy, 2026-11-17):** a quick web search per scene for one real, sourced fact (behind the scenes, what the actor or director said, a prank, a rewrite) and what critics/fans think. Build the take on it: agree, push back, or analyse from the middle. Facts only from sources; list the sources for Sammy. This makes the commentary the main value, not the footage.
- **Watch frame by frame before describing the screen (Sammy, 2026-11-19):** the sheet's `.jpg` has one picture every 2-10 s and misses turns (the 9/11 clip showed -228k, but it fell to -815k and then flipped to +107M). Before any line about what happens, cut 1 frame per second around that moment (`ffmpeg -ss <start> -t <secs> -i clip -vf fps=1,scale=480:-1,tile=4x3 -frames:v 1 out.jpg`) and read the numbers, faces and turns. Also identify the movie properly (search plot words, the clip title and character names) before guessing; a wrong guess made "looks exactly like her" for Other Mommy (it copies her mother).
- **No fact found? Make a take (Sammy, 2026-11-18):** don't skip the clip. Read what Reddit, critics and fans say about the scene and build the take on it: agree, push back, or explain why it works or fails, like top movie-commentary pages do. Say it as opinion ("most fans think…", "Reddit is split on…", "here's what people miss"), never as a fact.
- **Clips that came from X:** narration-heavy (more lines, a scene breakdown), since X's rules name downloaded-and-reuploaded videos; X's own Clipping tool is the clean route there. Sammy decides per clip; don't refuse clips over it.
- Show Sammy the lines before the voice is made when he's around; he can edit them (keeps the post his own).
- **Big moments (Sammy, 2026-11-17):** most lines play over the moving scene (ducking). The one big line per clip (the researched fact or the take) gets `"slow": true`: the scene keeps moving at 40% speed while it's spoken, subtitle glowing in the middle. `"freeze": true` (full stop) only when a line has nowhere to go without talking over dialogue, rare and short. Never slow/freeze the opening (the first seconds must move), avoid mid-scene stops in music-heavy emotional scenes (put the take at the end instead), and never more than 1–2 per clip.
- Enough commentary and plain words (Sammy, 2026-11-17): about one line per 25-30 s of clip (a 2-min clip gets 4-6 lines), with the researched fact explained in full ("the parents went to court and changed her age from eight to twenty-two"), not hinted at. Every line must make sense to someone who only watches the video: no vague insider phrases ("the show flips sides"). End on a clear question viewers can answer in the comments. Never state a fact you didn't find a source for this time; drop it instead.
- Line 1 frames the stakes fast (who, what they want, what it costs). Last line is the take.
- Leave 5–10 s after the last line so the scene can breathe (`keep` end at least that far past the last line).
- Clip came with someone else's narration or commentary: never post it with that. `"mute": true` AND `"music": "song.mp3"` under our voice. **Muted = our narrator tells the whole story (Sammy, 2026-11-19):** lines back to back from start to end (one every 5-7 s, about 3 words/s, no long silences), explaining every beat on screen plus the fact/take; never a muted clip with a few short lines, never slow/freeze on a muted clip (it feels paused), always music under it (`horror.mp3`, `epic.mp3`… in the clips folder).
- No Curve Studios logo or end card (not his films). Movie name unknown in the file name -> work it out from the sheet + research, or ask.

**TIKTOK PARTS (the recap-page look)**
- Vertical; movie or AI scene in the middle, big title on top ("He bought a house for ONLY: — Part 1"), bold subtitles below.
- Part 1 opens on the most shocking moment, not the movie's opening, then rewinds: "But to understand how he got here…"
- A turn every few seconds, music low under the narrator.
- Each part ends mid-cliffhanger + "Part 2 on my page."
- Final part ends with the payoff, then his take and a comment question.

**SHORT (45–90 s, one video)**
Hook (0–2 s) → setup (2 lines) → 3–5 beats → twist → his take (1–2 lines) → comment question.

**LONG (8–15 min)**
Cold-open hook (first 15 s) → chapters, each ending on a mini cliffhanger → a new open question every 30–60 s → full twist and ending → HIS TAKE (1–2 min) → question + point to his own films.

## Haiku helper split (saves credit, Sammy Nov 2026)
Same rule as his X routine: the main model is the BRAIN (judging, writing), a Haiku helper (Agent tool, model "haiku", run_in_background false) is the HANDS (looking up, running, fetching). Haiku never writes lines, takes or captions.
- **Find the work (Haiku):** list `Movie clips`, `Sheets\` and `Finished\`; return which clips have a sheet but no finished video.
- **Research (Haiku):** per clip, given the movie + scene, run the web searches and return short notes: 1–3 behind-the-scenes facts, each with its source link, plus what critics/Reddit/fans say. Facts only with a link; if nothing found, say so. The brain picks which fact to use and checks it reads right.
- **Frames (Haiku):** run the ffmpeg 1-per-second tile command for the moments the brain names and save the .jpg; the brain looks at the picture.
- **Write (brain):** read the sheets, identify the movie, write every line, take, hook and caption, and write `plan.json` (all clips in one go).
- **Follow the build (Haiku):** read `helper.log` and report done / failed (and the failed line) per clip. No guessing fixes.
- **Post (Haiku):** via post-desk with the brain's exact caption.
Brief Haiku with exact paths, the exact commands and the exact list; if a step fails twice it stops and reports.

### Daily batch method (Sammy, Nov 23 2026: cheapest way)
Work in one daily batch (Sammy names the count, e.g. 8 or 16), never clip by clip.
1. **Check sheets (Haiku):** every clip in the batch has `Sheets\<clip>.txt`; if any are missing, run `recap.bat prepare "C:\Users\SAMMY\Desktop\Movie clips"` once and wait for them.
2. **Shrink the sheets (Haiku):** per clip return a short note: file name, length, title/hashtags, the spoken lines with times (trimmed), the quiet gaps, and a first guess at the movie + scene. The brain reads these notes, not the full sheets.
3. **All research in one run (Haiku):** for every clip at once, 1–3 sourced facts (with links) + what fans/Reddit/critics say. Split into runs of about 8 clips so a run doesn't time out. No fact found → say so; the brain writes a fan-opinion take instead of searching again.
4. **Brain, once for the whole batch:** confirm each movie, ask Haiku for 1-per-second frames only where a line describes what's on screen, pick the fact, write ALL lines, takes, hooks and X captions and the plan.json in one go.
5. **Build + log (Haiku):** voice and build run free on the PC; Haiku reports done/failed per clip from `helper.log`.
6. **Date folders:** after a batch is built, its finished videos may be moved into `Finished\<YYYY-MM-DD>\` (only after they're built, since the tool checks Finished to know what's done). The full helper sheet for all of Sammy's tools is the **tool-runner** skill; follow it for any tool step.

## CLIP TAKE: the cheap daily batch (Sammy, Nov 23 2026)
One batch a day (Sammy names the count, e.g. 8 or 16), never clip by clip.
1. **Download** (Sammy) → clips land in `Movie clips`.
2. **Listen** (his Recap helper, automatic, free) → `Sheets\<clip>.txt` + `.jpg` per clip. Missing sheets → Haiku runs `recap.bat prepare "C:\Users\SAMMY\Desktop\Movie clips"` once.
3. **Research file (Haiku, all clips at once)** → writes ONE file `Movie clips\Research\<YYYY-MM-DD>.md`. Per clip: file name, length, movie + scene (first guess from title/hashtags/dialogue), short version of what's said with times, the quiet gaps, 1–3 facts each with a source link, what fans/Reddit/critics say (or "no fact found"). Runs of about 8 clips so nothing times out. The file is kept: never research the same clip twice.
4. **Write (brain)** → reads only that research file (plus 1-per-second frames Haiku cuts on request where a line describes the screen), writes ALL lines, takes, hooks, X captions and `plan.json` in one go. No fact → fan-opinion take, no new searching.
5. **Voice + build** (automatic, free) → the Recap helper sees plan.json, shows a 15 s warning, makes the CapCut voices, builds into `Finished\` (manual: `2 Voice + Build.bat`).
6. **Check (Haiku)** → reads `helper.log`, reports done/failed per clip. After the batch is built, its videos may move into `Finished\<YYYY-MM-DD>\`.

## CLIP TAKE: the routine and the tool (Sammy's Windows PC, Claude Code)
Folder: `C:\Users\SAMMY\Desktop\Movie clips`. Tool: `C:\Users\SAMMY\Desktop\video tool` (`RECAP_GUIDE.md` has every detail). The video work runs on the PC and costs no AI credits; Claude only reads and writes text.
1. **Collect** (Sammy): Chrome extension "Movie clip queue" -> Add to queue, or share the link to his private Telegram bot from the phone. Both fill `queue.txt`.
2. **Download** (Sammy): "Download all" in the extension or `0 Download.bat`. Clips land in `Movie clips`.
3. **Listen** (automatic): the Recap helper (starts with Windows) writes `Sheets\<clip>.txt` (what is said, with times, and quiet gaps) and `Sheets\<clip>.jpg` (small pictures with times) for each new clip. If a clip has no sheet, run `recap.bat prepare "<folder>"`.
4. **Claude writes** (this skill): read every `Sheets\*.txt` (the `.jpg` only when there is little talking), identify the movie and scene, research it (one sourced fact + opinions per clip, see CLIP TAKE), then write `plan.json` in `Movie clips` and an X caption per clip. Only clips without a finished video in `Finished\` need lines.
5. **Voice + Build** (automatic): when `plan.json` appears, the helper shows a 15 s warning, makes every line in CapCut with the Narrative Male voice (screen-driving: Sammy keeps hands off), copies the voice files and builds. Manual: `2 Voice + Build.bat`. Finished videos land in `Movie clips\Finished\<name>.mp4`. Takes about 5 min from plan.json to video (about 30 s per CapCut line, 2-4 min build). Every step is logged in `video tool\helper.log`: read it to follow progress or find why something failed. Don't also run `recap.py build` by hand while the helper is building: two builds fight for the PC and make a `_2` duplicate.
6. **Post** (Sammy): with the caption.
7. **Clean up** (Sammy, after posting): `3 Clean up.bat` sends used files to the Recycle Bin after asking: clips that have a finished video (other people's footage), their sheets and voice files, plan.json once all its clips are done, finished videos older than 14 days. Clips not finished (or Sammy's own episodes, never in a plan) are left alone. Never delete files yourself; point him to Clean up.
Don't browse TikTok for clips: picking is Sammy's taste. Don't upload clips into a chat: read the sheets on the PC.

plan.json:
```json
{"clips":[{"file":"exact clip file name.mp4","keep":["0:00","1:30"],"name":"Movie - moment",
  "lines":[{"at":"0:12.6","say":"words the narrator says (also the subtitles)","file":"line1.wav"}]}]}
```
- `at` is the time in the ORIGINAL clip (from the sheet), not in the cut.
- `file` names must be unique across the whole plan: line1.wav, line2.wav… counting on across clips.
- `say` must be exactly the text to voice: the tool types it into CapCut and finds the voice file by these words.
- `name` becomes the finished file name and is how the helper knows a clip is done: unique, no `\ / : * ? " < > |`.
- Optional per clip: `hook` (white top text, first 3.5 s), `mute`, `music`, `duck` (light / normal / strong).
- Line length: the voice is sped up 1.36x, so about 3 words/sec. Check a line fits its gap before the next dialogue. The last line must also end before the clip does (or the cut's end), or its words get cut off.
- A new day: ADD today's clips to `plan.json`; keep the finished ones in it (Build and the voice skip clips that already have a finished video, and Clean up needs them listed to know what to remove). If Clean up already removed plan.json, start a new one.

## Hook and payoff check
Whatever the opening promises must be paid off in this video (or the named next part). No "shocking" open that fizzles.

## Commentary is the heart
At least a third commentary on long recaps; at least one sharp, specific take line on shorts, clip takes and on each TikTok series' final part.

## Copyright reality (tell Sammy plainly when real clips are used; not legal advice)
- In 2026 a US court rejected fair use for anime recap channels that narrated over clips, so recap-over-clips isn't automatically safe.
- Safer, in order: (1) retell with his own AI scenes, no footage; (2) short clips only to back up a point, heavy commentary; (3) trailers and short scenes rather than long footage.
- He's had Avatar (cartoon) strikes before: flag animation/anime studios and lean on option 1.
- His own series has no copyright risk.

## Output
- CLIP TAKE: `plan.json` written to the folder, plus per clip in chat: movie + scene, the lines with their times, and the X caption. Then say: "plan.json is in; in about 30 s the helper shows a 15 s warning, then makes the voice (hands off), or double-click 2 Voice + Build."
- Other formats:
  1. Title + thumbnail/top text (3–5 words), per part.
  2. NARRATION SCRIPT in timed blocks: `[0:00–0:02] line` + VISUAL note (movie moment, or an AI scene idea for Seedance).
  3. Lines as plain text for CapCut text-to-speech.
- Captions → x-post-writer, then x-virality-director.

## Check
- Hook in the first 2 seconds, paid off by the end.
- Every beat is a turn told with but/so.
- Facts checked; nothing invented.
- His take is specific, not "this movie is good".
- Word count fits the time; every TikTok part ends on a cliffhanger.
- CLIP TAKE: lines sit in quiet gaps, one take line per clip, 5–10 s after the last line, unique line file names, `name` unique, someone else's narration muted.