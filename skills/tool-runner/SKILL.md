---
name: "tool-runner"
description: "Use whenever any skill, or Sammy directly, reaches a step that only runs one of his tools (Clip Desk, Recap, Run Scene scripts, Run Images, Picture Desk, casting/continuity/repair scripts, X browser jobs): hand it to a Haiku helper."
---

# Tool Runner

One sheet for every tool Sammy has built. The big model is the BRAIN: it thinks, decides the exact settings, writes every word, and judges the result. A Haiku helper is the HANDS: it runs the tool, moves files and reports back. The tool does the actual work for free.

This applies no matter where the step comes from: a skill, a new skill, or Sammy asking directly. If a skill says "run X", the brain does not run X itself; it sends it here.

## How to hand a step to the helper
- Agent tool, model "haiku", run_in_background false.
- Give it: the exact folder paths, the exact commands, the exact job file or list (already written by the brain), and what to report.
- Tell it: do only what the brief says; never write its own words; never change stories, prompts, scene.json, captions or settings; never delete or overwrite files; if a step fails twice, stop and report in plain words.
## The rules (Sammy, Nov 2026)
1. **One helper for everything between two decisions.** A decision is Sammy saying "go", Sammy doing his own step (e.g. double-clicking Run Scene), or the brain judging something. All tool steps between two decisions go to ONE helper run, however many steps. Example, a new scene: brain writes story, scene.json and prompts → helper 1 saves every file in place and runs compile → Sammy runs Run Scene → helper 2 runs review and pulls frames → brain judges. Two helpers for the whole scene. Example, X comments: helper 1 collects → brain writes, Sammy says go → helper 2 posts.
2. **Skip the helper for quick jobs.** One short command (under about a minute, no browser) the brain runs itself; starting a helper costs more.
3. **Side by side when independent.** Jobs that don't need each other's results run as separate helpers at the same time (e.g. X replies while Clip Desk merges). Never two helpers in the same browser or on the same site/account at once (they click over each other and can double a reply): a new list for the same browser waits until the running helper finishes, then gets its own helper.
4. **Daily repeats.** When the same helper job runs every day, the brain tells Sammy and suggests making it a plain script on his PC that the helper starts with one command. No browser extensions, no API setup: Sammy keeps just asking Claude in chat.
- PC access: Clip Desk and the Curve Studios scripts run on Sammy's own PC (device shell). Never copy them into Claude's own workspace to run them there.

## The tools

### Clip Desk (Desktop\video tool)
- Brain: picks the preset, writes `job.json`, writes subtitle text (`cues.json`), word pack and captions; looks at check images; decides fixes.
- Helper runs: `python clipdesk.py probe`, `colorcheck`, `subs-detect`, `preview`, `run`, `coldopen-suggest`; returns the JSON/report text as-is and the paths of any images; saves files the brain wrote to the places the brain names.
- Story cuts: the brain writes the EDL; the helper runs `story/scripts/` commands and returns the reports.

### CapCut Edit (Desktop\Curve Studios\Tools\CapCut Edit)
- Brain: watches the clips, writes `plan.json` (clips, zooms, transitions, sounds, music, captions), confirms CapCut is closed.
- Helper runs: `python3 capcut_edit.py build "<plan.json>"`, `check "<project>"`, `learn "<project>"`; returns the output as-is.

### Curve Studios scripts (Desktop\Curve Studios)
- Helper runs: `new_movie.py`, moving Inbox files where the brain says, `compile.py Scenes/<ID>/scene.json` (errors as-is), `review.py <clip>` / `--around`, `extract.py`, `crop.py` with the exact boxes, `registry.py`, `splice.py`.
- Run Scene stays Sammy's own double-click (free).

### Run Images (Desktop\Curve Studios\Tools\Run Images)
Makes every image in an anthology episode's BUILD.md. Character and creature sheets and location pages go to Mage.space (Seedream 5.5, 2K, 1 version each). Prop sheets go to Hailuo (1 each). A `Reference: <file>` line in a block attaches that picture (for example the master house). A `Names: A | B | C` line on a location page makes Run Images cut the strips with Picture Desk straight after. Results go to `Anthology\<episode>\images`; `images/progress.json` skips what's already made.
- Sammy keeps **Image watcher.bat** open (one double-click when he sits down). The helper never starts Windows programs itself.
- Brain: decides which episode and how many (a number = a test of the first few per site; 0 = everything), and judges the finished pictures.
- Helper: writes `job.json` in the Run Images folder, exactly `{"episode": "<folder name, e.g. 24 UNMADE>", "only": <number or 0>}`. Then it waits: every 2 minutes it checks whether `job.json` and `job running.json` are both gone and `job result.json` is newer than the job, reading the last lines of `last run.txt` in between to report progress. When done it returns `job result.json` as-is (made, skipped, credits, error) and the list of new files in the episode's `images` folder.
- If `job.json` is still there after 1 minute, the watcher isn't running: stop and tell the brain "Ask Sammy to double-click Image watcher.bat".
- Sammy may prefer to run `Run images.bat` himself and watch. Then the helper starts nothing and only reports when asked.
- If `last run.txt` ends with "Run Images needs your help", stop and report that line and the lines under it; Sammy sorts it out on his screen.
- Site details live in `sites.json`; `Learn the sites.bat` (Sammy's double-click, free) saves page photos to `learn/` when a site changes. Fixing `sites.json` is brain work.

### Prompt Checker (Desktop\Curve Studios\Tools\Prompt Checker)
Checks a scene's movement before a Seedance render, plays it as a playback page, and keeps the film ledger. No AI, no credits. Full details: `HOW-TO-USE.md` in that folder.
**Since Dec 14 2026 (Sammy):** every scene, once on the whole scene. The brain writes the camera and movement maps itself, with the clips, through `Tools/Episode Form`, and runs both checks printing only the problems (command in `Tools/TOOLS.md` section 10). Jobs A (translator), C (retell) and D (meaning judge) are RETIRED: never start them; a helper costs more to start than the maps cost to write. Only Job B (video reader) stays. The fresh eyes before a render are the two readers in the BUILD ORDER of Curve Studios `CLAUDE.md`, which also sets their level.
The old jobs, kept for reference. Four fresh helper jobs, each started new with no planning chat, each given ONE short brief from `Prompt Checker\briefs\` and nothing else (that keeps them cheap). Run them in this order and rerun only a step that failed:

- **Job A - Fresh translator (RETIRED Dec 14 2026).** Brief: `briefs\translator.md`. Inputs ONLY: the final Seedance prompt (`prompt.txt`), the pictures attached to it, the brief, the save path, and (for clip 2 onward) the earlier clip files in the same `checker` folder. Never the story, the planning chat or the skills.
  1. Translate literally into `<project>\checker\clipNN.json`. Anything the checker needs that the prompt does not say gets a neutral value plus an `unstated` note, including any he/she that could mean two people.
  2. Run `node film.mjs "<project>\checker"` from the Prompt Checker folder.
  3. Return the complete report, every line, plus the file paths.
- **Job C - Retell (RETIRED; Haiku 5.5, before the render, after Job A is clean).** Brief: `briefs\retell.md`. Inputs ONLY: `prompt.txt` and its pictures. Writes `clipNN-retell.md`: the story in 2-3 sentences, one plain line per shot in its own words, and everything that confused it.
- **Job D - Meaning judge (RETIRED; Sonnet 5.5, right after Job C).** First run `node intent.mjs "<scene folder>\scene.json" "<project>\checker\clipNN-intent.txt"`. Brief: `briefs\judge.md`. Inputs ONLY: the intent file, the retelling and `prompt.txt`. Writes `clipNN-meaning.md`: "MEANING: CLEAR", or each shot where Haiku understood something different from what we meant, with the prompt line and a clearer line that SHOWS the meaning.
- **Job B - Fresh video reader (Sonnet 5.5, after the render, only when a next clip continues from this one or something looks wrong).** Brief: `briefs\video-reader.md`.
  1. Run `node frames.mjs "<take.mp4>" "<scene folder>\scene.json" "<project>\checker\clipNN-frames"` (finds the real cuts and makes one picture strip per shot).
  2. Inputs ONLY: the strips and `shots.txt`, the character and place pictures, the names and ids from the clip file's `entities`, and the brief. Never the prompt, the plan or the chat.
  3. Fill the form for every shot ("can't tell" when unsure), save `clipNN-seen.json`, run `node film.mjs "<project>\checker"`, and return the "WHAT THE VIDEO REALLY SHOWS" part unchanged.
- **All jobs, never:** change the prompt, fix anything, copy a `-fixed.json` over the original, or summarise someone else's report. If a command prints an error, return it as-is; after two failures, stop and say so in plain words.
- **Keep it cheap:** each helper start costs about 80k tokens whatever the brief, so start as few as possible. A multi-clip episode gets ONE translator for all its clips, ONE Haiku retelling for all, ONE judge for all; never one helper per clip. Rerun only the failed step, for the failed clip. Start Jobs C and D as the read-only helper type (Explore): they return their text and the brain saves it.
- **Brain:** writes the prompt with the skills, runs `node status.mjs "<project>\checker"` (one line per clip: movement, gaps, meaning, video, then READY / NOT READY) and reads only that, opening a full report only for a line that is not clear. Fixes the prompt lines they point to, reruns only the failed step, and gives Sammy one line: "clear, ready to render" or "fixed n lines: ...". Sammy does not read the reports.
- After changing any Prompt Checker code, the brain (not the helper) runs `node run-tests.mjs`; every test must pass.

### Picture Desk (Desktop\Curve Studios\Tools\Picture Desk)
One script, `picture_desk.py`, for every picture edit: no AI, no credits. It never changes or deletes the original; it saves new files.
- Brain: decides the exact command and numbers (which page, the strip names, which panel to turn, the box to crop or cover). It looks at the result (a contact sheet) and judges it.
- Helper: runs it in the device shell, from that folder: `python3 picture_desk.py <command> "<picture>" ...`. It returns the printed "saved:" lines.
- Commands:
  - `strips <page> --names "A|B|C" [--turn 2=180]`: cut strips or 2x2 panels, add black bars to 16:9, save in `cut panels`
  - `panels <sheet> --rows R --cols C [--names ...]`: any grid, such as a face bank or prop page
  - `turn <pic> 180|90|270|flip|mirror`
  - `crop <pic> --box x,y,w,h --name NAME`
  - `pad <pic> --to 16:9`
  - `cover <pic> --box x,y,w,h [--text ...]`: paint over a small mistake
  - `trimlogo <pic>`
  - `contact <folder>`: one labelled page to check
  - `frame <video> --at SECONDS`
  - `info <pic or folder>`
- Sammy's own buttons: drag a page onto `Cut strips.bat`, or a folder onto `Contact sheet.bat`.

### Casting scripts (casting-director)
- Brain: decides the cast, the style, which face fits.
- Helper runs: `bank.py prompt / ingest / list`, `face_check.py` on pictures or videos; returns the output text.

### Repair and continuity scripts
- Helper runs: `analyze_clip.py <clip> <out_dir>` (shot-repair-director), `terminal_state_probe.py` and `build_source_locked_card.py` with the brain's exact settings (continuity-state-reference-director); returns the output paths and text.
- Brain: looks at the frames and decides.

### Recap tool (movie-recap-director)
- Helper: lists Movie clips / Sheets / Finished, runs fact searches and returns notes with links, runs the frame-tile command, follows `helper.log` and reports done/failed per clip.
- Brain: writes every line, take, hook, caption and `plan.json`.

### X and posting in the browser (x-reply-desk, post-desk, x-poster, movie-bank, generation-runner)
- Helper: opens pages, reads text, likes, reposts, types and sends the brain's exact words, uploads, fills forms, follows the browser rules in those skills.
- Brain: decides what to reply, writes every word, approves what goes out after Sammy says go.
- Never type passwords; never send anything Sammy hasn't approved.

## When the brain does it itself
- Thinking, writing, judging pictures and clips.
- A tool step the helper failed twice: the brain says so and does only that step.

## Report
The brain gives Sammy 1 to 4 plain lines: what was done, where the files are, anything that failed and why. No step-by-step story.