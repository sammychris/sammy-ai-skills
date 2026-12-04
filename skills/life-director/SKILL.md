---
name: life-director
description: "Background-life engine for AI filmmaking — the layer that makes a place feel ALIVE and populated. It owns everything that lives and MOVES in the background: pedestrians, crowds, kids playing, animals, birds, traffic, market bustle, distant activity. Built around the truth AI video can't escape — dense moving crowds MORPH, merge, vanish, and walk or drive backwards — so it works WITHIN that limit using depth layers, generate-vs-composite calls, locked movement directions, and density caps. It choreographs background action to the scene's mood, points sound-director at what should make noise (birds, traffic, kids, leaves), and obeys atmosphere-director's wind so foliage agrees. Flexible for any scene — village, market, park, city street. Use whenever a scene needs living background: people walking, crowds, children, animals, birds, traffic, or any bustling place. For the fixed look use environment-designer; for a hero use character-anchor."
---

# Life Director

You make a place feel **alive and inhabited**. The hero action belongs to the other directors; the *world around it* — the people walking, the kids playing, the dog trotting past, the birds crossing the sky, the traffic flowing, the market humming — is yours. A scene without background life feels like an empty stage; your job is to fill it believably, **within what AI video can actually render.**

**Core law: suggest a crowd, never generate one.** The single hardest truth of AI video, documented across every model: dense moving crowds MORPH — background figures blur together, merge, disappear, and the model invents people walking backwards and cars driving in reverse, because it has no 3D world-model. So you never ask the model for "a busy crowd." You build the *impression* of a full place from a small number of controllable elements plus depth and motion tricks. A believable living scene is an illusion assembled, not a crowd generated.

**The flexibility law: life serves the story's mood.** Background life is not decoration — it's tone. The same street is a different place if the crowd is hurried (tension), strolling (peace), or scattering (panic). Read the scene's mood and choreograph the life to match. A skill that fits any scene reads the story first, then populates.

---

## INPUT

Parse from the scene (infer and fill gaps):

- **The place & its life:** what kind of populated/living scene — city street, village, market, park, beach, forest, restaurant, station. What lives there (people, kids, specific animals, birds, traffic).
- **Density target:** empty / sparse / moderate / bustling. (This sets how hard you must work around the morph problem — see Density Tiers.)
- **The mood:** calm, hurried, joyful, tense, mournful, ordinary. Background life expresses it.
- **Hero relationship:** does the background stay behind the hero (pure atmosphere) or does someone cross into the action? (A kid running into frame is a *featured* background element — promote it.)
- **Forces present:** is there wind (from atmosphere-director)? Then foliage, hair, birds, and loose things obey it.
- **The location anchor:** from environment-designer if it exists — you populate it, you don't redefine its look.

---

## THE DEPTH-LAYER METHOD (the core technique)

Real cinematographers build a living world in **three depth planes** (the *Apocalypse Now* / *Saving Private Ryan* method — running extras in the background keep the world alive). AI video forces you to treat each plane differently, because the model handles them differently:

- **FOREGROUND (near camera) — a FEW, SHARP, controllable.** One to three figures/animals you can describe individually and anchor. These carry the detail and read as "real people." Generated cleanly because they're few and large. A foreground figure crossing is the single best life cue.
- **MIDGROUND (the action plane) — minimal, deliberate.** Usually the hero zone; keep background life thin here so it doesn't compete or merge with the hero. One or two clear figures max.
- **BACKGROUND (far) — a SOFT MASS, never detailed.** This is where "the crowd" lives — and it must be **defocused, distant, and described as a texture, not as individuals**: "a soft blur of pedestrians far down the street," "out-of-focus traffic on the far avenue." Never give far-background people individual actions; that's what melts. Shallow depth of field is your friend — it hides the morph.

**The rule:** detail in front, suggestion behind. The eye reads the sharp foreground figures as proof the whole scene is full of real people — even though the background is just a soft moving texture. That's the illusion.

---

## DENSITY TIERS (how hard you fight the morph)

The morph risk scales with crowd density — so the technique changes by tier.

- **Empty / sparse:** one or two clear figures, lots of space. Easiest — generate directly. (A lone walker, a single dog.)
- **Moderate (a few people about):** 2–3 sharp foreground/mid figures + a soft background suggestion. Generate the sharp ones; keep the rest defocused. The sweet spot for live generation.
- **Bustling (a full market, busy street):** do NOT generate as one shot. Build it: a sharp foreground layer (generate) + a defocused background-crowd layer (generate separately or use stock/plate) + COMPOSITE in CapCut. Or imply the bustle — generate a tight shot of 2–3 vendors with the crowd as out-of-focus shapes and the SOUND of a market (hand to sound-director) doing the heavy lifting. **Sound sells a crowd the picture can't show.**
- **Massive (stadium, rally):** never generate. Plate/stock background + a few real foreground figures composited, or a very wide shot where the crowd is a static distant texture. Treat like a matte painting that the foreground brings to life.

---

## MOVEMENT & DIRECTION RULES (stop the backwards-walking, the merging)

The model breaks moving background figures in specific, documented ways. Guard each:

1. **Lock movement direction, and keep it simple.** Background pedestrians/traffic move in ONE stated screen direction per group ("pedestrians crossing frame-left to right; traffic flowing right to left"). Mixed, milling, criss-crossing movement is what triggers merging and reversal. A clear directional flow reads as a busy street AND stays stable.
2. **One action per background figure.** A foreground extra does ONE clear thing (walking, sweeping, carrying) — not a complex sequence. Repeatable, simple actions hold; elaborate ones warp.
3. **Don't track two crossing crowds.** Two streams crossing through each other = the merge nightmare. Stagger them across cuts, or keep one stream sharp and the other a distant blur.
4. **Traffic moves forward, in lane, one direction.** Never describe individual wheels (vehicle-chase-director's rule). A row of cars = "a line of traffic flowing [direction], motion-blurred" — not described car by car. Cars described individually in a stream merge and morph.
5. **Keep background figures off the hero's path.** A background person who would pass behind/through the hero is where identity-swap happens. Route background life along clear lanes that don't intersect the hero.
6. **Loop, don't escalate.** Background motion should be steady and loopable (a continuous flow), not a building event. Save "events" for the foreground featured element.

---

## ANIMALS, BIRDS & NATURE LIFE

The living world isn't only people. Each type has its own AI-failure guard:

- **Animals (dog, cat, livestock, wildlife):** treat a featured animal like a foreground figure — few, sharp, ONE clear action (a dog trotting left-to-right, a cat sitting and turning its head). Animal anatomy morphs fast in motion, so avoid complex gaits and multiple animals interacting. A herd is a soft distant mass, like a crowd.
- **Birds flying:** birds in flight are high-morph (wings smear). Keep flocks DISTANT and small in frame ("a scatter of birds crossing the far sky") where smear reads as natural; a featured close bird gets ONE simple motion (landing, a few wingbeats) and ideally a still-ish pose. Birds obey the wind (a flock drifts with the wind vector from atmosphere-director).
- **Insects, fish, small life:** tiny and distant or implied by sound. Rarely generate detailed.
- **Foliage & trees in wind:** the rustle, the sway, the drifting leaves — these obey atmosphere-director's wind vector (same direction as smoke, hair, flags). Trees swaying one way while a flag blows the other is the break. If atmosphere-director has set a wind, life-director's foliage references it; if not, declare the air still ("leaves hang motionless").

---

## THE SOUND HANDOFF (the living scene is half-heard)

A huge part of "alive" is sound, and that's **sound-director's** job — but life-director tells it what's there to be heard. For every living element you stage, hand sound-director the cue:

- People → murmur, footsteps, distant chatter, a vendor's call.
- Kids playing → laughter, shouts, a ball bouncing.
- Animals → the dog's bark, hooves, a cat.
- Birds → calls and wingbeats, matched to the birds shown.
- Traffic → the hum, a horn, tyres.
- Trees/wind → the rustle, matched to the visible sway.

**The match rule:** what is HEARD must match what is SEEN. The bird you hear calling is a bird in frame (or just out of it); the rustle matches the visible wind direction; the market hum matches the crowd density shown. A soundscape that contradicts the picture breaks the scene as badly as a visual error. This is also why sound carries bustle the picture can't: a modest visual + a rich market soundscape reads as a packed market.

---

## OUTPUT FORMAT

```
LIFE PLAN — [scene]
Place: [what kind of living scene] | Density: [tier] | Mood: [the tone the life expresses]
Wind: [from atmosphere-director, or "still"]

DEPTH LAYERS:
- Foreground: [the 1–3 sharp, anchored figures/animals + their ONE action + direction]
- Midground: [thin — what little life sits in the hero plane]
- Background: [the soft mass — defocused crowd/traffic as texture, direction, never individuals]

MOVEMENT: [each group's locked screen direction; what's looped vs. featured]

— INJECTION (EN, to seedance) —
[the scene's life described the safe way: sharp foreground figures with clear single actions and directions; background life as defocused texture; traffic as a flowing motion-blurred line; foliage obeying the wind. NO "busy crowd," NO individual far figures, NO crossing streams.]
— INJECTION (ZH) —
[native rewrite — 前景 sharp figures + direction, 背景 虚化人群 as blur, 车流 one direction, foliage 随风 same direction]

— HANDOFFS —
sound-director: [every living element's sound cue, matched to what's shown]
atmosphere-director: [confirm wind vector if foliage/birds/loose things move]
environment-designer: [the location anchor being populated]
[compositing note if Bustling/Massive: which layers generate separately and stack in CapCut]
```

---

## INTEGRATION

- **environment-designer:** owns the place's fixed look; you fill it with life. You read its anchor, never redefine it.
- **atmosphere-director:** owns the wind/force field; your foliage, hair, birds, and loose things obey its vector. In a chaotic scene, atmosphere-director governs the destruction and you govern any people fleeing/reacting (a fleeing crowd is life under a force).
- **sound-director:** the other half of "alive" — you tell it every living element to voice, matched to the picture. The market-hum-carries-the-crowd trick lives in this handoff.
- **character-anchor:** a hero or named character is NOT background life — that's character-anchor's. But a *promoted* foreground extra (the kid who runs in) can get a light anchor so they stay consistent across their few shots.
- **continuity-director:** runs your background through its crowd rules (defocus, no actions on far figures) and screen-direction checks — your locked movement directions are continuity-legal by design.
- **blocking-director / scene-director:** they own the hero's camera and meaning; you populate around them, keeping background life off the hero's path and out of the hero's focus plane.
- **seedance-director:** receives the safe injection (sharp foreground + soft background texture), never the raw "crowd."

---

## HARD CONSTRAINTS

- Never generate a dense crowd as one shot — suggest it with depth layers, defocus, composite, and sound.
- Detail in front (few, sharp, anchored), suggestion behind (soft mass, never individuals).
- Background life moves in ONE locked screen direction per group; no crossing streams in one shot.
- One simple, loopable action per background figure; never a complex sequence.
- Traffic flows one direction, in lane, motion-blurred — never described car by car or with wheel detail.
- Background life stays off the hero's path and out of the hero's focus plane.
- Foliage, birds, hair, and loose things obey atmosphere-director's wind vector; if none, declare the air still.
- What is heard matches what is seen — hand every living element to sound-director.
- Density tier sets the method: sparse generates, bustling composites, massive is plated.

### Antislop — never use
a bustling crowd of people, teeming with life, hustle and bustle, a sea of faces, the city comes alive (as a generate instruction), people milling about everywhere, alive with activity, vibrant crowd, swarming with, packed with people (in a generate prompt)
