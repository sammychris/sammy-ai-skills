# Research Notes — Superpower Action Director

**Purpose:** External evidence supporting the operational rules in `SKILL.md`.

This file is not a style bible. The Style Director remains the authority for project style.

---

## 1. CHARACTER AND POWER RULES SHOULD PRECEDE CHOREOGRAPHY

### Freddy Bouciegues — *Free Guy* fight coordination
Source: Stunts Unlimited / Slate interview
https://stuntsunlimited.com/freddy-bougiegues-free-guy/

Bouciegues describes beginning by defining a character's powers, limitations and weaknesses, then building the world and choreography from those rules. He also describes previs as a useful template for directors and animators.

**Operational consequence:**
- create an Action Profile before move design;
- define what powers can/cannot do before spectacle;
- choreograph from character capability, not a generic move library.

### Brett Chan — *Warrior*
Source: Slashfilm interview
https://www.slashfilm.com/625516/warrior-stunt-coordinator-brett-chan-on-how-you-craft-a-great-action-scene-interview/

Chan emphasizes that action should tell story and that stature, build and temperament change how the same move reads. He contrasts a fast precision fighter with a freight-train-like opponent.

**Operational consequence:**
- mass, speed, power generation and temperament must alter choreography;
- avoid equal-mass syndrome;
- action must reveal character, not only determine a winner.

### Chris Brewster — superhero action
Source: Slashfilm interview
https://www.slashfilm.com/1069395/black-adam-fight-coordinator-chris-brewster-on-how-to-stage-an-epic-superhero-fight-exclusive-interview/

Brewster discusses adjusting combat behavior to the character's power scale and using character moments so the audience feels the protagonist's experience.

**Operational consequence:**
- durability and power scale alter aggression/defense/recovery;
- preserve emotional beats inside superhero action.

---

## 2. MAP THE SPACE BEFORE THE FIGHT

### Chris O'Hara — *Hobbs & Shaw*
Source: Stunts Unlimited
https://stuntsunlimited.com/interview-with-chris-ohara/

O'Hara describes mapping out the room as part of developing the fight.

**Operational consequence:**
- build an Environment Action Map before choreography;
- identify usable surfaces, obstacles, routes and breakable elements;
- treat geography as a constraint and opportunity.

### Action previs / stuntvis
Source: ActionVFX interview with Dave Macomber
https://www.actionvfx.com/blog/interview-with-hollywood-stuntman-dave-macomber

Macomber describes stunt previs as a way to convey the intended action and to align props, effects, wardrobe, sets and other departments. He stresses that visual flourishes should help people concentrate on the action concept.

**Operational consequence:**
- solve action logic before cosmetic complexity;
- make the action package legible enough for downstream departments to execute;
- effects exist to clarify/sell the action, not conceal weak choreography.

### Frame.io action editing / previs
Sources:
https://blog.frame.io/2021/07/01/art-of-the-cut-f9-fast-saga/
https://blog.frame.io/2021/08/18/art-of-the-cut-suicide-squad-james-gunn/

Editors describe previs/stunt-vis as a spatial template and ask which angle best communicates each beat.

**Operational consequence:**
- exact shot design is downstream, but the action specialist must state the information each beat requires the camera to reveal;
- restore spatial orientation when scale/geography become complex.

---

## 3. FAST ACTION MUST GUIDE THE EYE

### Vashi Nedomansky — *Mad Max: Fury Road* editing analysis
Source:
https://vashivisuals.com/the-editing-of-mad-max-fury-road/

The analysis describes eye trace and crosshair/center framing as ways to keep critical information easy to acquire across fast cuts, avoiding the viewer hunting for the subject.

**Operational consequence:**
- rapid cuts should preserve a visual acquisition bridge;
- eye trace, movement direction, force direction or shared objects can carry attention;
- center framing is one tool, not a universal mandate.

### Fast cutting without chaos
Source:
https://vashivisuals.com/the-fastest_cut/

The article contrasts comprehensible high-speed editing with disconnected "chaos cinema."

**Operational consequence:**
- speed is not created by random cutting;
- use cuts to reveal committed action and consequence;
- give the audience readable states between dense bursts.

---

## 4. GRAPHIC MOTION CAN REPLACE GENERIC SMOOTHNESS — WHEN STYLE PERMITS

### fxguide — *Into the Spider-Verse* visual techniques
Source:
https://www.fxguide.com/fxfeatured/why-spider-verse-has-the-most-inventive-visuals-youll-see-this-year/

The production deliberately reduced conventional motion blur, often animated on twos (and sometimes threes), held poses when useful, and used graphical lines and other comic-print devices to imply motion. The aim included making paused frames feel intentionally designed.

**Operational consequence:**
- graphic clarity can sometimes outrank continuous smoothness;
- holds/stepped cadence can make a pose or impact readable;
- motion lines and graphic devices may carry directional information;
- **never import these devices unless the active Style Lock permits them.**

Graphic style is not owned by Superpower Action Director. Style Director decides whether these techniques belong in the project.

---

## 5. WEB/TETHER MOVEMENT HAS ITS OWN PHYSICS AUTHORITY

### Insomniac / PlayStation Blog
Source:
https://blog.playstation.com/2018/09/06/insomniac-interview-the-tech-behind-marvels-spider-man/

Insomniac describes attaching swing lines to actual architectural points and using camera, field of view and animation to sell the superhero feel while preserving momentum.

**Operational consequence:**
- do not let this skill rewrite anchor/arc/momentum logic;
- when web/tether movement is defining, consume the **Web Acrobatics Director** output;
- the new skill's job is the larger power/environment/action-sequence system around that validated movement.

The existing Web Acrobatics Director already formalizes:
- real anchors;
- cast → catch → load → drive → release;
- tangent release vectors;
- momentum-linked traversal;
- wall-run/contact logic;
- three-dimensional evasive tether combat;
- camera coupling;
- web/tether failure guards.

Do not duplicate or compete with that specialist.

---

## 6. SEEDANCE-SPECIFIC CONTROLLABILITY SUPPORTS ROLE-BOUND REFERENCES

### ByteDance Seedance 1.0
Source:
https://seed.bytedance.com/en/seedance

ByteDance describes native multi-shot generation, consistency across shot transitions and prompt following for complex action and camera movement.

### ByteDance Seedance 1.0 technical-release note
Source:
https://seed.bytedance.com/en/blog/tech-report-of-seedance-1-0-is-now-publicly-available

ByteDance describes 10-second multi-shot videos with 2–3 transitions and coherent changes among wide, medium and close-up views.

**Operational consequence:**
- multi-shot action can be designed intentionally rather than assuming one continuous chase camera;
- scale changes should have narrative/information jobs;
- do not overload a short generation with unnecessary shot transitions.

### ByteDance Seedance 2.0 release
Source:
https://seed.bytedance.com/en/blog/seedance-2-0-%E6%AD%A3%E5%BC%8F%E5%8F%91%E5%B8%83

ByteDance states that Seedance 2.0 supports mixed multimodal references and can reference composition, motion, camera movement, visual effects and audio, with improved controllability for complex interactions.

### Dreamina Seedance 2.0 product page
Source:
https://dreamina.capcut.com/tools/seedance-2-0

Dreamina describes using separate image/video/audio references to guide look, motion, camera, editing style and audio.

### ByteDance Seedance 2.5 — current long-form / reference behavior
Sources:
https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5
https://seed.bytedance.com/en/seedance2_5

ByteDance states that Seedance 2.5 can generate up to 30-second audio-video clips, improves multi-shot continuity, supports many role-specific multimodal references, and adds timestamp-level editing. The same official release explicitly notes remaining room for improvement in the physical plausibility of complex motion and in stability when multiple subjects interact.

**Operational consequence:**
- 30 seconds is permission for a fuller causal sequence, not permission to multiply simultaneous actions;
- use timed action phrases and clean outgoing states;
- bind reference roles explicitly: identity, environment, motion, camera, style, power/VFX, audio;
- do not let one reference silently control every domain;
- put non-negotiable constraints early and keep instructions observable;
- treat complex multi-character physical interaction as a drift risk and simplify/split when needed;
- when a test fails, change one dominant variable first.

---

## 7. RESEARCH-DERIVED ANTI-DRIFT PRINCIPLES

1. **Character rules before moves.**
2. **Power rules before effects.**
3. **Map the space before choreography.**
4. **Causal action before cosmetic VFX.**
5. **One Primary Read at a time in dense action.**
6. **Guide the eye across cuts.**
7. **Use reaction/hold states to confirm consequence.**
8. **Let mass, speed and temperament differentiate opponents.**
9. **Role-bind multimodal references.**
10. **Keep web/tether physics under Web Acrobatics Director.**
11. **Keep style under Style Director.**
12. **Simplify before expanding prompt length.**

---

## 8. STYLE-DIRECTOR INTEGRATION

The active Style Director's Global Style Lock remains mandatory across its eight domains:
- visual/surface;
- lighting/color;
- framing/composition;
- camera/optics;
- staging/blocking;
- motion/performance;
- timing/editorial;
- effects/physical-world.

Superpower Action Director may ask: **"How does this action express the locked style?"**

It may not ask: **"What cool style should I add?"** when style is already locked.

If a reference-video technique conflicts with the active Style Lock, retain only the transferable action logic and discard the conflicting surface treatment.
