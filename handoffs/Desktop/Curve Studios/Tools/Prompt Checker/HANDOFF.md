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
