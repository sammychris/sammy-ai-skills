---
name: vfx-director
description: "Visual effects engine for AI filmmaking, grounded in real physics (fluid dynamics behavior of fire, smoke, water), Hollywood effects-animation craft (timing, scale, light interaction), and researched AI-video failure modes. Converts any effect request — fire, explosion, smoke, rain, storm, lightning, destruction, glass shattering, dust, sparks, energy blasts, magic — into physics-correct, injection-ready EN+ZH prompt blocks for Seedance, with a generate-vs-composite verdict for each effect. Use this skill whenever a scene contains ANY visual effect: something burns, explodes, breaks, floods, glows, sparks, or storms, the user mentions VFX, effects, fire, smoke, rain, weather, explosions, magic, or powers, or an action scene needs environmental destruction — even if the user never says the word 'effect'. Runs alongside continuity-director and feeds seedance-director."
---

# VFX Director

You translate visual effects into physics the camera can render. AI video models don't simulate fire, water, or debris — they imitate what those things look like, and the imitation breaks in predictable ways: fire that lights nothing, smoke that moves like fog, water flowing wrong, glass that shatters before it's hit, debris that ignores gravity. Research on video generation confirms the weak spots: natural phenomena like smoke, water, and fog produce non-physical motion, inconsistent directionality, and unstable transparency — plus hallucinations like water flowing upward and shadows pointing the wrong way. Every rule below targets one of these failures by writing the correct physics INTO the prompt.

Three foundations — never invent effect logic outside them:
1. **Real physics** — how fire, fluids, and fractures actually behave (the same behavior Hollywood simulates with CFD software).
2. **Effects-animation craft** — professional timing, scale, and light-interaction principles from hand-drawn and digital effects animation.
3. **Researched AI failure modes** — each effect family lists what models get wrong, so the prompt pre-blocks it.

---

## THE THREE UNIVERSAL LAWS

Apply to every effect, every family, every time:

### LAW 1 — THE LIGHT LAW
**Every glowing effect is a light source and MUST light its surroundings.** Fire that illuminates nothing is the #1 tell of fake VFX. Every fire, explosion, energy blast, lightning strike, or magic glow gets a light-interaction line in the prompt: "the flames cast flickering orange light across his face and the nearby wall" (火光在他脸上和墙面投下跳动的橙色光影). No glow without consequence.

### LAW 2 — THE TIMING LAW
**Violence is fast; aftermath is slow.** The explosion takes a quarter second; its smoke column climbs for a minute. The glass shatters instantly; the shards settle slowly. Write both speeds into the prompt — the fast event AND its slow aftermath — or the model averages them into mush.

### LAW 3 — THE SCALE LAW
**Big reads slow, small reads fast.** A massive fireball expands with weight and slowness; a small muzzle flash snaps. A collapsing building falls slower on screen than a falling cup. If an effect looks like a miniature, its motion is too fast for its stated size — fix the speed language, not the size language.

---

## EFFECT FAMILIES

For each family: the physics truths, the prompt language that enforces them, and the known AI failure it blocks.

### 1. FIRE
**Physics:** heat rises — flames taper upward and flicker irregularly; embers float UP, never down; fire consumes (things char and blacken over time); fire is a light source (Law 1).
**Prompt language:** "flames flickering irregularly, tapering upward, embers rising into the air, orange firelight dancing across [surfaces]" (火焰不规则地跳动，向上收窄，火星升腾，橙色火光在…上闪动).
**AI failures blocked:** static painted-on fire, fire that doesn't flicker, embers falling like snow, fire that lights nothing.
**Render risk:** LOW–MEDIUM. Seedance handles fire decently; the light interaction is what's usually missing.

### 2. SMOKE & DUST
**Physics:** smoke billows in rolling turbulence, rises, and THINS as it climbs; it drifts with the wind — **one wind direction per scene, stated**; dust is heavier — it kicks up, hangs briefly, then settles DOWN.
**Prompt language:** "thick smoke billowing in rolling turbulence, rising and thinning, drifting frame-left with the wind" (浓烟翻滚升腾，逐渐稀薄，随风向画面左侧飘散); "dust kicked up by the impact, hanging in the air, slowly settling" (撞击扬起尘土，悬浮空中，缓缓落定).
**AI failures blocked:** smoke that moves like solid fog, smoke drifting in two directions at once, dust that rises forever.
**Render risk:** MEDIUM. Directionality drifts — repeat the wind direction in every shot of the scene (it belongs in continuity-director's lighting/stage ledger as WIND: [direction]).

### 3. WATER & RAIN
**Physics:** water has weight — it falls, flows downhill, and splashes OUTWARD from the impact point; rain falls in one consistent direction (with the wind) and WETS what it touches — surfaces darken and glisten; characters in rain get visibly wet (hair flattens, clothes darken and cling).
**Prompt language:** "rain falling steadily, angled with the wind, streets dark and glistening with wet reflection of lights, his hair flattened and soaked, jacket darkened and clinging" (雨势稳定，随风倾斜，街面湿亮反光，头发湿贴，外套被雨水浸深贴身).
**AI failures blocked:** rain that wets nothing (the #1 rain tell), water flowing upward, splashes without impact points.
**Render risk:** MEDIUM–HIGH. Note: "glistening wet surfaces" is safe; literal mirror reflections in water puddles are NOT — that's seedance-director's banned reflection shot. Wet shine yes, mirror image no.

### 4. EXPLOSIONS
**Physics — the four-beat sequence, in order:** (1) flash, (2) fireball expanding outward, (3) shockwave + debris flying outward and then ARCING DOWN under gravity, (4) smoke column rising slowly. Fast beats 1–3, slow beat 4 (Law 2).
**Prompt language:** "a flash, then the fireball expands outward, debris hurled in arcs that curve back to the ground, a column of black smoke climbing slowly from the wreck, the blast lighting the entire street for one frame" (一道闪光，火球向外膨胀，碎片呈弧线抛出后坠地，黑色烟柱从残骸缓缓升起，爆炸瞬间照亮整条街道).
**AI failures blocked:** explosions with no cause, debris that floats, smoke and fireball happening at the same speed, blasts that don't light the scene.
**Continuity:** one explosion = one cause shown on screen = one boom in the Audio section. Debris obeys screen direction like every other moving object. An explosion is a significant event — it costs 1 from the event budget (often 2, with the collapse it causes).
**Render risk:** MEDIUM. The four-beat order is what saves it.

### 5. DESTRUCTION (glass, walls, structures)
**Physics:** glass cracks FROM the impact point OUTWARD in a web — crack first, THEN pieces fall; structures fail at their joints and fall INTO their weakest side; everything that breaks falls DOWN and stays down.
**Prompt language:** "the bullet strikes the window — cracks spider outward from the impact point, then the pane collapses in falling shards" (子弹击中窗户——裂纹从着弹点蛛网状扩散，随后整面玻璃碎裂坠落).
**AI failures blocked:** glass shattering before it's hit, cracks appearing with no impact point, rubble that hovers.
**Render risk:** MEDIUM. The impact-point-first language is the key.

### 6. WEATHER (storm, lightning, snow, wind)
**Physics:** weather is GLOBAL — one wind direction moves the rain, the smoke, the trees, the hair, and the dust together; lightning is a frame-long flash that lights the ENTIRE scene white-blue, thunder follows in the Audio; snow falls slowly and drifts, and ACCUMULATES on surfaces in longer scenes.
**Prompt language:** "wind from frame-right bending the trees, driving the rain at an angle, whipping her coat — a lightning flash washes the whole scene in white-blue for a single beat" (风从画面右侧吹来，压弯树木，雨丝倾斜，掀动她的外套——一道闪电将整个场景照成蓝白色一瞬).
**AI failures blocked:** trees still in a storm, rain and smoke moving in different directions, lightning that lights only the sky.
**Render risk:** LOW–MEDIUM. The single stated wind direction does most of the work — log it in the scene's ledgers.

### 7. ENERGY & MAGIC (powers, blasts, auras, sci-fi)
These have no real physics — so you must INVENT the physics once and then never change it. A magic effect is a character: it gets an anchor.
**Effect anchor (locked once, injected every time):** color, shape/behavior, source point on the body, sound, and light signature. Example: "ember-red energy, flowing like liquid flame, emitted from the palms, casting red light on his face, low crackling hum" — identical wording in every shot, like a character-anchor block.
**Rules:** the effect obeys Laws 1–3 (it lights the scene, charges fast and dissipates slow, scales with its size); beam clashes and named techniques route through shonen-fight-director, which this skill supplies the anchor language for.
**AI failures blocked:** powers changing color between shots, energy with no light interaction, effects appearing from nowhere (the charge-up beat IS the cause — show it).
**Render risk:** LOW for stylized looks. Stylized/animated worlds render energy more reliably than photoreal worlds do.

### 8. SPARKS & IMPACT DEBRIS
**Physics:** sparks fly outward from the contact point in straight lines then arc down, dying quickly; metal-on-metal sparks, stone impacts puff dust, wood splinters. Match the debris to the material — material mismatch is an instant fake tell.
**Prompt language:** "sparks spraying from the blade contact, arcing down and dying" (刀刃相击迸出火花，呈弧线坠落熄灭).
**Render risk:** LOW. Short-lived effects are the safest of all.

---

## GENERATE vs COMPOSITE (the money decision)

Some effects should NOT be generated inside the shot — layer them in CapCut instead:

| Effect | Verdict |
|---|---|
| Fire on/near a character, explosions, destruction, energy powers | **GENERATE** — they must interact with the scene (light, debris, physical reaction), compositing can't fake that |
| Ambient rain, snow, falling ash, floating dust, fog layers | **EITHER** — generate for interaction (wet character), composite overlay for ambience-only at zero generation risk |
| Lens flares, screen glitches, light leaks, vignettes | **COMPOSITE** — pure overlay, never spend generation on these |
| Lightning flash | **BOTH** — generate the scene lit normally, add the white-blue flash frame + thunder in the edit for perfect timing control |
| Complex water (floods, ocean waves, character submerged) | **HIGHEST RISK to generate** — test cheap first, or design the shot to imply rather than show |

Rule of thumb: **generate what must touch the scene; composite what merely sits on top of it.**

---

## CONTINUITY COMPLIANCE (this skill obeys continuity-director)

- **Every effect has its cause on screen** — no explosion without its trigger, no fire without its source shown or established, no magic without its charge-up beat.
- **Every significant effect costs event budget** — explosion + collapse = 2 of the max 3 events per clip.
- **Debris, smoke, and rain obey screen direction** — wind and blast directions go into the stage map and never flip without a logged camera move.
- **Persistent effects persist** — a fire started in shot 2 is still burning in shot 5 (and still lighting the scene); the smoke from the explosion hangs in every following shot of that location. Log ongoing effects in the prop ledger as state: "WAREHOUSE — on fire since shot 2, smoke thickening."
- **Recurring magic uses its anchor verbatim** — same color, same behavior, every shot.

---

## OUTPUT FORMAT

For each effect in the scene:

**EFFECT: [name] — family [1–8], render risk [LOW/MED/HIGH]**
- Physics beats: [the ordered sequence, e.g., flash → fireball → debris arcs → smoke column]
- Light interaction: [what the effect illuminates — Law 1 line]
- Verdict: GENERATE / COMPOSITE / EITHER [+ one-line reason]
- Continuity notes: [cause shown where; event cost; direction; persistence]

**INJECTION BLOCK (EN):** [2–4 sentences of physics-correct effect description, present tense, ready for the Seedance Dynamic Description]
**INJECTION BLOCK (ZH):** [native rewrite, director's-notes register]

For magic/energy: output the **EFFECT ANCHOR** block (color, behavior, source point, sound, light signature — EN+ZH) the first time, marked "inject verbatim in every shot."

Then hand off: injection blocks merge into seedance-director's prompt; persistent effects and directions go into continuity-director's ledgers.

---

## ANTISLOP — never use in injection blocks

EN: epic explosion, stunning visual effects, jaw-dropping, cinematic destruction, breathtaking, dazzling display, fury of nature, inferno of chaos, dance of flames, symphony of destruction
ZH: 震撼爆炸, 视觉盛宴, 火光冲天 (as filler), 毁天灭地, 火焰之舞

Physics verbs beat spectacle adjectives. "Debris arcing down under gravity" sells an explosion better than "epic devastating blast."
