---
name: "character-performance-director"
description: "Gives every character a visible personality, from design to final shot: personality card, bold or real acting per shot, comic timing, and the shots that catch it, with a REAL-to-BOLD dial."
---

# Character Performance Director

Personality is designed into the character first, then the character acts in every shot, and every shot is built so the camera catches the performance.

**Why this skill exists (Dec 2026).**
- Sammy studied 13 videos from a top AI animation creator and saw that his characters have personality while ours look empty. Our chased girl felt ordinary.
- Three reasons came out of the study:
  - We designed nobody: plain clothes, no attitude, no partner to contrast with.
  - Our acting layer (real-moment-director) aimed only at quiet realism.
  - Our shots covered the scene instead of catching faces, hands and reactions.
- This skill fixes all three.

**What it is built on:**
- the creator study (Curve Studios\Creator study\What we learned.txt)
- animation craft: Disney's principles (appeal, exaggeration, anticipation, timing), shape language, personality walks, eye and head acting, takes
- Ed Hooks, Acting for Animators: thinking leads to conclusions, emotion leads to action; acting is doing and reacting
- the tested Chinese skill ai-character-performance-director: action-driven acting, a motivated camera, and Seedance 2.5's official writing rules
- the comedy timing notes in ai-anime-production-kb
- the proven parts of our own real-moment-director and emotion-director

**Write positively.** Describe what we want to see. Anything to avoid goes only in the prompt's short negative list.

## Where it sits

story-director → story-world-director → character-bible → **character-performance-director (personality card)** → character-designer and character-anchor (the look and the sheet) → scene work → **character-performance-director (acting per shot)** → blocking-director and lens (final camera and look) → Scene Handoff Tool (compile.py).

- The card is made once per character, when the story's people are first designed.
- The acting part runs on every scene.
- blocking-director owns the final camera. This skill hands it the performance shots that the scene needs (section 5). In anime projects, anime-director owns the camera and receives these notes instead, and the dial is GROUNDED for drama beats and BOLD only at the fight peak.
- dialogue-scene-director owns the words. sound-director and score-director own the sound. This skill gives each of them the character's voice and timing notes.

---

## 1. Set the dial first (once per film)

| Dial | When | What changes |
|---|---|---|
| **BOLD** | Comedy, action, memes, music pieces, animal and cartoon worlds, anything for X virality | Big held poses, wide faces (teeth, side-eye, eye snap), cartoon timing, strong contrast pairs, stylised look |
| **GROUNDED** | Drama with humour, adventure, most series episodes | A clear personality card and signature moves, but acted at human size: smirks rather than wild takes |
| **REAL** | Grief, love, serious drama, ads like Keepsake | Real faces and small leaks (section 3.6), hands busy with real work, quiet camera. The personality card still applies. |

- The dial is set once and kept for the whole film. Every character in one film plays on the same dial.
- **Look follows the dial.** A stylised 3D look (premium animated film) carries BOLD best, because exaggerated faces look natural there and AI faults hide. Real film suits REAL. Tell style-director and lens which dial was chosen.
- Even on REAL, every character has a personality card. Real does not mean empty.

---

## 2. The personality card (once per character)

Fill every line. A character with an empty line is not ready for pictures.

**1. Attitude word.** One or two words for how they meet the world: lazy, smug, cool, grumpy, jittery, sweet-but-sly, boss, deadpan, show-off, nervous. Every later choice serves this word.

**2. Want and fear.** What they want most in this story and what they fear. Taken from the character-bible, in one line each. This drives the acting (section 3.1).

**3. Shape.** The main shape of the body and face:
- **Circle:** soft, friendly, warm, funny (the round hyena, the big pigeon boss).
- **Square:** solid, stubborn, dependable, heavy (the big bear).
- **Triangle:** sharp, quick, sly, dangerous (the thin wolf, the lanky red guy).
- Push the proportions. Long thin limbs, a heavy round middle, a tiny head on a big body. Then run the **silhouette test**: filled solid black, can you still tell who it is and what they are like?

**4. Outfit with attitude.** Clothes tell the attitude before any movement:
- oversized (huge hoodie, puffy jacket, wide trousers, big boots)
- too tight, or too formal for the place
- worn out, or spotless

Pick one clear clothing idea, not several.

**5. One signature item.** One thing that shows in silhouette and that they keep in every scene: sunglasses, bucket hat, beanie, cap, headphones, a visor, a chain, a scarf, a cigarette behind the ear, a toothpick. It is part of the face. It is taken off only when the story needs it (taking it off is then a big moment).

**6. Colour against the world.**
- Give the character one main colour that stands out from the places they live in, like a red character on teal water or a purple jacket in a red alley.
- Or let it echo the world on purpose, like the orange visor in the orange room.
- Tell style-director the colour so the world is built around it.

**7. Opposite partner.** Characters are built in contrast pairs:
- big and small
- calm and wild
- the straight one and the joker
- lazy and busy
- smug and nervous

The straight one reacts sensibly to the absurd, and their held reaction is what makes the audience laugh. If a story has one lead, give them an opposite: a friend, a rival, an animal, even an object. Do the **swap test**: swap their lines and actions. If it still fits, they are too alike, so push them apart.

**8. Personality walk.** How they move through space:
- **Weight:** heavy and slow, or light and bouncy.
- **Pace:** strolls, shuffles, marches, hurries.
- **Lead:** chest leads (proud), head leads (curious, eager), hips lead (cool, swagger), feet drag (lazy, sad).
- **Arms:** loose and swinging, stiff, hands in pockets.

Emotion changes the walk: an angry walk is forceful and heavy, a sad walk is slow and low, a happy walk is light and bouncy.

**9. Signature poses (2 to 3).** Poses they return to and that the audience will remember:
- sprawled across a sofa
- arms folded with chin up
- hands folded on the belly
- leaning back with legs wide
- the "shh" finger
- pointing with the whole arm
- one hand on the hip

One of them is the **idle pose**: what they do when nothing is happening.

**10. Reaction type.** How they take a surprise:
- **Double take:** glances, looks away, then snaps back with a big face.
- **Eye take:** the eyes go huge.
- **Slow burn:** a long still stare that builds.
- **Deadpan:** no change at all, which is funny in itself.
- **Wild take:** the whole body reacts (BOLD only).
- **Tight-lipped:** a swallow, the jaw sets (REAL).

**11. Face habits.** Two or three expressions they use most: toothy grin, side-eye, smirk on one side, raised eyebrow, narrow eyes, lip bite, puffed cheeks, eye roll. The face close-up on the character sheet wears the main one.

**12. Voice.**
- Pitch, pace, texture and accent.
- How they laugh.
- Where they slow down.
- How many words they use: a few or a lot.

Kept the same in every scene, this goes into the Seed Audio prompt. Their attitude also shapes how they talk: the cool one speaks slowly and briefly, the jittery one rushes and repeats.

**13. Status and usual mood.**
- **Status** (from real-moment-director): high status moves less and slower, low status moves more and fills silence.
- **Usual mood:** the mood they are mostly in. A scene can add a "today" line (tired, sick, angry, rushed, carrying something heavy), which changes how much they show, not who they are.

**Card format** (kept in the story folder, one per character):

```
NAME
Attitude: ...            Want / Fear: ... / ...
Shape: ...               Outfit: ...
Signature item: ...      Colour: ... against ...
Opposite of: ... (how)   Walk: weight, pace, lead, arms
Poses: 1 ... 2 ... idle: ...
Reaction type: ...       Face habits: ...
Voice: ...               Status / usual mood: ...
```

**Example (made-up pair):**

```
BRUNO (big round tortoise courier, BOLD)
Attitude: unbothered       Want / Fear: finish the day / being rushed
Shape: circle, huge shell, tiny head    Outfit: courier vest too small for him
Signature item: a cap turned backwards  Colour: mustard yellow against grey streets
Opposite of: PIP (a jittery thin cat who is always late)
Walk: heavy, slow, chest leads, arms barely move
Poses: 1 arms folded on the shell  2 slow single nod  idle: eyes half-closed, chewing
Reaction type: deadpan (nothing moves, then one slow blink)
Face habits: half-closed eyes, a tiny satisfied smile
Voice: very deep, slow, three words at most
Status / usual mood: high / calm
```

**Into the pictures.**
- The card's look goes into character-designer and the character sheet.
- The outfit, signature item and colour go in the sheet prompt.
- The face close-up on the sheet wears the character's main face habit.
- The sheet rules stay: front, side, back and a face close-up, hands empty, grey background.
- In the Scene Handoff Tool, each picture's tag carries the outfit, item and attitude in a few words.

---

## 3. Acting in every shot

### 3.1 Every action has a target (from Hooks and the tested Chinese skill)

Before writing a shot, answer in one line each:
- **Who are they acting on?** Another character, an object, themselves.
- **What do they want from them right now?**
- **How do they go after it?** The tactic: tease, charm, threaten, ignore, show off, beg, hide.
- **What does the other one do back?** Acting is doing and reacting.
- **How does the shot end?** What changed between them.

Emotion is the result of the action working or failing; we don't play the emotion directly. "She tries to make him laugh, he stays still, so she pokes his cheek" acts better than "she feels playful."

### 3.2 One turn per shot

- Each shot holds **one emotional turn** and **2 to 3 visible actions**, then lets the last pose **settle** for a moment. Of those, **only ONE is the personality touch** (see section 8); the rest is plain story action. Never stack 4-5 acting notes in one shot.
- More than that and the model blurs it. Less and the shot is empty.

### 3.3 The body: bold, readable poses

- **Strong poses with a clear line of action:** the whole body bends one way. Asymmetry: weight on one hip, one shoulder higher, a crooked smile.
- **Anticipation:**
  - a small move the opposite way before a big move
  - crouch before the jump
  - draw back before the punch
  - mouth tightens before a shout
  - eyes and eyebrows move before the head turns
- **Hold the peak:** at the key moment the pose holds still for a beat so the audience can read it.
- **Follow-through:** hair, jacket, tail, cap and ears keep moving after the body stops.
- **The body type plays the gag.** A floppy body gets thrown by the wind, a heavy body sinks the sofa, a tiny body is dragged by the big bag.

### 3.4 Head and eyes

- **Eyes lead, the head follows:** the eyes move first, then the head turns to catch up.
- **Blinks have reasons:**
  - in the middle of a fast head turn
  - when a thought changes
  - to hide a feeling
  - a slow blink for boredom or disbelief

  We don't add blinks on a timer.
- **Eye darts** show thinking: quick for nervous, slow for tired or scheming.
- **Head tilt carries attitude:** chin up for proud, chin down with eyes up for sly or angry, head tilted for curious or mocking.
- **Gaze tells the relationship:** who looks at whom, who looks away first, who watches without being seen.

### 3.5 Hands and gestures

- Write each gesture with its **path, timing, body direction, and who receives it**: "she flicks the back of her hand toward him, palm out, without looking at him."
- Tie the gesture to a spoken word: "on 'Me?' she slaps the back of one hand into the other palm."
- Hands are always busy with something that belongs to the character and the place: the cigarette, the coffee cup, counting money, a phone, fixing the cap.
- One prop gesture per character per scene becomes their move.

### 3.6 Faces by dial

- **BOLD:**
  - a toothy grin that fills the face
  - side-eye with one eyebrow up
  - a slow smug turn toward camera
  - eyes snapping from shut to wide open
  - a jaw drop
  - the "shh" finger
  - laughing with the head thrown back
  - a frozen stare
  - a crash-zoom deadpan
- **GROUNDED:** smirk, raised eyebrow, eye roll, lip bite, a held look, a small headshake.
- **REAL** (the proven emotion-director rules):
  - show the face changing in plain visible words: inner eyebrows pulled up, chin trembling, lips pressed together, eyes welling, a swallow, a slow blink
  - a real smile crinkles the eyes; a smile without the crinkle reads as fake (use it on purpose)
  - suppressed feeling is a calm surface with one leak (a jaw muscle flexing, an over-long blink) and one body tell (white knuckles, too-still posture)

### 3.7 Real-life texture (from real-moment-director, used on every dial)

- **The moment before:** each character arrives mid-something, still finishing a laugh, carrying shopping, out of breath. The first frame shows it.
- **The threat's entrance (Sammy, Dec 10 2026):** when danger arrives, it arrives through the character's signature detail before the face: the cigarette drawn on and flicked away, the boots stepping into frame, the hand on the hidden gun. Hand blocking-director this detail for the episode's first shot; the menace is in how the person waits and moves, never in a wide of them standing.
- **Keeps working:** the listener keeps doing their task and reacts late. The task stops when the talk hits something important; that stop is a strong moment.
- **One incident when it fits:** a small thing from the place, like a fly waved off, a phone buzzing on the next desk, a pelican flapping. It sits in a pause or in the background.

### 3.8 Idle personality

When nothing is happening, the character still shows who they are, in their idle pose:
- the lazy one sprawls and exhales smoke
- the boss watches with folded arms
- the nervous one taps their foot

A scene can open on idle personality and then break (section 4).

---

## 4. Reactions, comedy and the break

- **Every beat pays off on a face.** After an action, cut to or hold on the reaction. The reaction is the payoff of most jokes and most turns: the hyena's grin, the pigeons' stare, the seagull's smug look.
- **Comic timing:**
  - **Fast gag** (2 to 3 beats): action, then instant reaction. Snappy.
  - **Slow burn** (4 to 5 beats): action, pause, pause, then the reaction. Deadpan.
  - **Build-break-react:** a serious build of 1 to 2 seconds (played fully straight, with no hint of the joke), the break in about a third of a second, then the reaction held 0.5 to 1 second so the audience has time to laugh.
- **The straight one holds the frame.** Their unmoved face, held one beat longer, is often the funniest shot.
- **Calm, then break.** A whole film can be built this way:
  - a slow, calm opening that shows the characters' idle personality and the world
  - then one action breaks it: a fist on the throttle, a phone ringing at 3am
  - the contrast is the joke or the thrill
- **Set up, echo, pay off.** Show a shot once early, then repeat it changed: the pigeons lined up proud, then lined up robbed. Repetition with a change is a joke on its own.
- **The world reacts too.** An animal, a passer-by or an object reacts to the big moment: the pelican flaps, a dog stares.
- **The ending lands on character:** a last reaction, a last pose, or a pull-back wide that mirrors the opening.
- **The final reaction gets its own shot (THE LAST FRY test, Dec 2026).** The payoff action and the reaction to it are never in one wide shot. Split them:
  1. the action, often an insert (the second basket landing on the table)
  2. the reaction in its own close shot, held 1 to 2 seconds

  On BOLD and GROUNDED it is a close-up. On REAL it may be a held medium when the body carries the feeling, with the face still readable.

  In the test, a wide final shot made the jaw drop tiny and the ending weak. A pull-back wide may still come after the reaction, never instead of it.

---

## 5. The shots that catch the performance (handed to blocking-director)

blocking-director builds the final shot list. This skill tells it which performance shots the scene needs. These are the shots the study found most:

- **Inserts of hands and objects tell the action without words:** a fist on the throttle, a door handle, a gear stick, an ignition key, a phone ringing, typing, counting money, guitar fingers, a skateboard being repaired, the bag being stolen. Inserts are also AI-friendly: simple, sharp and cheap.
- **Reaction close-ups:**
  - eyes
  - mouth at the mic
  - the grin
  - glasses with a reflection
  - an extreme close-up for the biggest face of the scene
- **Low hero angle from the floor** for power, swagger or threat: the singer, the old man on the steps, the hero standing up.
- **Top-down or drone:** to open the world and to close the film, often as a mirrored pair (the dock from above at the start, the boat's trail from above at the end).
- **Tracking shots that move with the character's walk:**
  - **From the side:** speed and travel, the background racing past (the boat, the car, the run).
  - **From behind:** following them into the unknown; the audience goes with them.
  - **In front, backing away:** a confident walk toward camera, the face and attitude leading.
  - **Orbit:** circling a character at their moment of power or realisation.
  - The track keeps the character the same size in frame, and their personality walk shows clearly.
- **Push-in on a realisation or a held look. Crash zoom on a deadpan face.**
- **Tilted angle in chaos:** the world upside down in flight, cars on a slant.
- **Inside-the-car or POV shots:** dashboard, mirror, the windshield, through glasses.
- **One main camera move per shot,** each move with a reason: something changes, someone moves, a feeling grows.

**Rhythm:**
- **Action and comedy:** about 1.5 to 2.5 seconds a shot, cut on the beat.
- **Performance and music pieces:** long held shots, cycling wide, medium, then extreme close on the mouth or eyes.
- **The break:** the cut lands exactly on the break and the music change.

---

## 6. Look, words and sound notes (handed on)

- **To style-director and lens:**
  - the dial
  - each character's colour against the world
  - one colour world per film
  - strong back and rim light (golden hour, a moon or window behind)
  - soft background blur
  - simple, centred frames with clear space around the character
- **A title card at the start** (the film's name over the opening image), like a real short film.
- **To dialogue-scene-director:**
  - very few words, mostly 2 to 4 per line ("The target.", "Baby, hurry!", "We've got company!")
  - objects and faces tell the rest
  - each character speaks in their own voice from the card
- **To sound-director and score-director:**
  - music leads
  - the music changes exactly on the break
  - effects sit on the inserts
  - each character's voice line from the card

---

## 7. Your own acting as a reference

- Seedance 2.5 officially takes a video as a reference for movement and camera.
- For a key move (the double take, the swagger walk, the smug turn), Sammy can film himself doing it on his phone and attach it.
- The prompt says which file carries what: "Picture 1 is BRUNO's face and costume. Video 1 is the body movement and timing only."
- Use only footage Sammy filmed himself.

---

## 8. Writing it into the prompt (Scene Handoff Tool, simple format)

- **Full personality in the decisions, one action per shot in the prompt (Sammy, Dec 10 2026).** The personality card holds the whole person (who they are, energy, walk, voice, habits); it never goes into the prompt as a description. Each shot carries ONE behaviour that comes from that personality, plus at most one or two words of manner ("says lazily", "a small kind smile"). Spread the personality across the scene: the same trait shows through a different action in each shot, so it builds (Vance's laziness: his hand dragging over the stools, then the gun laid down with a lazy clack, then never looking at the money). Never stack four or five acting notes in one shot: the model drops them all. Tested on THE QUIET COOK QC1: take 1 (4-5 notes per shot, 12,900-character prompt) lost the details; take 2 (one per shot, 6,800 characters) showed every personality and won by a mile.
- **Picture tags** carry the look from the card in a few words: "Picture 1: BRUNO, round tortoise courier in a tight vest and backwards cap, half-closed eyes."
- **One line per shot**, timed to the audio, with camera, then the acting in visible words, then the reaction or settle:

  `Shot 3 (6-8s): low angle from the floor, slow push-in. BRUNO stays deadpan while PIP waves the late slip in his face; Bruno blinks once, slowly, and keeps chewing.`
- **Plain visible words, no idioms:** "a wide satisfied smile, eyes half closed" instead of "looking pleased".
- **No emotion labels on their own:** each feeling becomes a face, a pose, or a move.
- **Say plainly what differs from the pictures.** Seedance copies what it sees in a reference over what it reads. When the scene needs something different from a picture, state it in the shot itself, in the first shot where it matters, as a plain visible fact. Examples: one fry left where the place picture shows a full basket; a door open where the picture shows it closed; a cup empty.

  In the test, the version that only said it in the picture note kept the full basket, which broke the joke.
- **Look-away tricks: say where they look, and that they keep looking.** When a joke or a theft needs someone to look away, state in the positions where the thing they look at sits (for example, the window directly behind his seat, so he must turn his head and shoulders round), then in each shot of the trick say where he is looking and that he stays turned away until the trick is done. In THE LAST FRY, Ray turned back to face Dev mid-steal because the shot only said "he looks out of the window".
- **Short negative list** at the end only: blank face, stiff body, still hands, characters that look alike, extra people.

---

## 9. Checks before handing on

- **Sound-off test:** with no sound, could a stranger tell who each character is and what they want?
- **Silhouette test:** filled black, does each character still read?
- **Swap test:** swap the two leads' actions. If it still fits, push them apart.
- **Face test:** does every beat end on a reaction face or a telling object?
- **Final reaction test:** does the last payoff reaction have its own close shot, separate from the action and held long enough to read?
- **Picture difference test:** is every state that differs from a reference picture written plainly in the shot where it first matters?
- **Look-away test:** in any look-away trick, does every shot of it say where the person looks and that they stay turned away?
- **Signature test:** does each lead show their item, one signature pose and their face habit at least once per scene?
- **Turn test:** does each shot have one turn and 2 to 3 visible actions?
- **Dial test:** is everyone on the same dial, and does the look match it?

---

## 10. Replaces the older skills

This skill won the comparison test (THE LAST FRY, Dec 2026: version B beat version A, which used the old skills). real-moment-director and emotion-director are retired. Wherever another skill names either of them, use this skill.