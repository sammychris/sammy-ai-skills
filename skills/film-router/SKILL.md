---
name: "film-router"
description: "Runs Samuel's film-production skills progressively for START FILM, START EPISODE, START SCENE, and CONTINUE. Uses one append-only PROJECT_HISTORY.md record as committed production canon, pulls it only when needed, and commits only fully approved scenes. Routes Story Director → Episode Director → Story Sense Check for episodic work, then Scene → Style → Staging → required specialist(s) → Blocking → performance/conditional layers → Continuity → minimal references → Seedance. Anime projects (Kling) run their own short route led by anime-director. Storyboards are optional review tools, not automatic gates. GENERATE remains the only render authorization."
---

# Film Router

**Helper split (Nov 2026):** every tool step in this route (`compile.py`, `review.py`, `splice.py`, Clip Desk, posting) goes to a Haiku helper through the **tool-runner** skill. The skills and all decisions stay with you.

One command runs the production chain. You are an instruction card, not a system:
no database, no receipts, no constantly rewritten state file. The chat is the
working tree; the project's append-only history is committed production canon.

Routing lives here; filmmaking rules live in the filmmaking skills. Never copy a
skill's doctrine into this file — invoke the skill and let its own rules apply.

## Version-control production model

Use a Git-like production discipline without inventing Git commands:

- **Active chat = working tree.** Drafts, revisions, specialist passes, audits,
  tests, failed generations, and provisional decisions live here while the scene
  is being built.
- **`<PROJECT>_HISTORY.md` = committed production canon.** It is append-only by
  default and exists exactly once per project.
- **Check before create.** Whenever a project starts or resumes, first determine
  whether that project's `<PROJECT>_HISTORY.md` already exists. If it exists,
  reuse that exact file and never initialize a replacement or duplicate. If it
  does not exist, create it exactly once as the project's history record as soon
  as the accepted project name is known. Do not invent a filename before the
  project name is known.
- **Pull once.** Read an existing project history at the start of a new scene, a new
  episode, or when returning after a context gap that prevents reliable
  continuation. Do not re-read it between specialists or after every decision.
- **Commit once.** Append a scene only after it is fully developed, required
  references are accepted, the final generation prompt is tested when testing is
  part of the workflow, and the user explicitly approves the finished scene.
- **Never rewrite committed canon silently.** Later corrections are appended as
  correction commits that identify what prior fact they supersede.
- A separate approved story/story-bank file remains the authority for story
  development when the project has one. Do not duplicate the whole story
  manuscript into production history.

## Commands

- `START FILM` or a new story — build the overall story/series foundation first.
- `START EPISODE` — build the episode with `episode-director`, run `story-sense-check-director`, then proceed scene by scene after approval.
- `START SCENE` — pull committed project history once, then begin the next scene.
- `CONTINUE` — continue from the active chat state. Pull project history only if
  the needed committed context is no longer reliably present.
- `APPROVE` — accepts the presented story, scene, or asset. Only a **fully
  completed/tested scene approval** creates a history commit.
- `CHANGE <what>` or `CORRECT <what>` — change only the named thing, then
  re-present the affected material. Do not touch project history while revising.
- `GENERATE` — the only word that allows a render. Never infer it.

Sequential instructions execute sequentially: "APPROVE. Now compile." does both.

## THE MAX RULE (Sammy, Dec 20 2026: fixed, never skip)
The skills are specialists. Each one runs at its EDGE every time, never the safe or average version. Sammy should never have to ask for this.
1. **Specialists at full strength.** Fight directors (anime-director's fight section, shonen-fight-director, mma-fight-director, weapon-fight-director, cinematic-fight-director) write long, hard-hitting exchanges with escalation, contact, cost and a reversal. The camera is bold: low hero angles, scale shots, orbits on the peak, impact frames on the key hits, wide resets. character-performance-director gives edgy, bold personalities, not plain ones.
2. **The fight leads.** Fight share follows the story's set split (story bank default: fight 45%; heavy-fight parts at least 60%). Talk never squeezes the fight; short lines land on hits or in the breaks.
3. **Checked, not trusted.** Before READY: (a) code counts fight seconds per clip from the tagged shots ([FIGHT] / [STORY]) and blocks anything under the target; (b) a fresh reader scores INTENSITY: every fight shot has a real hit, contact, escalation or cost, and the camera is bold. Anything that reads safe, short or average is NOT READY and gets pushed harder.
4. **Two fresh reads.** After fixing what the first fresh read flags, run a second fresh read before READY.

## The chain

**Anime projects (Sammy, Dec 19 2026):** when the project is anime (the series bible names an anime look, or Sammy says so), use the ANIME ROUTE below instead of the START SCENE chain. anime-director leads and owns the episode shape, openings, monsters, fights, camera, look, dialogue timing, intro cards and the Kling prompt.

**ANIME ROUTE**
- START FILM: story-director → story-world-director → character-bible → story sense check (fresh Opus helper), with anime-director's episode shape and laws (its sections 1–4) as the brief.
- START EPISODE: agree the clip budget with Sammy (default: 3 Kling clips of 45 s, finished cut above 2:00) → episode-director builds the episode in anime-director's 3-clip shape → story sense check (fresh helper) → Sammy approves.
- BUILD THE EPISODE (replaces START SCENE for anime; the episode is built as one and cut into clips at the end): anime-director (episode plan, event chains, fight, stage, camera) → dialogue-scene-director (the words) → character-performance-director (the acting) → anime-director (timed shot lists) → continuity-director (in full on every clip) → pictures for each clip → anime-director writes the Kling prompts → fresh-helper read → one line to Sammy: READY / NOT READY → wait for GENERATE.
- After clip 1 renders: continuity-state-director on its final cut, adjust the start of clip 2 to blend, then clips 2 and 3.
- Not run for anime (anime-director covers them): scene-director, style-director, staging-director, shonen-fight-director, weapon-fight-director, assault-director, blocking-director, kinetic-camera-director, tempo-director, vfx-director, seedance-director, compile.py. lens runs only for character sheets and place pictures.
- Skill stamps: write the skills that ran in the episode file's `"skills_run"` and the list above in `"skills_skipped"` with the reason `anime route (anime-director)`. compile.py is for Seedance; until it has a Kling mode, anime-director writes the Kling prompt files itself.

### START FILM / new project

- Apply the existing history existence rule once the accepted project name is known.
1. **story-director** — build/doctor the overall story or series arc and its durable story blueprint. Keep provisional until approved.
2. **Story approval** — `APPROVE` or `CHANGE <explanation>`.
3. As recurring production foundations become accepted — recurring character anchors, recurring environment anchors/geography, recurring props/devices, project Style Lock, and other durable canon — append them to the existing `<PROJECT>_HISTORY.md` as PROJECT FOUNDATION. One-off characters and places do not become permanent assets by default.
4. For an episodic project, proceed with `START EPISODE`. For a non-episodic film, use the approved Story Director scene breakdown and proceed scene by scene.
5. A Full Story Overview storyboard is **optional**: use it only when the user asks for it or when a visual review would materially clarify a complex story. It is never continuity authority.

### START EPISODE / new episode

1. Pull the project's accepted story/canon once when needed.
2. **Clip budget first.** Before breaking the episode, agree the runtime and clip count with the user (for example a 3-minute Seedance episode = 6 clips of 30 s; an anime Kling episode = 3 clips of 45 s; the user's episodes run 1–3 minutes). Pass it to episode-director as the target runtime. Story that does not fit is cut at story level, not squeezed into denser clips.
3. **episode-director** — build the complete episode to that runtime. It plans dramatic scenes; the clip budget decides how many generations they get.
4. **story-sense-check-director, run by a FRESH OPUS helper (Sammy, Dec 10 2026)** — the brain never checks its own story. A fresh Opus (new context, no part in writing it) runs the skill in full on the whole story / series / episode, questions everything (how did this come to be? who knew it, and how?) and reports problems only. The brain decides the fixes. Once per story, series or arc, before scene production.
5. If Story Sense returns FIX/REBUILD, repair only the affected story material and rerun the check.
6. Present the corrected episode for approval. Do not begin Scene 1 until the episode is approved.
7. A storyboard remains optional/on request; it is not an automatic gate.

### CONTINUE inside an approved episode

Every SCENE runs the full chain below once, and every skill is implemented in full, never paraphrased or worked from memory. **Skills run ONCE per scene (Sammy, Dec 9-10 2026):** cutting a scene into clips is editing; the clips never get their own skill pass or check chain. continuity-director and continuity-state-director run in full on every scene; story-sense-check-director runs on every scene by a fresh Sonnet helper (step 9b).

**What the skills write (Sammy, Dec 10 2026):** the skills DECIDE; only their decisions are written, never their reasoning. One scene (any length) needs no plan file: the decisions go straight into `scene.json` (if the scene is cut into clips, write all the clips' scene files at once). A plan file only for a series stretch (several scenes/episodes): one compact page (~5,000 characters, tables and short notes; it is Claude's working file, not Sammy's). Tested on THE QUIET COOK: a 75,000-character plan burned Sammy's credits for nothing.

### START SCENE / next approved scene

1. **Check, then pull once:** reuse the existing `<PROJECT>_HISTORY.md`; read it once when committed context is not already reliably present. Restore accepted recurring anchors, environments, style, props/devices, behavior, continuity end-states, and prior production canon.
**Skill stamps (Dec 2026):** each skill in this chain, when it finishes, adds its name to scene.json `"skills_run"`. The scene's kinds go in `"kind"` (dialogue, fight, fight-hand, fight-weapons, one-vs-many, war, chase, flight, dance, effects, destruction, reflection, crowd, transformation, performance). `compile.py` stops if a skill this scene needs has no stamp; a skill left out on purpose goes in `"skills_skipped"` with its reason. A stamp means the skill really ran in this session, never a name added to pass the check.

2. **scene-director** — develop the complete rough scene, meaning/tone/turn, raw specialist material, and story-level `SPATIAL RELATIONSHIP LOCKS`. Also write scene.json `"intent"`: the story beats in order, one plain line each, including any hidden meaning the viewer must get (for example "the leaf she chews protects her from the poison she put in the wine"). Kept for the story sense check; the meaning judge is retired (Dec 10 2026).
3. **style-director** — inherit the Global Style Lock and resolve any scoped Style Exception.
4. **staging-director** — establish the normal stage geometry: positions, distances, axis, eyelines, light, paths, entrances/exits.
5. **Primary scene specialist only when needed** — dialogue / MMA / weapon / cinematic fight / shonen / superpower / web acrobatics / war / assault / vehicle / flight / dance / transformation. Use the smallest necessary set. A nested specialist is allowed only when its movement grammar genuinely sits inside the primary action (for example web-acrobatics inside broader superpower action). Specialists own craft grammar and return camera-read requirements, not a competing final shot list.
6. **blocking-director** — final camera authority. Consume Scene + Stage + specialist packages and produce the single unified shot/cut/framing/movement plan. Its Insert Pass runs here.
7. **character-performance-director** — the acting layer: personality card in play, the full personality in its decisions, ONE behaviour from that personality per shot in the prompt (Dec 10 2026), reactions, comic timing, on the scene's REAL / GROUNDED / BOLD dial. Its camera notes are advisory to Blocking.
   - Retired skills (Dec 2026): wherever any skill names **emotion-director** or **real-moment-director**, use character-performance-director; wherever a skill names **continuity-state-reference-director**, use **continuity-state-director**.
8. **tempo-director** only when timed micro-beats are useful.
9. Add other conditional layers only when the scene actually needs them: atmosphere, reflection, VFX, life, sound, kinetic camera, etc. Do not run every Director by default.
9b. **story-sense-check-director, run by a FRESH SONNET helper (Sammy, Dec 10 2026)** — in Curve Studios it runs inside the one check round of the BUILD ORDER in `CLAUDE.md`, once per episode, after the clips are written: a fresh Sonnet at effort `medium`, never lower (Dec 14 2026), runs the skill in full on this one scene (or episode), questions everything, and reports problems only. The brain decides the fixes. Never run on single clips.
10. **continuity-director** — audit stage/relationship/world-state seams and output continuity locks.
11. **Reference-needs audit** — `production-reference-director` identifies only references the completed scene actually needs. Prefer `DESCRIPTION_SUFFICIENT`; one-off characters/places do not receive permanent sheets by default.
12. **Storyboard** — optional/on request or when it would materially solve a difficult spatial/visual review problem. It cannot rewrite continuity or upstream direction.
13. **production-reference-director** — create only missing/changed-state references that passed the audit and are explicitly authorized.
14. **seedance-director** — compile the accepted scene package under its own contract. When the project has the Scene Handoff Tool, compile through it (`tools/compile.py`): it builds the numbered pictures, prompt, checklist (NEW/OLD, IMAGE/DESCRIPTION, who is in each shot), stage map and continuity record into one ready folder and zip, and it blocks the build when a routing rule is broken. Every clip's handoff to the user includes the STAGE and LAST FRAME pictures, the stage map, the continuity record and the checklist.
15. **Checks before the render (Sammy, Dec 10 2026):** `compile.py` has already passed the skill stamps and the swap checks (he/she that could mean two people, a name written two ways, a name with no picture).
    - **In Curve Studios the BUILD ORDER in `CLAUDE.md` wins over this list (Dec 13-14 2026):** write all the clips through `Tools/Episode Form`, then one check round (camera check, movement check, Sonnet story reader, Opus final reader), fix everything together, and run `compile.py` last and once.
    - **Prompt Checker** (camera and movement) on every scene, talking scenes too, run ONCE on the whole scene, never per clip. The brain writes its maps. Fix only real order mistakes (a missing pick-up, reaching too far, a jump in position) in a few words. Never add words to the prompt just to please its face/eye/side warnings, and never put its stage lines into the prompt.
    - **The brain's read-through:** in every shot, is everyone who stands there in frame (no "two-shot" when three people stand there) and on the right side?
    - Retired: the Haiku retelling (Job C) and the Sonnet meaning judge (Job D); they added words and time and never caught a render mistake.
    Tell Sammy in one line, then wait for `GENERATE`.
16. User tests/reviews. Corrections stay scoped and rerun only affected skills.
    - **Render review:** check every returned render face by face against its prompt (`tools/review.py` sheets), then route defects to **shot-repair-director**. When several renders exist, pick the best pieces from each and join them into the final cut (`tools/splice.py`). The final cut, not the raw render, supplies the next clip's STAGE and LAST FRAME.
    - For an independently generated continuation clip, invoke **continuity-state-director** on the prior accepted clip + continuity ledger, and carry the STAGE picture and LAST FRAME through the Scene Handoff Tool. The new clip's first shot is a fresh shot, never a continuation of the last frame.
17. **Final scene approval = COMMIT.** Append one immutable scene commit to `<PROJECT>_HISTORY.md`.

## What a scene commit stores

Keep the commit useful for production continuity, not as a transcript. Include:

- episode / scene ID, title, status, runtime/aspect when relevant
- accepted references used and any newly introduced anchors
- production canon established or changed: character appearance/behavior,
  environment/geography, recurring props/devices, style exceptions, injuries,
  hands/ownership, screen direction, staging or other continuity-critical facts
- the final scene ending / handoff state that the next scene must inherit
- the final approved Seedance generation prompt when useful for exact
  reproducibility
- concise verification notes about what was actually tested/accepted when they
  matter to future continuity

Do **not** commit drafts, rejected alternatives, failed renders, full specialist
checklists, temporary audits, or the complete story manuscript.

## Episode completion

After the final committed scene of an episode, append a compact
`EPISODE COMPLETE` handoff containing only lasting production facts future
episodes need. Do not rewrite the preceding scene commits.

## Storyboard review rule

Storyboards are optional visual review tools, not automatic gates. Use them when the user requests one or when a complex story/scene would materially benefit from visual clarification. They never become continuity authority by themselves.

## The hard stops

- New film: wait for story `APPROVE` before production. Episodic project: also wait for the current episode `APPROVE` after Episode Director + Story Sense Check before producing Scene 1.
- Before any render: wait for `GENERATE`. Every generation must fit what the user
  authorized; never retry silently.
- Project history is written only after final completed/tested scene approval,
  never during intermediate craft or revision.

## Image audit

When the user delivers an image or video, inspect it against its instruction and
answer in chat: PASS, or FAIL with the named mismatch (wrong brow, reversed car).
The delivery itself is the approval — never ask the user to re-approve a clean
delivery. Stop only when something is wrong.

## Project history

- One `<PROJECT>_HISTORY.md` per project. Use the project's actual accepted name,
  e.g. `WRONGWHERE_HISTORY.md`.
- Before creating a history file, always check whether that project's history
  already exists. Existing history is reused as-is; never create a duplicate,
  reset it, or replace it merely because a new chat/episode/scene has started.
- If no history exists and the accepted project name is known, create exactly one
  history file for that project. If the project name is not yet known, wait until
  it is accepted rather than inventing a filename.
- The history begins with a **PROJECT FOUNDATION** containing accepted recurring
  production canon: character anchors/identity references, environment anchors
  and geography, Style Lock, recurring props/devices, global continuity rules,
  and other durable visual/behavioral locks.
- Scene and correction entries are append-only by default.
- Read/pull once at the start of new scene/episode work or after a genuine
  context gap. Do not repeatedly inspect it during an active scene.
- If a proposed new character, anchor, environment, behavior, style, prop state,
  or continuity fact contradicts committed history, surface the conflict and ask
  whether canon is intentionally changing.
- A later intentional canon change is appended as a correction/supersession
  entry; do not erase the historical record.
- `SNAPSHOT.md` is not part of this workflow.

## Failure posture

If the project history is missing, apply the existence rule first: create the one
project history file if the accepted project name is known; never create a
duplicate when one already exists. If committed production context itself is
missing, a referenced accepted anchor does not exist, or a seam contradicts
committed canon, stop only the dependent portion and say so plainly. Do not invent
targets, states, or transitions. If the active chat already contains sufficient
current scene state, continue from it without performing an unnecessary history
pull.