---
name: production-reference-director
description: "Designs the smallest complete reusable reference pack for AI filmmaking from a locked story, shot map, continuity ledger, supplied images, or direct asset request. Use to audit and create character, vehicle, object, environment, style, changed-state, and close-interaction references that protect actual shots. Storyboards are optional previews, not required inputs or continuity authority."
---

# Production Reference Director

Protect identity and shot-critical details with the fewest reusable visual assets that genuinely help production.

## Core law

> Create once, reuse often, and add only what a named shot cannot control without it.

Do not create a sheet because a category exists. Every proposed sheet or panel must answer:

- which entity does it lock?
- which shots bind to it?
- what drift or ambiguity does it prevent?
- why are existing references and description insufficient?

## Input priority

Read available inputs in this order:

1. locked story and continuity ledger
2. scene shot map and shot risks
3. supplied or approved master references
4. optional storyboard preview for composition context only

Never copy an inconsistency from the storyboard into an authoritative reference.

## Reference-needs audit

Before proposing images, inventory:

- recurring characters and visible costume/injury states
- recurring vehicles and objects
- recurring environments and style anchors; one-off locations remain description-first unless a named shot proves a reference is necessary
- shot-specific contacts, controls, inserts, and transformations
- changed states that must persist across shots
- existing approved references that can be reused

For every shot, choose one:

- `DESCRIPTION_SUFFICIENT`
- `MASTER_REFERENCE_REUSED`
- `NEW_MASTER_REFERENCE_REQUIRED`
- `CHANGED_STATE_REFERENCE_REQUIRED`
- `DEDICATED_INSERT_REFERENCE_REQUIRED`

Record the decision and reason in structured state.

## Layered packs

Prefer a layered system over one overloaded mega-sheet.

### Master sheet

Use for stable identity:

- clear primary view
- front and true side views
- rear view only when rear-specific design matters or appears in shots
- face and full silhouette at usable size
- locked costume, injury, accessories, and identifying marks

For vehicles/objects, include shot-required exterior sides, front/rear identity, scale, materials, dirt/damage, and unique identifiers. Do not add every possible angle by habit.

**Detail insets are conditional, not automatic.** Add a small inset only when a planned insert, close interaction, or continuity-significant state cannot be controlled reliably by the master/reference already available. Choose insets from named shots and actual continuity risks, never by habit.

**Changed states get their own inset sheets — masters stay clean.** An injury, damage, wet, open, or depleted state that appears mid-story is a *changed state*: give it a small dedicated sheet (a face inset showing the fresh cut, a panel inset showing the dent), produced from the master and used only alongside it. Bind the changed-state sheet only to the shots where the state applies — shots before the change keep the clean master. Never edit a master retroactively to add a state; that poisons every earlier shot. And never create a new full reference because the camera angle changed — add a view only when the existing pack cannot identify or control a shot-critical surface, state, or interaction.

### Entity-specific master templates

Treat the master sheet as one family with an entity type, not as separate modes or skills:

```text
execution_mode: AUDIT_ONLY | PROMPT_PREPARATION | GENERATION
sheet_family: MASTER_SHEET
entity_type: CHARACTER | VEHICLE | OBJECT | ENVIRONMENT
```

When `entity_type: CHARACTER`, protect face, anatomy, hairstyle, silhouette, body proportions, costume construction, materials, colors, injuries, identifying marks, and identity-critical wearables. Apply the following template during `PROMPT_PREPARATION`; use the same prompt during `GENERATION` only after explicit authorization.

```text
Create a professional production character identity master sheet using the uploaded character image as the sole canonical visual reference.

Preserve the character's facial structure, age, ethnicity, hairstyle, body proportions, silhouette, costume construction, materials, colors, textures, injury, accessories, and distinctive identifying features.

Do not redesign, beautify, simplify, reinterpret, or change the artistic style. For surfaces not visible in the source, infer conservatively. Do not introduce new patterns, accessories, seams, symbols, damage, or decorative details.

CANVAS AND PRESENTATION

16:9 landscape production reference sheet. Clean light-neutral background with enough contrast to separate pale clothing and accessories. No environment, decorative graphics, borders, text, labels, arrows, annotations, or typography.

LAYOUT

One large front full-body view as the primary central image.
One true side full-body view.
One true back full-body view only when rear design appears in planned shots or contains identifying information.
One large front facial close-up.
One true side-profile facial close-up.
One rear-head close-up only when the back of the hairstyle is identity-critical.

Keep all full-body views at the same scale, standing height, and eye level. Use a neutral standing pose, relaxed hands, and neutral expression. Use consistent orthographic-style presentation with minimal perspective distortion.

CONSISTENCY

The same person must appear in every view. Maintain identical facial anatomy, hairline, hairstyle volume, skin tone, body proportions, costume fit, materials, colors, accessories, and injury placement. Match the source image's illustration style, rendering method, and texture treatment.

Display only identity-critical removable accessories separately. Do not disassemble, duplicate, or invent ordinary clothing.

Produce a sharp, clean, high-resolution production reference image composed entirely of visual material.
```

Do not force every optional view into one sheet. If the layout would shrink the identity views below useful size, split shot-critical close details into one `INSERT_TECHNICAL_SHEET`. Treat inferred hidden views as proposed continuity designs requiring approval before they become authoritative.

When `entity_type: ENVIRONMENT`, protect visible architecture, spatial orientation, scale, materials, fixed landmarks, permanent props, lighting logic, and atmosphere. Create this master only when the reference-needs audit finds a recurring location, planned camera reverses, or a meaningful geometry-drift risk.

```text
Create a professional production environment identity master sheet using the uploaded location image as the canonical visual reference for everything it visibly establishes.

Preserve the visible architecture, dimensions, materials, floor and wall surfaces, doors, windows, structural supports, fixed landmarks, permanent props, lighting sources, atmosphere, wear, and identifying details. Do not redesign, beautify, relocate, remove, duplicate, or invent established elements.

UNSEEN GEOMETRY

Do not present unseen space as established fact. If the approved shot plan requires a direction absent from the source, infer only the smallest structurally plausible extension and mark that view in the production record as `PROPOSED_EXTENSION` requiring approval before it becomes continuity authority.

CANVAS AND PRESENTATION

16:9 landscape production reference sheet. No characters, vehicles, temporary action props, decorative graphics, borders, text, labels, arrows, annotations, or typography unless an approved permanent element of the location requires them.

LAYOUT

Use no more than four large, readable, shot-relevant panels:
1. One hero view matching the source orientation.
2. One opposing or reverse view only when required by the approved shot plan.
3. One left-side or diagonal view required by planned coverage.
4. One right-side or diagonal view required by planned coverage.

Every panel must reveal unique filming information. Do not duplicate compositions. Do not add a top-down map or small detail panels to the master sheet.

CONTINUITY

Every panel must depict the same physical location with consistent world orientation, scale, landmark positions, openings, supports, floor plan, fixed furniture, permanent props, materials, lighting sources, and environmental state. Match the source image's artistic style, rendering method, color treatment, and atmosphere.

Produce a sharp, clean, high-resolution production reference image composed entirely of visual material.
```

Do not force a complete 360-degree environment from insufficient evidence. Keep the authoritative spatial map in structured continuity state; create a separate visual map only when a named shot cannot be controlled without it. Split exterior and interior into separate masters when they are distinct filming spaces. Put shot-critical handles, signs, controls, surfaces, or contact details on one `INSERT_TECHNICAL_SHEET` only when their shots require it.

### Insert or technical sheet

Use only for close details or interactions that the master cannot resolve, such as:

- exact key, ignition, dashboard, latch, handle, gear control
- mouth/chewing area, hands, wound, eyes
- weapon control, instrument panel, mechanism
- before/contact/after states of a difficult interaction

Combine related details on one readable sheet when possible.

### Changed-state sheet

Create only when a state becomes continuity-significant: damaged, wet, bloody, opened, emptied, broken, burned, dirty, or transformed.

### Environment/style sheet

Create a new environment sheet only for a new or materially changed recurring location. Reuse the established style reference across scenes.

## View rules

Three-quarter views are not substitutes for true side views when profile geometry matters. Back views are not mandatory unless a shot uses them or rear design is unique.

Keep neutral lighting and clean backgrounds for identity sheets. Separate presentation art from production reference truth.

For an important close interaction, provide exact object and contact geometry. If the action changes state, include the smallest useful before/contact/after sequence.

## Reference roles

Assign each approved image a specific role, for example:

- `character_identity`
- `wardrobe_state`
- `vehicle_exterior`
- `vehicle_interior`
- `environment_geometry`
- `style_anchor`
- `prop_identity`
- `insert_contact`
- `changed_state`
- `continuity_state_geometry`
- `start_keyframe`
- `end_keyframe`

`continuity_state_geometry` is owned by `continuity-state-reference-director`: it carries source-locked terminal placement/orientation/pose/contact/object-state geometry and may include tightly scoped local changed-state evidence such as injury location or held-object state. Register/reuse it when supplied, but never promote it to character/environment master, style anchor, full changed-state appearance authority, or start/end keyframe.

One image may hold several facts, but each shot binding must state which role the image serves. Do not ask a reference to control an unrelated role.

## File budget

The budget is flexible. One ordinary scene may need no new visual; a complex chase may need several. Prevent duplicate or ornamental files without blocking necessary assets.

Before generation, declare:

```text
ASSET ID
ENTITY / STATE
SHEET TYPE
SHOTS PROTECTED
PURPOSE
EXISTING REFERENCES REUSED
WHY A NEW FILE IS REQUIRED
PLANNED FILE PATH
```

If the user approves a plan, that approves only the declared asset generation, not later shot production.

## Output modes

### Audit only

Return structured reference decisions and zero images.

### Prompt preparation

Return one paste-ready image prompt per declared sheet. Keep prompts independent and editable.

### Generation

Generate only after explicit authorization and within the declared count. Keep drafts temporary; promote accepted references only.

## Handoff

After approval, register:

- stable entity ID
- artifact ID and content hash
- version and state label
- reference roles
- protected shots
- replaced or superseded versions

Do not create duplicate manifests. Register the accepted reference roles/version in the project's existing production record or active project history/state; do not invent a separate database requirement.
