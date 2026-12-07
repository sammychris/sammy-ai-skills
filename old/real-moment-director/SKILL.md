---
name: "real-moment-director"
description: "Makes Sammy's AI scenes feel real: life-isn't-a-straight-line writing rules, persona cards, today line, word-tied behaviour, camera imperfection, context incidents and skip time, for every story, Seed Audio and Seedance pack."
---

# Real Moment Director

Proven by the BEHAVIOUR TEST (Dec 4 2026, Mama Titi market interview): prompt B with this layer beat the normal prompt. Everything written was followed: hands busy from the start, a hand clap on a word, eyes pulled aside by someone passing close to the lens while she kept answering.

**Order of use:**
1. While writing the story and dialogue: section 5 (life isn't a straight line).
2. Once per story: section 1 (persona cards).
3. Per scene: the "today" line, the voice line (section 2), and skip time (section 4) for scenes without dialogue.
4. Per shot: one real moment paragraph (section 3), after the action, before the lens lock.

**Write positively.** Every line describes what we want to see and hear. Anything to avoid goes only in the prompt's negative section, as a short list.

**Rule of size:** after the script is written, this skill only adds short layers to Sammy's prompts.

**Test status (Dec 4 2026):** persona + behaviour + camera = TESTED, won. Incident (prompt C), skip time and section 5 (especially talking over each other in Seed Audio) = researched, to be tested. First test: one 10-30 s conversation with section 5.

## 1. Persona card (once per character, kept in the story folder)

**Core (every speaking character, three lines):**
- **Voice:** pitch, pace, texture, accent, how they laugh, where they slow down.
- **Personality:** temperament (sanguine / choleric / melancholic / phlegmatic / thoughtful, or a mix) and status here (who owns the space; high status moves less and slower, a queen barely turns her head; low status moves more, fills silence).
- **Usual mood:** the mood they are mostly in (cheerful, irritated, tired, suspicious).

The core drives the body: their hand gestures while talking, posture and energy come from personality and mood.

**Extras, for the character who moves differently** (often 1 in 4, sometimes none): body (build, weight on one hip, a shoulder lower), walk (slow and heavy, quick small steps, a limp, a swagger), business (2-3 things their hands do: fixing a headwrap, wiping hands, counting money), listening habit (keeps working, looks up late, looks away), culture (how this kind of person talks and walks with the body, when the story has a culture). Everyone else moves the ordinary way their core suggests, each in their own way.

**Consistent vs today:** the card is consistent: the same person in every scene. Each scene may add one "today" line for anyone it matters to:
- **mood today** (angry, excited, grieving),
- **physical state** (tired, sick, drunk, injured, hungry, carrying something heavy): this changes walk and body too (a sick man walks slow and holds the wall; a tired woman drags her feet and sits heavily),
- **time of day** (rushed morning, slow night),
- **place and event** (quieter in church, louder in the market, careful at a funeral).
Today changes how much, while the person stays the same.

**Style note:** 2D: bigger and cleaner gestures, same idea.

## 2. Voice line (Seed Audio)

Paste the persona's Voice line into the Seed Audio prompt where the character is introduced (plus the "today" line if it changes the voice: hoarse when sick, breathless after stairs). If an incident makes a sound (cough, laugh, a pot falling), write it into the audio prompt too, in a silence.

## 3. Real moment paragraph (Seedance, one per shot)

Four parts, written positively, short:
- **Behaviour:** the character is already doing their business when the shot starts; the listener keeps working and reacts late; one gesture tied to a spoken WORD ("on 'Me?' she claps..."); asymmetry (weight on one hip, crooked smile); eyes move around (the other person, the object, a passer-by), small natural blinks; breathing and shoulders move with the voice. For characters with core only, say "moves as her card" and let personality, mood and today shape it.
- **Camera:** one imperfection, matched to the style:
  - real film: handheld at chest height, subject slightly off-centre, a soft out-of-focus person or object crossing the foreground once, the camera reframes late when the subject moves, natural motion blur on gestures, focus breathing, highlights rolling off softly.
  - animation: off-centre framing, a foreground element crossing once, a late, eased reframe; shake only when the style uses it.
- **Incident (when it fits):** up to 1 per ~10 s, chosen scene by scene from what already belongs to that place, the moment and the story's mood. It can come from anyone or anything there, not only the speaker (market: a fly she waves off mid-sentence, a boy yawning at the back, a motorbike passing; office: a phone buzzing on the next desk; rough road: someone else stumbles). Test: it could really happen here, now, and feel ordinary. It stays small, has a clear cause in the place, and sits in a silence or the background. Name it concretely in one short line (the model acts on concrete events, not the word "random").
- **Timing:** anchor actions to spoken words. Keep shot cut times from the measured audio (each line on its speaker's shot), with actions inside a shot following the words.

## 4. Skip time (montage and ellipsis)

For scenes without dialogue that show time passing or a job being done: tidying a house, arranging a warehouse, a mission. Sammy sets the start and the end; Seedance fills the middle.
- **Montage** (the task in short pieces): open the Seedance prompt with "Montage, multi-shot, multiple camera angles and cuts", then length and shot count ("15s / 5 shots / 4:3"), the start state, the end state, and "fill the in-between with small real actions".
- **Ellipsis** (show only the edges of the event): them going in, 2-3 fragments (hands, a torch, a door, a bag dropped on a table), them coming out, and one sign afterwards (a fresh cut on a hand, a full bag). The audience fills in the rest.
- **Before-picture rule:** the place reference shows the START state (empty or messy warehouse) as the first frame; an optional end image as the last frame steers how it ends. For an ellipsis, the inside stays unseen.
- Speaking scenes use section 3 (word-anchored).

## 5. Life isn't a straight line (when writing the story and dialogue)

Real people take a little road before the point. Use these while writing the scene; pick what fits.
1. **Moment before:** nobody starts from zero. Each character arrives from somewhere or is mid-something: finishing a phone call, out of breath from the stairs, carrying shopping, still laughing at something. The first frame shows it.
2. **One detour before the point:** a greeting, an offer of water, a complaint about the weather or the road, then the real talk. One detour per scene. In short clips, start inside the detour (already mid-greeting) so it takes 2-4 s.
3. **Subtext:** characters talk around what they mean (argue about the rice while the real fight is about the money). Saying it straight is saved for the big moment of the scene, so it lands hard.
4. **Talking over each other (occasional):** in confrontations, a normal person standing their ground talks over the other, cuts in, or cuts themselves off and restarts ("I was going to... listen to me."). Use it now and then where the moment pushes them, mostly in confrontations, arguments and excited family talk. The key line of the scene stays clear on its own. In Seed Audio, write it as one short clash (2-3 words over the other's last words) and check the audio on the first tests.
5. **React, don't recite:** each line answers what the other person just DID as well as what they said (she rolls her eyes, so he changes his next line). Leave a beat for the reaction before the reply.
6. **Two things at once:** talk while doing (cooking, scrolling, packing, fixing a car). The task keeps going under the conversation and stops when the talk hits something important; that stop is a strong moment.
7. **A pause that means something:** one held silence per scene, where someone takes a moment before answering (looks away, swallows, keeps working).

**Guardrails:**
- **The hook wins (X):** the first 1-2 seconds grab. The detour is interesting in itself (a funny greeting, a strange task).
- **The story lands:** the point of the scene is clear by the end.

## Dials

| Dial | Low | Default | High |
|---|---|---|---|
| Behaviour | royalty, soldiers, cold killers: stillness, one small move | everyday people | market, comedy, argument |
| Camera imperfection | locked tripod, slight off-centre only | handheld drift, foreground cross | documentary, chase, fight |
| Incident | quiet: tense standoff, punchline, still room | one, when the place offers one that fits | up to 2 per 10 s (crowds, parties, busy market) |
| Straight line (section 5) | straight to the point (action, urgent news) | one detour + subtext | confrontation or family chaos: talking over, interruptions, two things at once |

Fights: behaviour shows in the breathing, the resets and the guard between hits; camera imperfection is late reframes and blur; incidents live in the wide or the background.

## Example (from the test)

Persona: Mama Titi. Core: husky fast voice that slows for the punchline; choleric-sanguine, queen of her stall; usually amused and impatient. Extras (she is the one who moves differently): market woman, heavy-set with her weight on one hip, builds tomato pyramids and wipes her hands on her wrapper, keeps working while asked.

Real moment paragraph: "As the question is asked she keeps building the tomatoes into a small pyramid and only glances up halfway through. On 'go and ask the tomatoes' she sweeps the back of her hand toward the pile and looks away to the side, laughing through her nose; on 'Me?' she slaps the back of one hand into the other palm. Her eyes move between the microphone, the reporter and a passer-by. Handheld from the reporter's side at chest height, she sits slightly off-centre, a passing trader's soft shoulder crosses the left foreground once, the camera reframes late when she leans in. In the pause after the question the microphone bumps the top of her pyramid and she stops a rolling tomato with one finger without looking."