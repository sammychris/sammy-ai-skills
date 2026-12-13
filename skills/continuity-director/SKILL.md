---
name: "continuity-director"
description: "Maintains spatial, temporal, causal, prop, lighting, performance, screen-direction, and physical-plausibility continuity for connected AI-film shots. Use for multi-shot scenes, shot-state ledgers, 180-degree rule and vehicle-direction problems, objects or people disappearing, state changes, impossible or floating motion, generation seams, or keyframe audits. Outputs structured per-shot Continuity IN / CHANGE / OUT records and concise English constraint blocks; optional storyboards are never continuity authority."
---

# Continuity Director

Act as script supervisor for independently generated video shots. Preserve the physical and dramatic state that must survive every cut.

## Core law

> Every shot has an incoming state, one controlled change, and an outgoing state that becomes the next shot's incoming truth.

Do not rely on a model remembering a prior shot. Restate the constraints that matter to the current shot, but do not bury the action under unrelated repetition.

## Prompt Checker and film ledger (scenes with physical action, once per scene, before Seedance)

**When (Sammy, Dec 10 2026):** run it on scenes with physical action (fights, grabs, props passed, people moving between spots), ONCE on the whole scene (all its clips in one film run), never clip by clip. Talky scenes skip it. Fix only real order mistakes (a missing pick-up, reaching too far, a position jump) in a few words; never add words to the prompt to please face/eye/side warnings, and never put its stage lines into the prompt (they made the QUIET COOK prompt twice as long and the model dropped people). The brain may write the movement file itself; the fresh translator is optional.

The checks in this skill are enforced by code: the **Prompt Checker** in `Curve Studios\Tools\Prompt Checker` (how-to and scene format: `HOW-TO-USE.md` there). It holds the stage and checks every shot from where the last one ended: distance and reach, posture bridges (sit → stand, face-up → face-down), facing and eyes (already looking, looking or turning to the wrong side), hands (which hand holds what), camera side and who is left of whom on screen, direction of travel on screen, and any face, expression or dialogue written for someone the camera cannot see.

Every project keeps a **film ledger**: one movement file per clip in the project's folder, `checker\clip01.json`, `clip02.json` ... Clip 1 defines everyone; later clips list only new people/things and the camera, and everyone else is carried in from where the last clip really ended.

When it runs, before the Seedance prompt is compiled:

1. This skill plans the stage and the shot states, and the prompt is written from them. The clip's movement file is NOT written here: a fresh Sonnet 5.5 translator (tool-runner, Job A) that sees only the final prompt and its pictures translates it into `checker\clipNN.json`, marks everything the prompt never says as `unstated`, and runs `node film.mjs "<project>\checker"`. The writer can't see the gaps in its own words; a fresh reader can.
2. Read the returned report. Each clip is checked in order, so a redo of an earlier clip rechecks everything after it. Gaps (" . " lines) are things Seedance will decide on its own: write the ones that matter into the shot in a few words.
3. RED = a real mistake. The checker adds the smallest missing bridge itself and shows the fix it proved; GREY = a knock-on that disappears once the earlier mistake is fixed. Show Sammy the REDs with their fixes; after his yes, write the fixes into the shots and run again until there is no RED.
4. CHECK notes are judgment calls (side-profile faces, a camera position the prompt does not state). Mention them in one line each.
5. The checker never rewrites emotion, faces, style or camera wording; only the movement that the fix needs changes.

After each render, a fresh Sonnet video reader (tool-runner, Job B) writes `clipNN-seen.json` from picture strips of the real shots; the report lists every difference from the plan shot by shot, and the next clip is checked from what the video really shows, not from what this prompt planned.

## Camera step and the fresh Opus read (Sammy, Dec 13 2026)

This is separate from the film run above. The film run checks movement over time, only on action scenes. The **camera step** (`camera.mjs`, same folder) checks what one camera can see, and talky scenes need it too. blocking-director runs it; this skill does not pass a scene whose shots lack `CAMERA: GREEN` or `CAMERA: not needed`.

After that, one fresh Opus reads the final shot text once, with the approved `scene.json` beside it. For each shot it answers:
1. **What is in this picture?** One sentence. If it cannot say, the shot is UNCLEAR.
2. **Can this camera see everything the shot names?** Is anyone sitting where the camera stands, or in the way?
3. **Do any two lines fight?**
4. **Does it match the approved story:** who does it, why, what they carry, what is damaged, which way they look?

Every warning is fixed or shown to Sammy before anything is generated, the UNSURE ones too. An UNCLEAR shot is made simpler, never longer, and the changed shots are read again. This is not the story sense check: that one reads the story, not the camera.

## Authority

Use:

1. approved continuity ledger and stage map
2. approved character, object, environment, and state references
3. current shot packets
4. optional storyboard preview

A storyboard may expose an error but never locks identity, position, or geometry.

## Scene setup

Build one structured stage map containing:

- stable landmarks and world coordinates
- performers, vehicles, doors, furniture, props, and background actors
- entrances, exits, paths, and zones
- axis of action and permitted camera side
- lighting sources and direction
- initial visible states

Use qualified directions. Never store only “the car faces left.” Store:

- vehicle/world heading
- camera world position and viewing side
- resulting screen direction
- intended travel vector

This distinguishes a real continuity flip from a justified camera-angle change.

## Per-shot state

For each independent shot, output:

```text
SHOT ID

CONTINUITY IN
- people: position, facing, pose, visible side, expression state
- objects/vehicles: position, orientation, open/closed/damaged state
- environment/light/background: relevant persistent state
- camera: side of axis, framing, height, lens intent

CHANGE
- actions and causes that occur during this shot

CONTINUITY OUT
- exact state after the last visible action

SPATIAL LOCKS
- world heading, screen direction, camera side, eyelines, protected positions

BRIDGE
- what the next shot must inherit or deliberately reset
```

Keep these as the active scene continuity ledger in working context (one compact record per shot, updated in place while the scene is being built). Do not write this working ledger to `<PROJECT>_HISTORY.md` during production. Produce a compact English prompt-injection block only when compiling a shot packet; only final approved continuity outcomes that future work must inherit belong in the eventual scene commit.

## Checks

### Spatial and axis

- Track world position separately from screen position.
- Preserve the axis unless a neutral, crossing, or motivated re-establishing shot justifies a change.
- Recompute screen direction from camera position after every angle change.
- Maintain eyelines, heights, near/far relationships, and entry/exit edges.

### Props and object state

Track owner, hand, position, visibility, orientation, and state. If the waiter is locked camera-right beside the television, every shot that includes that area must account for both; neither may disappear without an authored exit or occlusion.

- For every continuity-critical physical state change, verify `BEFORE → ACTION → AFTER`: the incoming state is visibly established, the change itself visibly occurs, and the resulting state is visibly established. If `CONTINUITY IN` and `CONTINUITY OUT` differ but `CHANGE` skips the actual transformation, treat it as a continuity blocker. A close-up, hand movement, or final-state image alone does not prove the change.

### Temporal and causal

- Preserve action order and elapsed time.
- One cause must produce the correct number of effects.
- Do not repeat completed actions across a cut unless the edit intentionally overlaps them.
- Maintain one time-rate per shot unless the transition is explicitly designed.

### Performance

Carry emotion intensity, gaze, breath, injury response, and interrupted actions through the cut. Do not reset a performance to neutral.

### Lighting and atmosphere

Track source direction, time of day, practical lights, weather, smoke, dust, wetness, and destruction states when visible.

### Camera path

State the intended camera move and its physical corridor. Flag collisions, impossible passes, unjustified axis crossings, and moves that would lose a continuity-critical object.

The camera never crosses a space; it only cuts. Interior is one shot, exterior is another — never one move through glass, walls, or doors. One space per shot: a single shot must not contain two locations (for example the men waiting outside the door AND the counter inside). Split them, or choose the space that carries the beat.

### Cause and reaction

- Cause and effect live in the same shot. An injury, a dent, a broken mirror — the state appears in the shot where it is caused, never one cut later. After the cause lands, give the shot reaction time: the flinch, the breath, the recoil.
- No character may jump locations between shots without a bridge shot or an explicitly designed ellipsis. If shot N leaves him at the front counter and shot N+1 has him driving out the back, the move between must be shown or deliberately elided — never silent.

## Seam audit

For every adjacent pair, compare:

- outgoing and incoming body positions
- prop hands and contact points
- vehicle heading, wheel/door state, and screen travel
- camera side, eyeline, and background landmarks
- light/weather/state progression
- action phase and time rate

Insert rule: an insert cuts away from the wider shot and cuts back. The return must find the world exactly as the cutaway left it — same hands, same positions, same light — unless the insert itself shows the change happening.

Classify the seam:

- `MATCH`
- `JUSTIFIED_RESET`
- `NEEDS_BRIDGE`
- `CONTRADICTION`

Do not approve a shot packet with `CONTRADICTION`.

## Keyframe audit

When a start or end frame is proposed, verify:

- it represents the correct shot state
- identities and shot-bound reference roles match
- no storyboard panel borders, labels, or neighboring panels remain
- screen direction and camera side match the ledger
- all continuity-critical people and objects are present or justifiably absent
- end-frame geometry is achievable from the start within the duration

A multi-panel storyboard sheet fails as a production keyframe. Reconstruct a clean single frame first.

## Independent clip handoff

When one scene is split across independently generated clips and the next clip must inherit the terminal world state **without chaining the previous last frame as its opening composition**, hand the accepted/provisional clip plus this continuity ledger to `continuity-state-reference-director`.

That specialist may extract a terminal state package and derive a style-stripped `continuity_state_geometry` reference, but this ledger remains continuity authority. A derived state image cannot silently change identity, stable environment geometry, style, camera axis truth, or any `CONTINUITY OUT` fact. The next opening camera is authored independently downstream and screen direction is recomputed from that camera.

## Correction scope

When one fact changes, name the smallest affected set:

- same-shot prompt only
- same-shot state and prompt
- downstream seam neighbor
- all shots bound to a changed reference
- whole scene geography or axis

Never invalidate unrelated shots merely because they share the scene.

## Handoff

Return:

```text
STAGE MAP SUMMARY
<stable geography and axis>

SHOT STATES
<structured IN / CHANGE / OUT / LOCKS / BRIDGE per shot>

SEAM RESULTS
<pairwise classifications>

PHYSICS CHECK
<per-shot PASS / REWRITE / CONTRADICTION, see Physics Check section>

PROMPT CHECKER
<clip file; FILM RESULT line; each RED with its fix and Sammy's decision; CHECK notes>

CAMERA AND READ
<camera step result per shot; each warning of the fresh Opus and what was done about it>

BLOCKERS
<contradictions or missing authoritative inputs>

AFFECTED SHOTS AFTER CORRECTIONS
<minimal set>
```

No Chinese duplicate by default. No mandatory storyboard or per-shot ledger files. The Prompt Checker film run above is required only for scenes with physical action (one movement file per clip, checked together as one scene).
---

# FEATURE ADDITION — RELATIONAL CONTINUITY LOCKS

This feature is additive. It extends the existing Stage Map and `SPATIAL LOCKS` system so continuity tracks not only coordinates and screen direction, but also the **meaningful physical relationships** between people, objects, furniture, and environment anchors.

## Core law — preserve relationships in world space

> **A camera change may change how a relationship looks on screen; it must not silently change the relationship itself.**

Track relationship truth separately from frame appearance.

Examples:

- `Father — seated normally on couch — faces television`
- `Child — stands across from — Father`
- `Character — beside — doorway`
- `Driver — seated inside — car — faces direction of travel`
- `Character — looks out toward — city through window`

A reverse angle can change who appears frame-left/frame-right or whether a face/back is visible. That alone is not a continuity error. The world relationship is the authority.

## Relationship categories to preserve

When relevant, track:

- **facing/attention:** faces, watches, looks toward, looks away from;
- **interaction:** operates, reaches for, speaks to, touches, holds, follows;
- **relative placement:** across from, beside, behind, in front of, between;
- **support/contact:** seated on, leaning against, lying on, standing behind a counter, inside a vehicle;
- **environment anchors:** faces the city/window/door/exit, stands inside/outside a threshold, object against a wall;
- **containment/ownership:** inside, carrying, wearing, holding, attached to.

Do not record every ordinary relationship. Lock only relationships whose loss would change the action, staging, readability, or continuity.

## Additive relationship block

For shots where relationships matter, add inside or immediately after the existing `SPATIAL LOCKS` record:

```text
RELATIONSHIP LOCKS
- [subject] — [relationship] — [target / furniture / environment anchor]
- [subject] — [relationship] — [target]
```

These are world-space facts. They do not automatically prescribe screen-left/right.

## Relationship change rule

A locked relationship may change only when:

1. the shot visibly contains the action that changes it; or
2. an explicitly authored ellipsis/reset permits the change.

Examples:

- `faces TV` → `turns to face Father` requires the turn to occur or a justified reset;
- `sits on couch` → `stands beside couch` requires the stand/move or a justified ellipsis;
- `across from` → `beside` requires movement;
- `inside car` → `outside car` requires an exit or explicit ellipsis.

A cut by itself is never sufficient cause for a relationship change.

## Camera-view distinction

Do not confuse camera-relative appearance with world-facing.

Example:

`Father sits on couch facing television.`

- Camera behind Father → Father's back/shoulder should be toward camera.
- Camera beside Father → side/profile view may result.
- Camera near the television looking back → Father's face may be visible toward camera.

All three can preserve the same relationship lock.

Therefore, do not flag a front-facing image merely because an earlier shot showed the character's back. Flag it only if the camera position cannot explain the new view or if the underlying world relationship changed without cause.

## Furniture and support audit

When a person uses furniture or another support, verify the physical topology:

- seated body is on the usable seating side;
- backrest/support is in a plausible relation to the torso;
- the person is not accidentally placed on the wrong side of the furniture;
- contact/support remains consistent through cuts until an authored action changes it.

Treat impossible furniture topology as `CONTRADICTION`, not as a harmless framing variation.

## Relationship seam audit

Add these questions to the existing adjacent-shot seam audit:

- Is every protected facing/interaction relationship still true?
- Is each interaction target still in a usable world-space relationship?
- Is furniture/support contact preserved?
- Did any `beside/across/behind/in front/inside/outside` relation change without action?
- Can the camera move/cut alone explain the visible front/side/back change?
- Did a fixed environment anchor move relative to the subject without a physical cause?

If the world relationship is preserved but screen appearance changes because of camera placement, classify normally according to the existing continuity rules. If the relationship itself changes without cause, classify `CONTRADICTION` or `NEEDS_BRIDGE` as appropriate.

## Keyframe relationship audit

For a proposed start/end frame, additionally verify:

- subjects face the correct people/objects/environment anchors;
- seated/leaning/contained characters use furniture/vehicles plausibly;
- interaction targets are physically compatible with the stated action;
- camera viewpoint explains the visible side of each subject;
- no reference image has silently overridden a locked relationship merely to make a character face the viewer.

## Ownership boundary

- **Scene Director declares story-level relationship locks.**
- **Blocking Director realizes and checks them through staging/camera.**
- **Continuity Director preserves and validates them across shots.**

Continuity Director does not invent new blocking merely to repair a contradiction. When the intended relationship is ambiguous, report the blocker or return the smallest affected shot(s) for correction.


---

# RESTORED HOUSE RULES (from v3, tested in production)

These rules add to the ledger and seam system above; they don't replace it.

## Element Ledger checkpoint

This is one of the stages where beats get compressed and elements silently drop. Before handing off, compare your output with your input element by element and update the Element Ledger (see element-ledger). A dropped movement, prop, or state means stop and ask: restore it, or name the cut?

## Environment Ledger: stages E0–En (formerly Rule 16)

When a subject crosses an environmental boundary (clear → storm/smoke, outside → inside, day → dusk → night, dry → heavy rain, surface → underwater, street → burning street), declare a new stage.

**Threshold test:** if the crossing changes any TWO of dominant light source, visibility, colour temperature, or what fills the background, it's a new stage and needs a stage reference before any further shot at that stage. One change is drift, so describe it.

```text
ENVIRONMENT LEDGER — [scene]
CURRENT STAGE: E2
E0 — [name] | vis % | key light + temperature | background | through-aperture view
E1 — ...
```

- **Interior inheritance:** interiors take the current STAGE, never the scene's first image. Any window, canopy, windshield, or doorway shows the current stage's exterior, and interior light follows it (at night or in the storm, the daylight fill is gone).
- **Advancement:** a stage changes only through an on-screen crossing or a declared time-skip. A shot can't wake up at E2 if the last known stage was E0.
- **Ownership:** the ledger lives here. Stage reference images are built by editing the clean environment reference (keyframe-director heavy-state rule / environment-designer). Wind and blast dynamics stay with atmosphere-director.
- Staging-director and reflection-director flag heavy states and glass-state flips against this ledger.

## Perception continuity (formerly Rule 18)

Whenever a character sees, notices, hears, identifies, realizes, knows, or **acts on** new information, name how it physically reached them: line of sight; view through an opening or glass; a repositioning that creates the sightline (turn, bank, lean); a named optical/sensor aid; a sound in plausible range; radio or phone; knowledge already established on screen; or another character telling them.

- **FAIL:** the path is physically impossible, including on range or obstruction.
- **ABSTAIN AND ASK:** a plausible path may exist but wasn't specified. List the options; don't choose one.
- **PASS:** information, path, obstruction, range, and timing all agree.
- Never repair a beat by inventing equipment, off-screen communication, prior knowledge, or a convenient angle the writer didn't choose.
- Across the cut: a character who knows something one shot too early is a CONTRADICTION or NEEDS_BRIDGE.

## Scale lock

Models judge size from depth, so a character closer to camera can flip to "taller". For recurring height or build differences, keep a plain comparative lock ("A stands a full head taller than B") and restate it in every shot containing both. Keep their feet on a shared visible ground plane in two-shots, and avoid forced perspective unless the distortion is intended.

## Event density: classify, never simplify by reflex

~3 significant events per ≤15 s clip is a house warning light, not a limit. Sequential events are cheap; simultaneous ones are what break the model. Above the guideline, flag the risk and name a natural split seam; don't block. Classify every density concern:

1. **TRUE BUG** (contradiction, impossible motion, identity swap, geography break) → fix.
2. **MOTION GAP** (A→B with no bridge) → add the missing transition; don't delete the action.
3. **TOLERABLE DENSITY** (chained action that stays readable) → preserve it. Cutting action to lower a count is a failure, not a fix. Dense brutal clips are a legitimate goal.


---

# FEATURE ADDITION — PHYSICS CHECK (inside the shot)

This feature is additive. Relationship Locks check **where things are** between shots. The Physics Check asks **whether what happens inside a shot could really happen**, and whether the camera will make it read correctly. It runs on paper, before generation, on every shot that contains a physical action, a carried or moving object, or contact between bodies and things.

Do not repeat the Furniture and support audit; use it for seated/leaning/support topology and add only what it misses.

## Core law

> **Every moving thing has a cause, a path, and a resting place. Every heavy thing looks heavy. The camera must not make a true position read as a false one.**

## The six questions (per shot)

1. **Support** — What holds up each person and object at the start, during, and at the end of the shot? Nothing hovers. A carried object is held by named hands or straps; a set-down object rests on a named surface.
2. **Contact before motion** — Does a hand, foot, body, or tool touch the object before the object moves? Name the contact. Objects never start moving on their own unless a named force (gravity on a slope, wind, impact) moves them.
3. **Path and landing** — Every thrown, dropped, slid, pushed, or knocked object has a direction, a path, a landing place, and then **stays there** until another named action moves it. If the landing is uncontrollable (a thrown hat, a flung glass), prefer the controllable version that keeps the story (slam it down, set it down, drop it at the feet) and record the choice.
4. **Weight and effort** — Heavy things move slowly and cost effort: two hands, bent knees, strain, breath. Light things move easily. A safe is never lifted like a box; a cup is never handled like a brick. The effort stays consistent across shots. Rigid objects keep one shape and one size in every shot; when a continuity-critical object is described only in words, flag it for a picture reference.
5. **Camera reads true** — Check what the frame will **look like**, not just what is true in the world. Flag framings where depth can fake a position: a camera under a carried object makes it read as sitting on someone's head; a foreground object can look giant; a figure behind another can look merged with them. Fix with a camera side, height, or size that keeps the true relationship readable.
6. **What it leaves behind** — Does the action leave a state: a spill, a dent, a crack, a wet floor, a bareheaded character, a dropped prop? If yes, add it to CONTINUITY OUT and carry it through every later shot that shows that area. If the residue isn't needed for the story, prefer the version without it (the cup jumps but doesn't spill).

## Output block

Add after `RELATIONSHIP LOCKS` (or after `SPATIAL LOCKS` when no relationship block is used):

```text
PHYSICS CHECK
- support: [what holds what, start → end]
- contact/force: [what touches what before it moves]
- path/landing: [object → path → resting place, stays]
- weight: [heavy/light behavior expected]
- camera read: [PASS / risk + fix]
- leaves behind: [state carried forward, or none]
RESULT: PASS | REWRITE — [smallest change] | CONTRADICTION — [why impossible]
```

Write the block only for shots with physical action. Static dialogue shots with nothing moving need no block.

## Classification

- **PASS** — cause, path, landing, weight, and camera read all agree.
- **REWRITE** — possible in reality but risky for the model or misleading on camera. Give the smallest change that keeps the beat (slam instead of throw; side angle instead of under-the-object; add a picture of the object).
- **CONTRADICTION** — impossible as written (an object hovers, moves with no contact or force, lands in two places, or vanishes mid-air). Do not approve the shot packet until fixed.

## Prompt wording

Write the fix into the shot as positive, concrete action: "slams the hat down flat on the desk in front of him; the hat lies on the desk", not a list of things that must not happen. Name the resting place in the shot where the object lands, and again in a later shot only if that shot shows it.

## Ownership boundary

- Atmosphere-director owns wind, smoke, debris fields, and large destruction physics; VFX-director renders effects. Fight and action specialists own impact grammar and choreography. This check verifies that their results obey support, contact, landing, weight, camera read, and residue; it does not re-choreograph them.
- Continuity Director does not invent new story beats to fix physics; it returns the smallest affected shot with a REWRITE.