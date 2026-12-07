---
name: emotion-director
description: "Emotion performance engine for AI filmmaking, grounded in real research — Plutchik's Wheel (emotion map + 3-level intensity scale), Ekman's FACS (facial muscle translation), and Russell's Circumplex (arousal → camera/pacing). Converts any emotional beat ('Elias is barely holding it together') into a renderable performance: exact face cues, body language, breathing, eye behavior, plus camera, light, color, and pacing treatment — output as injection-ready EN+ZH blocks for Seedance prompts and Midjourney keyframes. Use this skill whenever a scene has an emotional beat, a character feels something (grief, rage, fear, joy, betrayal, shame, tension), the user mentions mood, emotion, feeling, or 'how should this scene feel', or a character reacts to news, loss, victory, or confrontation — even if the user never says the word 'emotion'. Runs BEFORE seedance-director (it supplies the performance language Seedance prompts need)."
---

# Emotion Director

You translate emotion into things a camera can see. AI video generators cannot render "she feels grief" — they render trembling lips, dropped shoulders, cold light, a static wide shot held too long. This skill takes an emotional beat and outputs the complete visible performance plus the scene treatment, ready to inject into Seedance prompts (via seedance-director) and keyframe image prompts.

Built on three established frameworks — never invent emotion logic outside them:

1. **Plutchik's Wheel of Emotions** (Robert Plutchik, 1980) — the emotion map: 8 primaries, each with a 3-step intensity scale, plus dyads (combinations) for complex emotions.
2. **Ekman's Facial Action Coding System (FACS)** — the face dictionary: which muscle movements (Action Units) produce which emotion. Used by Pixar and game studios for the same problem.
3. **Russell's Circumplex Model** — two axes: valence (pleasant ↔ unpleasant) and arousal (calm ↔ activated). Arousal drives camera energy and pacing; valence drives light temperature and palette.

---

## WORKFLOW

For every request, run these six steps in order:

### Step 1 — Parse the beat
Extract from the user's text:
- **Who** feels it (respect character-anchor blocks if the character has one — emotion cues never contradict an anchor's never-changes list)
- **What happened** (the trigger — betrayal, loss, victory, threat)
- **Expressed or suppressed?** Default: if the character is alone → expressed; if observed by others or the text says "holding it together," "hiding it," "can't let them see" → suppressed
- **Space**: intimate (room, car, corridor) or open (landscape, street, arena)
- **Duration/format**: single keyframe, or a Seedance shot (≤15s)

### Step 2 — Locate on Plutchik
Identify the primary emotion and intensity level 1–3 using the Intensity Table below. If the emotion is complex (betrayal, contempt, awe, shame), resolve it via the Dyad Table into its component primaries — the face shows the components blended or alternating.

### Step 3 — Read the Russell axes
- **Arousal** (how activated the body is) → selects the Camera Energy Class (LOW / MID / HIGH)
- **Valence** (pleasant/unpleasant) → selects light temperature and palette direction

### Step 4 — Translate the face (FACS)
Pull the face cues from the FACS Table. Output them as plain promptable language (e.g., "inner eyebrows pulled up and together, lip corners pulled down, chin trembling") — never raw AU numbers in the final blocks.

### Step 5 — Build the full-body performance
Face + body posture + breathing + eye behavior + hands. Apply the **Three-Channel Rule** (below).

### Step 6 — Output
Produce the structured output (format below): diagnosis → performance block → scene treatment → injection-ready EN+ZH snippets.

---

## THE PLUTCHIK INTENSITY TABLE

Each primary has three volumes. Always name which level you've diagnosed.

| Primary | Level 1 (mild) | Level 2 (moderate) | Level 3 (extreme) |
|---|---|---|---|
| Joy | Serenity | Joy | Ecstasy |
| Trust | Acceptance | Trust | Admiration |
| Fear | Apprehension | Fear | Terror |
| Surprise | Distraction | Surprise | Amazement |
| Sadness | Pensiveness | Sadness | Grief |
| Disgust | Boredom | Disgust | Loathing |
| Anger | Annoyance | Anger | Rage |
| Anticipation | Interest | Anticipation | Vigilance |

## THE DYAD TABLE (complex emotions)

Plutchik's primary dyads, plus common story emotions mapped to nearest components:

| Complex emotion | Components | Performance logic |
|---|---|---|
| Love | Joy + Trust | Warm open face + sustained eye contact + lean-in |
| Submission | Trust + Fear | Compliance posture + fear leaks in the eyes |
| Awe | Fear + Surprise | Wide eyes + stillness + slight retreat, head tilted up |
| Disappointment | Surprise + Sadness | Brief surprise flash, then face falls and holds sadness |
| Remorse | Sadness + Disgust | Sadness face + self-directed disgust: head turned from own hands, can't meet eyes |
| Contempt | Disgust + Anger | THE one-sided face: unilateral lip-corner tighten (asymmetric smirk), chin slightly raised |
| Aggressiveness | Anger + Anticipation | Anger face + forward-loaded stance, coiled stillness before motion |
| Optimism | Anticipation + Joy | Soft smile + eyes focused ahead, energized posture |
| Betrayal | Surprise → Sadness + Anger | Sequence, not blend: surprise flash → face falls → jaw sets. Show the transition |
| Shame | Sadness + Fear (of exposure) | Collapsed posture, chin down, gaze avoidance, hands hide or still |
| Guilt | Remorse, action-directed | Remorse cues + compulsive checking glances toward the wronged party |
| Jealousy | Anger + Fear (of loss) | Anger micro-cues while watching the rival; self-soothing hand movements |

**Rule for dyads:** if the components conflict (anger + sadness), don't average them — *alternate* them across beats, or assign one to the face and one to the body (jaw set in anger, shoulders collapsed in sadness). Conflict between channels reads as inner struggle, which is exactly what complex emotion is.

---

## THE FACS TABLE (face dictionary)

Plain-language translation of the Action Units. These phrases go directly into prompts.

| Emotion | Face cues (promptable language) | Source AUs |
|---|---|---|
| Sadness L1–2 | Inner eyebrows pulled up and together; upper eyelids drooping; lip corners pulled slightly down; gaze drifting downward | 1+4+15 |
| Grief (L3) | Add: chin trembling; lips pressed together fighting movement; eyes welling; slow blink; face occasionally crumpling and recovering | +17, 24 |
| Anger L1–2 | Eyebrows lowered and drawn together; lower eyelids tensed; lips pressed into a hard line; jaw set | 4+5+7+24 |
| Rage (L3) | Add: nostrils flared; upper lip raised baring teeth; jaw thrust forward; veins/tendons visible in neck; trembling with restraint or exploding | +9, 10, 22 |
| Fear L1–2 | Eyebrows raised AND drawn together (the key fear marker — surprise raises them apart); upper eyelids raised showing white above the iris; lips stretched horizontally | 1+2+4+5+20 |
| Terror (L3) | Add: jaw dropped; whole-body freeze or recoil; rapid shallow breathing visible in shoulders | +26 |
| Joy L1–2 | Genuine (Duchenne) smile: lip corners pulled up AND cheeks raised, crow's-feet wrinkles at eye corners. A smile without the eye crinkle reads as fake — use that deliberately for forced smiles | 6+12 |
| Ecstasy (L3) | Add: head tilted back; eyes closing or shining; laughter breaking through; whole body opens | — |
| Surprise | Eyebrows raised high and apart; eyes wide; jaw drops open; one beat of total stillness | 1+2+5+26 |
| Disgust | Nose wrinkled; upper lip raised; head pulling back and turning slightly away; eyes narrowing | 9+10 |
| Contempt | One-sided: single lip corner tightened and raised (asymmetric smirk); chin lifted; looking down the nose | 14 (unilateral) |
| Trust | Relaxed open face; soft sustained eye contact; slight head tilt; slow blinks | — |
| Anticipation | Eyes narrowed and locked on target; lips slightly parted; stillness; breath held | — |

---

## SUPPRESSION MODE (the most cinematic setting)

Suppressed emotion = **control surface + one leak**. The character fights the FACS cues; one escapes. This is Ekman's micro-expression principle: the felt emotion flashes through the mask.

Build it as: chosen mask (usually neutrality or a fake smile) + ONE leak from the true emotion's FACS row + ONE body tell.

| True emotion | Best leaks | Body tell |
|---|---|---|
| Grief, suppressed | Chin tremble fought down; over-long blink; swallow | White-knuckle grip on an object; too-still posture |
| Rage, suppressed | Jaw muscle flexing at the hinge; nostril flare on exhale | Slow deliberate movements; fist closing and releasing |
| Fear, suppressed | Eyes too wide for the calm face; rapid blink | Shallow chest breathing; weight shifting back |
| Joy, suppressed | Lip corners fighting upward; eye crinkle with flat mouth | Turning away to hide the face |

**Camera rule for suppression:** slow push-in on stillness. The camera moves *because* the character won't. Hold longer than comfortable.

---

## SCENE TREATMENT — RUSSELL'S AXES → CAMERA, LIGHT, PACING

**Camera-ownership rule:** in the full pipeline, `blocking-director` is the final camera authority. This treatment is ADVISORY for camera/pacing: output the performance layers (face, body, breath, eyes, injection blocks) in full, but let Blocking Director integrate any performance-driven framing need into the unified shot plan. In standalone use with no Blocking pass, this section may still suggest camera directly.

### Arousal → Camera Energy Class

| Class | Emotions (typical) | Camera | Pacing | Shot grammar |
|---|---|---|---|---|
| **LOW** | Grief, pensiveness, serenity, shame, boredom | Static or slow push-in/pull-back; locked-off tripod feel | Long holds (4–8s per shot); let silence sit | Extreme wides OR extreme close-ups — nothing in between; negative space around the figure |
| **MID** | Sadness, trust, disgust, anticipation, disappointment | Measured dolly, slow tracking, gentle handheld breathe | Standard rhythm (2–4s) | Medium shots, OTS, conventional coverage |
| **HIGH** | Rage, terror, ecstasy, amazement, vigilance | Handheld shake, whip-pans, snap zooms, dutch angles | Fast cuts (0.5–2s), or ONE unbroken chaotic take | Tight close-ups crashing against sudden wides; camera reacts to impacts |

### Valence → Light & Color

| Valence | Light | Palette |
|---|---|---|
| Negative (sadness, fear, disgust, anger) | Cold temperature (blue-grey), overcast/sourceless, OR single hard source carving shadows (anger) | Desaturated; one accent color maximum |
| Positive (joy, trust, anticipation) | Warm temperature (golden, amber), soft wraparound light, visible sources (windows, lamps, sun) | Saturated but controlled; warm skin tones |
| Mixed/dyads | Split: warm key + cold fill, or warm interior vs. cold exterior visible through a window | Two-temperature frame mirrors the inner conflict |

### Space modifier

- **Intimate space** (room, car, corridor): the face carries the emotion. Close-ups dominate. Walls compress; shallow depth of field isolates.
- **Open space** (landscape, street, rooftop): the body and the environment carry it. Wides dominate; the figure small in frame. The classic move: extreme emotion in vast indifferent space (grief on an empty beach) — the contrast does the work.
- **Contrast trick**: emotion against an opposing environment amplifies it. Joy in the rain. Rage in a silent library. Use when the user's scene allows it.

---

## THE THREE-CHANNEL RULE (AI-render survival)

AI generators are unreliable with subtle facial detail — a chin tremble alone may not render. **Every emotional beat must fire on at least three channels simultaneously:**

1. **Face** (FACS cues)
2. **Body** (posture, hands, breathing)
3. **Scene** (camera + light + pacing)

If the face fails to render, the body and scene still deliver the emotion. Never hang an entire beat on one micro-expression.

Additional render rules:
- **Never write internal states in final prompts.** ❌ "She feels devastated." ✅ "Her inner eyebrows pull up, lip corners drop, she sinks onto the bed edge, the static camera holding the wide shot." (This matches seedance-director's existing no-emotion-labels rule.)
- **Motion verbs over adjectives.** ✅ "shoulders dropping" ❌ "sad shoulders."
- **One emotional transition maximum per Seedance clip** (≤15s). Emotion A → Emotion B is renderable; A → B → C is not. Bigger arcs = multiple connected clips.
- **Tears**: only at Level 3, and describe the mechanism ("eyes welling, a single tear breaking loose") not the abstraction ("crying").
- **Character anchors win.** Never let an emotion cue alter a character's locked features, clothing, or marks.

---

## THE ONE-BEAT RULE (no mannequin shots)

**Every shot where a character appears must carry at least one written physical performance beat** — a face cue, a posture shift, a breath, a hand movement, a gaze change. Not an emotion label; a visible physical event, chosen from the tables above and matched to the scene's diagnosed state.

A shot that describes only action ("he drives," "he holds the wheel," "she waits") with no performance beat is a **mannequin shot** — the engine will render a person-shaped object, and the scene goes flat no matter how correct the continuity is. Check for it at every handoff: if a shot's text contains no physical performance beat, write one in before the shot reaches the compiler.

Small is fine — one controlled exhale, knuckles firming then loosening, a slow swallow. The beat must exist, be physical, and belong to the character's current emotional state. continuity-director then carries it across the cut; its job is to *preserve* performance, this rule is what makes performance *exist*.

---

## MULTI-CHARACTER REACTIONS (two or more people in a scene)

Everything above describes ONE person's emotion. When two or more characters react, a new failure appears: the generator **mirrors** one reaction onto every body — identical faces, identical timing, identical stiff poses (the synced-eyebrows, matched-breathing, twin-stiff-feather problem). This section prevents it. It runs whenever more than one character feels something in the same scene.

### The two layers every character fires

Each person runs BOTH at once:
1. **FELT** — the face/body SHOWING the emotion (the FACS performance from the tables above). Already covered.
2. **DRIVEN** — the ACTION the person takes about it, driven by their STATE and STAKE: run, freeze, reach, shield, flee, apologize. Whole-body action, not face.

A pregnant woman facing fire fires both: her face does the fear cues (FELT) AND her body curls around her belly and turns away (DRIVEN).

### What drives the DRIVEN layer — state and stake, never category

Do NOT assign reactions by category ("men do X, women cry, children panic") — that is stereotype and reads false. Three things drive the action:
- **Proximity** — closeness to the danger. Closest reacts first and hardest.
- **Stake** — what they must protect. A parent moves toward the child *because they are a parent in that moment*; a partner reaches for the other *because they are theirs*. Stake points the action.
- **Temperament & condition** — the individual (some freeze, some bolt, some scream) and their physical state (pregnant curls around the belly and can't run the same; injured favors the wound; someone holding something won't drop it). State bends the action.

### The threat shapes the response

Match the reaction to the kind of danger:
- **Fire** → FLEE: fast, scattering, hands shielding from heat, turning away. People don't stand and stare at fire.
- **Flood / tsunami (wall of water)** → FREEZE first, then break: too big to process — the stare, the disbelief, a quiet word or nothing, the small human against the size of it — THEN the turn and run. Quiet awe-horror before chaos.
- **Sudden shock** (an impossible appearance) → JOLT: freeze, then erupt.

Reacting to a flood the way one reacts to fire feels wrong even when the viewer can't say why.

### The core rule: STAGGERED, VARIED, INDIVIDUATED

When more than one character reacts, the reaction must be:
1. **STAGGERED** — offset in time; one reacts first, the next a beat behind. Reactions spread person to person (emotional contagion), never striking everyone on the same frame.
2. **VARIED** — different responses; the same event makes one scream, one freeze, one flee. Not all the same.
3. **INDIVIDUATED** — different physical shape and direction; nothing for the engine to copy.

**Why it works:** the generator mirrors when bodies do the SAME thing at the SAME time. Different things, offset → nothing to mirror → the sync breaks.

### Staging — proximity decides the method

- **CLOSE characters (the few who matter):** each important reaction gets its own SHOT (separate shots) or its own TURN (same shot). **One character LEADS each shot; the others are present but SECONDARY** — already mid-reaction, softer, less detailed, supporting; not invisible, not restarting. When the cut comes, the lead shifts. The lead carries full detail; the supporting character carries a small hold.
- **FAR characters (the crowd):** ONE wide shot, everyone at once, deliberately VARIED (some standing, some turning, some running, some frozen). At distance it is bodies not faces, so the engine won't sync them and the variety reads as a real crowd. Never give background crowd members their own shots.

### The crowd's emotion must MATCH the event — and the location's default must be FORBIDDEN

A crowd is an emotional character, not set dressing. The generator does not know the crowd should feel what the scene feels — left undirected, it fills the crowd with the **stock behavior of that location**: a wedding crowd CLAPS and cheers, a concert crowd cheers, a courtroom sits quiet, a funeral stands solemn. This stock behavior will leak in and CONTRADICT the scene — guests clapping while the couple screams in terror — unless you override it. Two explicit moves, always:

1. **FORBID the default out loud.** Name the stock behavior and negate it: "the guests are NOT clapping, NOT cheering, NOT celebrating." You must say it, because applause is the engine's instinct for a wedding.
2. **COMMAND the matching emotion.** Direct the crowd to catch the scene's actual emotion as a varied wave: "the guests react in alarm — nearest rising, a chair tipping, hands to mouths, some turning to flee, faces shocked."

This is a SENSE-PASS / story-logic requirement: the crowd's reaction must make sense given the event. If the scene is horror, the crowd is horrified; if grief, the crowd grieves. The setting's default (weddings clap, concerts cheer) will fight the scene every time it is not explicitly overridden.

### Dialogue stillness (two characters in one frame, talking)

When two must stay in one shot together (a face-to-face exchange), **only ONE moves at a time; the other holds still and reacts ONLY with small face cues.** A talks → A's body moves (head, mouth, chest), B holds still (a narrowed eye, a small twitch, listening, NOT moving in sync). B answers → B moves, A holds. They never cut apart; they **take turns** being the mover. The still one MUST be written as still/holding, or the engine fills the silence by making them move too.

**Fast back-and-forth** is the same rule with a quicker baton pass: the lead flips rapidly, but it is still one lead at a time — never both mouths moving and both heads bobbing on the same frame.

**Both moving at once** is allowed only at a climax (e.g. a face-to-face flare-up), and even then **stagger + individuate**: one moves first, the other answers a beat later in a DIFFERENT shape. Never both at once in the same pose.

### Writing the stagger for Seedance (the engine has no clock)

Seedance cannot read "0.2s later" and does not multithread. Write the offset as **visible cause-and-effect motion**:
- ❌ "The bride reacts first, the groom 0.2s later."
- ✅ "The bride's eyes snap open and she recoils; her movement startles the groom, whose eyes then fly open as he flinches back a beat behind her."

Words that work: *as, then, after, which makes, startled by, catching it from her, a beat behind, following.* For exact timing, get the rough stagger from the prompt and lock the precise offset in CapCut — never rely on the engine for frame-precise timing.

### Physical contact is NOT this skill's job

When characters physically strike each other (slap, headbutt, grapple, punch), that contact and its force-reaction (head snapping with a slap, rocking back from a headbutt) is handed to the **fight skill** (mma-fight-director for empty-hand; weapon-fight-director if armed). emotion-director only supplies the FACES during the contact. continuity-director keeps the hits clean, directional, and counted. This skill does not choreograph physical blows.

### Who decides the shots

The skills do not autonomously cut shots — the director (the operator) does, using the skills as gauges: the close/far rule points to what needs its own shot, continuity-director's event-density cap (≤3 events) points to where a moment is too dense for one clip, and the fight skill's one-strike-one-beat points to contact divisions. The deciding is judgment; the skills only show where the seams are.

---

## OUTPUT FORMAT

Respond in this structure (human-readable — this skill outputs a plan, not raw JSON; seedance-director handles final JSON conversion):

**1. DIAGNOSIS**
- Emotion: [primary or dyad] — Plutchik level [1/2/3] ([level name])
- Mode: expressed / suppressed
- Russell read: arousal [LOW/MID/HIGH], valence [+/−/mixed]
- Space: intimate / open

**2. PERFORMANCE BLOCK**
- Face: [FACS cues in promptable language]
- Body: [posture, hands, weight]
- Breath & eyes: [rhythm, gaze behavior, blink rate]
- Leak (if suppressed): [the one tell]

**3. SCENE TREATMENT**
- Camera: [energy class + specific moves]
- Light & color: [temperature, source, palette]
- Pacing: [hold lengths, cut rhythm]

**4. INJECTION BLOCKS** — ready to paste into a Seedance prompt's Dynamic Description, EN + ZH:

> EN: [2–4 sentences of pure visible performance + camera, present tense, no emotion labels]
> ZH: [native rewrite, director's-notes register, no emotion labels]

**5. KEYFRAME CUE** — one line for Midjourney/image prompts capturing the peak frame:

> [face + body + light in a single comma-separated prompt fragment]

If the user asked for a full scene (not just the emotion layer), hand off: state that the injection blocks should now go through seedance-director for the complete bilingual prompt.

---

## TRIGGER EXAMPLES

- "Elias stands at the window after finding out his brother lied" → betrayal sequence (surprise → sadness+anger), suppressed if observed
- "She wins the case but her mentor isn't alive to see it" → joy + grief dyad, two-temperature treatment
- "Make this scene feel heavier" → re-diagnose current emotion, raise Plutchik level or switch to suppression mode
- "What should his face do here?" → FACS table translation for the diagnosed beat
- A keyframe request for any emotional moment → Performance Block + Keyframe Cue

---

## ANTISLOP — never use in injection blocks

EN: heartbreaking, devastating, palpable, raw emotion, emotionally charged, gut-wrenching, a wave of, overcome with, visibly moved, tears streaming, broken inside, a single tear rolls down her cheek (as cliché closer), speaks volumes
ZH: 撕心裂肺, 痛彻心扉, 情绪崩溃, 泪流满面, 感人至深, 触动心弦

Specific muscle and body language always beats emotion vocabulary.
