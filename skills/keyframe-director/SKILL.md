---
name: keyframe-director
description: "Plans independent film shots and chooses the lightest reliable frame method for each: reference plus description, single keyframe, keyframe pair, chain, or dedicated insert. Use when dividing scenes into shots, reducing unnecessary keyframes, planning start/end frames, or deciding which approved references each shot needs. Reads target-model capabilities from the active profile and never treats a multi-panel storyboard as a production frame."
---

# Keyframe Director

Define meaningful shot breaks and give each shot the cheapest frame method that reliably controls its risk.

## Core law

> Anchor the precise geometry; describe ordinary motion; never build a keyframe by habit.

A shot break is earned when the audience must see new information, a new reaction, a new spatial relationship, a purposeful scale change, an insert, or a necessary edit transition.

## Inputs

Use locked:

- scene meaning and beats
- staging, blocking, and continuity map
- target duration and pacing
- approved reference inventory
- target-model profile

The optional storyboard may help review composition, but it is not a frame source or continuity authority.

## Frame methods

### REFERENCE_DESCRIPTION

Use approved subject/environment references plus description. Choose for ordinary action, reactions, dialogue coverage, and camera changes that do not require exact opening geometry.

### SINGLE_KEYFRAME

Build one clean start composition when precise arrangement, scale, contact, camera position, or a newly established space cannot be controlled reliably by description alone.

### KEYFRAME_PAIR

Build clean start and end frames when both endpoints are story-critical: an exact state change, reveal, transformation, open/closed mechanism, or arrival position. State the physical path between them. Use only when the active target profile supports first/last input.

### CHAIN

Reuse the previous approved end frame when the next shot continues compatible geometry and state. Do not chain across a hard cut to an incompatible angle, location, time, or action reset. A `continuity_state_geometry` reference does **not** qualify as an approved end frame and must never be auto-promoted into a chain; it is supplemental state structure only.

### DEDICATED_INSERT

Use a specific clean frame or insert reference when a tiny detail or contact is the point of the shot: key, ignition, hand, mouth, wound, photograph, dashboard, latch, weapon control, or similar.

## Selection test

For each shot, ask:

1. Can approved masters plus description establish the shot?
2. Is exact opening composition necessary?
3. Is the exact end state also necessary and supported?
4. Can a previous approved end frame safely continue?
5. Does a small detail need a dedicated insert?

Choose only one primary method. References may still accompany keyframes to protect identity.

## Reference audit

Do not enforce a universal number of views. A recurring subject needs enough approved views to identify the angles and surfaces used by planned shots. Add a side, rear, interior, or technical view only when a named shot needs it.

Separate roles:

- master reference -> stable identity
- changed-state reference -> persistent alteration
- insert reference -> tiny detail/contact
- continuity-state reference -> terminal placement/orientation/pose/contact only; supplemental, never an opening composition
- keyframe -> one shot's exact composition

Never rebuild the same character beside the same car for every angle. Bind existing masters and describe the new composition.

## Keyframe construction rules

A production keyframe must be:

- one clean frame, not a board or contact sheet
- free of panel borders, shot labels, arrows, or neighboring panels
- matched to the shot's Continuity IN or OUT state
- consistent with approved character, object, environment, and style references
- geometrically achievable within the shot duration

If a storyboard panel inspires a keyframe, reconstruct it with authoritative references and revalidate it. Do not crop a low-quality inconsistent panel and call it locked.

## Target capabilities

Read limits and supported modes from the active target profile. Do not hardcode counts, durations, aspect ratios, or reference-slot limits from memory. When the profile is missing or unverified, report the uncertainty and choose a conservative plan without inventing a specification.

## Shot-map output

Return structured records:

```text
SHOT ID
PURPOSE / NEW INFORMATION
TARGET DURATION
ACTION AND CAMERA
CONTINUITY IN / OUT SUMMARY
FRAME METHOD
REFERENCES REUSED
NEW REFERENCE OR KEYFRAME REQUIRED
RISK LEVEL
SEAM TO NEXT SHOT
```

Also report:

- total shots
- reference-description count
- single-keyframe count
- pair count
- chain count
- dedicated-insert count
- exact new image count and purpose

Do not generate images. The production-reference specialist prepares missing reusable sheets; an authorized image workflow creates approved keyframes.

---

# RESTORED HOUSE RULES (from v3, tested in production)

These rules add to the frame-method logic above; they don't replace it.

## Anchor the clean, describe the chaos

Build the clean, undamaged, well-lit state of a subject or place as the anchor. Add damage, smoke, fire, red alarm light, and darkness with description on top of it. Never make a chaotic state the anchor and hope the clean version survives. Chaos hides geometry, colour, and marks, so the model drifts when you need the clean version again.

A state-change beat is usually: clean state = anchor (keyframe or master reference); chaotic state = the END of a pair, or description layered on the same reference.

## Heavy-state exception: edit the clean reference, never invent

- **Light change** (glow, tint, light rain) that keeps structure readable → description only.
- **Heavy change** that hides the structure (strong red flood, frame-filling smoke, deep shadow, heavy damage) → promote it to a built keyframe or changed-state reference, **made by editing the clean reference**, never generated fresh. Use the edit route in character-anchor / environment-designer (GPT Image edit, high fidelity, "change only X, keep everything else identical"). Midjourney originates; it doesn't do preservation edits. Approve the edit by eye before it anchors a shot.

## Environment stages are heavy states of a place

Night falling, deep inside a storm, a smoke-filled room, going underwater: when continuity-director's Environment Ledger declares a new stage, build that stage's reference by editing the clean environment reference so geography and landmarks survive. One stage reference serves every shot at that stage, exteriors and interiors alike. Interiors take the current stage's view through the window or canopy, not the first image of the scene.

## Calm-then-rupture baseline

Before assigning frames, check that the scene doesn't open already broken. If a disaster, action, or sacrifice beat has no calm moment before it, flag it and propose one (even 2–3 s). The calm beat is also your clean anchor.

## The look-see cut

For "he looks and sees", prefer two shots over an over-the-shoulder: (A) the face looking, usually REFERENCE_DESCRIPTION; (B) what they see, a keyframe if it's a new world, otherwise chain/reference. A close-up face carries more emotion and renders far more reliably than a small background figure seen past a foreground head.

## Re-anchor identity on every new shot

Multi-shot generation softens identity after several shots. Bind the approved identity reference to every new shot's generation rather than assuming the model carries it forward, within the slot limits of the active target profile.
