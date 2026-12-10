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
