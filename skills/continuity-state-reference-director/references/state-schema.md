# Terminal State Schema

Use this reference when the terminal handoff is spatially complex, partially occluded, involves several subjects, vehicles, difficult contacts, or several state-changing events near the end.

## Table of contents

1. Evidence source model
2. Character state schema
3. Object/environment schema
4. Camera history schema
5. Confidence rules
6. State-change replay
7. Ambiguity rules
8. Example

## 1. Evidence source model

Treat late-video evidence as a timeline rather than one privileged frame.

- `COVERAGE_SOURCE`: latest late moment that reveals the useful spatial layout.
- `TERMINAL_SOURCE`: last readable moment that proves the latest visible state.
- `INTERMEDIATE_CHANGE`: every continuity-relevant action between those moments.
- `LEDGER_PRIOR`: incoming authoritative continuity before the extracted clip.

Compute:

`TERMINAL_STATE = LEDGER_PRIOR + COVERAGE_VISIBLE_STATE + INTERMEDIATE_CHANGES + TERMINAL_VISIBLE_STATE`

Do not double-count a change already completed before the coverage source.

If terminal evidence contradicts committed canon, record the contradiction rather than silently replacing canon.

## 2. Character state schema

For each continuity-relevant character:

```text
ENTITY ID / NAME
PRESENCE
- in world: yes/no/unknown
- visible at terminal: yes/no/partial

POSITION
- world zone:
- relation to stable landmark(s):
- approximate spacing to other subjects when useful:
- elevation / plane: ground | platform | wall | air | hanging | vehicle | other

ORIENTATION
- torso/pelvis heading:
- shoulders if materially twisted from pelvis:
- head/gaze heading:
- resulting screen direction under previous camera: history only

POSE / SUPPORT
- standing | crouched | kneeling | seated | prone | supine | hanging | airborne | supported by [contact]
- seating depth when seated: edge/front/middle/back/unknown
- body lean: forward/back/left/right/neutral + degree if important
- weight-bearing/support points:
- balance/recovery state:

MOTION / ACTION PHASE
- static | accelerating | translating | rotating | falling | rising | being pulled | landing | recovering | other
- world motion vector:
- immediate action phase at cut:

LOAD / CONTACT
- grapple/contact partner:
- tether/cable/weapon connection:
- tension: slack | taut | compressive | supporting | unknown
- contact points:
- source-visible geometry notes: subject centroid/zone, critical joint/support/furniture relationships when needed for card audit

HANDS / OWNERSHIP
- left hand:
- right hand:
- held/attached objects:

POWER / EFFECT STATE
- active source:
- target/contact:
- persistence:
- structural representation for state board:

PERFORMANCE / CHANGED STATE
- expression/arousal that must not reset:
- injury:
- wet/dirty/bloody/burned/transformed state:
- wardrobe damage/change:

EVIDENCE
- confidence status:
- timestamp/source:
- notes:
```

Do not use this schema to re-describe stable facial identity, hairstyle detail, costume construction, or project style. Those belong to approved references.

## 3. Object/environment schema

Track only continuity-relevant facts:

```text
LANDMARK / OBJECT ID
- stable or changed-state:
- world position / zone:
- orientation:
- owner/contact if any:
- open/closed/broken/wet/burning/empty/etc.:
- movement state:
- confidence + evidence:
```

Environment state can include:

- door/window breach;
- broken cover/railing/table/vehicle part;
- debris field;
- puddle/wetness;
- fire/smoke/fog/dust;
- power-created obstruction;
- moving platform/vehicle speed and heading;
- persistent light source state when continuity-critical.

Stable environment geometry is still owned by the environment master/stage map. The terminal state only records changes and current placements.

## 4. Camera history schema

Store separately:

```text
PREVIOUS CAMERA — HISTORY ONLY
- world side / axis side:
- approximate camera world position:
- height:
- angle/viewpoint:
- shot size:
- primary movement:
- subject movement relative to camera:
- resulting screen directions:
- state at exact cut: camera moving/settled; subject moving/settled
```

This information helps diagnose screen-direction changes but does not bind the next opening composition.

## 5. Confidence rules

### TERMINAL_CONFIRMED
Use only when the terminal readable evidence directly shows the fact.

### UPDATED_BY_ACTION
Use when an action after the last wide/coverage view clearly establishes a new fact even if the final composition hides it.

Example: a close shot shows Drake attach a tendril to Nia's right ankle; final frame shows only Nia being pulled. The attachment is `UPDATED_BY_ACTION`.

### LAST_CONFIRMED
Use when the entity leaves frame but no later event establishes a different state.

Example: the dropped chip packet was last visible by the parapet and no action moves it.

### UNKNOWN
Use when later action could have changed the fact but evidence cannot resolve it.

Do not guess. Either:

- omit exact geometry from the board;
- mark the state intentionally open;
- recover evidence from an earlier/later source;
- ask the user only when the dependent next action requires exact truth.

## 6. State-change replay

Write late changes in timestamp order before summarizing the final state.

Example:

```text
25.2s — coverage: Nia left of vent; Drake beside water tower; chip packet foreground-left.
26.4s — Nia moves toward center and turns torso toward Drake.
27.6s — Drake fires tendril from right arm.
28.1s — tendril visibly attaches to Nia's right ankle.
28.5–29.4s — Drake pulls; Nia becomes airborne and travels toward him, head looking back.
29.6s — last readable terminal evidence before fade.
```

The terminal ledger must reflect the 29.6s state, not the 25.2s wide composition.

## 7. Ambiguity rules

- Occlusion does not equal disappearance.
- Off-screen under the new opening camera does not equal a new world position.
- Screen-left/right is never stored without camera qualification.
- A close-up cannot prove unseen prop/environment state, so carry the last confirmed state unless a later action changes it.
- Motion blur can prove direction but may be too weak to prove exact limb/contact geometry.
- Fade/black frames are not state evidence.
- If the clip cuts to a wholly different location before ending, determine whether that new location is the actual story handoff or merely an editorial tag. Do not merge two spaces.
- If a character changes identity/look because of generation drift, do not encode that drift as continuity identity. Use the approved identity reference and flag the render mismatch.

## 8. Example terminal handoff

```text
NIA
- position: center-right roof zone, roughly 4 m from water tower
- elevation: airborne ~0.8 m
- torso: rotating world-southeast
- head/gaze: back toward Drake
- support: no ground contact
- motion: being pulled world-east toward Drake
- contact: neutralized structural equivalent of tendril attached to right ankle, taut
- hands: free
- performance: winded, alert; joking expression gone
- confidence: terminal pose TERMINAL_CONFIRMED; ankle attachment UPDATED_BY_ACTION

DRAKE
- position: rear-right beside water tower
- elevation: grounded
- torso: toward Nia
- stance: wide, braced
- right-side power connection: taut toward Nia
- confidence: position LAST_CONFIRMED; pull action UPDATED_BY_ACTION

CHIP PACKET
- position: foreground-left puddle
- state: dropped/crumpled
- confidence: LAST_CONFIRMED
```
