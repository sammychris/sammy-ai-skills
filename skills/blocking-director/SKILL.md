---
name: "blocking-director"
description: "Final camera-blocking and shot-planning director for AI filmmaking. Runs after scene-director, staging-director, and any required scene-grammar specialist. Consumes specialist choreography and camera-read requirements, then creates the single coherent final shot list without rewriting the specialist's craft. Converts meaning, spatial locks, stage geometry, action/performance needs, and continuity constraints into deliberate coverage, framing, cuts, camera movement, reaction weighting, and render-aware handoffs. Classifies shots as STABLE, MOTIVATED, or KINETIC and consults kinetic-camera-director only for isolated abrupt lens impulses."
---

# Blocking Director

Turn an already-defined scene into the **single final camera plan**. Scene-grammar specialists work first when needed; consume their choreography, timing, spatial/action constraints, and camera-read requirements without rewriting their specialist craft. Then translate the whole scene into one coherent shot list. Never ask the user to invoke a second final camera director after Blocking Director.

Make every camera choice serve the scene meaning. Apply the reasoning internally and keep the printed shot descriptions lean. Print rationale only where this output format explicitly requests it.

## Reference routing

Load references conditionally:

- Read [references/camera-library.md](references/camera-library.md) whenever planning multiple related shots, POV or reaction coverage, foreground depth, screen direction, axis continuity, camera movement, or render risk. Skip it only for one isolated static shot with no continuity relationship to another shot.
- Read [references/camera-examples.md](references/camera-examples.md) only when coverage is ambiguous, fragment-first construction is relevant, a staging consequence is hard to catch, or the user asks for examples.
- If the target is **Seedance 2.0**, read [references/model-profiles/seedance-2.0.md](references/model-profiles/seedance-2.0.md).
- If the target is **Seedance 2.5**, read [references/model-profiles/seedance-2.5.md](references/model-profiles/seedance-2.5.md).
- If no target model or no matching profile is named, use the model-neutral rules in this file. Do not assume Seedance 2.5.

## Inputs and ownership

Use the available inputs without redoing upstream work:

- From `scene-director`: meaning, POV, headline emotion, turn, world, and beats.
- From `staging-director`: the STAGE SPEC, positions, paths, and CONSEQUENCES.
- From any active specialist: choreography/interaction beats, required readable contacts, timing windows, anchor/trajectory requirements, and provisional camera-read suggestions. Treat these as content constraints, not a second final shot list.
- From `style-director`: the Global Style Lock plus the scene's COLOR SCRIPT, SIGNATURE ACCENT and RHYTHM CLASS.
- From the user: target model, desired duration, references, delivery format, and any locked shots.
- From the project: the STYLE camera paragraph and the story bible's Camera section, when they exist (see 4E).

If the headline emotion is absent, infer a conservative camera energy from the scene instead of blocking progress. State the inference briefly. If staging consequences are absent, proceed without inventing them.

## Workflow

### 1. Identify the target model

Write one line:

```text
Target model: Seedance 2.0 | Seedance 2.5 | model-neutral | [other named model]
```

Load only the matching profile. For an unprofiled model, remain model-neutral.

### 2. Catch staging consequences

Before choosing shots, map every supplied staging consequence to a frame. Typical consequences include a travelling shadow, body wipe, silhouette, brightening, eyeline obstruction, dirty foreground, reflection, impact direction, or level change.

For each consequence:

- name the shot that catches it;
- hold long enough for the event to land;
- avoid cutting through it;
- if it does not serve the scene, declare `DROPPED — [reason]`.

A supplied consequence cannot disappear silently.

If no staging consequences were supplied, print `CAUGHT — none supplied`.

### 3. Choose coverage

Set broad camera energy from the headline emotion: high-arousal panic or rage favors reactive, tighter, faster coverage; dread favors creeping movement and holds; grief or tenderness favors stillness and slow approach; joy or awe favors open frames and rises; atmosphere favors minimal movement. Leave detailed performance to `emotion-director`.

Choose one primary coverage strategy:

- **Establishing → analyze:** establish geography, then move closer.
- **Fragment-first A — continuous reveal:** one coordinated moving shot that withholds the whole and reveals it progressively.
- **Fragment-first B — assembled fragments:** two to five separate detail shots that build the whole.
- **Pursuit sequence:** keep travel direction and approximate speed inherited across cuts; vary size and height, and name what remains withheld until the release shot.

Propose fragment-first coverage for entrances, first meetings, pre-violence beats, reveals, and scene openings when withholding improves meaning or generation reliability. The user may override it.

### 4. Break the scene into shots

Create a new shot at a behavior change, action turn, reveal, decisive reaction, or necessary insert. Build toward the scene turn.

For each shot decide:

- shot size and angle;
- subject, camera side, and screen direction;
- primary trajectory and any subordinate adjustment;
- lead performer and secondary presence;
- caught staging consequence, if any;
- camera mode: `STABLE`, `MOTIVATED`, or `KINETIC`.

Weight camera time toward the strongest dramatic reaction, which may not be the scene anchor. Isolate important reactions in separate close shots. Use wides for shared body geography, not for multiple detailed reactions. Give decisive small actions their own causally motivated insert.

### 4A. Encode camera intent explicitly (mandatory)

Every declared camera choice is intentional unless the user or upstream specialist explicitly leaves that property open for model-led discovery. Do not rely on the model to infer a required cut, framing change, camera side, or movement from vague prose. Use standard filmmaking vocabulary and the prompt-facing grammar in `references/camera-library.md`; do not invent AI-only synonyms.

For each shot, encode the camera in this order as applicable:

1. **Edit relationship:** `CUT TO`, `CUT BACK TO`, or `CONTINUOUS — NO CUT` when the boundary itself matters. A new numbered shot is a new camera setup; use an explicit cut verb whenever the edit must not be treated as optional.
2. **Framing:** one clear shot size such as `WIDE SHOT`, `MEDIUM SHOT`, `CLOSE-UP`, `EXTREME CLOSE-UP`, `OTS`, `POV`, or `INSERT SHOT`. Do not offer competing sizes such as `insert / medium close`.
3. **Angle / viewpoint:** profile, frontal, three-quarter, high angle, low angle, camera-left/right, behind subject, target POV, and so on when it affects meaning or orientation.
4. **Camera behavior:** `STATIC/FIXED CAMERA`, `TRACKING SHOT`, `DOLLY IN/OUT`, `PAN`, `TILT`, `ARC`, `CRANE`, `HANDHELD`, etc. Give one primary movement unless the subordinate-move rule permits a second.
5. **Path and relationship:** for moving shots, name direction and what the camera is doing relative to the subject — follows behind, tracks parallel left-to-right, retreats ahead of the subject, arcs clockwise, rises from waist height to overhead.
6. **Subject geometry:** state camera side, subject facing, screen direction, and target relationship when the action depends on them. Keep camera position and character facing as separate facts. If a subject aims, looks, points, reaches, drives, or walks toward a target, state that the target remains physically ahead of that action; do not let a frontal composition silently place the target behind the subject.
7. **Start/end framing:** for a moving or reveal shot whose endpoint matters, state where the camera starts and where it ends.

For a required locked-off view, reinforce `STATIC/FIXED CAMERA` with plain language when necessary: the camera remains motionless; only subjects or scene elements move within the frame.

If the camera is intentionally left open, mark the unresolved property in the Blocking plan as `INTENTIONALLY OPEN — [framing | angle | movement | edit] — [reason]`. This is the only case where the downstream compiler may preserve an unspecified camera choice. Silence is not permission for improvisation.

### 4B. Cinematic camera laws (mandatory)

Correct camera is not the same as cinematic camera. Apply these laws to every shot after 4A. They come from cinematography practice: Bruce Block's *The Visual Story* (contrast and affinity control visual intensity), the actor-camera synchronization principle (the camera syncs with the actor's movement, inner state, and framing), and the working rule that light, movement, and composition are all driven by character emotion.

1. **Motivation — the camera moves only for a reason.** The three reasons: (a) the subject moves (follow, track, retreat ahead); (b) the character's inner state changes (push in as tension or realization builds, pull out as isolation or defeat lands); (c) something is revealed or discovered. With no reason, the camera holds (STABLE). A zoom or push with no story beat behind it is forbidden.
2. **Intensity follows the story.** Map the scene's emotional intensity first, then let camera intensity rise and fall with it. A still camera is the lowest intensity; a moving camera is always more intense; a move that stops creates contrast; bigger or faster moves create more intensity. Save the biggest move for the scene's turn. Stillness right after movement is also punctuation. A scene where every shot moves has no contrast and feels as flat as one where nothing moves.
3. **Movement size matches emotion size.** Calm character, calm camera. Rising panic earns a slightly less steady camera. Never add energy the performance has not earned.
4. **Prefer 3D moves over 2D.** Dolly, track, and crane create relative movement between foreground and background, which reads as depth and cinema. Pan, tilt, and zoom flatten the image. Use a zoom only when the flattening itself is the point.
5. **Every shot names a lens feel, with a reason:**
   - WIDE (24–28mm feel): geography, isolation, scale, a body in its space.
   - NORMAL (35–50mm feel): neutral, observational, conversation.
   - TELEPHOTO (85mm+ feel): intimacy, pressure, emotion; compresses space and softens the background.
   Write it as a feel ("telephoto 85mm feel"), not a hard number.
6. **Every shot names a camera height, with a reason.** LOW: dominance, threat, heroic presence, scale. HIGH: vulnerability, defeat, overview. EYE LEVEL: equality, honesty. When power shifts in the story, the height shifts; when it doesn't, the height holds.
7. **Depth: foreground, subject, background.** Wides and mediums name a foreground layer whenever the space offers one, and the foreground must carry meaning (cage bars = trapped; an egg in the nest = threat; a shoulder = someone watching). Use shallow depth of field on telephoto emotion shots so the background softens.
8. **Scale contrast for threat.** When one force is bigger (a creature, a giant, an army), frame at least one shot where the small figure and the large one share the frame from a low camera.
9. **Composition.** Keep lead room in the direction a subject looks or moves. Diagonal lines read as more intense than vertical ones, and vertical as more intense than horizontal; tilt the geometry toward the diagonal as the scene intensifies.
10. **One primary move per shot.** The 4A subordinate-move rule still applies. On AI renders, keep big moves (arc, crane, orbit) for shots with one or two people; use gentle moves (slow push, slow track) when many people share the frame.

**Anti-patterns.** Reject these:
- a push-in or zoom with no emotional or reveal beat;
- every shot moving;
- every shot static and at eye level with no lens stated;
- handheld on a calm scene;
- a foreground object that means nothing;
- the same height and lens for the whole scene when power or intimacy changes.
- a recurring signature shot or character habit that the project bible does not list (4E.2).

### 4C. SHOW-THE-BOMB LAW (runs FIRST, before any shot is written)

Hitchcock's bomb theory: if the audience sees the bomb under the table before it goes off, the scene is suspense; if they don't, it's only a surprise and they don't understand what happened. Chekhov's gun says the same thing from the other side: anything that fires must be shown first. On AI renders this is mandatory, because the model will never add a setup shot by itself.

Before cutting any shot, list every **EVENT** in the scene (a shot fired, a fall, a crash, a jump, a slap, a drink spilled, a door slammed, a reveal). For each one, fill an **EVENT CHAIN** with four shots, in this order:

1. **SETUP (the bomb):** a close insert of the object or body part that will cause the event, in its risky state, *before* the trigger. The gun waved around in his hand. The bell above the counter. The foot on the pedal. The glass on the table edge. It needs its own shot, held long enough to read (1–2 s). A dialogue line about it ("Don't point that at me") is a bonus, not a substitute.
2. **TRIGGER:** the cause, in its own insert (a pothole, a bell ringing, a shove).
3. **REACTION / ACT:** the act itself (the gun fires). **Target law:** at the moment of the act, either the target is in frame in its line of fire, or neither the target nor its empty place is visible (a tight weapon-only insert). Never show the target's empty place, such as an empty seat or a bare wall, at the moment of the act, because it reads as a miss.
4. **EFFECT:** the result or the faces that tell it (both men frozen, the crack, the blanket).

Print the chains as an **EVENT CHAIN LEDGER** at the top of the Blocking plan:
```text
EVENT CHAIN LEDGER
- [event] — SETUP Shot N (what) → TRIGGER Shot N → ACT Shot N (target in frame / weapon-only) → EFFECT Shot N
```
A missing cell is a **STOP**: add the shot, or flag the conflict if the shot count is locked. The Insert Pass below runs *after* this law and adds anything else.

(Learned twice in one week, Oct 2026. Nemesis: the race bell that made the gun fire was buried in the wide. The Wolf: the gun was waved only in a wide shot, with no setup insert, and then it fired at an empty seat, so it looked like he missed Marvin.)

### 4D. FIRST 3 SECONDS LAW (part 1 of every story; runs with 4C, before any shot is written)

On X, video autoplays muted in the feed, and viewers decide to stay or scroll within about 3 seconds. Part 1 of a story is the part that opens the posted video, so its first 3 seconds are built as the hook. Part 2 and later parts simply continue.

1. **Frame 1 is already moving.** At 0.0 s someone is mid-action: marching, reaching, shouting, falling, or the camera is already tracking or pushing in. The story starts inside the action (cold open / in medias res).
2. **Start at the hottest moment of the real scene,** the latest point where it still makes sense, and give the setup in passing.
3. **Show the "versus" by 3 s.** The hero(es) and the threat, crowd or problem are both seen by 3 s, in one frame or one cut apart.
4. **It reads with the sound off.** The gag, danger or tension is visible in the picture. A line of dialogue can land on top; the picture carries the opening.
5. **Shot 1 lasts 1.5–3 s and cuts by 3 s.** Choose one opener: a tracking or push-in shot already moving with the hero; a close insert of the key object or face mid-action; or a striking face close-up at the peak of a reaction. Shot 2 adds new information (usually the threat or the reveal).
6. **Frame 1 works as a thumbnail:** faces clear, strong contrast, the main subject large in frame.

Print a **HOOK LINE** at the top of the Blocking plan for part 1:
```text
HOOK (0–3 s, sound off): [what the viewer sees: who, the threat, the motion in frame 1] — opener: [tracking / push-in / insert / face close-up]
```
This text goes into scene.json as "hook"; the Curve Studios compile.py blocks part 1 when "hook" is missing or shot 1 runs past 3 s.

(Sammy, Oct 2026: the first 3 seconds decide whether the viewer stays.)

### 4E. PROJECT CAMERA RULES AND SHORT-FORM FRAMING (research-backed, runs with 4C and 4D)

1. **Read the project's camera rules first.** Before planning, read the project's STYLE camera paragraph and, if the project has one, the **Camera section of its story bible** (for WRONGWHERE: `STORY BIBLE.md` → Camera). Project rules decide the series' camera style; the laws in this file still apply underneath them.
2. **Never invent recurring habits.** Do not invent signature shots, repeated motifs or "this character is always framed like X" rules. A behaviour written for one scene (a character not turning round, a knock signal) belongs to that scene only, unless the bible lists it as recurring.
3. **Phone-first coverage.** Viewers watch on small screens: faces, hands and key objects read; small figures in wides do not. Default pattern: **one quick establishing wide when the place or geography changes → close shots** (a face close-up for every major reaction, an insert for every decisive small action) → return to a wide only when geography changes or must be re-read. Close shots of one subject are also the most consistent shot type for AI video. Never go all-close for so long that the viewer loses where people are.
4. **Trust and angle.** Research (Baranowski & Hecht, 2018) found faces filmed at **eye level are trusted most**; low and high angles both lowered trust. Keep characters the audience should trust and feel with at eye level in emotional moments. Use low or high angles only when power or vulnerability is the point (law 6).
5. **When to track.** Track when a character moves with purpose (running, chasing, walking into danger), when the audience should travel with them, or when a reveal unfolds across space. Otherwise hold (law 1).
6. **Action rhythm.** Quick wide (geography) → insert on the contact → reaction close-up, then repeat. On a power moment, hold the strong key pose for a beat before the next cut (Spider-Verse practice) so the image lands.
7. **Edit devices are post.** Split screens for simultaneous action, on-screen sound words, impact flashes and freeze frames are planned as **EDIT notes** in the plan, never written into the generation prompt.

### 5. Run the Insert Pass (mandatory)

After every draft shot list and before the plan is shown, sweep the draft for inserts. The pass is mandatory; inserts are not. An insert is added only when it answers one of the four questions with a named purpose — dramatic, emotional, continuity, clarity, rhythm, or generation (inserts are the cheapest, highest-success-rate shot type: small subject, simple motion, contact moments models fumble in wides). If the only honest answer is "it would look cool," that is decoration — cut it.

The four questions:

1. **What important action is too small to read clearly?** The phone into the pocket, the key turn. A wide will swallow it — give it its own insert, or split it out of an overpacked shot.
2. **What visible state requires its cause to be shown?** The cut, the dent, the cracked mirror. If a later shot shows a state, some earlier shot must show the cause on camera — usually an insert.
3. **What physical or emotional detail deserves focused attention?** The drawing, the photograph, a hand along the car body, dust settling. Texture inserts give the scene its life and its room to breathe — even a short scene earns them when the detail carries weight.
4. **What triggers a sudden action or reaction?** A bell rings and a jumpy man fires his gun; a door slams and someone drops a glass; a look makes someone flinch. The trigger gets its own shot (usually an insert), the reaction gets its own shot (usually a close-up), and only then comes the action. Cause → reaction → effect, one shot each. Never leave a trigger inside a wide where the action happens: the audience sees the effect but not the reason. (Learned on Nemesis, Oct 2026: a race bell that made the Nervous One fire into the ceiling was written inside the wide, so on screen he just tipped the gun up and shot for no visible reason.)

Feeds: scene-director flags emotionally loaded objects during the scene story; continuity-director flags state changes whose causes are invisible. The Insert Pass gathers both and revises the shot list.

Insert rules:

- **A required insert is a real camera shot, not optional emphasis.** Author it as a separate numbered shot with an explicit edit and framing, for example: `CUT TO — INSERT SHOT / EXTREME CLOSE-UP — STATIC CAMERA.` If continuity returns to the previous setup, make that return explicit in the next camera instruction with `CUT BACK TO` when the edit must be preserved.
- **For a continuity-critical physical action that changes an object state, show the visible state change itself.** The shot must make the progression readable as `BEFORE → ACTION → AFTER`: the starting state is visible, the physical transformation visibly occurs, and the resulting state is visible. Do not substitute a close-up of the object, generic hand movement, or only the final state for the transformation. Example: battery visibly inside the remote → fingers visibly remove it → battery visibly outside the remote in the fingers.
- Do not use `micro insert`, `with an insert`, `insert / medium close`, or similar hybrid wording for a detail that must be seen. Those phrases can read as optional reframing. If there is no cut, it is not an insert; name the continuous move or reframing that actually occurs.
- If the shot count is user-locked and a newly earned mandatory insert requires an additional cut, flag the conflict instead of burying the insert inside an existing shot or silently changing the locked count.
- Inserts punctuate; they do not carry geography. An insert may open a scene as its establishing beat, but geography must arrive within a shot or two.
- A tracking insert (a hand along the bodywork, feet working pedals, rolling wheels) keeps the subject small and lets the camera supply the motion — a MOTIVATED or KINETIC shot tagged insert. It is still a distinct camera setup when the insert is mandatory.
- Record the sweep in the plan: each insert named with its one-line purpose, or `INSERT PASS — none earned`. A silent pass is a skipped pass.

### 6. Classify camera mode

Classify every shot exactly once:

#### STABLE

Use a locked or nearly locked frame. Let actors, light, shadows, wipes, or depth changes move through it. Handle directly.

#### MOTIVATED

Use controlled camera travel motivated by subject movement, discovery, emotion, geography, or reveal. Handle directly.

Give the shot one primary trajectory. Allow one subordinate adjustment only when it:

1. shares the same motivation;
2. forms one continuous physical path;
3. does not require independent timing;
4. preserves axis and screen direction;
5. is permitted by the selected model profile.

Examples: retreat while gradually lowering; arc while slowly pushing closer. Split crane + whip + orbit + crash zoom into separate shots.

#### KINETIC

Use only when the final shot contains an abrupt camera impulse caused by a physical force or a clearly motivated editorial attention shift. Examples include impact recoil, collision shake, blast knockback, a whip toward a sudden event, snap/crash zoom, hard bank, or directional lurch.

The depicted action alone never determines this classification. A fall, body slam, explosion, collision, charge, or reveal remains STABLE or MOTIVATED when the lens does not react abruptly.

Do not ask the user to invoke another skill. Locate and consult the installed `kinetic-camera-director` yourself:

1. Prefer the skill path exposed by the active skills catalog.
2. Otherwise check `$CODEX_HOME/skills/kinetic-camera-director/SKILL.md`.
3. If `CODEX_HOME` is unset, check `~/.codex/skills/kinetic-camera-director/SKILL.md`.
4. Read its complete `SKILL.md`, give it the physical force or editorial trigger, geography, emotional charge, move job, and beat duration, then merge its `GENERATE` and `POST` blocks into this shot plan.

The user invokes only Blocking Director. The kinetic specialist never takes over the scene.

##### Kinetic fallback

If the separate skill cannot be found, continue and print:

```text
KINETIC SPECIALIST UNAVAILABLE
```

Then apply this fallback:

- Name the physical force or editorial trigger that motivates the abrupt lens impulse. If neither exists, reclassify as MOTIVATED or STABLE.
- `GENERATE`: specify only a clean, moderate base trajectory or locked frame. Do not include violent shake, rapid whip, crash zoom, or collision recoil wording.
- `POST`: specify the short impulse separately, synchronized to the impact and sound: decaying position/rotation shake, a 3–6-frame scale punch, a whip transition joining two clean framings, or a brief directional lurch and settle.
- Keep one kinetic impulse per beat, inherit geography, and ration the strongest slam.

Impact recoil, shake, whip, snap zoom, and collision impulses remain split between generation-safe motion and post-production even when a model profile allows richer compound movement.

### 7. Protect continuity and editability

- Keep eyelines matched and remain on the chosen side of the 180-degree axis unless a visible camera move carries the audience across.
- Create clear visual separation across ordinary cuts through shot size, angle, subject, composition, or camera behavior. Prefer two forms of contrast when they serve the scene. When cutting between similar views of the same subject, change the angle by at least 30 degrees or use a clearly motivated cut on action. Never move the camera solely to satisfy contrast. A declared pursuit sequence may keep tracking behavior while size, height, and inherited motion carry the separation.
- Inherit subject direction and approximate speed across motion cuts.
- End moving shots with usable motion into the cut; avoid a frozen tail.
- Re-anchor position and facing after every cut.
- Keep enough reactions, inserts, and geography to protect the edit.

## Output format

```text
# BLOCKING: [scene title]

Target model: [model or model-neutral]
Anchor: [whose scene] | Camera weight: [strongest reactor]
Energy: [headline camera energy] | Builds to: [turn]
Rhythm class: [HOLD / BUILD / ACTION from style-director, and where it shifts]
Coverage: [strategy] — [one short reason]
HOOK (0–3 s, sound off, part 1 only): [what the viewer sees] — opener: [tracking / push-in / insert / face close-up]

CAUGHT
- [consequence] → Shot N [how the frame catches it]
- DROPPED — [reason, only when applicable]
[If no consequences were supplied: CAUGHT — none supplied]

INSERT PASS
- [insert shot] — [purpose: dramatic | emotional | continuity | clarity | rhythm | generation]
[or: INSERT PASS — none earned]

PROP THREADS
- [object] — SEEN Shot N → REACHED Shot N → USED Shot N → LOST/RECOVERED Shot N
[or: PROP THREADS — none]

REACTION HOLDS
- [hit / fall / reversal] → Shot N holds [who] [2–3 s]
[or: REACTION HOLDS — none (not an action scene)]

Shot N — [CUT TO / CUT BACK TO / CONTINUOUS when required] [shot size] — [angle/viewpoint] — [camera behavior]
Mode: STABLE | MOTIVATED | KINETIC
Why: [motivation — subject moves | inner state changes | reveal | HOLD: no motivation]
Lens: [WIDE | NORMAL | TELEPHOTO] feel — [reason] | Height: [LOW | EYE LEVEL | HIGH] — [reason]
Depth: [foreground (meaning) → subject → background], or none for inserts
[1–3 lean sentences describing camera side/path, subject facing/screen direction, start→end framing when relevant, and physical blocking. Name the lead. Do not write dialogue or detailed emotional performance.]
Tag: [reaction | insert | fragment | dirty OTS | establishing | eyeline | catch | reaction hold | prop thread, only when useful]
Risk: [model-neutral or selected-profile risk, only when not routine]

For a KINETIC shot, append:
KINETIC BEAT — [physical force or editorial trigger]
GENERATE: [clean moderate camera/base clip; EN and ZH if supplied by the specialist]
POST: [separate impulse recipe and sync point]

HAND-OFF
- keyframe-director: [frame-method and reference needs]
- emotion-director: [lead per shot]
- continuity-director: [axis, direction, props, landmarks, prop-thread states]
- sound-director: [kinetic sync points and impact-frame sync points, if any]
- edit / POST: [impact frames at named hits, if the Style Lock permits]
```

## Hard constraints

- Keep Blocking Director the single final camera-planning authority; preserve scene-grammar specialists rather than replacing their choreography or interaction logic.
- Classify every shot as STABLE, MOTIVATED, or KINETIC.
- Part 1 of a story obeys the FIRST 3 SECONDS LAW (4D): frame 1 already moving, the versus seen and readable with the sound off by 3 s, shot 1 cut by 3 s.
- Every shot states Why, Lens, Height, and (for wides and mediums) Depth per 4B. A moving shot without a named motivation is reclassified STABLE.
- Camera intensity across the scene follows the story's intensity; the biggest move is saved for the turn.
- Handle STABLE and MOTIVATED directly; consult Kinetic Camera Director automatically for KINETIC.
- Preserve GENERATE/POST separation for violent camera impulses.
- Never default to Seedance 2.5; load a model profile only when the target is known.
- Keep camera vocabulary in `camera-library.md`, not in model profiles.
- Treat declared camera language as hard intent. Do not soften an explicit cut into optional emphasis, merge two required camera setups, or replace a named movement with generic "cinematic camera" prose.
- A mandatory insert must be a distinct camera setup. Never label a required detail merely `micro insert` or bury it inside another framing.
- Every trigger that causes a sudden action (a sound, a signal, a look, an object) has its own shot before the action. A wide that contains trigger, reaction and action together fails the Insert Pass.
- Leave framing, angle, movement, or edit unspecified only when it is explicitly marked `INTENTIONALLY OPEN`; otherwise complete the camera contract.
- Apply camera reasoning internally; print only the compact rationale fields defined above.
- Preserve scene ownership boundaries: specialists own craft grammar; Blocking Director absorbs only their camera-read needs into the final unified shot plan.
- Shot lengths follow the style-director RHYTHM CLASS; an ACTION scene built from 4–5 s holds is a failure, and so is a HOLD scene chopped into 1 s cuts.
- A decisive prop never appears in a hand without an on-screen pickup; every prop thread is printed.

Avoid empty labels such as: breathtaking, cinematic masterpiece, sweeping, epic, dramatic, seamless, the camera dances, or kinetic chaos. Describe the actual frame, trajectory, force, and cut.

---

# FEATURE ADDITION — RELATIONSHIP-FIRST BLOCKING + SPATIAL SANITY CHECK

This feature is additive. It strengthens the existing subject-geometry, staging, eyeline, axis, and camera rules without replacing them.

## Core law — camera must obey the physical relationship

> **First preserve the real relationship between the subjects, objects, furniture, and environment; then place the camera. Never distort the relationship merely to obtain a preferred composition.**

Read any `SPATIAL RELATIONSHIP LOCKS` supplied by Scene Director as story-level constraints. Combine them with the Staging Director's exact positions/paths and any approved continuity state. A downstream camera choice may reveal the relationship from a new side, but it may not silently reverse or physically contradict it.

## Relationship-first blocking rules

### 1. Character-to-target relationship

When a character faces, watches, operates, approaches, speaks directly to, or interacts with a target, keep the target physically compatible with that action.

Prefer the compact relationship:

`Character faces the television while operating it.`

Do not expand this into unnecessary anatomical micro-directions unless one body part intentionally differs. Natural posture should follow the relationship.

A frontal-looking composition does **not** permit the target to drift behind the character. If the camera is placed near the target and therefore sees the character frontally, that is valid because the world relationship remains intact.

### 2. Furniture/support relationship

Treat furniture as physical geometry, not decoration.

If a character sits normally on a couch/chair/bench:

- the body occupies the usable seating side;
- the backrest supports or sits behind the torso in the furniture's natural use;
- the character is not silently placed on the wrong side of the backrest;
- the camera may view the person from front, side, or behind, but the furniture relationship must remain physically believable.

Example: if Father sits on a couch facing a television and the camera is behind Father, the shot should naturally read Father's back/shoulder toward camera, with the television ahead. A reverse camera near the television may show Father's face; that does **not** change where Father is facing or how he sits on the couch.

### 3. Character-to-character relationship

If characters face each other, stand across from each other, sit beside each other, follow one another, or one stands behind another, preserve that world-space relation while designing coverage.

Do not let shot/reverse-shot coverage make two people who are supposed to face each other appear to look in unrelated directions. Existing axis and eyeline rules still govern the edit.

### 4. Character-to-environment relationship

Protect story-critical environmental relationships:

- faces the city/view/window;
- stands beside the doorway;
- waits behind the counter;
- vehicle points toward the exit;
- object rests against a specific wall;
- person remains inside/outside a threshold.

The environment anchor must stay on the physically correct side of the relationship even when camera viewpoint changes.

### 5. Relationship language before coordinates

Use semantic spatial language first: `faces`, `across from`, `beside`, `behind`, `in front of`, `inside`, `outside`, `toward`, `away from`, `seated on`.

Use exact left/right, clock positions, degrees, or distances only when required by:

- locked continuity;
- screen direction;
- axis control;
- a shot-critical composition;
- or the user's explicit instruction.

Do not over-specify coordinates when the relationship itself is sufficient.

### 6. Camera-to-character relationship

Keep camera placement and character facing as separate facts.

Examples:

- `Camera behind Father; Father faces television.` → Father's back/shoulder is toward camera.
- `Camera beside Father; Father faces television.` → Father reads in profile/three-quarter depending on exact placement.
- `Camera near television looking back at Father; Father faces television.` → Father may face toward camera because the camera occupies the target side.

Never rewrite the character's world-facing merely to satisfy a desired front-facing portrait.

### 7. Over-the-shoulder geometry

For an OTS/dirty OTS:

- the foreground subject's back/shoulder/head edge must logically face the camera;
- the viewed target must exist beyond that foreground subject in the relevant eyeline;
- furniture, walls, or props must not create an impossible body orientation;
- do not call a shot OTS when the foreground character is actually front-facing toward camera unless the geometry truly supports that viewpoint.

## Mandatory spatial sanity check

Before finalizing the Blocking output, silently audit every shot that contains an interaction, seated/leaning support, important eyeline, or environment anchor.

Check:

1. **Facing:** Is each character facing the person/object/view the scene says they face?
2. **Interaction target:** Is the target physically where the action requires it to be?
3. **Support/furniture:** Is the character using the couch/chair/bed/counter/vehicle from a plausible side and posture?
4. **Relative relation:** Are `beside / across / behind / in front / inside / outside` relationships still true?
5. **Camera relationship:** Does the chosen camera position logically produce the visible front/side/back view?
6. **Eyeline:** Does the look direction connect to the intended target?
7. **Occlusion:** Has furniture/another body accidentally blocked or inverted the intended relationship?
8. **Environment anchor:** Is the window/city/door/TV/exit/landmark still in the correct world relation?
9. **Cut integrity:** Does the next shot preserve or deliberately change the relationship rather than silently flipping it?

If any answer fails, **revise the blocking before output**. Do not knowingly hand a spatial contradiction to Continuity Director or the generation model.

## Relationship handoff

When relationship locks are important, include them in the existing Continuity Director handoff alongside axis, direction, props, and landmarks. Continuity Director preserves them as world-space facts even when screen position changes after a cut.

---

# FEATURE ADDITION — ACTION COVERAGE, PROP THREADS & REACTION HOLDS

This feature is additive. It comes from a side-by-side study (Sept 2026) of two high-performing Seedance 2.5 action shorts against WRONGWHERE S05A. Both cut every ~1–1.5 s in action, yet the moments that landed hardest were the held beats after impact and the chain of close shots around one decisive weapon. S05A (a HOLD scene) was right to hold; the lesson is for ACTION scenes, which need a different grammar.

## 1. Rhythm class drives shot count

Read the style-director RHYTHM CLASS before breaking the scene into shots.

- **HOLD:** 3–6 s shots; few cuts; stillness after movement is punctuation.
- **BUILD:** 2–4 s shots; cuts tighten toward the turn.
- **ACTION:** 1–2 s shots. Alternate geography (wide, small figures) → contact (close/insert on the hit) → reaction. Inside one 30 s generation an ACTION segment typically carries 10–16 shots, not 6–7.

On AI renders, fast action cuts are also safer: each short shot asks the model for one motion only.

## 2. Reaction hold after every major hit

After each major hit, fall, reversal or power reveal, give one shot of 2–3 s that holds on the reaction: the receiver's face or body settling, or the attacker's roar, or the hero face-down in the dirt. No cut lands without its hold.

- The hold is STABLE (or a very slow push) — stillness after speed is what makes speed read.
- Name it in the plan's REACTION HOLDS block.
- The hold belongs to the strongest reactor (Reaction-Weighting still applies), not automatically to the hero.

## 3. Prop threads

Any object that decides a later beat (weapon, key, sword, case, device) gets a visible chain of shots:

```text
SEEN      — planted in frame before it matters (lying on the ground, in a cradle)
REACHED   — insert on the hand closing on it (the pickup is never skipped)
USED      — the decisive use, readable (often a close or insert)
LOST / RECOVERED — if it leaves the hand, show where it lands; the recovery is its own insert
```

- A decisive prop never appears in a hand without an on-screen pickup.
- The recovery insert (the hand closing on the weapon again after a knockdown) is usually an emotional turn — protect it as its own shot.
- Print every thread in PROP THREADS and hand its states to continuity-director.

## 4. Down-and-rise beat

When the hero is knocked down, the rise is a story beat, not a transition. Cover it in at least three shots: DOWN (wide, small in frame, the threat large) → EYES/HAND (close or insert: eyes open, hand finds the prop) → RISE (the push up, or the run back in). Do not cut from down to already-standing.

## 5. Entry and power angles

For entrances and power reveals, prefer fragment-first B with body fragments: feet-first walking shots, a silhouette in a doorway against light, worm's-eye low angles, a straight-down top shot on a body on the floor. These are fragment-first examples, still bound by 4B motivation and the Style Lock's camera sentence.

## 6. Impact frames are POST

When the Style Lock permits graphic impact treatment, list impact-frame cues (flash, speed-line burst, silhouette card, 2–6 frames) in HAND-OFF → edit / POST, synced to sound at the named hit. Never ask the generator to render them; the generated shot carries the clean physical contact.

## 7. Color script and accent in the frame

Place the shot where the style-director COLOR SCRIPT turns on the story turn, not mid-beat. When a SIGNATURE ACCENT object is in the scene, give it at least one shot where it is the brightest, most saturated thing in frame.