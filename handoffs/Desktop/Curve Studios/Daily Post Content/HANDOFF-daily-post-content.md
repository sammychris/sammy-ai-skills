# HANDOFF: Daily Post Content — style test  (creative)

**Last updated:** 2026-12-09 (20:50)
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

## ▶ RESUME HERE (THE QUIET COOK, Dec 9 night)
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
