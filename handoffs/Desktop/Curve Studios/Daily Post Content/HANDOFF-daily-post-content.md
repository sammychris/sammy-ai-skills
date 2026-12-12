# START HERE (Dec 12 2026): THE QUIET COOK, where the last Claude stopped

Read this section first. Older notes are below it; where they disagree, this section wins.

## The goal right now
Sammy wants ONE clear, short way to write Seedance prompts, so that a fresh reader can catch a mistake before he pays for a video. EP06's video had wrong shots because of how I wrote the prompt, not because of Seedance (his two storyboards from the same prompt repeated the same faults).

## The shot form (being tested, not installed anywhere)
Every shot: CAMERA (where it is, which way it faces) / LEFT / CENTRE (if needed) / RIGHT / BACKGROUND / ACTION (one action + the spoken line). Outside shots with vehicles add TRAVEL (which way each one drives).
Reader's questions: 1 can the camera really see this from there? 2 is each thing in one place only? 3 do sides, lanes and travel match the shot before? 4 is there only one action?
Planned roles: blocking-director plans the shots, seedance-director writes them in this form, compile.py (the "pack builder") blocks empty parts, a fresh Opus at LOW effort with continuity-director reads the final text + pictures only.

## The test waiting for Sammy
- File: `THE QUIET COOK/Scenes/QC8/storyboard test.txt` (seven EP06 shots that failed before, in the new form). Pictures 01-07 in `THE QUIET COOK/Scenes/QC8/ready`.
- Read twice by fresh Opus readers; faults fixed. The last small fix (panel 5) was not read again.
- Sammy makes ONE storyboard image on Dreamina (Seedream 5.5, 16:9) and says when it is in Downloads.
- Then: check each panel against its own lines and tell him plainly pass or fail. A storyboard proves the picture, not the movement.
- If it passes AND he says yes: put the form in seedance-director and compile.py together, make compile.py require seedance-director and refuse empty parts, add the blind reader + a list of known Seedance mistakes to continuity-director, and use one position rule everywhere (inside each shot, never a global block). Back up first. If it fails: change the form first.

## What was found
- compile.py copies my shots word for word and drops positions, continuity and the scene lighting line. seedance-director was never run on any scene file.
- Approved short seedance-director of Oct 20 was never installed: `Tools/Scene Handoff Tool/backups/seedance-director-SKILL-simple-format-2026-10-20.md`.
- Prompt Checker and the 3D preview only test my plan, not the prompt text. The blind read tests the prompt.
- Sammy's older car scenes that worked: The Last Stop (prompts in `Documents/Codex/2026-08-01/i/work/the-last-stop/.film-pipeline/FILM_PIPELINE.sqlite`, table shot_packets) and `Videos/Old work/4 Dramas/Final The escape.mp4` (its prompt was not found; made from 13 takes of 15 s, about 6 shots each).

## Where each episode is (THE QUIET COOK, folder `THE QUIET COOK/`)
| Ep | Files | State |
|---|---|---|
| 01 | `Scenes/QC1/videos/QC_master_full_v2.mp4` (69 s) | Picture done, not released. Needs music, subtitles, captions. `Audio/SCORE PLAN.md` is timed to this cut |
| 02 The Driver | `Scenes/QC3/videos/QC3_take1_kitfix.mp4`, `Audio/EP02 audio.wav` | Done, not released |
| 03 | `Scenes/QC4/videos/EP03_master.mp4` (35 s), `Audio/EP03 subtitles.srt` | Done. The TV news banner has made-up words to cover in the edit |
| 04 The Sheriff | `Scenes/QC6/videos/QC6_take1.mp4`, `Audio/EP04 subtitles.srt` | Generated, kept |
| 05 The Box | `Scenes/QC7/videos/QC7_take1_timed_sound.mp4` | Done with its sound. Slow standoff at the start of the fight could be trimmed |
| 06 Highway | `Scenes/QC8/videos/QC8_take2.mp4` = base | SAMMY edits it himself. My mixed cut was deleted. After his edit write a new timed sound prompt. Take 2 line times: "They're still back there." 2.3-3.1; "Hold on." 12.6-14.0; "Green pickup. I have the plate." 27.7-29.6 |
| 07 The Motel | `Scenes/QC9/`; video in Downloads `dreamina-2026-12-11-6507-QC9...mp4` (4421 is the same) | Generated from a pack built the OLD way, with the grounded fight skill. Sammy: leave it. Not filed, not reviewed, no sound |
| 08-10 | pictures already made and cropped | Not built. Build one at a time |
Outlines: `SERIES - 30 episodes.md`. Characters, voices: `STORY.md`. Picture prompts: `BUILD.md`, `PICTURES.md`. Crew for EP07-EP11: RUNNER leads PIKE and CROW. City: New Orleans.

## Release and other jobs waiting
- Release steps: `Curve Studios/RELEASE-WORKFLOW.md`. THE QUIET COOK has NO end card.
- Music (after the picture): Sammy's idea is to add action-beat music like his TikTok narration videos if the plain version does not do well on X. Music is never asked for in Seedance or Seed Audio.
- Run Images cannot drive Dreamina (stuck on a hidden button), so Sammy makes pictures by hand.
- Longer goal (Sammy): a system fast enough for 8 videos a day, without mistakes.
- Lagos sitcoms (`LAGOS SITCOMS/`): Full Permission EP03 and Silent Partner EP02 are next there, later.
- Other style tests (THE TASTER, THE COIN and so on): paused, see the older notes.

## Out of date in the older notes below (ignore)
- "Sound first before every pack": now video first, then sound, since EP06.
- "Build EP06-EP10 as one batch": now one episode at a time.
- "Mage only": pictures are on Dreamina now, Seedream 5.5.
- `EP06_cut_v1.mp4` and its sound prompt: deleted.
- "Positions once at the top" of the prompt: may change if the new shot form passes.
- "Shot 13 rendered fine": wrong, the car faced the wrong way.

## More to know
- Whole conversation, words only: `CHAT LOG - Quiet Cook to Dec 12.md` beside this file. Search it, do not read it all.
- Claude checks: story sense check = fresh Sonnet; continuity = the main Claude; Prompt Checker (`Tools/Prompt Checker/HOW-TO-USE.md`, scene files qc6, qc8, qc9) = script run once.
- Skills: `C:/Users/SAMMY/sammy-ai-skills`; push only on his yes; he installs them himself in the Claude chat or Desktop app.
- Screens with news get their own shot; foot chases need 4-5+ angles with a real sprint (menus are in blocking-director).
- Sound: timed prompt written with sound-director on the finished clip; that version hit every punch in EP05.

## How Sammy wants to work (do not break these)
- Before building an episode, show a short list of the skills (including which fight or chase skill) and wait for his yes. Fights use cinematic-fight-director. Load every required skill fresh; skills_run lists only what really ran.
- Three checks every scene: story-sense-check by a fresh Sonnet, continuity-director + continuity-state-director, Prompt Checker once; plus the blind read of the final prompt.
- Never cut or mix his takes without showing the shot list and getting a yes. Never delete without telling him. Never change a skill or tool without his yes.
- Video first, sound after. No end card, no music in the prompts. Hale is a woman. Pictures on Seedream 5.5, never Hailuo.
- He uses voice typing: "Cadence / Sidens / students / silence director" = Seedance or seedance-director ("students" can also mean Claude); "diving scene" = driving scene; "drum / form / poem checker" = Prompt Checker; "Park" = pack builder.
- He is tired of repeated mistakes: short plain answers, check before saying something is right, own mistakes plainly.

---

# HANDOFF: Daily Post Content — style test  (creative)

**Last updated:** 2026-12-10 (evening)
**To continue:** upload this file to a new chat and say "continue from my handoff." The working-system handoff is `Curve Studios\HANDOFF-studio-system.md`.

## 1. Snapshot
Short standalone AI films for @sammychrise on X, made to find which LOOK makes AI read as a movie to his audience (followers were built on movie clips; AI posts get ~300–2,500 views). Each style gets two stories; each is made, posted, and compared by reach. Folder: `Desktop\Curve Studios\Daily Post Content\<STORY>\` (Characters, Places, Scenes\<ID>\scene.json → Scene Handoff Tool compile.py → ready pack → Run Scene). Everyday clips are 4:3; 16:9 only for the series.

## 2. Current state (read this first)
| Style | Story 1 | Story 2 |
|---|---|---|
| Bright retro fantasy | THE RETURN (images only) | THE RESCUE (images only) |
| Dark retro 80s fantasy | THE TASTER (images + Seed Audio prompt) | THE GIFT (images only) |
| Neon sci-fi | THE ARM (images only) | SOLD AS IS (images only) |
| 2D sitcom | SILENT PARTNER (SP1 made, Dreamina CPP) | FULL PERMISSION (made, posted) |
| Fight clips | WATCH THE HANDS, 3D MMA (images only) | PICK ME UP, 2D dark anime MMA (images only) |
| **Dark Seinen (new, Dec 7)** | to pick | to pick |

All image prompts: `Daily Post Content\IMAGE PROMPTS - all stories.md`. Existing stories keep their own styles (Sammy: do NOT convert them).

## 3. Next step
**THE TASTER (Dec 7 night):** audio made (30 s, `THE TASTER\Audio\`, split at 15.0 s into part 1 / part 2). Measured: lines at 1.2, 4.3, 6.9, 9.6, 15.3, 27.1 s; choke 18.3–19.8 s; 6 s silence 20.7–27.1 s; lute button 29–30 s. ~~split into 2 parts~~ (changed same night: Seedance 2.5 on Dreamina takes the full 30 s audio; Sammy wants ONE video, never split without asking). TAS1 = the whole scene: 15 shots, 30 s, 4:3, full audio as @Audio1, ready pack `Scenes\TAS1\ready`. TAS2 folder and the two part audios are unused leftovers. Characters: QUEEN, TASTER (cast.json); look in movie.json/STYLE.md (late-80s real-film, candle-gold vs blue shadow).
**Dec 9: TAS1 done (learning test only, not regenerated). Dark Seinen started with THE QUIET COOK:** story developed through story-director → sense check (PASS, appeal 9/10) → world → personality cards (dial REAL). File: `THE QUIET COOK\STORY.md` (~60 s, 10 beats, Ben/Ruth/Vance/Kit).
**Story approved; two clips decided (Dec 9):** QC1 = beats 1–5 (~30 s, ends on Vance grabbing Ruth), QC2 = beats 6–10 (~28 s, opens on Ben's face going cold).
**Immediate next action:** Sammy generates ONE Seed Audio for the whole story (~60 s, prompt in `THE QUIET COOK\SOUND.md`). Claude measures it, builds the scene whole (film-router chain), and only then cuts the audio and the prompt into QC1/QC2 for the video, then the full check chain.
~~Old: Sammy generates TAS1 (30 s) → Claude reviews it.~~ Then: pitch Dark Seinen story options borrowed from proven movies (Sammy's rule, Dec 7: borrow strong existing stories so time isn't wasted on weak ones), each 45 s to about 1:15, in the BROTHERS Megalobox look. Sammy picks two.
Then:
1. Develop the two picked stories with story-director → story-sense-check-director → story-world-director; personality cards with character-performance-director.
2. Character sheets and places with the BROTHERS style block (Anthology\07 BROTHERS\BUILD.md).
3. Scenes through the full film-router chain (blocking + lens together, character-performance-director) and compile.py.
4. Make and post the remaining styles' stories; compare reach.

## ▶ RESUME HERE (THE QUIET COOK, Dec 10, evening)
**LATEST (Dec 10 evening) — start here:**
- **Series plan (Sammy):** X = the workshop, every series posted there; each other platform gets its own series (Quiet Cook → Instagram, Full Permission → Facebook/TikTok test). Build ahead, post one a day. Each Quiet Cook episode must stand alone (stand-alone opening + caption line per episode in the series file).
- **Series files:** `THE QUIET COOK\SERIES - 30 episodes.md` (30 outlines, 2 fresh-Opus checks done, all fixes in; ends: Ruth kills the Deacon, ep 30 new diner under witness protection; "On film" note: the DRIVER has a swallow tattoo on his right hand from EP02 take 1). `LAGOS SITCOMS\` holds FULL PERMISSION + SILENT PARTNER, each with `SERIES - 30 episodes.md` (fresh-Opus checked, fixed).
- **EP01 DONE:** `THE QUIET COOK\Scenes\QC1\videos\QC_master_full_v2.mp4` (69.0 s, original quality, no music/subs/end card) = cold open (QC2 Ben "Close your eyes" → swing, 0–5.27) → cigarette insert (QC1-OPEN 0–1.96) → old standing wide (3.75 s) → boots (QC1-OPEN 1.97–3.67) → rest of the old master. Cut on exact frame numbers (old master frames 316 / 541). Old `QC_master_full.mp4` kept; Clip Desk's low-quality `QC_master.mp4` + its reports still in the folder (Sammy never answered whether to delete; Clip Desk quality bug to fix in his VS Code session).
- **EP02 DONE ("The Driver", Scenes\QC3):** keeper = `Scenes\QC3\videos\QC3_take1_kitfix.mp4` (take 1 with the body on the floor recoloured from Ben-white to Kit's brown coat + jeans, 1.9–3.7 s; original `QC3_take1.mp4` kept). Sound made FIRST: Seed Audio take B, trimmed 2.5 s → `Audio\EP02 audio.wav` (prompt in `Audio\EP02 SOUND.md`); shots retimed to it; Run Scene uploaded it. Known: driver shows Ben's tattoo (Sammy kept take 1), gear insert long, car-away short.
- **Personality cards + voice tags:** `THE QUIET COOK\STORY.md` — each card now has a word-for-word Seed Audio voice tag; new DRIVER card. One personality action per shot (Sammy confirmed: one, not two).
- **Voices:** cloning paused (Sammy: wait until a series goes viral). Rough samples in `Audio\Voices\` (Ben, Vance; Ruth has no spoken lines). Demucs 4.1 installed (pip); its model download kept dropping, never finished.
- **EP03 (Dec 10 night):** Sammy: build EP03-EP05 before any music. Audio DONE: `THE QUIET COOK\Audio\EP03 audio.wav` (+ .mp3, `EP03 subtitles.srt`), 35 s; measured with Whisper word times (anchor 0-4.6, "He's alive." 11.0-12.0, silence 12.1-14.1, "Cash first" 17.8, "Where" 19.6, county line 20.4-22.8, "Ben" 23.4-24.1, "I know his name" 25.0-26.0, knocks 26.9/27.2, car away 30.2-34.4). Scene built: `Scenes\QC4\scene.json` (17 shots). MARLOW card + voice tag in STORY.md; MARLOW + GYM MAN added to cast.json. Pictures DONE and cropped (MARLOW - 1, DUNN - 1 = the gym man, THE GYM, THE UNDERPASS). SPLIT into 2 clips (Seedance max ~30 s): QC4 = gym 0-14 s (`Audio\EP03 audio part 1 gym.wav`), QC5 = underpass 14-35 s (`...part 2 underpass.wav`); whole 35 s plan kept as `Scenes\QC4\scene - EP03 whole 35s.json`. Both packs compile PASS. Prompt Checker on the gym action: no RED. Fresh-Sonnet sense check: FIX 7/10, fixes 1/2/6 applied (news anchor on phone, freeze on face + tattoo, driver's face before the car leaves). NEXT: Sammy runs QC4 (Run scene picks the newest pack), saves `Scenes\QC4\videos\QC4_take1.mp4`; then Claude recompiles QC5 so it is newest, Sammy runs it → `Scenes\QC5\videos\QC5_take1.mp4`; then join. Phone-clip ref = `Scenes\QC4\EP02 phone clip.png` (QC3 frame 3.3 s). Driver's right hand kept out of frame. News screen (Sammy, Dec 10): take 1's propped phone made no sense to Sammy -> part 1 rewritten: an old TV on the gym wall plays the news, MARLOW pauses it with a remote from the bench, holds his wrist beside the frozen tattoo. Recompiled QC4 (PASS). If Seedance's TV picture is poor, lay the real EP02 footage (QC3_take1_kitfix 0-3.4 s) over the TV screen in the edit. Sammy: part 1 is NOT regenerated (keeps the take he has); next: part 2 (QC5). Rule for later: a screen gets its own shot (memory screen-gets-own-shot).
**EP03 JOINED (Dec 10 night):** takes in place: QC4_take1 (phone, rejected), QC4_take2 (TV, approved), QC5_take1 (approved). Master = `Scenes/QC4/videos/EP03_master.mp4` (35.18 s, stream-copy join, original takes, clean cut at 14.08). Known: TV news banner has made-up text (blur/cover at edit stage); Marlow jumps from inside the ring to outside at ~8 s (accepted). NEXT: EP04 sound prompt.
**EP04 (Dec 11):** audio `THE QUIET COOK/Audio/EP04 audio.wav` (30.0 s; lines: Hale 1.3-3.4, Ben 4.5-5.3, Hale 6.3-7.0 + 8.3-9.4, silence 9.5-13.4, creak/run 13.5-14.2, bell ~14.6, chase 15-20, scuffle 20.4-22.3, crack ~22.2, phone voice 23.1-24.7, "Confirmed." 25.9-26.4, bell ~27.9). HALE (woman, card + voice in STORY.md) + STRANGER sheet cropped (HALE - 1, STRANGER - 1; cast.json). ONE clip QC6 (30 s fits, inside + lot), 18 shots, compile PASS, 7.5k chars. Sense check FIX 7/10, fixes 1-6 applied (wider hook, cuff glance, keys fumble, Hale hand on holster, live-call dot, Ben looks at his hand), Prompt Checker run (Tools/Prompt Checker/scenes/qc6-sheriff.json, no RED) + continuity fixes (phone in LEFT hand, hat picked up, camera in front of the stranger), recompiled PASS 7.9k. Rule (Sammy Dec 11): sense check + continuity-director + continuity-state-director + Prompt Checker once are mandatory on EVERY scene (memory three-checks-every-scene). NEXT: Sammy runs QC6 -> `Scenes/QC6/videos/QC6_take1.mp4`.
- **NEXT:** (0) EP03-05 first. (1) release EP01 + EP02: music in MiniMax (score plan `Audio\SCORE PLAN.md` already retimed to the v2 cut), subtitles, captions, X post; THE QUIET COOK posts with NO end card (Sammy, Dec 10). (2) EP03 sound-first: sound-director prompt → Sammy makes audio → measure → scene.json → compile. Driver must keep the hand tattoo. (3) Lagos sitcoms: Full Permission EP03, Silent Partner EP02.
- **New rules today (CLAUDE.md, skills, memory):** sound comes first, before every video pack (Sammy, Dec 10); no music in Seedance/Seed Audio (MiniMax later); suspense opener, never people just standing (blocking-director pt 7, character-performance "threat's entrance", compile.py WARN); one sheet per scene for new people + props or words only (character-designer, memory); fresh reader runs story-sense-check (Opus = whole series, Sonnet = each scene, before continuity); compile.py unlocked/edited/relocked (backup in `Scene Handoff Tool\backups\`). Skills to push to GitHub (other Claude): character-performance-director, film-router, blocking-director, continuity-director, staging-director, tool-runner, curve-studios-workflow, story-sense-check-director, character-designer; compile.py changed too.

**NEWER (Dec 10, morning):** QC1 DONE: `Scenes\QC1\videos\QC1_take2.mp4` is the keeper (Sammy: better than take 1 "by a mile"; ending smile + dark eyes approved; door shot with no Ben is correct staging). Take 1 kept as `QC1_take1.mp4`. Take 2 = the SHORT prompt (6,800 chars, `Scenes\QC1\scene.json`; the long take-1 file is `scene - take1 long.json`). Only open nit: the outside opening runs ~3.7 s, trim it in the cut. NEXT: QC2 (shots 15-28 of `PLAN QC1-2.md` section 6, read only that section) as ONE short scene.json, STAGE + LAST FRAME taken from QC1_take2 (extract.py), audio `Audio\QC2 audio.mp3`. QC2 has the action (pot swing, gunshots, walk back): run the Prompt Checker ONCE on QC1+QC2 together (`checker\clip01.json` = QC1 take 2 short version, add clip02.json). NEW WAY OF WORKING (Dec 10, saved in CLAUDE.md, skills in `C:\Users\SAMMY\sammy-ai-skills`, tools): skills once per scene; no plan file for one scene (scene.json is the plan); plans only for series stretches, one compact page; short prompts (positions once, camera + 1-2 sentences per shot, name everyone in frame); one personality action per shot; Prompt Checker only for action scenes, once per whole scene, no stage lines; Haiku retell + Sonnet judge retired. Run Scene now uploads the audio itself (untested on Dreamina). Skills changed locally (not yet on claude.ai or GitHub): film-router, character-performance-director, blocking-director, continuity-director, staging-director, tool-runner, curve-studios-workflow.
**OLDER (Dec 9, late night):** Sammy: run every skill on the WHOLE 60 s first, cut after. Done: `THE QUIET COOK\PLAN QC1-2.md` = pass 1 with all 13 skills (scene, style, staging, fight, dialogue, blocking, lens, performance, tempo, vfx, continuity, continuity-state, sense check). 29 shots (QC1 1a–14, QC2 15–28), cut at 30.0 s. SRT for this story = `Downloads\subtitles (3).srt` (right words, wrong times; `(2)` is THE TASTER). Audio re-measured (pitch check): "Ruth." 29.2, "Ruth..." 50.8. Fixes vs the old QC1: shot 1 split (house rule one space per shot), pot moved in front of Ben (right-hook geometry), camera positions in world terms (the old checker run had 13 REDs from left/right flips), Ben's walk back added (no teleport), 7 rushed shots re-cut. Open: Sammy approves the plan; picture-count limit on Dreamina (QC1 10, QC2 12). Next: pass 2 for QC1 (PASS.md, rewrite `Scenes\QC1\scene.json` from section 6, compile.py, check chain) → Sammy renders. The old `Scenes\QC1` build is superseded, not deleted.
**OLDER (21:31):** audio take 3 measured and cut at the shot break into `THE QUIET COOK\Audio\QC1 audio.mp3` (0–30 s) and `QC2 audio.mp3` (30–60 s), nothing trimmed. Whole scene planned: `THE QUIET COOK\SCENE PLAN.md` (timings, stage, props, QC2 draft). QC1 = `Scenes\QC1\scene.json`, 14 shots, with stage lines + the meaning-judge fixes already in. ONLY step left: run compile.py on QC1 once more (last rebuild timed out on the PC link; it can take over a minute), confirm PASS, then Sammy renders QC1. Then QC2 is compiled from the QC2 draft with STAGE + LAST FRAME.
**Folder:** `Desktop\Curve Studios\Daily Post Content\THE QUIET COOK\`
- `STORY.md`: the story (10 beats, ~60 s), sense check, world, personality cards (dial REAL), the cut point.
- `PICTURES.md`: all picture prompts (BROTHERS / Megalobox look). All pictures DONE.
- `SOUND.md`: the sound plan + ONE Seed Audio prompt for the whole ~60 s (no music: voices, effects, rain only).
- `Characters\`: BEN - 1 (long sleeves, the one to use), RUTH - 1, VANCE - 1, KIT - 1, BEN'S / RUTH'S / VANCE'S / KIT'S THINGS - 1 (+ `BEN - old short sleeves.jpg`, not used).
- `Places\`: THE DINER INSIDE.jpg (3 views of one room, names in grey bands above, used as ONE reference), THE DINER OUTSIDE.jpg (opening shot), the clean page `WORLD 1 - LOCATION PAGE THE DINER - 1.jpg` (+ the old one with labels, not used).

**Where we stopped:** Audio DONE (Dec 9, 20:50): 3 Seed Audio takes (60 s each, no music) moved from Downloads to `THE QUIET COOK\Audio\` as `QUIET COOK audio - take 1/2/3 - <id>.mp3`. **Sammy picked take 3** (`QUIET COOK audio - take 3 - 2901.mp3`). Takes 1 and 2 kept, not used. Next: measure take 3, then build the scene whole.

**Next, in order:**
1. Move the audio takes from Downloads into `THE QUIET COOK\Audio\` (move, not copy); compare; keep the best (no-music version is the plan). If Seed Audio stopped at 30 s, discuss with Sammy how to keep it one sequence.
2. Measure the audio (each line, hit, silence) and check the story intention is met (STORY.md).
3. Build the scene WHOLE through the film-router chain: scene → style (BROTHERS style block, `Anthology\07 BROTHERS\BUILD.md`, rewrite the scene lines for the diner) → staging (from THE DINER INSIDE picture: door left, till right, Ruth at the till, Vance on the stool beside her, Kit by the door, Ben behind the counter) → character-performance-director (acting per shot) → blocking + lens together → continuity → Scene Handoff Tool compile.py (simple format, 4:3), timed to the audio.
4. Only then cut into two clips: QC1 = beats 1–5 (ends on Vance grabbing Ruth), QC2 = beats 6–10 (opens on a new close-up of Ben's face going cold; carries a STAGE picture + QC1 last frame as reference only). Cut the audio at the same point.
5. Full check chain (Prompt Checker handoff, `Tools\Prompt Checker\HANDOFF.md`): lint.py, fresh translator, retell + judge, status.mjs → give Sammy a one-line READY / NOT READY.
6. Music later in MiniMax (score-director): radio tune + dark low cello / sparse piano, silent during the violence, soft return after, rain only on Ruth's last face.

**Folder access the new session needs:** `Curve Studios\Daily Post Content`, `Curve Studios\Tools` (Scene Handoff Tool + Prompt Checker), `Curve Studios\Anthology\07 BROTHERS`, and `Downloads`.
**Open ideas (after this film):** a music skill / score-director extension for short instrument pieces in MiniMax that fit a clip.

## 4. Done — don't redo
- [x] FULL PERMISSION made and posted (Seed Audio entry); SILENT PARTNER SP1 made.
- [x] BEHAVIOUR TEST (Mama Titi): B (persona + behaviour + handheld) won.
- [x] THE BOXES made and posted (Dec 5).
- [x] THE NOTEBOOK / Keepsake ad finished, posted, submitted to the Pitch-Off (Dec 6–7).
- [x] LAST FRY TEST (Dec 7): A (old skills) vs B (character-performance-director). **B won** (A "too boring"). B2 (15 s, 9 shots, fixes below) made and posted. Files: `LAST FRY TEST\A old skills\`, `LAST FRY TEST\B new skill\` (Scenes FRY1, FRY2; videos FRY A, FRY B, FRY B2).

## 5. Decisions (and why)
- **Dark Seinen is its own style with new stories:** Sammy, Dec 7. Look = exactly the BROTHERS image style (Megalobox: rough ink lines, hard cel shadows, grainy film texture, dusty desaturated colours, realistic adult anatomy).
- **Borrow proven movie stories for Dark Seinen:** a strong known story shape, retold with our own characters and world; length 45 s to ~1:15 as the story needs.
- **character-performance-director replaces real-moment-director + emotion-director:** it won the LAST FRY test; designed personality + bold acting fixed the "empty" characters.
- **Don't download other people's AI clips from TikTok:** aggregator risk; build his own.

## 6. Tried and didn't work
- Splitting THE TASTER into two 15 s parts because of a Seedance 2.0 API limit read online: wrong for Dreamina Seedance 2.5 (30 s with audio works). Check his own past clips and ask before splitting.
- LAST FRY A and B: payoff action and reaction in one wide shot → weak ending. Fix: insert of the action, then the reaction in its own close-up, held.
- B: the basket came out full because the place picture showed it full. Fix: state "empty except one last fry" plainly in the shot.
- QC1 take 1: 12,900-char prompt (skill notes + stage lines in every shot) → Ben vanished from "two-shot" frames. Short prompt (6,800) fixed it.
- 75,000-char plan file for one scene: burned credits; now no plan file for one scene.
- EP01 first opening = two men standing in the rain: "one of the weakest". Fix: open on the threat's detail (cigarette, boots).
- EP02: the word "tattoo" in the driver's phone shots put the tattoo on the driver's hand. Next time: "BEN's swallow tattoo", "the DRIVER's hands are bare".
- EP02: the body on the floor came out in Ben's white clothes. Next time name the body's clothes (brown coat, jeans) in the prompt.
- Master joins by time: stray frames (old master's timestamps are off by ~3 frames). Cut by frame number.
- B: Ray looked back at Dev during the steal. Fix: positions say the window is directly behind Ray's seat, and each shot says he stays turned away.

## 7. Formats, templates and prompts
- Captions: x-post-writer → x-virality-director → x-post-gate. Short hook, line breaks.
- BROTHERS style block: `Anthology\07 BROTHERS\BUILD.md` (use it word for word for Dark Seinen).

## 8. Idea bank
- Dark Seinen (picked Dec 7): **THE COIN** (from No Country for Old Men, gas-station coin toss, ~1 min) and **THE QUIET COOK** (from A History of Violence, diner, ~1 min). Not picked: Go Down in the Third (Pulp Fiction), The Hustle (The Hustler).

## 9. Clips and assets
See section 2 and each story folder.

## 10. Results
None recorded yet in this file.

## 11. Open questions
- "I don't know if I have to download the AI clips from TikTok" (answered: no).

## 12. Session log (append only, newest at bottom)
- **2026-12-07:** File created from the Daily Post Content notes in the studio-system handoff. LAST FRY test done (B won, B2 posted). Dark Seinen added as the sixth style; stories to be borrowed from proven movies.
- **2026-12-07 (night):** Dark Seinen picks: THE COIN (No Country gas station) + THE QUIET COOK (A History of Violence diner). THE TASTER audio made (no timer); TAS1 built and compiled; TAS2 drafted. sound-director updated (no timer when audio leads, timed when video leads) and pushed.
- **2026-12-09:** THE QUIET COOK story built (STORY.md): ritual + tattoo planted, Vance grabs Ruth first, climax is Ben's choice ("Ruth. Close your eyes."), ends on Ruth stepping back. Waiting on Sammy: approve, and 2 clips vs 30 s.
- **2026-12-09:** Sammy: break into two clips, keep the whole story. QC1 beats 1–5, QC2 beats 6–10.
- **2026-12-09:** Picture prompts written (PICTURES.md) in the BROTHERS Megalobox look. Order agreed: pictures → sound (whole 60 s) → scene built whole, cut in two only at the final prompts.
- **2026-12-09:** Lighting image removed (Sammy): the diner page already carries the night lamp light; no separate lighting picture.
- **2026-12-09:** 9 QUIET COOK pictures made, moved from Downloads to `THE QUIET COOK\Characters` and `\Places`. Ruth, Vance, Kit, all 4 things sheets: good. Ben: sleeves came out short/rolled (story needs long sleeves hiding the tattoo) → re-run with BEN - 1 as reference. Diner page: Sammy keeps it (16:9, the high view is fine); only the painted-in panel labels must go (code paint-out left smudges, so an AI edit 'WORLD 1 FIX' with the page as reference). Then the page is split into TWO pictures: DINER INSIDE (top 3 panels together, read like a sheet of one room) and DINER OUTSIDE (bottom panel); names go in a grey band above each panel, outside the art, like a storyboard (test whether Seedance ignores it).
- **2026-12-09:** Ben re-run with long sleeves: good (now `BEN - 1.jpg`; old one kept as `BEN - old short sleeves.jpg`). Diner labels removed by AI edit: clean (now `WORLD 1 - LOCATION PAGE THE DINER - 1.jpg`; old kept as `... - old with labels.jpg`). Split into `Places\THE DINER INSIDE.jpg` (3 views, names in grey bands above) and `Places\THE DINER OUTSIDE.jpg`. Pictures stage finished.
- **2026-12-09:** Sound plan done (SOUND.md): one plan for 60 s, no score (only the radio in the world; it never comes back after Ben turns cold), drone → pulse → riser cut on Ruth's gasp (end clip 1) → silence → pot smash + 2 shots (one sub) → ringing → rain only. Two Seed Audio prompts, no timestamps (audio leads).
- **2026-12-09:** Corrected (Sammy): the sound is ONE audio for the whole story, cut only when the video is made. One 60 s Seed Audio prompt now; a dark score added (low cello + sparse piano from when the men arrive, silent for the violence, a soft piano/cello return in the aftermath, rain only on the last face).
- **2026-12-09:** Music taken out of Seed Audio (Sammy: its music is weak). Seed Audio = voices, effects, rain only; music (radio tune + dark score) made separately in MiniMax later. Idea noted: extend score-director for short instrument pieces that fit a clip (after this film).
- **2026-12-09 (20:35):** Session ended at 97% usage; everything packaged in RESUME HERE for the other Claude account. No skills or tools were changed this session.
- **2026-12-09 (20:50):** Continued on account 1. Memory from account 2 imported. 3 audio takes moved from Downloads into `THE QUIET COOK\Audio\`; Sammy picked take 3 (strongest, no music, as planned: music later in MiniMax).
- **2026-12-09 (21:45):** Take 3 measured (all timings in `THE QUIET COOK\SCENE PLAN.md`). Whole scene built through the film chain (STYLE.md, cast.json, objects.json, SCENE PLAN.md with the QC2 draft). Problem found: the story cut (28.2 s) leaves 31.8 s for QC2, over Seedance's 30 s. Asked Sammy: A) cut at 28.2 + trim 1.8 s of rain at the end (recommended) or B) cut at 30.0. QC1 built on A and compiled: PASS (`Scenes\QC1\ready`, 13 shots, `Audio\QC1 audio.mp3`). Next: Sammy's A/B, then the check chain (Jobs A, C, D) on QC1 → READY line → Sammy renders QC1 → QC2 compiled with STAGE + LAST FRAME.
- **2026-12-09 (21:15):** Sammy: no trimming; cut where a shot ends. QC1 = 0–30.0 s (14 shots, ends on Ben's cold face, "Ruth."), compiled PASS. QC2 = 30.0–60.0 s, opens on a new shot, "Close your eyes." Audio cut into `Audio\QC1 audio.mp3` and `Audio\QC2 audio.mp3`. Seedance takes all 9 pictures. Next: check chain on QC1.
- **2026-12-09 (21:25):** Stopped by Sammy: building one prompt took 20-30 min (9 full skills loaded, audio measured by hand, 3 helper checks, compile timeouts). He is considering abandoning this approach. State left: QC1 scene.json has stage lines + judge fixes (last compile not finished; ready pack may be incomplete). Ideas offered, not built: one short scene checklist instead of loading every skill, a PC audio-measure script, drop the helper checks, fix compile speed.
- **2026-12-10:** Reviewed QC1 take 1; found why it failed (prompt 12,900 chars: skill notes + per-shot stage lines; 75,000-char plan burned credits). Rewrote QC1 short (6,800), Prompt Checker 1 real catch (Vance's reach), rendered take 2: approved. New way of working saved to CLAUDE.md, 7 skills (local), Prompt Checker guide, TOOLS.md; Run Scene + extension fixed to upload the pack audio.
- **2026-12-10 (evening):** QC2 rendered and approved; cold-open master built, then v2 with the cigarette/boots opening. 30-episode series written for THE QUIET COOK, FULL PERMISSION, SILENT PARTNER (fresh-Opus checks). EP02 built sound-first, rendered, take 1 kept with the body recoloured. Voice tags added to the personality cards; voice cloning paused. Next: release EP01+EP02, then EP03 sound-first.

**EP05 'The Box' (Dec 11):** sound plan + Seed Omni Audio prompt in `THE QUIET COOK/Audio/EP05 SOUND.md` (30 s, one clip, one place: the house; lines: Ruth 'Ben... who is this man?', Ben 'Turn off the light.', zip-tie man 'Easy. He wants you back. Alive.', Ruth 'Ben... who are you?'). Pictures in PICTURES.md: Characters/MEN AND BOX - 1.jpg, Places/THE HOUSE.jpg. NEXT: Sammy makes audio + 2 pictures; then measure, build QC7, three checks (sense, continuity, Prompt Checker), compile. Use the new blocking-director menus (screen/chase).
**EP05 scene BUILT before audio (Dec 11, Sammy's new order: scene → audio → timing → video):** `Scenes/QC7/scene.json`, 19 shots, times 'TBD'. Three checks done: sense FIX 7/10 (pistol laid down and left by Ben, list grab motivated, Ruth's first line now just 'Ben?', syringe knocked by Ben, Ruth flinches), continuity ledger, Prompt Checker (fridge moved beside the back door; PICTURES.md updated). Sound prompt updated to match. Batch plan: EP05-08 built one at a time; pictures for all four made in one Run Images run (Mage ~205 credits = 4 sheets, places on Hailuo at 4). NEXT: build EP06 'Highway'.
**Run Images for THE QUIET COOK (Dec 11):** run.js now reads `THE QUIET COOK/BUILD.md` (sites.json "projects"; backup `run before other projects.js`; pushed to sammy-tools 1d3bcb8). EP05 boxes: MEN AND BOX sheet (Mage, 4K) + THE HOUSE page (Hailuo). Pictures land in `THE QUIET COOK/images/`; Claude moves/crops them.
**EP05 pictures made by Run Images (Dec 11, 46 credits):** Characters/MEN AND BOX - 1 (+ ZIP-TIE MAN, RUNNER, BOX AND PROPS crops), Places/THE HOUSE (+ THE BEDROOM, BEDROOM 2 wardrobe wall, BEDROOM 3, THE KITCHEN; page came as 2x2 grid, cropped by hand). **EP06 drafted** (QC8, 17 shots, sound plan, BUILD.md boxes: truck+black car sheet, highway+bridge page); shoebox fix applied; story check running.

**EP05 GENERATED (Dec 11):** `THE QUIET COOK/Scenes/QC7/videos/QC7_take1.mp4` (30 s, video first, all beats land; zip-tie man renamed BRACK). Timed Seed Omni Audio prompt (video mode, one sound per real hit) at the end of `Audio/EP05 SOUND.md`; Sammy makes it on the muted clip. **NEXT: build EP06-EP10 as one batch, by the brain (no agents)**: each scene complete (skills + three checks: fresh Sonnet sense check, continuity, Prompt Checker once), all new pictures as boxes in `THE QUIET COOK/BUILD.md` (Mage only, stacked-strip place pages, combined sheets), then Run Images once for all. EP06 draft in QC8 was written by a helper: review/rebuild it. Fight/chase episodes = video first, then timed sound.

- Dec 11: EP05 SOUND chosen = timed version (Seed Omni Audio on the finished clip). Filed as Scenes/QC7/videos/QC7_take1_timed_sound.mp4, audio as Audio/EP05 audio.wav. Fight hits land within 0.3 s of the real actions.

- Dec 11: EP06-EP10 picture prompts written in THE QUIET COOK/BUILD.md (7 boxes: vehicles, JUNE+CAR MAN, crew PIKE+CROW+props, highway/bridge, motel, gas station, farm). Made on Dreamina 3K (Mage out of credits); Run Images cannot drive Dreamina yet. Crew = RUNNER leads PIKE and CROW, EP07-EP11. NEXT: Sammy makes the 7 pictures; then PLAN EP06-10 (whole stretch, skills once) before scenes.

- Dec 11: EP06-EP10 pictures made by hand on Dreamina 3K, filed: sheets in Characters (VEHICLES EP06-10, JUNE AND CAR MAN, CREW AND PROPS) cropped to BEN'S TRUCK, BLACK CAR, CREW TRUCK, HALE'S CRUISER, JUNE, CAR MAN, PIKE, CROW, RIFLE, LAMP, HALE'S FILE; pages in Places (WORLD 6-9) cut to 16 strips. Originals in images/. Run Images Dreamina run got stuck on a hidden button (not fixed). NEXT: PLAN EP06-10.

- Dec 11: EP06 built (Scenes/QC8, 18 shots, 30 s, video first; three checks done; compile PASS). movie.json look trimmed: diner world/lighting/Vance framing removed (each scene sets its own lighting); old copy in THE QUIET COOK/old/. NEXT: Sammy generates EP06, then Claude writes the timed sound prompt with sound-director from the clip.

- Dec 11: EP06 take 1 failed outside (cars flipped direction; Seedance cannot hold 2-vehicle geography across many cuts). EP06 rebuilt as an inside-the-truck chase: 15 shots, 3 outside shots all from the near roadside (scene - take1 version.json kept). New: Scenes/QC8/EP06 3D preview.html (blocks + map, no download) found 2 plan faults (bridge shot hid the truck; Ruth-window shot looked the wrong way), fixed. NEXT: Sammy watches the preview; then start pictures for the 3 outside shots, 5 s tests, compile.

- Dec 11: EP06 take 2 (rebuilt plan) good except shot 4 (camera in the middle of the road). EP06_cut_v1.mp4 (32.3 s, 60 fps, no sound) = take2 0-5.37 + take1 7.66-11.16 (pass + chase) + take2 8.08-19.82 + take1 19.73-21.2 (sparks) + take2 19.82-30.02. Timed sound prompt in Audio/EP06 SOUND.md (USE THIS ONE). NEXT: Sammy makes the sound in Dreamina on the cut; after approval rename to EP06_master.mp4.

- Dec 11: Sammy REJECTED EP06_cut_v1 (built without his OK; take 1 is garbage except one shot; the bad side shot was not removed). Take 2 is the base. Never cut or mix takes without showing Sammy the shot list and getting his yes first.

- Dec 11: EP07 "The Motel" built (Scenes/QC9, 18 shots, 30 s, PASS): scene-director approved by Sammy, dialogue + mma + full chain, fresh Sonnet FIX 8/10 applied, continuity + Prompt Checker (qc9-motel.json) all clear. Ready for Run scene. City named: New Orleans (EP16).

- Dec 12: BLIND READ TEST on the EP06 prompt (reader sees only prompt.txt + pictures, describes camera / behind / faces / second reading per shot). Known faults in take 2: shot 1 (headlights ahead through the windscreen), shot 7 (road ahead seen in Ben side window; this is the "side view shows the middle of the road" Sammy meant, NOT shot 4), shot 15 (cracked windscreen drawn behind CARMAN). Opus flagged all 3 as "two parts cannot both show" (also 5 and 13, which rendered fine); Sonnet rated shot 1 LOW, 7 vague, 15 caught. Neither predicted the headlights would land in front. Both missed the extra cars in shots 4 and 9. Wording: "from the dashboard looking back at" flipped twice; "from the dashboard facing them: RUTH at frame-left, BEN at frame-right" (shot 6) rendered right in the same clip. Method not yet a rule: waiting for Sammy.

- Dec 12: BLIND READ TEST round 2 (fresh Opus + continuity-director, EP06 prompt, verdict PASS / UNCLEAR / CONTRADICTION + smallest fix). Low effort and normal effort gave the same 3 contradictions (1, 7, 13), both real in take 2. CORRECTION: shot 13 did NOT render fine: the black car faces the camera, pointing back the way it came, while the truck drives away. Shot 15 = UNCLEAR in both, right reason. Not predicted by anyone: headlights in front (1), extra cars (4, 9). Recommended: Opus LOW + continuity-director, last step, on the final prompt. Waiting for Sammy to make it a rule.

- Dec 12: STORYBOARD TEST by Sammy (EP06 prompt pasted into Dreamina image, 2 different boards in Downloads). Same faults as video take 2 from the same words: shot 3 headlight glare in front/side window instead of behind (3 of 3), shot 7 road/bridge in Ben side window (3 of 3), shot 9 a third vehicle (3 of 3; the line gives the black car two positions), shot 13 black car front faces us (3 of 3), shot 15 cracked glass behind CARMAN (2 of 3). Shot 1 was drawn RIGHT in both boards, wrong in both video takes. So the prompt is the cause. Writing rule found: one shot = one picture the camera can really see; name camera facing, sides and which glass; one position per thing; no facts outside the frame. Proposed: make a storyboard from the final prompt before paying for the video. Six rewritten shots given to Sammy to test. EP07 video is already in Downloads (not filed or reviewed).

- Dec 12 ROOT CAUSE: compile.py "simple" format (simple_prompt, line ~602) leaves out positions, core_continuity, the scene lighting line and the scene negatives ON PURPOSE (Oct 2026 decision), but the Dec 10 rule says positions once at the top. So QC6-QC9 prompt.txt never contained them, while the checks read scene.json. seedance-director was not run on QC6-QC9 (its backward check reads only the final payload). Not fixed yet: waiting for Sammy.

- Dec 12 HISTORY: seedance-director on the account and GitHub is the OLD long version (identical to Tools/Scene Handoff Tool/backups/seedance-director-SKILL-before-simple-format-2026-10-19.md). The Oct 20 simple-format version (approved after WRONGWHERE EP06A) exists only in that backups folder; only compile.py got the change. compile.py BASE_SKILLS does not require seedance-director; none of 142 scene files is stamped with it. Three rules disagree on positions: current skill = block at top; Oct 20 = only inside the shot; Dec 10 = once at top; tool = none. CORRECTION to the root cause note: do NOT just put the blocks back (Oct: global states leaked onto other people). Evidence so far favours camera facing + frame sides inside each shot (EP06 shot 6 rendered right). Plan: storyboard test of the 7 rewritten EP06 shots FIRST, then change skill + tool together.

- Dec 12 WORKING EXAMPLE FOUND: THE LAST STOP SC-005 (Codex, Aug 2026). Clip: Downloads/Videos and audio/Raw takes Hailuo/Hailuo_Video_SC-005 - THE LAST STOP 6 shots_541004828967575557.mp4. Prompts: Documents/Codex/2026-08-01/i/work/the-last-stop/.film-pipeline/FILM_PIPELINE.sqlite, table shot_packets. The car points the same way in all 6 shots. Every shot states: camera side, what is at frame-left and frame-right, which way the car nose points, where off-screen things are, start state, one action, end state. EP06 shots mostly lack these. Caveat: one parked car, 6 shots in 15 s (EP06: two moving cars, 15 shots in 30 s); the photo still showed too early in shot 1. Proposed shot method: camera + facing, frame-left / frame-right / background, vehicle nose direction, start, one action, end, kept short.
- Dec 12 THE CHASE SAMMY MEANT: Videos/Old work/4 Dramas/Final The escape.mp4 (61 s, about 28 cuts; built from 13 raw 15 s Flova takes of Aug 4, 5-9 cuts each, opening made 6 times). Its prompt was NOT found on this PC. Correction: its cutting pace equals EP06, so "fewer shots" is not proven; the difference seen is 15 s clips with about 6 shots, and simple repeated camera spots. Raw takes also had faults (cars swapping sides, storyboard panels leaking in).
- PROPOSED SHOT FORM (untested, waiting for Sammy): CAMERA (where, facing) / LEFT / RIGHT / BEHIND / ACTION, outside shots add TRAVEL. Reader questions: can the camera see it from there; is each thing in one place; do sides and travel match the last shot; is there one action. No skill or tool changed.
- Dec 12 STORYBOARD TEST READY: THE QUIET COOK/Scenes/QC8/storyboard test.txt (7 EP06 shots in the new form: CAMERA / LEFT / CENTRE / RIGHT / BACKGROUND / ACTION / TRAVEL). Two fresh Opus-low reads: the first found 1 contradiction + 5 unclear panels, the second 1 unclear, fixed in two lines (that last fix not reread). Waiting for Sammy to generate it on Dreamina. If it passes: put the form in seedance-director + compile.py.
