# HANDOFF - Prompt Checker
Updated: 8 Dec 2026

## What it is
A small code tool (Desktop\Curve Studios\Tools\Prompt Checker) that checks each scene shot by shot for movement and
continuity mistakes before a Seedance render. Claude translates the prompt into a scene file; the
code checks it. No word library, no Gemini, no 3D, no extension.

## Decisions (agreed with Sammy)
- Built from the Continuity Sandbox v3.23.0 engine (shot-by-shot record, order rules, body bridges,
  reach, facing, hands, camera axis, cars/planes). Old Sandbox folder left untouched.
- Dropped: Language Library, Meaning Registry, word catalogs, Gemini, 3D view, Chrome extension.
- Only engine change: accepts exact positions (`at`) and exact facing angles.
- New checks added: eyes (already looking, looking/turning to the wrong side, looking behind),
  face expression on someone the camera can't see (the "man smiles" mistake), screen side, focus.
- Results: GREEN / CHECK / RED / GREY (grey = caused by an earlier red shot).
- Claude suggests fixes for RED shots and reruns; Sammy approves fixes. Emotion/face/style lines stay as written.

## Status
- Built, installed, and runs on Sammy's PC. 6 tests pass (yesterday's smile mistake, eyes, turning,
  sitting-then-walking, punching from too far, shot 2 starting in the wrong pose).
- How to run and the scene format: HOW-TO-USE.md in the folder.

## Round 2 (8 Dec): tested against the old Sandbox's own test scenes
- Mud fight (old expectation: 2 real gaps) -> catches both: Shot 2 standing moves while down, Shot 4 face-up to
  face-down with no roll. Shot 3 correctly GREY (knock-on).
- Cage fight (old expectation: clean) -> movement clean; NEW catch: after the camera crosses, the prompt puts
  the fence behind Kor on frame-right, but the fence is behind Dre. Needs Sammy's call (real swap or mistake).
- Teahouse, 10 shots (old expectation: clean) -> clean, one CHECK note.
- Added: auto-fix loop (adds the missing bridge, rechecks, repeats; saves <name>-fixed.json; honest GREY),
  hands check, screen-direction-of-travel check, left/right frame check between people and places.
- 10 tests pass.

## Round 3 (8 Dec): all 17 old Sandbox test scenes run
- 14 more scenes (jets, missile, weapon swap, wedding, Showman/Titan, Powerhouse): all match the old result
  except 2 NEW catches - Tests 16 and 17 put lip-sync lines on two soldiers while the camera is over-the-shoulder
  from BEHIND them (same mistake type as the "man smiles" scene). Needs Sammy's call.
- Fixes: face follows the eyes (head turn), shots without a stated camera give CHECK not RED for faces,
  scene change/time skip ("reset"), "eyes stay on him" (holds), rise onto knees/hands, auto-fix never loops.
- Learned: nearly every wrong result came from my translation, not the engine. Translation rules added
  to HOW-TO-USE.md.
- 24 tests pass on the PC.

## Round 4 (8 Dec): film ledger + continuity skill updates
- Film ledger built: `node film.mjs "<project>\checker"` checks clip01, clip02 ... in order; each clip starts
  from where the last one really ended (from clipNN-render.json when continuity-state-director wrote one,
  otherwise the planned ending) and lists every difference between plan and render. Demo in tests/film-demo.
- Proposed (waiting for Sammy to save): continuity-director must run the Prompt Checker before every Seedance
  prompt; continuity-state-director writes clipNN-render.json after each render and reports plan-vs-render
  differences.
- 25 tests pass on the PC.

## Round 5 (8 Dec): playback
- Every check now also saves a playback page (<name>-playback.html / clipNN-playback.html): the simulated scene
  played move by move from above, with facing arrows, eye lines, props in hands, the camera and its view, red
  frames on impossible moves, each shot's problems and fixes, and a camera strip (left/right on screen, how much
  face shows). Part of the same tool, opens in any browser. Example: tests\sitting-smile-wrong-playback.html.

## Round 6 (8 Dec): first real scene - THE TASTER (TAS1)
- Checked the TAS1 prompt as generated: found the QUEEN drinking from a goblet she never picked up (Shot 8, and the
  drop in Shot 10 depended on it). Sammy confirmed both in the real video - the tool works on real scenes.
- Sammy's review showed the bigger problem: the prompt never said where things are in each shot, and the place
  picture (throne on a raised step apart from the table, musicians beside the throne) disagreed with the words,
  so wide shots and close-ups showed different rooms.
- Built: STAGE LINES - one short line per shot from the tracked state at the start of that shot (not a global
  block); `stage-into-scene.mjs` writes them into scene.json; compile.py (backup in its backups folder) prints
  "Stage: ..." after each shot. New claims: "hands_free", "holding", "eyes_only", props that are "gone".
- Engine/tool fixes: look without a target ("eyes lowered"), pouring into a cup standing within reach, auto-fix
  adds a pick-up when a prop was never picked up.
- THE TASTER\checker\clip01.json now holds the version restaged from the feast hall picture (clean); the first,
  as-generated check was replaced. TAS1 is not being regenerated (learning only).
- Proposed: staging-director Rule 0 - build the stage from the place picture first (waiting for Sammy to save).

## Next
1. Sammy saves the staging-director update; update the local skills copy, then push if he says yes.
2. Try it on the next real scene.
3. Optional: translate the old saved scenes (mud fight, cage, teahouse) to see what the engine catches.
- Moved into Curve Studios\Tools and listed in TOOLS.md (section 10).
- Leftover: Desktop\prompt-checker.tgz (install package) can be deleted.

## Round 7 (2026-12-09) - fresh readers
- Decision: the writer never translates or checks its own prompt. Two fresh Sonnet 5.5 jobs (no Haiku):
  A) translator before the render (prompt + pictures only, marks UNSTATED gaps, runs film.mjs);
  B) video reader after the render (picture strips only, fills clipNN-seen.json, runs film.mjs).
- Checker: UNSTATED gaps; gaps repeated in 3+ shots said once per clip; no face checks on objects;
  holding/hands_free accepted inside opening_state_assertions; props never placed "on" an occupied seat.
- New: frames.mjs (finds the real cuts, matches shots in order, one start|middle|end strip per shot),
  checker/video-compare.js, film.mjs "WHAT THE VIDEO REALLY SHOWS vs the plan".
- TAS1 test: translator found the goblet never picked up (shot 8), the jug still in hand (9, 12, 13).
  Video reader found the taster on the queen's left in the wides (plan: right), a goblet entering from
  the frame edge (shot 5), the jug brown not pewter, table missing in close-ups. Hands/which goblet were
  mostly "can't tell". One shot pairing slipped (the floor insert landed on shot 12).
- Pushed sammy-tools d005c75, e7d2a7b (backup skips _to_delete).
- PC leftovers: Prompt Checker\_to_delete\ (old update copies) - Sammy can delete it.
- Pending: Sammy saves the 3 skill cards (tool-runner, continuity-director, continuity-state-director),
  then ask once to push skills.

## Round 8 (2026-12-09) - full check chain before the render
- compile.py: skill stamps (scene.json "skills_run", "kind", "skills_skipped"); older scenes without stamps only warn.
- lint.py: swap checks (he/she that could mean two people, name written two ways, capital name with no picture,
  shot that never names who is in it). Backups in Scene Handoff Tool\backups (2026-12-09).
- Prompt Checker: briefs\ (translator, retell, judge, video-reader), intent.mjs (scene.json intent -> clipNN-intent.txt).
- TAS1 test: lint found 4 he/she lines (shots 5, 6, 7, 12). Haiku retold the story well but never understood the
  leaf protects her, nor whose goblet was poisoned; the judge listed 7 lines to fix (shots 1, 4, 8, 11, 12, 13, 14).
  Lesson: scene.json needs "intent" beats with the hidden meaning; the judge's fixes must SHOW, not explain.
- Cost seen: Haiku retell ~100k tokens, judge ~94k (mostly helper start-up); translator brief now 1 page.
- Pushed sammy-tools b864ce7. Skill cards shown: tool-runner (Jobs C, D, briefs), film-router (stamps, intent, step 15).

## Round 9 (2026-12-09) - all 17 old Sandbox prompts through the chain
- Ran: fresh Sonnet translator x17, Haiku retell x17, Sonnet meaning judge x17 (prompts saved in scenes\old-prompts.json).
- Translator, round 1 (one-page brief): most REDs were the translator's own format slips (a spot written as a
  target, "east" as a target, "vehicle" type, missing reach before a strike, weapons held at start).
- Fix: prepare.js now forgives those slips (format only, meaning unchanged); brief now lists types, spot and
  direction format, fall causes, strikes, held-at-start. Re-scoring the same round-1 files: REDs dropped a lot,
  5 scenes clean (11, 17, 18, 19, 20).
- Meaning judge: 1-7 problems per scene (65 in all), almost all real wording gaps: whose hand/hook ("his ear",
  "the button"), editing words Seedance can't film ("interpolate to the end image", "muted video reference",
  "crosses the axis", "in the break"), unplaced things (pillar, referee, crowd), and missing links (watch press
  makes him vanish).
- Round 2 (fresh translators on the new brief) stopped: Sonnet helper limit hit, resets 22:30 Lagos. To redo then.
- Pushed sammy-tools 3704d20.

## Round 10 (2026-12-09) - translator rounds 2 and 3 on all 17 old prompts
- Fixes from what the runs showed: unknown strike names map to the nearest known one; reach toward the camera is a
  gesture; lift/grip/hand-over imply the reach and touch; lightning, fire, missiles and jets hit or let go without
  hands; held things take their holder's spot; a strike between two people just out of reach is a CHECK ("a step
  in is implied"), not RED; a guessed camera turns screen-side mistakes into CHECK. Brief: camera placement, controls
  are touched not held, spacing for people who touch, ground-fighting postures, "a RED is a finding: never edit the
  file to make it go away".
- Result (latest code): round 1 had 11 scenes RED, round 3 has 6. Clean: 10, 11, 13, 14, 15, 16, 18, 19, 20, 21, 23.
- Real catches that agree with the old Sandbox tests: mud fight (Kare strikes while still down after the fall),
  five-shot battle (soldiers lip-sync with the camera behind them). New: valley strike (pilot's face written in the
  HUD-only shot).
- Still translation noise: cage fight (the camera's axis crossing), teahouse (cup pick-up, roll side), Powerhouse
  ground control (moving while kneeling). Next fix: give the translator worked examples for these.

## Round 11 (2026-12-09) - finishing the build
- Translator brief: worked examples (camera crossing the axis, cup pick-up and place, fall + roll, going down on top,
  ground punches, getting up). Code: a roll with no side becomes a gap note; moving on the knees is a crawl (auto-fix
  says "shifts in close on the ground"); re-gripping a cup after putting it down needs the reach again; gripping a
  person no longer counts as holding them.
- Old prompts now: 10 of 17 clean. Remaining REDs are mostly real: mud fight (both men fight standing after the fall
  with no getting up; Duman swaps screen side in shot 4), five-shot battle (soldiers lip-sync with their backs to
  camera), cage fight (Kor's face after the camera crosses), valley strike (pilot's face in a HUD-only shot),
  Powerhouse (trips while still kneeling). Teahouse: one screen-side and one pillar spacing left to check.
- Video reader: each strip now has the middle moment 3x bigger underneath. TAS1 rerun: much clearer notes (queen's
  hand reaching for the goblet, goblet leaving her hand, clay jug, queen chewing something in shot 4); left/right hand
  still mostly "can't tell". Close-ups no longer flag a missing table or wall (framing); wide shots still do.
- Cost: a helper's start-up is ~80k tokens whatever the brief; read-only helper type saves ~7%. Real saving = fewer
  helper starts: one helper per job for ALL clips of an episode, rerun only what failed (HOW-TO-USE "Keeping the
  helpers cheap"). New: status.mjs = one line per clip + READY / NOT READY.
