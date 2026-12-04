# Camera Library

Read this reference when assigning camera movement, compound trajectories, follow or reveal behavior, axis changes, or motion risk. It defines camera vocabulary; model-specific limits belong in `model-profiles/`.

## Contents

- Shot sizes and angles
- Camera trajectories
- Reveal modes
- POV, reactions, and depth
- Primary trajectory rule
- Axis and continuity
- Cut connection
- Prompt-facing camera grammar
- Model-neutral risk

## Shot sizes and angles

Use the smallest frame that carries the beat:

- **Extreme wide / wide:** geography, scale, isolation, arrival, aftermath.
- **Medium wide / medium:** bodies in action and working coverage.
- **Medium close-up / close-up:** reaction, recognition, decision, turn.
- **Extreme close-up:** one decisive detail or emotional peak.

Use angle for meaning:

- eye level: neutral relationship;
- low angle: power, threat, or vulnerable upward POV;
- high angle: smallness, defeat, exposed geography;
- dutch/canted: instability or broken orientation;
- OTS / over-the-hip: relationship, eyeline, power through foreground depth;
- bird's-eye: fate, pattern, or geography.

## Camera trajectories

### Hold

Lock the camera. Use when an event must happen to the frame: a shadow travels across a face, a body wipes the lens, a silhouette forms, or a character enters fixed architecture.

### Push-in

Advance toward the subject as truth, pressure, or recognition approaches. Avoid pairing it with the subject advancing at the same rate, which can cancel the visual change.

### Pull-back

Retreat to reveal context, distance, abandonment, or scale. The widening frame must reveal something meaningful.

### Rear follow

Travel behind a moving subject. Preserve distance and travel direction. A gradual rise from boots to shoulders can be one coordinated trajectory when the target model permits it.

### Lead / retreat track

Move backward ahead of the subject while facing them. Use when the face matters during approach. Protect the route and avoid unexplained speed drift.

### Lateral track

Travel parallel to the subject. Match speed and keep screen direction stable. Background parallax and accidental axis crossing increase risk.

### Low track

Track at knee height or below to emphasize speed, feet, wheels, contact, or threat. Preserve ground geometry.

### Arc

Travel through part of a circle to change relationship or reveal depth. A visible arc may cross the axis because the audience sees the transition.

### Orbit

Sustain a larger circular path. Use sparingly for encirclement, intimacy, disorientation, or display. Keep the subject orientation independent from camera travel: moving the camera never turns the character.

### Crane / rise and descend

Change height to reveal scale, power, geography, or a destination. A rise or descent may accompany another trajectory only when it is a gradual subordinate component of the same physical path.

### Gaze-connected move

Let attention travel within one shot from a face or eyeline to the observed object. Keep the causal gaze readable and avoid an independently timed flourish.

## Reveal modes

- **Continuous reveal:** one shot travels through fragments to the whole. The camera stalks; no cuts.
- **Assembled fragments:** two to five separate detail shots build the whole. The editor assembles; each cut must remain legible.

Do not describe an assembled fragment sequence as one continuous camera move.

## POV, reactions, and depth

- **Look-out POV:** place the camera at a character's eye position to show what they see. Use when the observed person or space owns the beat.
- **Look-down POV:** show the character's own hands, body, or object from their eye position. Use when disorientation or self-checking owns the beat.
- Build a POV chain as: character looks → what they see → reaction. Match camera height and facing to the character.
- Give a strong reaction aimed at another character its own near-frontal close-up from the target's position. Do not weaken it in a crowded profile two-shot.
- Stage in depth with foreground, midground, and background. Use dirty OTS, over-the-hip, or foreground bodies to preserve relationship, power, and generation-safe occlusion.
- Keep the lead closer, sharper, or more compositionally dominant; let secondary figures remain present without competing.

## Primary trajectory rule

Give every MOTIVATED shot one primary trajectory. Permit one subordinate adjustment only when it is continuous, causally unified, axis-safe, similarly timed, and allowed by the selected model profile.

Usually compatible:

- rear follow + gradual rise;
- retreat track + gradual lower;
- arc + slow push closer;
- controlled handheld base + small reframing.

Usually split:

- crane + whip;
- orbit + hard direction reversal;
- track + independently timed crash zoom;
- whip + impact shake + snap zoom;
- any compound that changes subject, axis, and speed at different moments.

Kinetic impulses are a separate post layer unless the installed Kinetic Camera Director explicitly supplies another safe split.

## Axis and continuity

- Establish the axis between facing subjects or along dominant travel.
- Keep shot/reverse-shot eyelines complementary.
- A visible move can cross the axis; an invisible cut across it is a deliberate break and must be declared.
- Preserve screen direction through cuts unless the reversal is shown.
- Match movement direction and approximate speed across a cut.
- Keep camera position and character facing as separate facts.
- Re-anchor position, facing, and landmarks after each cut.

## Prompt-facing camera grammar

Use standard filmmaking language in a consistent order so a downstream video model receives one deliberate camera instruction rather than a bundle of suggestions. This is output grammar, not a new camera vocabulary.

### Camera contract

For each shot, state only the fields that matter, in this order:

1. **Edit boundary** — `CUT TO`, `CUT BACK TO`, or `CONTINUOUS — NO CUT` when the edit relationship must be explicit.
2. **Framing** — one primary size: extreme wide, wide, medium wide, medium, medium close-up, close-up, extreme close-up, OTS, POV, or insert shot.
3. **Angle / viewpoint** — profile, frontal, three-quarter, high/low angle, over-the-shoulder side, camera-left/right, behind subject, subject POV.
4. **Camera behavior** — static/fixed, push-in, pull-back, tracking, rear follow, lead/retreat track, lateral track, pan, tilt, arc, orbit, crane, controlled handheld, or a kinetic specialist instruction.
5. **Path / direction** — where the camera travels and its relationship to the subject.
6. **Subject geometry** — where the subject faces or moves, screen direction, target position, and any axis-critical relationship.
7. **Start → end frame** — when the movement or reveal depends on a specific endpoint.

A compact prompt-facing header can therefore read:

```text
CUT TO — INSERT SHOT / EXTREME CLOSE-UP — STATIC CAMERA.
```

or:

```text
TRACKING SHOT — low side profile. Camera tracks parallel left-to-right at the subject's walking speed, beginning full-body and ending medium.
```

Do not stack alternatives (`insert / medium close`, `wide or medium`, `pan/track`) when the shot is meant to be controlled. Choose the camera.

### Required cut vs continuous reframing

An **insert shot** is an editorial cut to a detail. If the detail must be seen, make the cut explicit and give the insert its own numbered shot. If the camera stays in the same shot and changes attention by push, pan, tilt, rack focus, or gaze-connected movement, name that continuous behavior instead; do not call it an insert.

When returning from a required insert to the previous setup, use `CUT BACK TO` when the return setup is itself continuity-critical. Re-anchor the subject position, facing, hand/prop state, and screen direction after the cut.

### Static camera

When stillness is important, say `STATIC CAMERA` or `FIXED CAMERA`. If generation risk is high, reinforce it in plain language: the camera remains motionless for the duration of the shot; only the subject or scene elements move within the locked frame. Do not pair `STATIC` with tracking, dolly, pan, tilt, arc, crane, or orbit instructions.

### Moving camera

Name the standard move first, then the path. Examples:

- `TRACKING SHOT — side profile. Camera tracks parallel with the subject from left to right.`
- `REAR FOLLOW — camera follows directly behind the subject at matched speed.`
- `LEAD / RETREAT TRACK — camera moves backward ahead of the subject while maintaining a frontal view.`
- `DOLLY IN — begin medium and advance slowly to a close-up.`
- `PAN RIGHT — fixed camera position rotates right to reveal the doorway.`
- `ARC — camera travels clockwise around the subject from frontal three-quarter to profile.`

For meaningful travel, describe what remains in view or what becomes revealed as the move progresses.

### Camera side and target alignment

When an action depends on facing or aim, protect the physical line explicitly. Example: a character using a remote toward a television should be blocked as `character faces TV; remote and eyeline point toward TV; TV remains physically ahead of the character; camera views from the side/three-quarter side.` A front-facing character image is not permission to place the target behind them.

Keep these as separate facts:

- camera position;
- character facing;
- character travel direction;
- target/object position.

The camera moving around a subject never rotates the subject automatically.

### Intentional openness

Most production shots are declared. Leave a camera property unspecified only when the user or owning specialist explicitly wants model-led discovery. Mark that omission in the Blocking plan as intentional so downstream stages do not mistake a missing camera instruction for creative permission.

## Cut connection

Make one shot prepare the next:

- rear follow ends near the hand → next shot begins on the hand;
- arc reveals a doorway → next shot enters it;
- gaze drops → next shot descends toward the observed object;
- subject falls frame-right → next shot continues frame-right;
- vehicle enters a tunnel → next shot inherits its travel direction.

Cut before motion dies or continue useful movement through the last frame. Avoid paying for a frozen tail.

## Model-neutral risk

- **SAFE:** locked frame or one slow, simple trajectory.
- **CAUTION:** controlled compound trajectory, substantial parallax, multiple interacting subjects, or small axis transition.
- **HIGH:** long orbit, rapid direction change, complex crowd movement plus moving camera, or several independently timed changes.
- **KINETIC:** an abrupt lens impulse motivated by physical force or a clear editorial attention shift, such as impact shake, recoil, collision jolt, violent bank, whip, snap zoom, or force-thrown camera. The depicted event alone does not make the shot kinetic. Consult Kinetic Camera Director and split GENERATE from POST.

When no model is named, prefer SAFE; use CAUTION only when the shot's meaning clearly requires it; split HIGH; treat every kinetic impulse through the kinetic workflow.
