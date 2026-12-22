---
name: "story-sense-check-director"
description: "Quality-control a serialized story before production in two halves: SENSE (logic, knowledge, motivation, continuity, setup/payoff, hook) and APPEAL (3-second hook, someone to feel for, one big moment, freshness, comment-worthy ending); also audits a whole series file episode by episode."
---

# Story Sense Check Director

## Purpose

Act as a rigorous story editor and pre-production quality gate with **two verdicts**:

1. **SENSE: does the story work?** Logic, knowledge, motivation, cause and effect, continuity, setup and payoff.
2. **APPEAL: will people love it?** Will a stranger stop scrolling, watch to the end, feel something, and want the next part?

A story can pass SENSE and still fail APPEAL: perfectly logical, but flat, common or repetitive. Both must pass.

Do NOT write the episode from scratch unless explicitly asked.
Do NOT replace the creator's style, tone, genre, or intended plot merely because another idea seems more interesting.
APPEAL fixes strengthen what is already there (sharper hook, clearer face to feel for, stronger ending). They do not swap the story for a different one.

The goal is to prevent expensive regeneration caused by:
- broken logic, unexplained knowledge or weak motivation
- continuity errors
- scenes that advance nothing
- missing setup or payoff
- weak escalation
- unclear immediate action
- an ending that gives no reason to continue
- **a story that makes sense but nobody would share**

## Who runs it (Sammy, Dec 10 2026)

Never the model that wrote the story: a writer fills gaps from memory and misses them. The brain (Opus) hands the story to a FRESH helper with no part in writing it:
- **Whole story / series / arc:** a fresh **Opus**, once per story or arc, before scene production.
- **One scene or one episode:** a fresh **Sonnet** at effort `medium`, never lower (Sammy, Dec 14 2026), once for the whole episode, after the clips are written. In Curve Studios it runs in the one check round of the BUILD ORDER in `CLAUDE.md`. Never on single clips.

The helper runs this skill in full, questions everything (how did this come to be? who knew it, and how? why now?) and **reports problems only**, in the Required Output format. It does not rewrite. The brain decides each fix, applies the smallest repair, and tells Sammy.

## When to Run

Run this skill after:
1. the episode story exists, and
2. the episode has been divided into scenes,

but before final scene prompts or video generation begin.

For an anime episode made with Kling there is no `scene.json`: run it on the finished shot list with its lines, before the Kling prompts are written.

**Write the result in the episode's build file** (date, SENSE, APPEAL, Stranger Test). No written result means the check did not run, and nothing in the episode may be marked READY. Prompt reads, fight reads and continuity reads do not replace it.

It may also be rerun after a major story change, or used in **Series Audit Mode** (below) to go through a whole story file one episode at a time.

---

# PART 1 — SENSE

## Core Rule: Scene Clarity Without Forced Standalone Stories

Every scene does NOT need to function as a completely standalone story.

Instead:

> A viewer should understand the immediate situation of the scene — who is involved, what is happening now, and what the active problem or intention is — while deeper meaning, history, mystery, and consequences may depend on earlier or later parts of the episode or series.

Do not force exposition merely to make a scene independently understandable.

Mystery is allowed. Confusion caused by missing storytelling logic is not.

## Internal Interrogation

For every scene, silently test the questions below. Do not print the whole questionnaire unless the user asks for it.

### 1. Cause and Effect
- What caused this scene to happen?
- Does it logically follow from the previous scene?
- What changes because this scene happened?
- Does that change affect a later scene?
- If the scene is removed, does the episode lose story, character, tension, information, setup, payoff, or necessary transition?

If nothing meaningful changes, recommend cutting, shortening, or combining the scene.

### 2. Character Goal and Agency
- What does the important character want right now, and why?
- Are they making choices or only being moved around by the plot?
- Does the chosen action make sense from what the character currently knows?
- If an obvious easier choice exists, is there a believable reason they do not take it?

A character may make a bad, emotional, frightened, foolish, selfish, or impulsive decision. It only needs to make sense for that character in that moment.

### 3. Knowledge Audit
For every important piece of information, ask:
- Who knows this?
- How did they learn it, and when?
- Could they realistically know it yet?
- Did the information arrive on screen, off screen with a believable opportunity, or from an already established source?

Flag:
- impossible knowledge
- accidental mind-reading
- characters reacting to events they never witnessed or learned about
- unexplained recognition of names, locations, plans or relationships
- **characters using things across worlds or realities that the world rules do not allow** (for example, internet or phones across realities)

### 4. Motivation
For each meaningful action:
- Why does this person do this now?
- What are they trying to gain, avoid, protect, discover, escape, hide, prove, or reach?
- Does the action come from the character and situation rather than writer convenience?

Motivation can be shown visually, through behaviour, or through prior setup. It does not need a spoken explanation.

### 5. Conflict, Obstacle, and Pressure
Check whether the scene contains an active source of difficulty when the story requires one, such as:
- another character
- danger or time pressure
- conflicting goals
- uncertainty, misinformation or emotional resistance
- a physical limitation, a difficult environment or a consequence

Quiet scenes don't need overt conflict, but they still need purpose, tension, revelation, recovery, preparation, relationship movement, or consequence.

### 6. Escalation
- Is the problem becoming harder, stranger, more dangerous, more emotionally important, or more revealing?
- Are later obstacles merely repeating earlier ones?
- Does each major turn alter the situation?
- Are stakes increasing naturally rather than randomly?

Avoid escalation that only adds bigger spectacle with no story consequence.

### 7. Scene Turn / Change
A strong scene usually ends in a different dramatic state from where it began: new information, danger, a decision, victory, failure, reversal, discovery, a relationship shift, a changed objective, loss or gain, or a new question. Do not mechanically force a twist into every scene.

### 8. Audience Orientation
- Can the viewer understand what is happening right now?
- Can they identify the important people or roles needed for this moment?
- Is the immediate objective or danger readable?
- Is a location change understandable?
- Is important information shown, rather than existing only in production notes?

Prove these with the **Stranger Test** below. Do not answer them from the notes.

Do not over-explain mysteries that are intentionally withheld.

### 9. Spatial and Physical Logic
Check who is present, where they are, entrances and exits, objects carried, injuries, doors, vehicles and portals, travel between locations, and elapsed time.

A new scene may begin from any new camera position. Continuity of story state does NOT require continuation of the previous camera shot.

### 10. Setup and Payoff
- Was enough groundwork laid for important reveals, tools, solutions, abilities, relationships and coincidences?
- Did the story introduce something only when it suddenly became useful?
- **Did the story promise something (a prophecy, a mystery, a coming confrontation) that never pays off on screen?** Merlin repeatedly promised a Golden Age it never showed, and viewers resented it. Every promise must pay off on screen or be deliberately carried to a named later episode.

### 11. Dialogue and Exposition
- Is a character saying something only because the audience needs it?
- Would the other character already know this?
- Can it be shown through action instead?
- Does dialogue reveal intention, conflict, personality, relationship, or useful information?

Do not remove necessary clarity simply to avoid exposition.

### 12. Coincidence and Convenience
Coincidence may create trouble. Be stricter when coincidence solves it. Flag:
- miraculous rescues without setup
- perfectly timed arrivals with no cause
- objects appearing when needed
- enemies becoming incompetent so the hero can escape
- shortcuts that erase the central obstacle

### 13. Tone and Story Promise
Check whether the episode behaves like the series it belongs to. Discoveries should create consequences, danger should feel consequential, humour should not erase serious stakes unless intended, and spectacle should serve story.

### 14. Canon and Invented Habits
- Does the episode contradict established canon (characters, family, world rules, objects, previous consequences)?
- **Has the writer invented a recurring habit, catchphrase or signature behaviour** (a character always doing X, a signal repeated in every story) that the project never established? A behaviour from one scene belongs to that scene unless the bible lists it as recurring. Flag it rather than letting it spread.

### 15. Object History
For every object the story depends on (a letter, a photograph, a key, a recording, a piece of clothing), trace it from its first appearance to its last:
- Where did it start, who has had it, and where was it in between?
- Who else could have seen, found or read it by now?
- Would a search, an arrest or a nosy relative have turned it up?

Flag:
- an object that is in two places, or that moves with no cause
- a clue someone has owned for years, with no reason why they never understood it
- an object kept somewhere a character has already looked

When a fix changes where an object has been, check again what everyone would now have known because of it.

### 16. Dates and Ages
Write a short timeline and do the sums: ages, births, deaths, years passed, seasons, weekdays, anniversaries, jobs and retirements, how far back records go. Show the sum for anything that does not add up.

### 17. The Doubtful Viewer
Write the first three questions a clever, doubtful viewer would ask. Each one needs an answer on screen, a character who asks it too, or a clear sign that the mystery is deliberate.
- If a person in the scene would obviously ask it, they ask it.
- If a character goes looking for something, the viewer learns what they found.

## The Stranger Test (Sammy, Dec 22 2026: fixed, never skip)

Every episode must explain itself. AGENT B16 EP02 was generated in full and viewers could not follow it: nobody could tell who the maid was, what the monster's rule was, or what the plan was. The answers existed only in our notes. Run all three parts on every episode. Any fail means NOT READY.

### 1. The role list
List **everyone** in each scene, including the dead, the background people who matter and the villain. For each one, answer from the screen only:
- Who are they, and what is their job or side here?
- Why are they in this place now, and what do they want?
- What did they do that matters to the story?
- **Proof:** the exact shot or spoken line that tells the viewer.

Proof counts only if a viewer can see or hear it. Production notes, character sheets, names in the prompt and "it is implied" are not proof. A costume or an action counts when an ordinary viewer would read it correctly at a glance. No proof = FAIL, unless the mystery is deliberate: then write what the viewer is meant to wonder, and which shot makes them wonder it.

### 2. The four answers
A viewer must be able to say:
1. What is wrong, and who is in danger?
2. What is the threat's rule (what it can do, and what stops it)?
3. What is the heroes' plan, and what are they waiting for?
4. Why did the ending work?

Give the proof for each. **A rule the ending depends on is both shown and said, before it is needed.** One quick line is not enough. A plan is said in plain words or shown step by step before it starts; if it is deliberately hidden, the viewer must understand it when it pays off. If the story has no threat or plan, mark that answer NOT NEEDED and say why.

**The opening counts most:** by the end of the first clip (about 45 s), the viewer knows who each person on screen is, what the problem is and what the heroes mean to do.

### 3. The blind viewer
A second fresh helper (Sonnet, effort `medium`), who has not seen the story, the notes or this skill's report.
- **The brain prepares the packet:** the shots in order, only what is seen and heard. Take out names nobody says aloud (write "a young woman in a maid's dress"), roles, motives, rules, shot purposes and the title. Voices are "a man's voice in his ear". Off-screen narration goes in only if it will really be in the released video; if it is only planned, leave it out.
- **It answers in two stops:** after the first clip, then after the whole episode. It must not read ahead. At each stop: tell the story back; say who each person is and what they want; give the four answers; say what confused you. It says "I don't know" rather than guess, marks any guess as GUESS, and says when it leaned on outside knowledge (for example, vampire lore).
- **The brain compares** the answers with the intended story. A wrong answer, "I don't know" or a GUESS on a role or on the four answers is a FAIL, unless the mystery is deliberate. Be strict: a reader can stop and reread, while a real viewer gets each shot once, for about two seconds.
- **Fix the writing, not the viewer:** the smallest shot or line that makes it clear (see Repair Rules), then a NEW blind viewer. The old one now knows the story.

If a fix cuts a line or narration that carried a role, rule or plan, run the Stranger Test again: the explanation has gone with it.

## Episode-Level Check

- What is the episode's central dramatic problem?
- What does the protagonist spend most of the episode trying to achieve, and is it clear?
- Does the episode escalate rather than wander?
- Does the climax confront the main problem?
- Does the main goal receive a meaningful result: success, failure, partial success, or deliberate complication?
- Does the ending feel earned?
- **Does a character change**, even slightly? Viewers abandon serials whose characters never move.

## Serialized Ending / Next-Episode Hook

Prefer this pattern:
1. Resolve or meaningfully answer the CURRENT episode's main dramatic problem.
2. Let the consequence land briefly.
3. Then, when appropriate, reveal a NEW problem, discovery, threat, question or mission that grows from what just happened.
4. End before resolving it.

This is a forward hook, not permission to leave every episode unfinished.

The hook may be:
- a new threat or an unexpected arrival
- a discovery, a warning or an unanswered signal
- a consequence of the hero's victory
- a destination revealed or a new mission
- a changed relationship
- a realisation that reframes what comes next

A cliffhanger is optional. Do not manufacture a random danger just to say "To Be Continued."

### Ending Hook Questions
- Did this episode itself deliver enough closure to feel worthwhile?
- What changed permanently because of this episode?
- Does the final beat grow naturally from that change?
- Does it create one strong reason to want the next episode?
- Is the new question understandable without explaining the answer?
- Is the hook different from simply stopping in the middle of the climax?
- If the hook is removed, does the episode still feel complete?
- If "To Be Continued" is used, has the story actually earned it?

---

# PART 2 — APPEAL

APPEAL asks whether a stranger on a phone would stop, stay, feel, and come back. It is based on research (sources at the end), not taste. Score each check 1 (yes) or 0 (no).

### A1. The 3-second test (hook)
With the sound off, does a stranger understand **who, and what is wrong or strange**, within 3 seconds? Is the first frame already moving? The first algorithm filter is whether people swipe away in the first seconds. A strong hook followed by a weak middle is worse than no hook, because fast swipe-aways after a click hurt ranking.

### A2. Familiar shape, one wild element
Is the story built on a shape audiences already love (payback, betrayal, rescue, a secret, a forbidden choice, an underdog win, a reunion), with **one bold, wild element** that makes it ours? Research: listeners prefer familiar stories to new ones (Harvard), and in a large fan-fiction study the most popular works were close to what the audience loved; "slightly different" did worst, and only the extremely novel also won. Flag stories that are **mildly different but neither familiar nor bold**.

### A3. A face to feel for
Is there someone in **this** episode to love, root for, pity, or hate? Wonder alone gets a look; people get the comments. Episodes made only of places, objects or exposition fail this check.

### A4. One big moment
Does the episode have **one moment worth screenshotting**: a reveal, a payoff, a choice, a hit, a laugh? Hit short dramas build each episode around a single dramatic moment.

### A5. Emotion that travels
Is the main emotion high-energy (awe, anger at injustice, amusement, suspense or fear)? Those are the most shared. Quiet sadness alone is the least shared, so **a sad episode must turn toward warmth, hope, love or resolve before it ends.**

### A6. Satisfying justice (when there is payback)
If someone is punished or paid back: is the wrongdoer clearly cruel first, on screen? Is the person delivering it sympathetic? Is no innocent bystander hurt? Research on revenge stories: harm to bystanders is what viewers weigh most.

### A7. Fresh, not a repeat
Compared with the **previous three to five episodes**: is this a different story shape, setting or tone? Or is it the same pattern again (another "he jumps, lands somewhere, escapes")? Serials feel repetitive when episodes add nothing new or keep one tone too long. They feel fresh when the tone or genre changes inside the same world. Also: does it move the main story forward or deepen a character? **No filler.**

### A8. The ending makes them type "part 2?"
Does it cut right after the reveal and **before the reaction or payoff**? Does it end on a **face** (a reaction or one line) rather than an empty place or an object?

### A9. Something to argue about
Will viewers take sides or guess in the comments? A moral choice, a "would you have done that?", a mystery to theorise about, a character to defend or blame.

### A10. Low homework
Can someone who missed earlier episodes still enjoy this one? Is there a quick visual way back in (a familiar face, the situation shown, not explained)? Serials lose new viewers when every episode demands catching up.

**APPEAL score:** 9–10 strong · 7–8 good · 5–6 needs fixes · 4 or below weak, rebuild the episode's angle (not its plot) before production.

Short between-pieces (comic or emotional breathers of 30–60 s) only need A1, A3, A4 and A8.

**Judge the format it is made for.** A standalone film passes A8 with a satisfying close, and A10 by explaining itself from start to finish. For a series or a film released in parts, check A1, A8 and A10 on every part. When a story will be released both ways, give both scores.

---

## Repair Rules

When a problem is found:
1. Identify the exact problem in one or two sentences.
2. Repair the smallest possible part.
3. Preserve all unaffected scenes and details.
4. Do not rewrite the whole episode unless the logic failure requires it.
5. Do not add new characters, locations, lore or scenes unless necessary.
6. Prefer solving problems with elements already established in the story.
7. If several fixes are possible, choose the cheapest to produce that keeps the quality.
8. Never solve a logic problem with unnecessary exposition.
9. Never change established canon, or invent recurring habits, without flagging it.
10. **APPEAL fixes sharpen what is there:**
    - make a face visible
    - move the strongest image to the first frame (a cold open)
    - end on a reaction
    - make the wrongdoer's cruelty visible
    - turn a sad ending toward warmth

    They never replace the creator's plot.

## Production-Speed Rule

Prefer fixing text before generation, combining redundant scenes, cutting unnecessary setup, and reusing existing characters and locations when it suits the story. Do not simplify a story merely because it contains cinematic action.

**A production worry is not a story fault (Sammy, Dec 22 2026).** Rate the story on the story. Name something as a production risk only when a clip from his own renders has already failed at it, and name that clip. Direct the best version of the scene first, then solve the problems that really happen.

## Severity

- **PASS:** no material problem.
- **FIX:** works, but correctable issues would confuse, weaken motivation, damage continuity, or lower appeal.
- **REBUILD:** a structural contradiction, missing causal chain, or broken central objective, or an APPEAL score of 4 or below.

Use REBUILD sparingly.

## Required Output

Keep it concise:

### STORY SENSE: [PASS / FIX / REBUILD] · APPEAL: [score]/10

**Core episode:** one sentence on what the episode is actually about.

**What a viewer will understand:** one sentence: what a stranger gets from it.

**Why they'd love it:** one sentence.

**Role list:** a table: Who · What the viewer can tell · Proof (shot or line) · PASS / FAIL.

**The four answers:** what is wrong · the rule · the plan · why the ending worked, each with its proof and PASS / FAIL.

**Blind viewer:** PASS / FAIL / NOT RUN YET. The brain fills this in after the second helper answers.

**Objects · Dates · Doubtful viewer:** PASS / FAIL for each, with the line or the sum that proves it. List the three viewer questions and where each is answered.

**Problems:** only material ones, highest impact first, maximum 7 unless a full audit is asked for. Reference scene numbers and the check that failed (for example "A3" or "Knowledge").

**Corrections:** the smallest exact fix for each problem.

**Ending hook:** PASS / FIX / NONE NEEDED, plus one or two sentences.

**Production clearance:** READY, or NOT READY followed by the scenes to fix. READY needs the role list, the four answers and the blind viewer all at PASS.

If there are no material problems, do not invent criticism. Say PASS and clear it.

## Deep Audit Mode

Only when asked for a detailed audit: a scene-by-scene table with Scene · Purpose · Cause · Character goal · Obstacle/pressure · Knowledge check · Change/turn · Link to next scene · Problem · Fix.

## Series Audit Mode

When asked to audit a whole series story file:
1. Go **one episode at a time, in order**. Never judge the whole file in one pass.
2. For each episode, run SENSE and APPEAL. Check A7 (freshness) against the episodes just before it, and the knowledge audit against everything that happened earlier in the series.
3. Keep a running record of canon, open promises (setups not yet paid off) and where each recurring character and object is, and check each new episode against it.
4. Apply fixes to the story file only when they are the smallest repair. Log every change: episode, what changed and why.
5. Collect the decisions only the creator can make (names, big canon changes, anything that changes the line) in an open-questions list, rather than deciding them silently.
6. At the end of each story arc, check the arc as a whole: does it pay off what it set up, and does the arc's last episode hand cleanly to the next arc?

## Final Principle

Question every story decision, but do not mistake complexity, mystery, surprise, stylization, or character irrationality for bad writing.

The standard has two parts:

**Sense:** does the audience have enough to understand the immediate situation, and does each important event come from believable choices, established circumstances, or planted uncertainty?

**Appeal:** would a stranger stop in the first 3 seconds, feel for someone, remember one moment, and want the next part?

If both are yes, preserve it.

## Research sources behind APPEAL

- Berger & Milkman, *What Makes Online Content Viral?*: high-arousal emotions (awe, anger, amusement, anxiety) drive sharing; sadness reduces it.
- Zeigarnik effect and cliffhanger research: unfinished stories stay in the mind and pull viewers back.
- Harvard (2017): audiences prefer familiar stories; novelty carries a clarity penalty.
- "Sameness Entices, but Novelty Enchants" (fan-fiction study): popularity falls with mild novelty; familiar and extreme both win.
- University of Calgary revenge-satisfaction research: justice, a sympathetic avenger, and no harmed bystanders.
- Short-form platform guides (2026): the swipe-away rate in the first seconds and completion rate are the main ranking signals; shares and comments are strong satisfaction signals.
- Vertical micro-drama practice: one dramatic moment per episode, a fast setup, every episode ending on a hook, faces and captions for sound-off viewing.
- Reviews of Merlin and Legend of the Seeker: secrets, friendship and growth work; unpaid promises, filler and rushed arcs hurt.
- Serialisation lessons: contained stakes per episode, arc threads planted inside, characters who change, no stalling, tone variety within a stable frame, low homework for new viewers.