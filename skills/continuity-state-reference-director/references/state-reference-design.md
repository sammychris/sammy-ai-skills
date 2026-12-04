# Continuity State Reference Visual Design

Use this reference whenever preparing, generating, or auditing a Continuity Card.

## 1. Purpose

A Continuity Card is a **state control artifact**, not a storyboard, beauty frame, start frame, or identity reference.

It communicates:

- exact current placement and spacing;
- pose/support and seating depth;
- body/head orientation;
- current contact/attachment/load;
- continuity-critical props and damaged geometry;
- current local changed appearance such as injury, blood, dirt, wetness, torn clothing, or held object;
- current motion direction only when needed.

It must carry as little authority as possible over identity, project style, environment finish, lighting, palette, lens, and the next camera.

## 2. Absolute rule — source geometry is not negotiable

When source evidence visibly contains a state fact, preserve it directly.

Do not re-stage:

- where someone sits on a seat;
- how far forward/back they sit;
- body lean;
- feet/knee/hip/shoulder/elbow/hand/head relationships;
- standing/crouching/hanging support points;
- person-to-person spacing;
- person-to-furniture relationship;
- contact/grapple/tether points;
- prop position/orientation;
- continuity-critical furniture and landmark boundaries.

A clean clay reconstruction that changes any of these is worse than an ugly accurate trace.

## 3. Visual source hierarchy

Choose in this order.

### A. Source-locked Continuity Card — default

Use when one source frame contains the required terminal geometry.

Transform that exact frame into a neutral structural representation. Preserve geometry pixel-for-pixel in composition; only simplify appearance.

### B. Evidence Composite Card

Use when no single frame contains all terminal truth.

Combine:

- the latest source frame that proves broad layout;
- exact later source crops/frames that prove terminal updates;
- concise callouts saying which later facts supersede the broad-layout panel.

The panels are **simultaneous state evidence**, not sequential storyboard beats.

### C. State Map + source details

Use when terminal geography cannot be represented clearly by available camera views.

The map encodes world placement/facing/attachments; source panels preserve actual pose/contact/appearance-change evidence.

### D. Synthetic reconstruction — last resort

Use only when the dependent next clip genuinely requires a unified structural view that source evidence cannot provide.

Requirements:

- use source images as image-edit/reference inputs;
- do not reconstruct from prose alone;
- run full Geometry Fidelity Audit;
- reject on any staging-relevant mismatch.

Never default to a fresh text-to-image clay room.

## 4. Continuity Card layout

Default one-card layout:

### MAIN STATE BOARD

Large panel. Source-locked geometry.

Use neutral grayscale/white/gray treatment to suppress style while retaining the exact source layout.

### CURRENT-STATE DETAIL PANEL

Use only when a local changed state matters.

Examples:

- cut beside LEFT eye;
- swelling below RIGHT eye;
- blood streak on cheek;
- torn right sleeve;
- wet/burned/dirty area;
- broken glasses;
- gun in right hand;
- device active under left hand.

Prefer the smallest exact source crop that proves the state. For a left-eye injury, crop the left eye/cheek region rather than the whole face when possible.

If there is no changed local appearance/state, omit the panel. Do not create decorative portraits.

## 5. Neutralization treatment

Preferred source-locked treatment:

- grayscale or near-grayscale;
- reduced texture/color authority;
- broad tonal simplification;
- restrained edge/contour emphasis;
- no beauty relighting;
- no depth-of-field addition;
- no crop/reframe that changes continuity relationships;
- no anatomy correction;
- no object replacement;
- no background redesign.

A clay/white-model look is acceptable only when achieved without moving geometry.

Use `scripts/build_source_locked_card.py` when a deterministic artifact is sufficient.

## 6. Current-state appearance and identity

The detail panel records **what changed**, not who the person fundamentally is.

Identity authority remains the approved character reference.

When exact changed appearance must persist in future shots:

1. record the change on the Continuity Card/ledger;
2. preserve its exact side/location from source evidence;
3. hand the change to Production Reference/character authority for a changed-state appearance reference when needed.

Do not allow a drifted generated face from the prior clip to replace the approved identity simply because it contains the injury.

## 7. State Map

Use only when necessary.

Show:

- subject markers/silhouettes;
- stable landmarks;
- world-facing arrows;
- current motion vector when necessary;
- object/damage positions;
- neutral attachment lines.

The map is world-state documentation, not a next-camera plan.

## 8. Contact State

Use only when difficult surviving contact is ambiguous in the main card, for example:

- hand-on-wrist grapple;
- tether attached to right ankle;
- half-inside vehicle doorway;
- two bodies interlocked;
- object pinched in a specific hand.

Prefer a direct source crop/trace of the contact. Synthetic contact geometry is last resort.

## 9. Labels and model-facing use

Short labels on the card may help humans, for example `A FATHER`, `B SAMMY`, `LEFT-EYE CUT`, `RIGHT HAND: GUN`.

Do not depend on the video model reading embedded text. Bind the card externally by role and state.

Example:

```text
@State01 = CONTINUITY STATE ONLY. Use source-locked placement, spacing, pose/support, body/head orientation, contacts, prop locations, changed geometry, and explicitly labeled local changed-state facts. Do not inherit identity, general costume design, palette, lighting, environment finish, lens, depth of field, or camera composition. @State01 is not the start frame.
```

## 10. Generation/edit instructions

### Preferred: deterministic transformation

Use the exact selected frame and create a neutral card without generative re-staging.

### If using an image-edit model

Supply the real source frame(s). State explicitly:

```text
Transform this exact source into a neutral continuity-state reference. Preserve the source geometry exactly: same subject locations, seating depth, body lean, joint positions, hand positions, contact points, furniture boundaries, spacing, and object placement. Do not re-pose, re-stage, recompose, repair anatomy, move furniture, or redesign the room. Change only surface appearance into neutral grayscale/white-clay/technical treatment.
```

If the edit moves continuity-critical geometry, reject it.

### Never use this as the default

```text
Create a gray room from this written state description...
```

That invites re-staging and is prohibited when source evidence exists.

## 11. Geometry Fidelity Audit — mandatory

Compare card and source evidence side-by-side.

### People

- same subject count;
- same world/screen zone under the evidence camera;
- same relative order and spacing;
- same standing/seated/crouched/hanging state;
- same seating depth: edge/front/middle/back;
- same weight-bearing/support points;
- same body lean;
- same feet/knees/hips/shoulders/elbows/hands relationship when visible;
- same torso facing;
- same head/gaze direction when relevant;
- same hand-object ownership;
- same contact/attachment point.

### Environment/objects

- same furniture boundaries that define blocking;
- same subject-to-furniture relation;
- same important landmark positions;
- same continuity-critical prop locations/orientations;
- same doors/openings/damage/debris state;
- no invented or removed staging-relevant object.

### Changed appearance

- correct character;
- correct body side;
- correct injury/damage location;
- correct held object/local device state;
- no invented injury or disappearance of a confirmed one.

### Firewalls

- no new identity design;
- no new environment design;
- no project style authority;
- no next-camera authority;
- not labeled or treated as start/end keyframe.

**PASS** only when every staging-relevant visible fact matches. If Father is visibly sitting on the front edge of a sofa, a card that places him deep in the sofa is `FAIL` even if every other element looks plausible.

## 12. Card selection examples

### Simple dialogue

Terminal frame shows both characters clearly and exact furniture relationships.

Use one source-locked Continuity Card.

### Injury close-up after a wide

Wide at 27s proves positions. Close-up at 30s proves a new cut beside left eye.

Use Evidence Composite Card:

- main wide neutralized from 27s;
- small source-derived left-eye crop from 30s;
- ledger states no position changed after 27s, or records any confirmed change.

### Fast fight ending in close-up

Last wide is outdated because both fighters move afterward.

Do not pretend the wide is terminal geometry. Use terminal source crops plus a State Map, or block exact synthetic geometry if evidence cannot establish it safely.
