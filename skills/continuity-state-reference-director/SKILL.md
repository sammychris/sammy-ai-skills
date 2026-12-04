---
name: continuity-state-reference-director
description: "Preserves exact terminal state between separately generated film clips without forcing the previous shot, camera, style, or identity drift onto the next clip. Use for clip-to-clip continuity, 'run continuity state on this video', terminal-position handoffs, source-locked Continuity Cards, injuries/wardrobe/object state, or when a prior screenshot contaminated the next generation. Analyzes the late video window, combines coverage with later state changes, records placement/facing/pose/support/contact/props/damage/power state, and builds the smallest state-only handoff. Visual cards must transform/trace real source evidence rather than freshly re-stage visible geometry from prose; optional local panels preserve injuries or other changed state. Previous camera is history only; next opening camera remains independent. Continuity Director remains authority."
---

# Continuity State Reference Director

**Helper split (Nov 2026):** you read the evidence and decide the state. Running `terminal_state_probe.py` and `build_source_locked_card.py` goes to a Haiku helper through the **tool-runner** skill, with your exact settings.

Preserve **where the world is now** without turning the previous clip's last image into the next clip's visual design or opening composition.

## Core law — STATE IS NOT SHOT

> **State records the current world. Shot design decides how the camera sees that world next. Never collapse those two jobs.**

## Geometry-lock law — TRANSFORM, DO NOT RE-STAGE

> **When source evidence visibly contains a continuity-critical position, pose, contact, or object location, preserve that geometry directly from the source. Never rebuild it approximately from prose.**

For the main Continuity Card, exact visible geometry includes:

- seating depth and edge position;
- standing/crouching/hanging support points;
- feet, knees, hips, shoulders, elbows, hands, head angle and body lean;
- subject centroids and spacing;
- contact/grapple/attachment points;
- furniture boundaries and landmark relationships;
- continuity-critical prop locations and orientations.

A pretty neutral reconstruction that changes any of those facts is a **FAIL**. Geometry outranks visual polish.

Keep these separate:

- **WORLD STATE** — positions, orientations, pose/support, motion, contacts, props, damage, power/effect state, weather/state changes.
- **PREVIOUS CAMERA RECORD** — where the prior clip's camera was and what screen directions it produced. History only.
- **STATE DOCUMENTATION CAMERA** — a neutral view chosen only to expose the state clearly when a visual state reference is needed.
- **NEXT OPENING CAMERA** — independently authored downstream by the owning scene/Blocking specialist.

A next clip may open on an insert, extreme close-up, OTS, high wide, reverse, ground-level detail, or any other valid shot while inheriting the same world state.

## Authority and ownership

Use authority in this order:

1. explicit current user instruction and accepted project canon;
2. active `continuity-director` ledger/stage map and any approved terminal handoff state;
3. an accepted rendered clip as evidence of visible state changes;
4. approved character/environment/prop/changed-state references for stable identity and geometry;
5. derived continuity state reference images;
6. storyboard/previs images last, for review context only.

If the rendered clip visibly contradicts locked canon, do **not** silently promote the drift into continuity. Flag the conflict and determine whether the user accepts the render as a correction. Until then, mark the extracted state `PROVISIONAL`.

This specialist does **not** replace:

- `continuity-director` — authoritative scene continuity and seam logic;
- `production-reference-director` — stable identity, environment, prop, insert, and changed-state references;
- `style-director` — project visual/style authority;
- `blocking-director` or a scene-grammar specialist — the next opening shot and exact camera;
- `keyframe-director` — start/end production keyframes;
- `storyboard-director` — optional visual review boards;
- `seedance-director` — final prompt compilation.

## Hard firewalls

### Previous-video firewall

Treat the previous video and its screenshots as **state evidence**, not as the next clip's ordinary appearance/start-frame reference.

The Continuity Card may derive its geometry directly from a selected source frame or crop. That source is transformed/neutralized for the card; the raw screenshot itself is not automatically passed into the next video generator.

Do not automatically use the prior clip, its last frame, or a raw crop as the next generation's character, environment, style, or start-frame reference. A raw screenshot may contain generated drift in identity, materials, lighting, lens, composition, or environment finish.

Use a raw prior frame directly in the next generator only when the user deliberately requests that workflow and its role is explicitly constrained.

### Identity/style firewall

A continuity state image controls only state. It does **not** control:

- face or identity;
- skin, hair, costume design, materials, colors, or character rendering;
- environment art direction, materials, palette, or beauty lighting;
- project style, surface treatment, VFX lookdev, or grading;
- lens, depth of field, or next-shot composition.

Character references remain authority for **WHO**. Environment references remain authority for **WHAT/WHERE THE STABLE WORLD IS**. Style Lock remains authority for **HOW THE FILM LOOKS**. The continuity state reference controls **WHERE EVERYTHING IS RIGHT NOW**.

### Start-frame firewall

> **Never auto-promote a continuity state reference to `start_keyframe`, `end_keyframe`, or a chained continuation frame.**

Its role is `continuity_state_geometry` / `continuity_state_only`.

A state reference can accompany a newly authored opening shot, but it is never the opening shot merely because it comes from the previous clip.

### Unknown-state firewall

Never invent an exact terminal position, facing, hand, contact, or prop state just to complete a board.

Classify uncertain facts and leave them open or block the dependent handoff.

## Default command behavior

When the user says **"run continuity state on this video"** or equivalent, the default job is **analysis + compact handoff**, not story writing.

Default steps:

1. analyze the terminal window;
2. extract the terminal state ledger;
3. run the state-reference needs test;
4. prepare the minimal next-clip state package and, when needed, a paste-ready Continuity Card prompt;
5. keep the user-facing response brief by default.

Do **not** generate an image unless the user has explicitly authorized `GENERATE`. This rule exists because project-wide generation lock forbids silent image/video generation.

### User-facing response modes

- **Quick mode (default):** short continuity result + decision + prepared prompt if generation is needed.
- **Generate mode:** same extraction, plus generation of the Continuity Card after explicit `GENERATE`.
- **Deep mode:** only when the user asks to inspect evidence, reasoning, or timestamps in detail.

## Terminal State Window method

Do not equate "last frame" with "final state".

### 1. Probe the late segment

Inspect the final readable segment before fade, black, credits, or unusable motion blur. For ordinary clips, start with roughly the last 8–10 seconds and expand earlier only when required to recover geography or a state-changing action.

When a local video file is available, use `scripts/terminal_state_probe.py` to extract a sampled late-window contact sheet and candidate frames. The script is mechanical evidence preparation only; it does not decide continuity truth.

### 2. Select two evidence functions

Choose independently:

- **COVERAGE SOURCE** — the latest useful moment that exposes the important people, landmarks, props, and spatial relationships.
- **TERMINAL SOURCE** — the last readable moment before the clip ends that proves the latest pose/orientation/action state.

They may be the same frame, but do not force them to be.

### 3. Replay the state changes

List every continuity-relevant visible action from the coverage source through the terminal source:

- movement or plane change;
- turn/body-facing change;
- head/gaze change when important;
- stand/sit/crouch/fall/hang/land;
- contact/grapple/tether/attachment change;
- prop hand/ownership/state change;
- injury/wardrobe/damage change;
- door/window/vehicle/mechanism change;
- power/effect activation, attachment, depletion, or persistence;
- environment damage, wetness, fire, smoke, debris, blockage, or other persistent state.

Then compute the **terminal world state** from coverage geometry plus every later state-changing event.

### 4. Preserve world truth, not screen shorthand

Store world position and heading separately from screen direction.

Never store only `faces frame-right`. Prefer qualified truth such as:

- torso faces toward the water tower / world-northeast;
- head looks back toward Drake;
- previous camera rendered this as screen-right.

A new camera can reverse screen-left/right without changing the world state.

## Evidence confidence

Assign each continuity-critical fact one status:

- `TERMINAL_CONFIRMED` — directly visible in the last readable terminal evidence.
- `UPDATED_BY_ACTION` — not fully visible at the end, but a subsequent visible action establishes the new state.
- `LAST_CONFIRMED` — last known state remains valid and no later evidence changes it.
- `UNKNOWN` — exact state cannot be established safely.

`UNKNOWN` never becomes fabricated geometry in a state image.

Read [references/state-schema.md](references/state-schema.md) when a scene has several characters, occlusion, complex contact, moving vehicles, significant destruction, or ambiguous late action.

## Terminal State Ledger

Track every continuity-critical entity using [references/state-schema.md](references/state-schema.md). At minimum preserve:

- presence, world zone/landmark relation, elevation;
- torso/pelvis facing and head/gaze when relevant;
- exact pose/support, motion phase, load/contact/attachment;
- left/right hand occupancy and object ownership;
- active power/effect state;
- performance state that must not reset;
- injury, blood/wetness/dirt, wardrobe/accessory damage or other changed appearance;
- props, damage, doors/openings, debris, weather/effects and moving-platform state;
- confidence status and evidence timestamp/source.

The text ledger is authoritative. A visual card is a compact encoding of verified state, not a replacement for it.

## Previous camera record

Record when useful:

- prior camera side of axis;
- approximate world position/height;
- shot size and angle;
- resulting screen directions;
- whether camera/subject was moving at the cut.

Label it:

`PREVIOUS CAMERA — HISTORY ONLY`

Do not propagate its framing into the next clip unless Blocking/scene grammar independently chooses to reuse it.

## Visual source hierarchy

When a visual state artifact is needed, choose the safest method in this order:

1. **SOURCE-LOCKED CONTINUITY CARD** — preferred. Use a source frame that already contains the required terminal geometry; transform/trace that exact image into neutral state form without moving anything.
2. **EVIDENCE COMPOSITE CARD** — when no single frame contains the complete terminal truth. Use a latest useful coverage panel plus later terminal update crops/details. Treat all panels as simultaneous continuity evidence, not sequential storyboard shots.
3. **STATE MAP + SOURCE DETAILS** — when late action changes positions that cannot be faithfully expressed in one source view. Use a neutral map for world placement plus source-locked local pose/contact/detail evidence.
4. **SYNTHETIC RECONSTRUCTION — LAST RESORT ONLY.** Use only when exact terminal state cannot be represented by source-locked evidence and the dependent next clip genuinely requires a synthetic structural view. If used, it must be image-edit/reference-driven, not free text-to-image restaging, and must pass the full geometry audit.

Never choose a fresh text-to-image clay scene merely because it looks cleaner.

## State-reference needs test

For the next clip, choose one:

- `TEXT_STATE_SUFFICIENT`
- `CONTINUITY_CARD_REQUIRED`
- `CONTINUITY_CARD_PLUS_MAP_REQUIRED`
- `STATE_BOARD_PLUS_CURRENT_STATE_REQUIRED`
- `CONTACT_FRAME_REQUIRED`
- `BLOCKED_UNKNOWN_STATE`

Prefer text only when positions are simple and unambiguous.

Require a visual state reference when one or more applies:

- multiple characters must keep precise relative placement;
- current pose/orientation is difficult to describe compactly;
- a grapple/tether/contact/vehicle arrangement is easy to drift;
- the terminal shot hides geography that the next clip needs;
- several props/damage landmarks must remain spatially related;
- the written prompt would become long or repetitive just to restore state;
- the target model supports structural/clay/white-model reference control that can carry this information more efficiently.

Use the **smallest complete state pack**.

### Default solution — one combined Continuity Card

`CONTINUITY CARD` contains two functional parts in one artifact:

1. **MAIN STATE BOARD — SOURCE LOCKED**
   - derive from the selected source frame whenever that frame contains the required geometry;
   - preserve exact pose, seating depth, body lean, support/contact, spacing, furniture boundaries, and prop placement;
   - neutralize appearance without reposing or recomposing the source.
2. **CURRENT-STATE DETAIL PANEL**
   - include only continuity-critical changed appearance or local state that the main board cannot communicate: injury, blood, swelling, torn clothing, dirt, wetness, damaged accessory, exact object-in-hand, local device state, etc.;
   - prefer tight source-derived crops of the changed area rather than a full-face/full-body image, minimizing accidental identity/style authority.

If no visible appearance/local-state change exists, the detail panel may be omitted. Do not fill space with invented "no change" portraits.

### When to split into two images

Use `STATE_BOARD_PLUS_CURRENT_STATE_REQUIRED` when one card becomes crowded or when an injury/object detail must remain large enough to be unambiguous:

1. `STATE BOARD` — source-locked geometry.
2. `CURRENT STATE` — source-derived changed-state details only.

### When no single frame contains the whole truth

Do **not** manufacture a fake all-in-one scene. Build an `EVIDENCE COMPOSITE CARD`:

- main panel = latest frame that still proves the broad layout;
- terminal update panels = exact later source frames/crops proving changed pose, facing, contact, injury, hand/object state, or motion phase;
- concise labels state which facts supersede the main panel;
- written terminal ledger remains authoritative.

The panels are continuity evidence, not a chronological storyboard and not future shot instructions.

### More complex scene — add a map only when needed

Use `CONTINUITY_CARD_PLUS_MAP_REQUIRED` when exact world geography cannot be recovered clearly from the source-locked card alone. Add one top-down state map; do not replace source evidence with the map.

### Very complex interaction — maximum three images by default

Add `CONTACT STATE` only when a difficult grip, tether attachment, mechanical contact, or interlocked body geometry cannot be read cleanly from existing source evidence.

Do not create four or five references by habit.

## State image visual contract

### Main State Board — exact-source neutralization

The default is a **source-locked neutral trace**, not a newly composed 3D scene.

When a suitable source frame exists:

- preserve the source image's exact pixel-space geometry and aspect ratio;
- preserve every continuity-critical silhouette, support point, body lean, seating depth, subject spacing, furniture edge, landmark relationship and prop position;
- transform only appearance: desaturate/neutralize color, suppress texture/detail, simplify tonal rendering, and optionally add restrained contour/edge emphasis;
- do not crop away continuity-critical geometry;
- do not move, rotate, enlarge, shrink, beautify, anatomically "correct," or re-pose people or objects;
- do not replace furniture/architecture with newly imagined equivalents;
- do not change camera perspective in the state board when doing so would require reconstructing the scene.

A white/clay look is allowed only as a **geometry-preserving transformation of source evidence**. It is not permission to generate a fresh clay room from a text ledger.

Use `scripts/build_source_locked_card.py` when a deterministic source-preserving card is appropriate. This is preferred over generative reconstruction because it cannot silently alter pose or placement.

### Current-State Detail Panel

Use source-derived local crops for exact visible changes:

- injury location and body side;
- swelling/blood trail/burn/dirt/wetness;
- torn or missing clothing/accessory;
- exact weapon/object held;
- device state or localized damage.

Prefer the smallest crop that proves the changed state. Example: for a cut beside the LEFT eye, crop the left-eye/cheek region rather than using a full face when possible. The written legend states whose body part it is and what state persists.

If an exact changed appearance must be rendered on the character in future shots, hand that fact to the owning character/production-reference specialist for a changed-state appearance reference. The Continuity Card records the change; it does not replace identity authority.

### State Map

Use a top-down white/gray structural plan only when source imagery cannot expose world geography compactly. The map may encode world position, facing vectors, motion vectors, landmarks and attachments, but it never overrules source-confirmed pose/contact evidence.

### Camera-contamination guard

The previous camera is history only. A source-locked board may necessarily inherit the old viewpoint because that is how its exact geometry is observed. The next prompt must explicitly label that viewpoint as **STATE EVIDENCE ONLY — NOT NEXT CAMERA**. Blocking Director independently authors the next opening.

If the target model keeps copying the state-card viewpoint, prefer state map + source detail crops, reduce the state image's role, or omit it rather than compromising the next shot.

### Model-facing text

Use concise labels/callouts on the card when helpful for human review, but do not depend on the video model reading embedded text. The external reference legend remains authoritative.

Read [references/state-reference-design.md](references/state-reference-design.md) before preparing or generating a state artifact.

## Image-generation mode

The skill may prepare and create its specialist Continuity Card after explicit `GENERATE`.

**Preferred creation method:** deterministic source-locked transformation/compositing.

If an image-edit model is used, it must receive the actual source frame(s) and be instructed to preserve geometry exactly. Do **not** use fresh text-to-image generation to reconstruct a visible pose or room from the ledger when source imagery exists.

On `GENERATE`:

1. select the source frame(s)/crop(s) that prove the terminal state;
2. build only the declared Continuity Card/state artifact count;
3. preserve exact source geometry and the identity/style firewalls;
4. include current-state detail crops only when there is a real changed-state need;
5. run the **Geometry Fidelity Audit** below before showing the artifact as usable;
6. if a generative edit fails geometry fidelity, mark it `FAIL` and fall back to a deterministic source-locked trace/composite when possible; do not present the pretty but inaccurate image as continuity;
7. never silently spend another generative attempt without authorization.

### Geometry Fidelity Audit — mandatory

Before presenting a generated card as usable, compare it side-by-side with source evidence using the full audit in [references/state-reference-design.md](references/state-reference-design.md). Mandatory checks include subject placement/spacing, seating depth/support points, limb/head/body orientation, contacts, hands/objects, furniture relationships, landmarks, props, and persistent changed state.

Any mismatch that could alter the next clip's staging is `FAIL`. Approximate visible terminal geometry is not acceptable. A failed card remains rejected working material.

## Reference-role binding for the next clip

Use explicit role separation. The exact tag names depend on the target model/interface, but the authority must read like this:

```text
CHARACTER REFERENCES
[character refs] = identity, face, body design, hair, costume, materials, colors only.

ENVIRONMENT REFERENCES
[environment refs] = stable architecture, layout, materials, permanent landmarks, environment identity only.

CONTINUITY STATE REFERENCE
@State01 = CONTINUITY STATE ONLY — use only source-locked current placement, relative spacing, elevation, pose/support, body/head orientation, contact relationships, active connections, object locations, confirmed damage/state-changing geometry, marked motion direction, and explicitly labeled local changed-state facts. Do not inherit face identity, general hairstyle/costume design, skin/material rendering, color palette, lighting style, environment art direction, lens, depth of field, or camera composition from @State01. @State01 is NOT the starting frame or ending frame.

NEXT OPENING SHOT
Begin from the independently authored shot below. Preserve the inherited world state even when the new camera angle changes screen-left/right or hides some state elements.
```

If a specific target model supports role-bound structural/clay references, use that feature. If it does not, keep the text ledger authoritative and use the state image conservatively.

Read [references/engine-guidance.md](references/engine-guidance.md) when the target model is named or a state image will be supplied directly to a generator.

## Next-opening handoff

Hand the terminal state to the owning scene/Blocking specialist before it designs the new opening.

The next opening is **unbound compositionally** but **bound physically**:

- camera may start elsewhere;
- screen direction may change after recomputation from the new camera;
- subjects may be off-screen in an insert if their world positions remain unchanged until an authored action moves them;
- no character or object may teleport because the opening framing does not show them.

An insert can open the new clip. Geography should return when the scene needs it; the state reference is what protects the hidden world during that insert.

## Relationship to existing specialists

- **Continuity Director:** remains authoritative for scene continuity; validate extracted state against its ledger/stage map.
- **Production Reference Director:** owns stable identity/environment/prop/changed-state assets; register this artifact only as `continuity_state_geometry`.
- **Style Director:** remains appearance/style authority; a neutral state card never becomes a Style Lock/Exception.
- **Blocking / scene grammar:** receives world state + previous-camera history separately and authors the next opening independently.
- **Keyframe Director:** never auto-promote a state card to start/end/CHAIN.
- **Storyboard Director:** a Continuity Card is not a storyboard approval gate.
- **Seedance Director:** label the card explicitly in the `REFERENCE LEGEND`; explicit state role outranks image-order assumptions.

## Project-history rule

Keep extraction details, candidate frames, probe contact sheets, and temporary state boards in active production work.

Do not append them to `<PROJECT>_HISTORY.md` during development. After final scene approval, only the accepted terminal/handoff facts future work needs belong in the scene commit; include a state-reference artifact only when it is genuinely useful for later reproducibility.

## Output contract

Keep normal user-facing output brief.

```text
# CONTINUITY STATE — [CLIP] → [HANDOFF]
STATUS — [provisional/validated]
EVIDENCE — coverage [time]; terminal [time]
STATE — [1 short line per character + critical prop/environment state]
PREVIOUS CAMERA — history only
NEXT OPENING — unbound
DECISION — [text/card/card+map/etc.]
PLAN — [artifact count/type]; generation [authorized/not authorized]
BLOCKERS — [none or named unknown/conflict]
```

Only provide full source-window replay, expanded ledger, camera history and reference binding when the user asks for detail. If generation is not authorized, prepare the minimal state-card prompt without rendering it.

## Validation checklist

Before handoff, verify all applicable items:

- [ ] coverage source chosen for information, not because it is the last shot;
- [ ] terminal source is the last readable state before fade/black/unusable frames;
- [ ] all state-changing actions between coverage and terminal were replayed;
- [ ] world position/facing is separated from screen direction;
- [ ] torso facing and head/gaze are separated when needed;
- [ ] pose/support, motion phase, load/contact, hands/ownership are captured;
- [ ] props, damage, weather, active effects, and changed environment state persist;
- [ ] every critical fact has a confidence status;
- [ ] no `UNKNOWN` fact was invented in text or image;
- [ ] previous camera is labeled history only;
- [ ] next opening camera remains independent;
- [ ] previous screenshot/video is not automatically used as a generation reference;
- [ ] state reference uses the smallest complete pack;
- [ ] default visual artifact is a Continuity Card when one image is sufficient;
- [ ] main state geometry is source-locked whenever visible source evidence exists;
- [ ] no visible terminal pose/room was freshly re-staged from prose;
- [ ] seating depth, support points, body lean, spacing, contacts and furniture relationships match source evidence;
- [ ] current-state changed appearance is preserved through source-derived detail crops or a split current-state image when needed;
- [ ] state image is style/identity stripped without changing geometry;
- [ ] character/environment/style authorities remain separate;
- [ ] state image is not assigned start/end/chain keyframe authority;
- [ ] reference legend explicitly says STATE ONLY and NOT START FRAME;
- [ ] generation occurred only after explicit `GENERATE`;
- [ ] generated state image, if any, was audited against the text ledger;
- [ ] working extraction artifacts were not committed to project history.

A failed mandatory check blocks the dependent handoff until repaired or explicitly left open.