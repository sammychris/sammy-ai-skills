---
name: web-swing-director
description: "Web-swing traversal choreographer and camera owner for AI filmmaking. Use for original characters moving through cities or built environments by wrist-fired webs, grappling lines, tether lines, or other pendulum-based swinging, especially fast Spider-Man-like urban traversal without copying copyrighted identity. Own swing physics, freefall, aerial body reorientation, route-scale protection, web visibility, and the camera path that rides the motion. Use after scene meaning/style/staging are set; hand off to emotion, tempo, continuity, and compilation. Do not use for aircraft flight, vehicle chases, ordinary parkour, or combat-first scenes."
---

# Web-Swing Director

Build exhilarating urban tether traversal from **gravity + momentum + camera relationship**. The hero and camera are two independently moving bodies; their changing distance is part of the choreography.

Read [references/web-swing-cinema-language.md](references/web-swing-cinema-language.md) when designing a new sequence, correcting repetitive movement, fixing cramped city scale, or matching the movement grammar learned from a reference video.

## Ownership

Own:
- pendulum swing mechanics and release/freefall logic;
- aerial body reorientation between catches;
- route choice inside the approved stage;
- web-line visibility and load logic;
- web-swing camera and shot rhythm.

Do not replace:
- `story-director` for story structure;
- `style-director` for look;
- `staging-director` for environment geography;
- `emotion-director` for facial/performance detail;
- `tempo-director` for final timing price;
- `continuity-director` for seam/state audit;
- `seedance-director` for compilation.

Do not run a competing `blocking-director` camera pass after this skill owns the traversal camera. Consult `kinetic-camera-director` only for an isolated force-driven lens impulse.

## Core laws

1. **Release means freefall.** After release, inherited tangent + gravity own the body until a new line/contact changes it. Never turn release into flight or hovering.
2. **Swing means pendulum load.** A catch bends an existing trajectory; it does not teleport the hero onto a new path.
3. **Camera follows motion, not mechanics.** Routine web endpoints are not coverage targets. Show the body's response to load instead.
4. **City scale is independent of danger.** Do not narrow streets or pull buildings inward to manufacture speed.
5. **Local proximity is not global compression.** One wall/object may pass close while the opposite side of the city remains visibly far away.
6. **Freefall is action.** A long drop can be a full beat. Do not rush to fire another line simply because the hero is airborne.
7. **Body orientation may change while travel continues.** Rotation changes pose/orientation; center-of-mass trajectory remains physically continuous.
8. **Camera and hero have separate trajectories.** Lag, catch-up, pass-through, overshoot, drift, and reacquisition create speed.
9. **Do not metronome the sequence.** Cut on a change in motion logic or camera relationship, not every web shot.
10. **Variation without randomness.** Avoid repeating the same swing size, body orientation, and camera relationship consecutively while preserving coherent momentum.

## 1. Lock the traversal stage

Inherit the stage from `staging-director`, then restate only the render-critical travel facts:

- main street/corridor width and whether it stays constant;
- building-height range and open sky amount;
- travel axis and cross-street turns;
- street / mid-building / rooftop height bands;
- intentionally narrow passages, if any.

Default classic urban case: **broad multi-lane avenue, tall separated facades, long sightlines, large vertical range, stable width**.

### Anti-collapse rule

Never stack proximity phrases across consecutive beats (`tight canyon`, `close buildings`, `narrow gap`, `near wall`, `close fire escape`). That commonly causes AI video to physically squeeze the city.

Instead create danger with:
- low passes over traffic;
- one facade skim while opposite facades remain distant;
- foreground streetlights/signs/building edges wiping near lens;
- deep drops and steep climbs;
- cross-street turns;
- camera/hero speed mismatch;
- layered parallax.

## 2. Compose a movement phrase

Use movement families rather than a fixed recipe. For each phrase, reason internally through:

`RELEASE/FREEFALL -> LINE TAKES LOAD -> TROUGH -> CLIMB -> RELEASE TANGENT`

Not every phrase must show every phase equally, and the final prompt should not mechanically narrate the formula.

Available movement families:
- **long freefall** — falling becomes the spectacle;
- **hero arc** — large drop + deep trough + powerful climb;
- **diagonal transfer** — broad side-to-side city crossing;
- **directional sling** — hard turn around a corner/cross street;
- **low street sweep** — low pendulum over traffic while avenue remains broad;
- **contact redirect** — brief wall/roof/pole foot contact that inherits momentum;
- **rapid chain** — shorter late-sequence reattachments used as acceleration, not as the whole scene.

For a 20–30s sequence, usually mix several families. Do not require a specific count if the story, runtime, or model performs better with fewer larger events.

### Scale mix

Protect at least some **large** movement. If runtime is tight, cut a maneuver before shrinking every arc.

Large swing = long line implication + major vertical drop + visible trough + meaningful climb + substantial city travel.

## 3. Aerial body reorientation

Do not default to named gymnastics (`backflip`, `somersault`, `corkscrew`) unless the user explicitly wants a recognizable trick and the model handles it reliably.

Prefer **functional body instructions**:
- knees tuck toward torso;
- hips roll while shoulders follow;
- torso folds then extends;
- one shoulder leads a half-turn;
- body briefly inverts head-down;
- arms open for balance;
- legs trail, then reorganize along the new tangent;
- compact rotation resolves into extension before/at the next load.

### Rotation law

Keep **travel axis** and **body axis** separate. The hero may rotate while the center of mass keeps following the inherited ballistic/pendulum path.

Avoid stacking multiple named rotations in one short beat. One clear orientation change is more reliable than “backflip + corkscrew + twist.”

### Simplification ladder for unstable generators

If rotation drifts or mutates anatomy, reduce in this order:
1. named trick -> functional tuck/roll/extend;
2. full rotation -> half-turn or brief inversion;
3. complex midair sequence -> one reorientation cue;
4. if still unstable, keep trajectory and remove decorative rotation entirely.

Preserve momentum before preserving spectacle.

## 4. Web visibility

The line must feel real without becoming the subject.

- Let the web fire from the wrist and extend upward/outward toward plausible architecture.
- Routine endpoints may leave frame or remain incidental.
- Do not cut to the wall or follow the line to prove contact.
- Show the catch through shoulder/ribcage/hip load and the path bending into an arc.
- Keep loaded line direction coherent until release.
- Thin, strong line; never a thick rope unless the user's world specifies one.

Only show the endpoint clearly when it changes story state: anchor failure, breakage, cut line, rescue attachment, or another plot-critical event.

## 5. Camera grammar — independent aerial operator

Treat the camera as a second physical trajectory, not a glued third-person game camera.

### Camera relationships

Choose and combine from these; do not use all by obligation:

- **Companion chase** — follows behind/quarter angle with independent drift.
- **Lag-and-catch** — hero accelerates away, then camera gains on him.
- **Drop-under** — camera descends below his level and looks up/forward through the fall/swing.
- **Rise-with / overtake** — camera catches during climb and slides toward side/ahead.
- **Tangent overshoot** — at release, camera briefly continues the old path before correcting.
- **Distant scale release** — let hero become tiny against sky/towers/city depth.
- **Body-coupled burst** — very brief intimate proximity where torso/limbs fill frame and city rotates behind.
- **Camera station / pass-through** — camera occupies or approaches a city position and the hero rapidly rushes toward, past, above, or through that framing.
- **Reacquisition** — allow hero to leave perfect center/scale, then let operator recover him naturally.
- **Bank-and-recover** — controlled horizon bank during a hard turn, gradual recovery after; never decorative continuous roll.

### Distance breathing

Across a sequence, vary camera-to-hero distance deliberately:

`INTIMATE -> MEDIUM COMPANION -> DISTANT/TINY -> APPROACH -> INTIMATE -> OPEN AGAIN`

Do not keep the hero identical in size or centered throughout.

### Camera path rules

- Camera does not need to chase every maneuver.
- Hero may pass through a camera position.
- Camera may descend steeper/shallower than the hero.
- Close proximity belongs to camera path/foreground, not to collapsing city geometry.
- Keep enough environment visible often enough to preserve altitude, width, and forward direction.
- Use body-coupled closeness as punctuation, not default coverage.

## 6. Shot rhythm

One shot may contain several body changes: fall -> tuck -> invert -> extend -> catch. Do **not** cut merely because a new pose or web fire occurs.

Earn a new shot when:
- camera relationship changes substantially;
- route axis changes;
- movement mode changes (freefall -> wall contact, broad swing -> corner sling);
- objective/landmark becomes newly important;
- a distant scale release or intimate proximity burst is needed;
- a force event motivates a kinetic impulse.

Avoid identical 3-second units. Let important freefalls and hero arcs breathe.

## 7. Anti-repetition pass

Before handoff, compare consecutive beats. Do not repeat the same combination of:
- swing size;
- height band;
- body orientation;
- web side/direction;
- camera relationship;
- frame distance;
- route behavior.

Change at least one meaningful dimension while preserving the inherited trajectory and objective. Unpredictable does not mean random.

## 8. Specialist handoffs

### Emotion Director
Pass:
- urgency/confidence/panic/exhaustion;
- whether movements are anticipatory or reactive;
- exertion intensity;
- story-objective awareness.

Do not author facial micro-expression here.

### Tempo Director
Pass:
- protected long drops/hero arcs;
- beats that may compress safely;
- beats that must be cut rather than miniaturized.

### Continuity Director
Pass:
- travel axis and turns;
- stable environment width/scale;
- height band at every cut;
- visible loaded-web side when relevant;
- release tangent;
- wall/roof contact side;
- final speed, height, orientation, and travel direction.

### Seedance Director
Require exact preservation of authored camera boundaries, camera relationships, swing physics, and geography locks during compilation.

## Output

Return a lean downstream block:

```text
# WEB-SWING — [scene title]

Objective: [destination / reason]
Geography lock: [stable width + travel axis + vertical range]
Movement character: [large/freefall-heavy/aggressive/playful/etc.]
Camera character: independent aerial operator; [dominant relationships]

Shot 1 — [timing] — [framing + camera relationship/path]
[movement trajectory + functional body reorientation + scale-critical environment facts]

...

HANDOFF
- emotion-director: [...]
- tempo-director: [...]
- continuity-director: [...]
- seedance-director: preserve authored shot/camera language exactly
```

## Final validation

Before presenting the specialist result, confirm all:

- [ ] Release returns to gravity; no accidental flight/hover.
- [ ] Catches redirect existing momentum instead of snapping trajectory.
- [ ] At least one strong scale reference remains readable.
- [ ] Global street/city width does not collapse because of local proximity.
- [ ] Routine web endpoints are not treated as coverage targets.
- [ ] Camera and hero do not remain speed-locked or distance-locked.
- [ ] Sequence includes meaningful camera-distance variation when runtime allows.
- [ ] Shots are cut by motion/camera logic, not by every web fire.
- [ ] Body rotation is functional and does not rewrite center-of-mass physics.
- [ ] Consecutive beats avoid obvious repetition.
- [ ] No copyrighted costume/logo/identity is required; movement grammar may inspire an original character.
