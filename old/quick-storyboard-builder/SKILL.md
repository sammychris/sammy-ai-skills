---
name: quick-storyboard-builder
description: "Builds a fast, reference-first storyboard workflow from a movie or scene description without invoking the full film pipeline. Use when the user wants paste-ready reference-sheet prompts, a lightweight scene shot breakdown, a storyboard prompt or explicitly authorized storyboard generation, or role-mapped connector prompts that combine storyboard panels and approved references for quick Seedance multi-shot clips."
---

# Quick Storyboard Builder

Turn a movie or scene description into the minimum useful reference prompts, a purposeful shot list, and either a paste-ready storyboard prompt or an explicitly requested storyboard image. Keep the workflow in chat and keep it fast.

## Boundary

Use `production-reference-director` as the only filmmaking specialist dependency. Apply its current reference-needs rules and master-sheet templates rather than copying or weakening them.

Do not invoke the full `film-router` chain, project-history workflow, review gates, specialist stack, production Seedance Director, production shot packets, or project-file system. Do not invoke other directing specialists. Use general filmmaking judgment for the lightweight shot breakdown and compile the lightweight Seedance bridge inside this skill.

An image-generation tool may execute an explicit `GENERATE` request; it is an execution tool, not an additional directing dependency.

Create no files by default. Keep working state in the current conversation.

## Route the request

Accept any of these entry points without forcing the user through earlier steps:

- movie description -> identify the minimum reusable references
- direct asset request -> return the requested reference-sheet prompt
- scene description -> create the lightweight shot breakdown
- `PROMPT` or “storyboard prompt” -> return paste-ready storyboard prompt(s)
- `GENERATE` or “generate the storyboard” -> generate only after the required reference images are available
- `SEEDANCE BRIDGE` -> combine the accepted shot breakdown, storyboard, and role-mapped references into quick multi-shot Seedance clip prompts

If the user has already specified `PROMPT` or `GENERATE`, do not ask again. Otherwise, after presenting the shot breakdown, ask only:

> Do you want `PROMPT` or `GENERATE`?

## 1. Prepare reference prompts

From a movie description, identify only recurring or shot-critical entities whose appearance or geometry would otherwise drift. Consider:

- characters and important costume or injury states
- environments, separating distinct interiors and exteriors
- vehicles and recurring objects
- close-interaction inserts or changed states only when the scene requires them

For every proposed reference, state its entity, sheet type, purpose, and the scene information it protects. Do not propose a sheet merely because the category exists.

Use `production-reference-director` in `PROMPT_PREPARATION` mode to return one independent, paste-ready prompt per requested sheet. Tailor the template to the entity and supplied description:

- `CHARACTER` -> identity, face, silhouette, body proportions, costume, injury, and shot-relevant views
- `ENVIRONMENT` -> visible architecture, spatial orientation, permanent landmarks, materials, lighting, and no unapproved unseen geometry
- `VEHICLE` -> exterior identity, shot-required sides, interior controls, damage, dirt, and unique identifiers
- `OBJECT` -> form, scale, materials, functional surfaces, and shot-critical details
- `INSERT_TECHNICAL_SHEET` -> exact close interaction or detail that a master sheet cannot resolve
- `CHANGED_STATE` -> only a persistent damaged, wet, bloody, open, broken, depleted, or transformed state

Write every prompt so the user can attach one source image in another image chat and paste the prompt directly. Do not generate the sheet unless the user explicitly says `GENERATE` for that sheet.

## 2. Break down the scene

Derive a natural shot count from the scene. Never force sixteen shots or impose a generic beginning-middle-end allocation.

Give every shot a distinct purpose. Add a shot only when it contributes new:

- action or spatial information
- character or emotional information
- discovery, obstacle, reveal, or consequence
- reaction or point of view
- story-critical insert
- transition or change in dramatic pressure

Avoid decorative camera variety, repeated coverage, filler reactions, and unnecessary fragmentation of simple actions. Preserve basic geography, entrances, exits, prop state, world direction, and screen direction across connected shots. Use camera variety only when motivated by the scene.

Format the breakdown as:

```text
SHOT 01 — <short purpose>
Purpose: <why the shot exists>
Characters: <named characters visible; write `crowd` when applicable>
Frame: <shot size, angle, composition, and subject placement>
Action: <single readable visual beat>
Camera: <locked camera or motivated movement>
Continuity / screen direction: <incoming state, orientation, and outgoing state when relevant>
References: <only the sheets needed in this panel>
```

Derive `Action` from what the user wrote. Translate it into one visible, physically performable beat; do not replace it with an unrelated invention. Use `Frame` to describe what the camera sees and where subjects sit in the composition. Use `Camera` to describe whether the camera is static, pans, tracks, pushes, pulls, tilts, cranes, or changes focus. Ask one concise question only when missing action would materially change the scene.

### Distinct-character rule

When a shot requires several named characters, preserve every distinct character. Never replace a missing character with a duplicate of another character. Treat a crowd as a crowd; do not count every background person unless specific individuals are named.

For a continuous camera move that cannot be understood from one still, use `SHOT 04A` and `SHOT 04B` as start/end panels rather than pretending they are unrelated shots.

## 3. Build the storyboard prompt

When the user chooses `PROMPT`, return zero images and create no files. Produce one complete, independently paste-ready prompt containing:

- the scene description
- the supplied reference-image roles
- the complete shot breakdown without inventing or deleting shots
- one panel per shot or required A/B phase
- clear spatial and screen-direction instructions
- dedicated inserts and reactions already present in the breakdown
- the distinct named characters required in every panel

Use a maximum of sixteen panels per storyboard sheet. If more panels are needed, return separately paste-ready prompts labelled `SHEET 1`, `SHEET 2`, and so on. Repeat the essential reference and presentation rules in every prompt so each sheet works independently.

Default visual presentation:

- rough professional production storyboard
- pure pencil or clean ink line drawing
- no shading, color wash, painterly rendering, or photoreal finish
- straight rectangular panels with consistent gutters
- readable shot IDs and brief camera/action labels
- recognizable subjects based on the attached references
- header: `STORYBOARD PREVIEW — NOT PRODUCTION REFERENCE`

Add this instruction verbatim to every storyboard-sheet prompt:

```text
DISTINCT CHARACTER RULE
Show every required named character as the correct distinct person. Never replace one character with a duplicate of another. Background crowds may remain crowds and do not require individual counting.
```

Treat supplied reference sheets as visual anchors for recognizability. Do not claim that the storyboard can achieve perfect identity or geometry. Do not treat unapproved inferred environment areas as established. If a style reference is supplied, use it; otherwise keep a coherent neutral storyboard-drawing style rather than making the character sheet override the environment design.

End a prompt response with:

```text
IMAGES TO ATTACH
<reference images required for this sheet>

EXPECTED STORYBOARD SHEETS
<count>
```

Do not include promotional links, bilingual duplicates, Seedance instructions, or written `\n` separators.

## 4. Generate only when authorized

Treat `PROMPT` and `GENERATE` as different instructions.

Before direct generation:

1. Confirm that every required source or reference image is attached in the current conversation.
2. State the exact number of storyboard sheets to be generated.
3. Generate only that declared count.

If a required image is missing, ask the user to attach it; do not invent an authoritative substitute. Never regenerate after a correction or failed attempt unless the user explicitly says `GENERATE` again.

## 5. Connect the storyboard to Seedance

Run this optional stage only when the user asks for `SEEDANCE BRIDGE`. Return text prompts for the user's Seedance interface; do not call the full production Seedance Director and do not claim that this quick bridge has production-pipeline authority.

Require:

- the accepted written shot breakdown
- the generated storyboard sheet or relevant panels
- the approved character, environment, vehicle, object, and optional style references used by those shots
- the target Seedance interface's current duration and reference-input limits, when known

If the target limits are not available, ask for the intended clip duration rather than inventing a limit. Divide a long scene into the smallest coherent clip units that fit the target. Split at a completed action, reaction, reveal, or continuity handoff; never cut in the middle of an essential motion.

For each clip unit, output one independent prompt and an attachment list. Map authority by role:

```text
written shot breakdown -> action order, visible beats, named character identities, and continuity
storyboard panels -> framing, composition, camera progression, and visual sequence
character sheet -> identity, face, body, costume, injury, and accessories
location sheet -> established architecture, scale, landmarks, and materials
vehicle/object sheet -> geometry, design, material, damage, and state
style reference or style text -> final rendering, light, color, and atmosphere
```

If the storyboard conflicts with an entity reference, preserve the entity reference. If it conflicts with the accepted written shot breakdown, preserve the written breakdown. Never use the storyboard as identity authority.

Format each bridge prompt as:

```text
SEEDANCE QUICK BRIDGE — CLIP <ID>

Create one <duration>-second multi-shot sequence.

REFERENCE ROLES
<map each attached image to one role and state what it controls>

SEQUENCE
SHOT <ID>
Characters: ...
Frame: ...
Action: ...
Camera: ...
Continuity into next shot: ...

<repeat only for shots in this clip>

AUTHORITY
Use the written sequence for action order, named characters, and continuity. Use storyboard panels for composition and camera progression. Use entity sheets for identity and physical design.

MOTION AND LOOK
<physically natural performance, motivated camera motion, and chosen final style>

AVOID
Do not redesign or omit named characters. Never replace one required character with a duplicate of another character. Crowds may remain natural crowds. Do not invent unsupported location geometry or props. Do not render storyboard borders, labels, panel grids, pencil lines, or annotations in the final video.

IMAGES TO ATTACH
<ordered attachment list for this clip only>
```

Use only the references needed by that clip. Do not attach unrelated sheets merely because they exist. A correction changes only the affected clip prompt and never authorizes video generation.

## Correction handling

Apply a correction only to the affected reference prompt, shot, or storyboard sheet. Preserve unaffected work. A correction never authorizes generation.

Keep the storyboard a quick visualization deliverable. If the user later moves the material into the full `film-router` pipeline, treat it as optional preview context rather than approved production continuity.
