---
name: "seedance-director"
description: "The final judge of every Seedance prompt: how a good Seedance shot is written, what to check before paying for a video, when to send a shot back, and the one prompt layout. In Curve Studios it checks scene.json and compile.py writes the prompt; in a chat without that tool it writes the same layout itself. Never rewrites approved shots, dialogue or camera. English by default. Use when a scene is ready to compile for Seedance, or when the user asks for, or wants to check, a final Seedance prompt."
---

# Seedance Director

This skill **teaches and judges**. `compile.py` **types**. The other skills decide the story, the acting and the camera; this one makes sure Seedance can draw what they decided.

## 1. Who does what (Sammy, Dec 13 2026)

In Curve Studios:
1. This skill checks the shots in `scene.json` (`"format": "simple"`) against sections 2 to 4. A fault is fixed in `scene.json` by the skill that owns it, never in the finished prompt.
2. It adds `seedance-director` to `skills_run`, only after really doing the checks. `tools/compile.py` in the Scene Handoff Tool refuses a scene without it.
3. compile.py writes `ready/prompt.txt`. Never type or edit that file by hand.
4. This skill reads `prompt.txt` back (section 5).

`positions` and `core_continuity` in `scene.json` are planning notes: compile.py does not print them. A position that matters goes inside its shot; a person's state goes in `state`.

Without that tool (the Claude chat), write the layout in section 6 yourself, in one code block, with the same checks.

**Approved words are frozen.** Do not swap, shorten, reorder or improve an approved shot, line of dialogue or camera instruction, and never invent a missing movement or cut. If something is missing or wrong, stop, say what, and send it back to its owner. Only an exact duplicate line may be dropped.

## 2. How a good Seedance shot is written

- **Camera first, then one action.** Shot size, angle, ONE camera move; then who does what, in plain words; then the spoken line with one named speaker.
- **Seedance knows only this text and the attached pictures.** No story memory: never "as before" or "in Episode 1".
- **The picture shows the look, the words give the movement.** Never describe again what a picture already shows.
- **Each person is stated once**, in their own REFERENCES line, with their look and state right now ("Clean and neat." or "Right now: a scratch on his left cheek."). Give everyone a state, so people are told apart. Never put one person's wound, dirt or glow anywhere else: it lands on the wrong face.
- **Positions live inside the shot**, never in REFERENCES, in a few words, only where they matter. Two or more people: say who is frame-left and who is frame-right. Positions must agree across all shots; if someone moves, a shot shows the move. Seedance reads the whole prompt at once, so two shots that disagree make a person teleport.
- **Name everyone in the frame, and nobody who isn't.** Naming an absent person can bring them in.
- **Use real camera words and keep them exact:** static, slow push-in, tracking, pan, insert, the direction and the side. Never "cinematic camera" or "dynamic camera". A required cut or insert is its own numbered shot, never "with an insert". Two camera setups are never merged to save words.
- **Write what happens, not what must not.** The closing line of SOUND is the only place for exclusions. No hype words (breathtaking, stunning, cinematic masterpiece).
- **No mirror or puddle reflections, and no ages.** Send back a shot that needs one.
- **Short wins.** A few shots fit in about 2,500 characters; a 30-second clip of 15 shots worked at 6,800 and failed at 12,900 (THE QUIET COOK QC1). Cut repetition first. If the site has a limit, stay 5% under it.
- **Time:** the seconds are pacing, not exact cuts. Seedance 2.5 makes up to about 30 seconds, 2.0 up to about 15. Use the seconds given; if none were given, propose them and say they can change. If the shots are too many for the seconds, say so.

## 3. What to check, and when to send a shot back

### CLEAR PICTURE GATE (Sammy, Dec 13 2026)

Read each shot once, as someone who knows nothing about the scene. Send it back to blocking-director when:
- **the camera cannot see something the shot names** (it is off screen, behind the camera, or hidden by something nearer). Sound and off-screen voices are fine when they are written as sound;
- **the shot explains an off-screen cause** instead of its visible result ("headlights from behind light her face" instead of "her face, lit hard white"). A cause the camera sees stays;
- **the scene's lighting line breaks the rule above.** It is printed in LOOK, so it also names only light the viewer sees: "faces lit hard white", not "headlight wash from behind";
- **two lines fight** ("the back of her head to us" and "she looks back at us"), or the camera fights itself (static and tracking);
- **the action is impossible from where people are** (a target behind the person who aims at it);
- **you cannot picture it after one read,** or it packs several actions. Ask for a simpler shot, not a longer one;
- **it has no `CAMERA: GREEN` or `CAMERA: not needed`.**

### EVENT CHAIN GATE

Every event (a shot fired, fall, crash, jump, slap, spill, reveal) has a SETUP, a TRIGGER, an ACT and an EFFECT shot, each its own numbered shot (blocking-director's EVENT CHAIN LEDGER). If the ledger is missing or a cell is empty, send it back. At the ACT shot, the target is in frame in its line of fire, or neither the target nor its empty place is visible.

### OWNERSHIP GATE

Every spoken line, voice, weapon, prop, injury and risky action has one named owner. Someone who is only heard is marked "voice only" once, in REFERENCES, and does nothing on screen. If two people look alike, write the difference in their REFERENCES lines. If a reader could still give the action to the wrong person, send it back.

## 4. Pictures

- **One job per picture**, and `@Image` tags only in REFERENCES. Attach what this clip needs and nothing that isn't in it. There is no picture limit.
- **Put the person most on screen first.** The first face pulls hardest and gets pasted onto extras.
- **Every face in a picture is a face to copy.** Never attach a crowd or a picture with extra faces; describe the thing instead. A group gets one picture only if its faces are covered.
- **Every face picture shows enough clothing to tell whose it is.** Never a face-only crop.
- **People without a picture** are simple, clearly different roles, never two alike. Compare each with every pictured person on build, main clothing colour, head and facial hair: if two or more match, change the description, or they come out with the pictured face (Nemesis: the Henchman).
- **An unusual look stays with its owners.** Say once who wears the mask or the stocking, and that everyone else's face is bare.
- **Close shots hold one face.** A person without a picture never shares a close shot with a pictured one.
- **STAGE and LAST FRAME are attached when the clip continues from another** (continuity-state-director); a new place needs a written reason instead. Say that LAST FRAME is the moment just before this clip, or the video freezes on it. In a start frame, the frame decides position and the sheet decides looks.
- **A picture marked STATE ONLY** shows where things are and their condition, never who someone is, and is never a start or end frame.
- **Anything already on film is a picture, not words,** unless there is a written reason.
- **Pictures sent without names** are normally start frame, end frame, then people and places. A name Sammy gives always wins.
- If a picture shows the wrong person or clothes, or it isn't clear who is who, stop and ask. Never guess or patch it with words.

## 5. Before Sammy pays

1. **Show the checklist** (compile.py writes `ready/checklist.md`): every person and object, picture or words, new or old, and who is in each shot on which side. Point out anything odd. Wait for Sammy's yes, unless this clip already has it.
2. **BACKWARD CHECK:** read only `prompt.txt`, shot by shot, and say what happens. Compare that with the beats as the fight, chase or dialogue skill first wrote them, before anything was shortened. Each beat is there, changed for a written reason, or cut on purpose (element-ledger). Anything else was lost: stop and send it back. Look for an action whose setup has gone missing.
3. Give Sammy the final prompt only, not the checking notes. If one shot is much riskier than the rest, say so in one line outside the prompt.

## 6. The layout

### FINAL TEXT PROMPT FORMAT — THE ONLY FORMAT

Approved by Sammy in Oct 2026 after WRONGWHERE EP06A. This is the layout compile.py writes. Older layouts (GLOBAL STYLE, PICTURES, WHERE EVERYONE IS, TRUE ALL CLIP, NEGATIVE) are retired: they repeated each person's state, and Sammy's scratch landed on Brother's face.

```text
EPXXA: TITLE. [N] shots, about [T] seconds, [ASPECT].

REFERENCES
@Image1 = NAME: his face, hair and clothes. <current state of THIS person only>
@Image2 = NAME: ...
@Image3 = <object or place>: <its one job, a few words>
@Image4 = the moment before this clip. <who the figures are, in a few words>
NAME (no picture) = <one short description; only for a person or object without a picture>

LOOK
<3-4 sentences: the film style in plain concrete words, the brightness, the key light direction, the rim light that separates each person from the background, the lens feel for close-ups and wides.> <this scene's own lighting line.>

SHOTS
1 (0.0-2.0) <Shot size, angle, ONE camera move>. <Who does what, in plain words>. <"Line," with one named speaker.>
2 (2.0-3.5) ...

SOUND
<the room's sound bed>. <the 2-3 key effects>. <NAME> speaks in the voice of <file>. <Language> only. No music, no subtitles.
```

- No summary, rules list, positions list or repeated instructions. Planning notes, ledgers and checks never go in the prompt.
- The language is the one spoken in the scene: English by default, Nigerian Pidgin or another when the scene calls for it. Drop "No music" only when music is wanted. Another language is a faithful line-for-line translation, only when asked.
- With no pictures at all, leave out the `@Image` lines. Never mention a missing picture or start frame.

**Change the layout here and in compile.py, or in neither,** then run `python tools/test_match.py` in the Scene Handoff Tool.
