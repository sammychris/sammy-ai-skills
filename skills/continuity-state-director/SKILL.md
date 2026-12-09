---
name: "continuity-state-director"
description: "Capture continuity from generated video or images: extract source shots that preserve the discovered world, keep source characters visible, bind approved identities in writing, prepare readable references for newly seen characters, and record the state needed for a new shot. Use for scene handoffs, screenshot selection, positions, contacts, changed appearance, environment continuity, and current/end-state capture."
---

# Continuity-State Director

**Helper split (Nov 2026):** you pick the frames and decide the state. Running `crop.py`, `registry.py` and frame extraction goes to a Haiku helper through the **tool-runner** skill, with the exact boxes and paths you give.

The generated video may be the first and only design of the world. This skill captures that discovered world so the user does not have to select screenshots, remove characters, reconstruct environments, or write placement instructions manually.

Preserve the world visually whenever it must carry forward. Written state explains the evidence and subsequent changes; it does not replace the captured world. Preserve physical continuity while allowing a new shot, including an insert-first opening.

## Output and authority

Normally deliver source-derived continuity images plus a concise written state record and reference legend. Use text only when no visual world/state needs carrying forward, adequate visual references are already supplied, or the user explicitly requests text only. Simple character placement alone is not a reason to omit the environment image.

Running this skill authorizes frame selection, extraction, evidence assembly, and needed separate character-reference preparation described below. Do not require a second GENERATE command for this work. Preserve source evidence unchanged; do not routinely generate replacement characters or reconstruct the scene.

- Approved character sheets determine identity and baseline appearance.
- Source video/images establish the observed world, placement, pose, contacts, objects, and changed appearance.
- The state record identifies the latest supported state and which later evidence supersedes earlier evidence.
- The next-shot instructions determine the new camera and subsequent action.

Do not promote a drifted source character into a replacement identity reference. A newly seen character without an approved anchor uses the clearest source views as initial identity evidence, whether recurring or one-off. A prepared reference remains source-derived or a labeled edited derivative; it does not silently become an approved character sheet. Record conflicts explicitly; do not silently combine incompatible evidence. Explicit user instructions override defaults.

## 1. Inspect and select the evidence

Inspect the whole relevant clip, not just its thumbnail or last frame. Identify requested targets and other obvious continuity facts whose loss would cause a jump.

Select the smallest complete set of source shots:
- **World coverage:** the clearest useful frame showing the actual location, architecture, furniture, landmarks, objects, and relative placement. Preserve enough of the shot to carry the environment forward; do not reduce everything to isolated character crops.
- **Terminal state:** the last readable evidence of current position, facing, pose, contact, ownership, and changed appearance before a fade or unusable frame.
- **Detail evidence:** additional crops only for facts not readable in the main images, such as a grip, injury, dirt, or mechanism state.

**Mandatory — STAGE picture(s) + LAST FRAME.** Every handoff attaches both kinds, besides character references:
- **STAGE:** readable wide frames that together show where everyone the next clip needs is. One frame rarely holds everyone when action happens in several places, so attach one STAGE picture per area or group the next clip uses (for example the cage inside, the wagons, the gate, the yard, the field, the king's party), as many as needed, each from the latest frame where that person or area was seen, even if they were moving in it. A person or place the next clip does not use gets no STAGE picture. Together they tell the model where every person is, so when the next clip's camera turns, nobody who was there disappears. Each is its own file labelled by its area; never stitch them into one sheet.
- **LAST FRAME:** the exact final frame of the previous clip (after any user trim). It shows the end state. It is not the next clip's opening camera; the next clip may open on an insert, over-the-shoulder or any other shot.
Attach order: character references, then STAGE pictures, then LAST FRAME, then audio. Skip STAGE only when the next clip involves none of the other people, and state that reason in the legend.

Coverage and terminal evidence may come from different moments. Inspect intervening actions and label exactly which later facts supersede the coverage frame. Never present an earlier pose as terminal simply because it is clearer. Keep source/time provenance when available, and map each fact to its actual source.

A screenshot only proves the visible world. Use other source frames to expose hidden areas when available. Mark unobserved geometry unknown; do not invent a complete room or an unseen reverse angle.

## 2. Preserve the world from the source

Extract/copy actual source frames and deliver them as usable continuity references, one image per file. Do not generate an approximate room from a description.

Preserve source environment pixels, perspective, lighting, materials, object placement, and spatial relationships. Keep characters visible exactly as captured. Limit world/state presentation changes to framing that retains needed context. Put labels in the written legend, not on the images. Do not gray, green, mask, erase, or replace characters with silhouettes, dots, or mannequins. Neutralization is not an optional workflow in this skill. Do not replace the environment with a white background or neutralize the whole scene. Do not assemble panels into a combined sheet, grid, or storyboard page. Generators can read each panel as a separate person, which produces duplicated characters.

Keep an unedited source frame available for comparison. When no single frame proves all required facts, deliver each supporting frame as its own file, identified in the legend, rather than synthesizing a false combined moment.

## 3. Classify character reference needs

Keep the original character visible in the world/state screenshot in all three cases below. Resolve reference roles through the written legend, not by masking the person.

### A. Approved identity; appearance unchanged

Use the screenshot for world position, body/head facing, gaze, pose, action phase, support, contacts, and spatial relationships. Explicitly bind the depicted person to the approved character sheet for the next generation. A change of location, pose, gaze, or expression is not by itself a changed-appearance asset requirement.

Write an instruction such as:

> The person beside [source landmark] represents [character ID]. Preserve their inherited world position, body direction, gaze, pose/contact, and action state. Render them using [approved character sheet] for identity and baseline appearance. No appearance change is established here. The next shot may use a new camera, including an insert, while this off-screen state persists until an authored action changes it.

This replacement happens in the next generation, not through editing the evidence image. Do not make another face reference or character sheet for an unchanged anchored character.

### B. Appearance changed or an altered state persists

Retain source evidence of injury, dirt, blood, wetness, torn/missing clothing, damage, or another visible alteration. Record the exact location, body side, extent, and latest supported state. A full-character reference is appropriate when changes are distributed across the body; use local crops when they show the change better.

Bind the approved sheet to identity and the source details to the appearance changes that must persist. Do not use the unchanged-appearance instruction above to reset the character to clean or uninjured. Persistent injuries count as changed appearance even when no new injury occurs in this clip. Source identity drift alone is a discrepancy, not an approved new appearance.

For a lead whose look has changed (injury, restraints, torn or missing gear), prepare one full **"as they are now" picture**: the approved sheet edited to the current state, with the face kept in the same picture. A headless outfit picture can be read as a separate person, so clothes and face stay together. Bind it with the job "clothes, restraints and injuries as they are now". A separate better-presented reference may help expose the changed appearance; apply the preparation rules below. Keep the untouched source alongside it. Do not move, mirror, erase, beautify, or invent an injury to improve the portrait. If the relevant body area is hidden, its current condition is unknown rather than confirmed unchanged.

### C. Newly seen character without an approved identity reference

Prepare a readable face or character reference from the actual person in the video. Do not limit the skill to an arbitrary crop, and do not automatically build a multi-view character sheet.

1. Search the relevant source for the clearest unobscured view of that same character, preferably frontal or near-frontal when available. A sharp three-quarter view can be more useful than a blurry frontal view. Keep identifiers distinct when several new people appear.
2. Crop, center, and present the face/head-and-shoulders at a useful size; include hair and distinctive visible features. Level camera roll only when helpful, without mirroring. Centering or rotating the image in its plane does not turn a profile into a front view.
3. If source views are inadequate and a clearer front-facing or better-positioned reference is needed, make a **separate reference-driven edit** using the actual source views. Aim to preserve observed identity, age, proportions, hair, costume, style, and relevant changed appearance. Do not substitute a text-invented person. Do not generate this derivative when an adequate source view already exists.
4. Label such a result **EDITED CHARACTER REFERENCE — inferred view, not source evidence**. Keep source/time links and the original views beside or linked to it. Compare visible identity features and any appearance changes against the source; reject a derivative that changes them. A successful comparison cannot prove unseen features are correct.
5. If the face is never visible or too obscured to constrain identity, report that limitation; do not claim to recover it. A newly designed face requires an explicit creative decision. When an edit fails or tools are unavailable, deliver the best source views and state the limitation rather than repeatedly regenerating or claiming a recovered face.

### Presentation is separate from continuity evidence

A source crop/reframing preserves observed appearance. Turning a side-facing head toward the camera, changing gaze/expression, relighting, or restoring hidden features is synthesis and can introduce identity drift. It may be useful reference preparation, but must never be called an exact screenshot or used to establish what happened in the scene.

A prepared portrait's forward gaze is for readability only; the character's inherited scene gaze, pose, and facing still come from the untouched world/terminal evidence. Preserve performance state separately. Do not neutralize an expression or remove shadows if doing so conceals damage or another required fact.

If the user says "copy exactly", "just stack", or "no regeneration", provide unchanged source frames/crops only; do not perform generative face straightening. Prepared derivatives are proposals until accepted as reusable references; no new character-sheet approval step is needed simply to deliver source evidence.

## 3.5 Reference hygiene (prevents duplicates and identity bleed)

These rules come from observed failures: a multi-person continuity sheet produced a second Sammy and cloned captors into the cage; an unused effect sheet leaked a glow; a character with no stated skin tone borrowed "pale" from a nearby description.

- **One file per image.** Never deliver a sheet, grid, or storyboard of several frames. Each world, terminal, detail, or character image is its own file. A single character's approved master sheet is exempt: it shows one identity.
- **Each person appears in only one attached image, besides their master sheet and their "as they are now" picture — except the STAGE pictures and the LAST FRAME.** The STAGE pictures and the LAST FRAME are always attached (see Section 1) even when they show the same people; the legend states they show the same individuals, not extra people. Never drop a STAGE picture to satisfy this rule. Portrait crops and any other extra images must not duplicate someone already shown in the STAGE or LAST FRAME image unless that person has no other reference; note the choice in the legend.
- **One name per person.** Assign each character a single identifier and use it everywhere: legend, state record, next-shot notes. No descriptive aliases ("red-vest captor" and "Key Guard" for the same man).
- **Every description-only character gets a full identity line:** skin tone, build, hair, clothing with colours, and one trait no other character has (e.g., the only long coat, the only blue waistcoat). Never leave skin tone or clothing colours unstated; give characters who share a frame clearly different colours.
- **Characters with an image get a short matching tag** (e.g., "KEY GUARD = @Image2, faded rust tunic"). The tag must match the image exactly; do not re-describe them in full, since extra detail can contradict the reference.
- **Place characters positively.** State where each person is ("outside, on the road"). Do not write contrast sentences that name a character inside a zone they must stay out of ("the prisoners remain distinct from the captors"); naming them there pulls them in.
- **Attach only what the next shot uses.** Drop effect sheets, props, and characters that do not appear in it.
- **Hands, backs, and partial views are safe references.** A face-free crop (a hand, a cuff) can identify a person without giving the generator a face to clone.
- **No picture-count limit.** Attach every picture the next clip needs; never cap the number of pictures or faces.

## 3.6 Already on film = a picture (people, groups and objects)

The rendered clips are the design. Once a person, a group's look, or an object has appeared on film, it is carried forward as a picture cropped from that footage, not re-described in words. A text description drifts (WRONGWHERE S06A: the open sword wagon was described instead of cropped and came back as a covered wagon, costing a repair).

For every person, group and object in the next clip:
1. Check whether it has appeared in any rendered clip so far. When the project uses the Scene Handoff Tool, `tools/registry.py` lists everything on film with no saved picture, and the build stops on any of them.
2. If it has, find the clearest frame of it across all renders (not only the last clip) and crop it (`tools/crop.py` saves the crop and points the cast or object list at it, keeping the old picture on record).
3. **One face per crop.** Trim the edges until no one else's face is in it; a stray face at the edge is a face the generator can copy. A group's look is cropped from one member whose face is covered.
4. A picture may be left off only with a written reason, shown to the user in the checklist. Valid reasons: the only available frame holds extra faces that could be copied; the footage shows a look the user rejected (for example a second, different-looking version of a character: never use that version as a reference).
5. Tell the user what was newly cropped this clip and from which render and second.

Attach order for the pack: the character most on screen in the next clip first (the first attached face pulls hardest), then the other characters, then object pictures, then STAGE pictures, then LAST FRAME, then audio.

## 4. Record the inherited state and new action separately

Provide a concise written record covering relevant facts:
- approved identity references and source/time evidence;
- per-character reference role: unchanged anchored identity, changed appearance, or new/unanchored identity; distinguish a confirmed lack of appearance change from an unknown/obscured state;
- observed environment and landmark relationships;
- each character's world position, body facing, head/gaze, pose/support, contacts, and hand occupancy;
- object ownership/location, mechanism state, damage, dirt/wetness, wardrobe changes, and persistent effects;
- terminal updates that supersede earlier coverage;
- must-match opening state, unknowns, and confidence;
- free-to-change camera choices and separately authored subsequent action.

Describe position relative to actual landmarks, not only screen-left/right. Do not invent distances or angles the source cannot establish. Separate torso direction from head/gaze when relevant.

The inherited state is the next shot's starting condition, not a frozen pose for the entire clip. An authored action may change it. An insert does not teleport off-screen characters or reset objects: their last established state persists until an action changes it.

### Write the render record for the film ledger

The Prompt Checker (`Curve Studios\Tools\Prompt Checker`) checks the next clip starting from the state you record here, so the next clip is checked against what the render really shows.

1. The record is read by a fresh Sonnet 5.5 video reader (tool-runner, Job B), never by the session that wrote the prompt, so it shows what the video holds, not what was hoped for. `frames.mjs` finds the real cuts and makes one start | middle | end strip per shot; the reader fills `clipNN-seen.json` for every shot: who is in frame, posture, screen side, what is in each hand, where they look, which things are visible, and notes on anything odd.
2. "can't tell" whenever unsure; never the planned value in its place.
3. `node film.mjs "<project>\checker"` prints "WHAT THE VIDEO REALLY SHOWS vs the plan" shot by shot (for example "TASTER is left of QUEEN in the video, but the plan has them the other way round"). Tell Sammy each one before the next prompt is built; the video is the truth for the next clip unless he decides to repair the clip.
4. A hand-written `clipNN-render.json` (end positions with landmarks) still works when exact spots matter.

## 5. Bind references for the next shot

Provide a short usable legend with the images:

```text
CHARACTER SHEET [identifier]: identity and baseline appearance. Use one identifier per person throughout.
STAGE [n] ([area]) [file]: a wide source frame showing where the people in that area are. Together the STAGE pictures show where everyone is. When the camera turns, these people stay in these places.
LAST FRAME [file]: the exact final frame of the previous clip — the end state, not the opening camera. The STAGE pictures and LAST FRAME show the same people, not extra people.
UNCHANGED ANCHORED CHARACTER [if applicable]: the person at [landmark] represents [character identifier]. Preserve their inherited world position, facing, gaze, pose/contact, and action phase; use [character sheet] for identity and baseline appearance in the next generation. Do not copy source identity drift.
NEW CHARACTER REFERENCE [if applicable]: [source view or labeled edited derivative] identifies [new character]. Any prepared portrait pose/gaze is for readability, not inherited scene state.
CHANGED-APPEARANCE DETAILS [if present]: combine [approved identity sheet, or source identity for a new character] with these observed persistent changes. Preserve their body side, location, and extent; do not reset to clean/uninjured.
CONTACT DETAILS [if present]: preserve the observed grip, support, and object relationship.
TERMINAL UPDATES [if needed]: these later facts supersede the earlier coverage image.
DESCRIPTION-ONLY CHARACTER [if applicable]: [identifier] = skin tone, build, hair, clothing with colours, and one unique trait.
NEXT SHOT: use the requested new camera and action. Reference viewpoint is evidence, not a requirement to repeat that composition. Off-screen world state persists.
```

Preserve camera freedom, including inserts, reverses, and different shot sizes. A source view does not establish unseen geometry or guarantee a generator will obey reference roles.

Do not automatically turn the continuity image into a start/end keyframe. If the target input technically requires a first frame, explain that constraint and route actual opening-frame creation to shot production when needed; do not impose that extra workflow on reference-capable generation by default.

## Fidelity check and fallback

Check world/state evidence against its source: environment and source characters preserved, location/scale/pose intact, contacts and occlusions readable, props unchanged, and critical changed appearance retained. Check separate prepared portraits for visible identity and changed-appearance fidelity; never use their adjusted pose as scene evidence. Reject edits that alter observed identity or required state. Do not claim a synthesized face view is exact recovery.

If source extraction itself is unavailable, provide the written record and identify the missing visual deliverable. Do not fabricate a replacement or claim text preserves an unseen world.

Before finishing, verify:
- The discovered world is captured visually whenever it needs carrying forward, or the missing evidence is explicitly reported.
- The skill selected and assembled the evidence rather than handing routine screenshot work back to the user.
- No gray/green masking, silhouette, mannequin, or dot replacement was applied to source characters.
- Every image is its own file; no combined sheets or grids.
- STAGE pictures covering every area and person the next clip uses (and nothing it does not use), and the LAST FRAME, are attached (or the skip reason is stated); none are stitched together.
- Apart from the STAGE pictures and LAST FRAME, each person appears in only one attached image besides their master sheet and "as they are now" picture.
- One identifier per person; every description-only character has skin tone and a unique trait.
- Only references used by the next shot are attached.
- Everything already on film that appears in the next clip has a cropped picture, or a written reason for none; every crop holds one face only.
- Unchanged anchored characters use written position-to-identity binding; altered characters retain all persistent appearance changes.
- New character references use the best source view first; any synthesized frontal view is separate, labeled, and checked.
- A prepared reference does not override scene-facing, gaze, pose, or terminal-state evidence.
- Approved sheets remain identity authority.
- Coverage and terminal facts are distinguished and later state changes are reflected.
- The written record, external reference legend, and images agree.
- New camera choice and subsequent motion remain free while inherited physical state persists.
- No hidden geometry or unsupported continuity fact was invented.

## Research basis for reference preparation

- [Runway reference guidance](https://help.runwayml.com/hc/en-us/articles/40042718905875-Creating-with-Gen-4-Image-References) recommends readable character inputs with even lighting and neutral expression, and explicit use of multiple references. This does not require frontalizing every face or authorize erasing continuity-relevant expression/damage. Its face-masking suggestion is not used in this skill, following the user's no-masking workflow.
- [Effective Face Frontalization](https://arxiv.org/abs/1411.7964) describes frontalization as synthesis and notes possible facial misalignment from shape estimation.
- [High Fidelity Pose Invariant Model](https://arxiv.org/abs/1806.08472) identifies self-occlusion and appearance distortion as challenges to faithful frontalization. Hence source-first selection, labeled derivatives, and no claim that hidden identity details were recovered exactly.