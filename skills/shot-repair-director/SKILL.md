---
name: "shot-repair-director"
description: "Repairs a generated AI video clip shot by shot instead of regenerating the whole scene: finds duplicates, identity bleed and drift, picks the cheapest fix, and writes bridge prompts through the Scene Handoff Tool."
---

# Shot Repair Director

**Helper split (Nov 2026):** you judge the shots and choose the fix. Running `analyze_clip.py`, `compile.py` and splices goes to a Haiku helper through the **tool-runner** skill, which returns the output paths and text.

A generated clip is rarely all bad. Usually one or two shots break and the rest are worth keeping. This skill finds exactly what broke, fixes it with the cheapest method that works, and makes any rebuilt shot flow into its neighbours like water through a pipe: same positions, light, emotion, style and sound on both sides of the cut.

## Non-negotiable rules

- **Run the named skills in full, every time.** When a step says continuity-state-director, continuity-director, staging-director, blocking-director, seedance-director or sound-director, read and apply that skill fully. Never paraphrase them or work from memory. Skipped skills waste the user's generation credit.
- **Watch the clip; never write state from memory.** Every position, look and sound comes from the analysed frames and audio.
- **Spatial relationships are always stated in full:** each character's position against fixed landmarks, facing, distance between people, who is behind / beside / in front of whom, and frame-left / frame-right for every shot.
- **A cut is a new camera.** The previous shot's last frame and the next shot's first frame are state evidence, not the opening or closing image of the repaired shot. Pin them as start/end frames only when the repaired shot is the same continuous take (no cut).
- **Never hand the generator a face it can copy.** Attach a neighbour frame only if every person visible in it is actually in the repaired shot (see Step 5). This is the rule that stops duplicates coming back.
- **Every repair goes through the Scene Handoff Tool** (Step 5B): the repair prompt is compiled, passes the mistake check including the look-alike check, and comes out as a ready folder with numbered pictures, like every other clip.
- **Keep what worked.** Change only what caused the defect. Never delete the user's files or clips.
- **Plain words to the user.** No jargon, no terminal instructions. Run tools yourself and explain what was done and what's next.

## Inputs

Ask for anything missing before judging defects:

1. The clip.
2. The scene prompt that generated it. Without it, defects are only "looks wrong," not confirmed.
3. The cast list: character sheets and descriptions (from the Scene Handoff Tool's saved cast list when available).
4. The previous scene's END STATE, if the first shot is involved.

## Step 1 — Analyse the clip

Run `scripts/analyze_clip.py <clip> <out_dir>`. It splits the clip at every cut and saves, per shot: start/end time, duration, first/middle/last full-resolution frames, audio loudness, plus boundary frames for every join and a one-frame-per-second contact sheet. View the contact sheet and the frames of every shot. If a cut looks missed or false, rerun with `--threshold 0.2` or `0.35`.

## Step 2 — Shot ledger

Write one entry per shot. Every field, every shot:

```
SHOT 03 — 9.08–12.58s (3.50s)
Camera: medium, inside cage facing east bars, static
Cast visible: SAMMY (frame-left, slumped against the bench, facing the floor);
  TOVAN (frame-right, crouched at the bars, facing out, ~0.5 m right of SAMMY)
Landmarks: east bars fill background; road and figures visible beyond
Action: TOVAN grips the bars and watches outside; SAMMY does not move
Emotion: TOVAN tense, alert; SAMMY exhausted
Lighting: soft daylight from behind the bars (east), interior in cool shade
Style: painterly 3D, matches scene
Props / state: SAMMY cuffed; TOVAN cuffed
Sound: audio present, mean -25 dB; content per user: [ambience / dialogue / SFX / music]
```

**Sound.** The script measures whether audio exists and how loud each shot is. It cannot tell what the sound is, and you cannot listen to audio. Ask the user once for each shot, or for the whole clip: dialogue (who, what line, which voice), sound effects, ambience, music. Record their answer in the ledger. Flag large loudness jumps between neighbouring shots (over about 8 dB) as a possible audio seam.

## Step 3 — Find defects

Compare every ledger entry against the scene prompt and the cast list. Name each defect with its shot, time and type:

- **Duplicate:** the same character twice in one frame, or visible in two places at once. Example: SAMMY standing outside the cage while also inside it.
- **Identity bleed:** a character takes another's look. That includes a look-alike, hair or beard copied, skin tone leaking from a nearby description, or an injury passed to the wrong person.
- **Position / continuity break:** someone in the wrong place, facing the wrong way, or appearing/vanishing without cause.
- **Missing or extra:** a scripted character or prop is absent, or something unscripted appears (an animal, an extra person).
- **Style drift:** the rendering style changes in one shot.
- **Effect leak:** an effect from an unused reference appears, e.g. a crossing glow in a scene with no crossing.
- **Physics / logic:** an impossible action.
- **Sound defect:** a wrong voice, wrong language, missing scripted sound, music when banned, a line that doesn't match the mouth, or a loudness jump at a cut.

For each defect, also record its likely cause. The cause decides the fix prompt. Known causes:

- a multi-person reference sheet;
- a missing skin tone or clothing colour on a character without a picture;
- an alias (two names for one person);
- a contrast sentence placing someone in the wrong zone;
- an unused reference attached;
- **a character without a picture who is the same age and build as someone with a picture** (e.g. an undescribed "young man" in a clip that has SAMMY's sheet: the generator paints SAMMY's face on him);
- **a faceless crowd** ("twenty men") with no faces of their own, so the generator fills them with faces from the attached pictures or with the looks of description-only characters written elsewhere in the prompt;
- **a neighbour/state frame attached that shows someone who is not in the shot** (their face gets copied into the shot).

## Step 4 — Triage: cheapest fix that works

Work down the ladder and stop at the first level that fixes the defect.

**A. Cut or cover (free).** The defect is brief or at a shot edge. Trim it in CapCut, or cover it with a reaction shot or insert that already exists. For sound: replace or mute the audio in CapCut, or rebuild it with sound-director.

**B. Regional edit (cheap).** The defect sits in one area and doesn't interact with anyone. A duplicate who just stands there, a wrong prop, a stray object, a skin-tone or cheek fix on someone who barely moves. It needs a platform with regional or local video editing (Seedance 2.5 on Dreamina or Higgsfield). Check whether the user's platform has it; if not, go to C.

**C. Reshoot one shot (medium).** The defect interacts with others (touches, blocks, speaks, moves through the frame), covers most of the shot, or the whole shot has drifted. Use the bridge method in Step 5.

**D. Regenerate the scene (expensive).** Several shots share one structural cause, or the staging, story logic or performance is wrong throughout. Patching won't save it. Fix the scene prompt using the causes from Step 3, then regenerate.

## Step 5 — Bridge method for a reshot shot

The rebuilt shot must fit between its neighbours without a visible seam.

**Gather:**
1. STAGE image: the last wide frame before the problem that shows where everyone is.
2. LAST FRAME of the previous shot: the state going in.
3. FIRST FRAME of the next shot: the state the repaired shot must deliver.
4. Character sheets only for the people in the repaired shot. Each person appears in only one attached image besides their master sheet.
5. The repaired shot's original prompt section.

**Frame-attachment rule (stops duplicates coming back).** Before attaching items 1–3, list every person visible in each frame. Attach a frame **only if every person visible in it is actually in the repaired shot.** If a frame shows anyone who is not in the repaired shot, do one of these instead:
- pick a different frame from the analysed shots that shows the same state without that person (an earlier or later moment of the same wide, or a frame where they are out of view); or
- do not attach it, and describe that state in words in the IN or OUT block (positions, facing, distances, props, light).

Example (WRONGWHERE 05A): the last frame before the broken shots shows TOVAN and SAMMY inside the cage, but the repaired shots contain only LEADER and the gang. Attaching that frame would hand the generator SAMMY's face again, the exact cause of the duplicates. So the IN state (the gang standing in the yard, the wagon parked by the wall) is written in words or taken from a yard-only frame.

**Trace the flow:** run continuity-state-director and continuity-director in full on the previous and next shots. Write:

```
IN  (end of shot N-1): positions, facing, distances, contacts, props, light, emotion, sound
OUT (start of shot N+1): the same list
CHANGE (inside shot N): what must happen for IN to become OUT
```

If OUT cannot follow from IN plus the scripted action, report the conflict to the user before writing anything.

**Write the shot prompt:**
- Keep the original shot's action and camera intent. If the cut had a new camera, keep it new, and use blocking-director if the original camera caused the defect.
- **Length:** the repaired section must match the gap exactly in the final edit (e.g. 8.9 s for 05A shots 4–5). Seedance generates in whole seconds, so generate about 1 second extra on each side (a handle), rounded up to the next whole second, and write the action so the handle seconds are calm continuations of IN and OUT. Trim to the exact length in CapCut.
- Start from IN, end at OUT. State all spatial relationships in full.
- Carry lighting direction and quality, colour, style and emotion from both neighbours.
- Remove the defect's cause: one name per person; skin tone plus clothing colours plus a unique trait for description-only characters; injuries assigned only to their owner; no contrast sentences; only the references this shot uses; the twin line ("Throughout the video, keep only one of each character in frame; do not generate duplicates or twins").
- **Crowds and background men:** cover their faces with dark headwraps and cloth scarves over the nose and mouth, and dress them in a clothing colour no named character wears, so there is no face or outfit to copy. Named characters who must be recognised stay uncovered.
- **Description-only characters** are written only into the shots where they are visible, never into shots they are not in.
- Sound: match the neighbours' ambience and level; repeat any dialogue line word-for-word with the same voice reference; list required SFX; keep music rules from the scene.
- Compile with seedance-director.

**Edge cases:**
- **First shot:** IN comes from the previous scene's END STATE.
- **Last shot:** OUT comes from the scene's intended END STATE. If none exists, write one with the user.
- **Continuous take:** pin the frames as start and end images (still subject to the frame-attachment rule).
- **Two neighbouring shots broken:** repair them as one block with one IN and one OUT.

## Step 5B — Build the repair through the Scene Handoff Tool

Never hand-assemble a repair prompt outside the tool. Write the repair as its own scene spec (e.g. `scenes/S05A_R1/scene.json`) and compile it:

1. `cast` and `objects` list only the people and objects in the repaired shot(s).
2. `world_images` holds only the neighbour frames that passed the frame-attachment rule, each with its role (stage / last_frame / first_frame). When a required frame was refused, set `no_stage_reason` to say why, and put that state in words in `starting_state`, `positions` and `core_continuity`.
3. `core_continuity` carries the fixed state for the whole repair, including anything that differs from a reference picture.
4. `duration` is the generation length including the handles; note the exact trim length in the title or legend.
5. Run `python3 tools/compile.py scenes/<ID>/scene.json`. This runs the mistake check, including the **look-alike check** (characters without pictures compared with those with pictures on skin tone, hair, build, clothing colour, age and facial hair; shared clothing colours; missing skin tone or colours; more than 4 pictured people).
6. Act on every look-alike or shared-colour warning before delivery: give a distinct colour, a unique trait, covered faces, a picture of their own, or split the repair. Rebuild until the check passes with no unaddressed warnings.
7. Deliver the ready folder: pictures numbered in attach order, prompt, legend, checklist, review page.

## Step 6 — Regional edit prompt

```
Edit only the marked area: [what is wrong] → [what it should be].
Example: Remove the second man with SAMMY's hair standing at frame-left by the wall.
Replace with the empty road and wall behind him.
Keep the lighting, camera movement, all other characters, timing and sound unchanged.
```

Tell the user to mark the smallest area that covers the defect, and to review the result at normal speed and at half speed. A fix can look clean when paused but flicker in motion.

## Step 7 — Checklist before generating

Give the user a list of every character and object in the repaired shot, each marked IMAGE (has a reference) or DESCRIPTION (text only), so they can supply missing images or correct mistakes first. Then list the references in attach order. The ready folder's checklist from Step 5B is this list.

## Step 8 — Verify the joins

When the fixed shot comes back, run `analyze_clip.py` on the spliced result, or on the new shot plus its neighbours. Compare the boundary frames of each join: positions, faces, light, style. Compare loudness across the cut. Check that no one from outside the repaired shot has appeared in it. Report any jump and which of A–D fixes it.

## Output: Repair Report

1. **Shot ledger:** every shot, every field.
2. **Defects:** shot, time, type, cause.
3. **Fix plan:** each defect with its level (A/B/C/D) and a one-line reason. State how many shots need work versus how many are kept.
4. **Fix prompts:** a regional edit prompt, or the ready folder from Step 5B per repaired shot.
5. **References:** the IMAGE/DESCRIPTION checklist and attach order, noting any neighbour frame refused by the frame-attachment rule and why.
6. **Splice instructions:** exact timecodes to cut out; how much handle to trim from each end of the new shot so it fills the gap exactly; a note on audio (keep the original track under the new picture when the shot has no dialogue, or use the new shot's audio when it does).

Keep the report short and plain. Lead with the verdict, e.g. "Two shots need work, five are fine."

## Worked example (WRONGWHERE compound clip, 30s, 7 shots)

- Shots 1, 2, 6: no defects. Keep.
- Shot 3 and 7: TOVAN pale and carrying SAMMY's red cheek. That's identity bleed: the skin tone leaked from the captive description, and the injury leaked from SAMMY. Shot 7 barely moves, so it's level B (regional edit of skin tone and cheek). Shot 3 is level C unless a regional edit holds up.
- Shot 4: a SAMMY duplicate stands outside while SAMMY is inside the cage. He doesn't interact with anyone, so it's level B (regional removal).
- Shot 5: the red-vest guard has the LEADER's long hair and beard (look-alike bleed), SAMMY is outside against continuity, and the style flattens. That's level C, bridge method between shot 4's last frame and shot 6's first frame.
- Verdict: three shots need work, four are kept, and the scene is not regenerated.

## Worked example 2 (WRONGWHERE 05A, the toll yard, 30s, 7 shots)

- Shots 1–3 and 6–7: no defects. Keep.
- Shot 4 (12.58–16.71s): a man with SAMMY's hair and jacket in the left foreground. Shot 5 (16.71–21.50s): a SAMMY copy smirking beside LEADER, plus copies of UNDERCUT PRISONER and BEARDED PRISONER among the gang. Cause: the YOUNG BRIGAND had no picture and matched SAMMY on age and build; the faceless gang borrowed the prisoners' written looks.
- Fix: shots 4–5 as one level C block (8.9 s; generate 10–11 s with handles). IN = the gang standing in the yard, written in words because the last frame of shot 3 shows SAMMY and TOVAN in the cage. OUT = first frame of shot 6 (men lined at the wall, LEADER by the gate), which passes the frame-attachment rule. Attach only LEADER's sheet; gang faces covered; YOUNG BRIGAND gets a distinct look or his own picture; no prisoner descriptions in the repair.
- Verdict: two shots need work, five are kept.