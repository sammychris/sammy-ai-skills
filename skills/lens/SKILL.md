---
name: "lens"
description: "Sammy's image skill: open it before writing ANY image prompt (character sheets, cast sheets, prop sheets, location pages, still frames, boards) for any project, live action or anime. Holds his fixed image rules plus the lens and light layer for sheets, places and Seedance prompts (never lighting images)."
---

# LENS

Built from PJ Ace's "LENS: the anamorphic blockbuster skill" (Nexus BTS Part 2, Nov 2026), reshaped for Sammy's pipeline. His original is kept separately and unchanged.

**The core idea:** Seedance copies what it SEES in a reference image far more than what it READS in a prompt. So:
1. Bake the look into the images first (characters, places, lens, light).
2. Give Seedance only the part of each image it needs.
3. Back the images up with short written locks.

## SAMMY'S IMAGE RULES (read first, every image job, every project)
These are Sammy's standing rules. Follow all of them without being asked; he should never have to repeat one.

**Before any run**
- Say how many generations the job takes, and which pictures each one is (e.g. "4 images: B16, Aoi, cast sheet, rooftop"). Fewest generations possible; nothing wasted.
- List what is attached to each prompt (or "nothing") and wait for his go.
- Size: 16:9, 3K (or the largest the tool gives).

**Character sheets**
- Front, side, back and a face close-up, all on ONE sheet, same height and scale. Simple, no extra panels.
- Plain flat grey background (black only when the character is mostly grey).
- Hands empty: no weapons, bags or held things. Props go on their own prop sheet.
- No labels or writing except what is part of the costume (a sleeve number).
- Main characters get their own sheet. Minor characters share a sheet: **two or three per sheet at most** (four squeezed the fisherman short, Dec 19 2026). Each on its own row, divided by thin grey bands, so Claude can cut them out.

**Place pages**
- His format: **wide horizontal panoramic strips stacked on one 16:9 page** (like AGENT B16 "B16 flat"): top strip from high above like a map, then wide views from the other sides.
- Describe only the place. No people, animals, labels, signs, writing or logos. Never say the place is empty.
- The light lives in the place picture and the video prompt words; never a separate lighting image.

**Prop sheets**
- Several views of each prop: side, top, front, below. Same size in every view.

**Style changes**
- When changing a series' drawing style, attach NOTHING: an old sheet pulls the new picture back to the old look (AGENT B16, Dec 19 2026: the attached B16 came out a copy of the old clean style; the unattached one had the true new style). Describe the look in words instead.
- When redoing or extending an approved picture in the SAME style, attach that approved picture.
- Anime looks: add "Rough, hand-drawn TV-anime feel, not polished or glossy." Sammy rejects the polished, too-clean AI look.

**Combining pictures (boards)**
- Never crop or cut any part of a picture; only add grey borders to fit. Label each panel in a grey band with the real name used in the prompt.

**After a run**
- Move his downloads into the project's folders (Characters, Places), old versions to the project's "old" folder, nothing deleted.

## Where LENS sits

LENS is a layer on top of Sammy's existing skills. It never replaces them.
- The episode's style, colour plan and signature colour come from its `BUILD.md` and style-director. LENS uses them as they are.
- Faces, costumes and casting come from the character sheets in the build (and character-designer, character-anchor, casting-director). LENS keeps them exactly.
- The scene's key light and focus intent come from staging-director when it has run; the final shot choices come from blocking-director. LENS follows them and adds the lens and light wording.
- When something is already decided upstream, LENS uses that decision and only adds what is missing.

LENS runs in three places only: character sheets, location images, and Seedance video prompts. For anime projects (Kling) it runs only on character sheets and location images, in the ANIMATION LOOK; anime-director writes the light for the video prompts. It never makes lighting images (Sammy, Dec 6 2026). It does not run during story, world or editing work.

## Step 1: choose the look

Read the episode's `BUILD.md`, section 1 (the style decision), before writing anything.
- **REAL-FILM LOOK** when the style is live action, photoreal, realistic CG or grounded realism (for example UNMADE, HOLDING BACK, BABEL, CLEAN, LOW TIDE).
- **ANIMATION LOOK** for every other style: stylised 3D, painterly 3D, 2D, stop-motion look, comic-book look (for example SIGN HERE, MAIDEN VOYAGE, SMALL HANDS, WRONGWHERE).
- A hybrid episode (MAIDEN VOYAGE's 1912 layer) uses the look of each layer.

Say in one line which look you chose and why, then work one stage at a time.

## Start every job by asking

- What are we making: a character sheet, a location image, or a Seedance video prompt?
- Which episode and scene: the story passage, mood, time of day, and the main light source in the world.
- Which references already exist (sheets, places, approved frames)?

Write prompts in English. Describe the look in plain visual words, never camera, lens or film brand names. Write every line positively: say what should be there.

## The core rules (every episode)

**Sheets**
- Get each sheet in one or two generations. Every extra edit softens the image and the softness carries into the video. For a costume change, make a fresh sheet of the same pose instead of editing the edit.
- The face close-up matters most. Get it right first; the body views can be redone.
- Light sheets evenly; the drama comes later from the light written in the video prompt.
- Before approving a sheet, run one or two short Seedance tests. About half of sheets that look fine as stills break in motion (proportions, muddy texture).
- Face close-ups go on the same sheet as the body views (Sammy's rule).

**Lens by shot**
- Wide place or establishing shot: a wide 24mm-style view.
- Place with a hero object or layers of depth: a 35mm-style view.
- Tight room, corridor or vehicle: a 40mm-style view.
- Faces always get a 50mm or 85mm-style view, so they keep their true shape.
- In prompts, describe the result ("a wide view with deep space", "a close portrait with a soft background") rather than numbers, unless the model clearly benefits from the number.

**Focus**
- One named point in sharp focus, the camera one to three metres from it, and name the layers that melt into soft blur in front and behind.

**Light (the fight against flat video)**
Seedance pulls every shot toward the same even exposure. Make the light impossible to misread:
- one main light with a clear direction and a hard edge;
- a back or rim light that separates the subject from the background;
- deep shadow that still holds texture and readable faces;
- small motivated practical lights (lamps, fire, screens);
- a warm and cool contrast between the main light and the fill or sky;
- a sky or outside image too, so inside and outside share one light.

**Shadow side** (for close-ups, dialogue, night, interiors and tension)
The main light comes from beyond the subject and the camera sits on the unlit side of the face: strong fall-off from light to shadow, a rim light separating subject from background, shadows holding texture, faces staying readable with a gentle bounce of light on the shadow side.
Use it softly or leave it out for comedy beats, wide shots where several faces must read, daylight exteriors, and fast action.

## REAL-FILM LOOK (realistic episodes only)

Add these traits on top of the core rules, written as things you can see:
- **Lens glow:** tall vertical oval highlights, named on what they sit on (lamp bulbs, a wet floor, window glow).
- **Edges:** focus falling off softly toward the frame edges, with a slight bend.
- **Flare:** one gentle horizontal streak off one named bright source: cool blue for cool sources, warm orange for fire or tungsten. A small touch of flare.
- **Texture:** real 35mm film grain, a warm fine grain for night and interiors, a clean fine grain for daylight.
- **Skin and cloth:** true-to-life skin with pores and fine texture, real fabric weight and wear.
- **Frame:** a three-quarter angle, the camera to one side looking diagonally into the depth, at knee, waist or chest height. Images stay 16:9 (Sammy's rule); cinema bars can be added in the edit.
- If the episode's style leaves out a trait (for example the edge bend), leave it out and say so.

## ANIMATION LOOK (every other style)

The same camera and light ideas, translated into the episode's own style. The style in `BUILD.md` always wins.
- **Lens glow:** soft painted or rendered glows on lights, in the style's own shape (round, oval or brush-made).
- **Focus:** one sharp subject and a softly blurred or simplified background, the way animated features stage depth.
- **Flare:** a small designed light streak or bloom off one bright source, only when the style uses it.
- **Texture:** the style's own surface (brushstrokes, clean 3D, ink lines, clay) in place of film grain.
- **Skin and cloth:** the style's designed shapes and materials in place of real pores.
- **Light:** the full core light rules apply: hard key, rim, deep readable shadow, colour contrast, shadow side. Strong light is what makes animation feel cinematic (Arcane is the model).
- **Frame:** the same three-quarter, diagonal-depth staging, 16:9.

## STAGE 1: character sheet prompt

Start from the sheet prompt already in the episode's `BUILD.md` and keep its words for the person, clothes, colours and style. Add:

Real-film look:
```
[the BUILD.md sheet prompt]
The face close-up framed like a portrait at about 85mm, the body views framed like 50mm. Soft even studio light, true-to-life skin with pores and fine texture, real fabric weight and wear. The same face, costume and proportions in every view, like a real photograph.
```

Animation look:
```
[the BUILD.md sheet prompt]
The face close-up framed like a portrait at about 85mm, the body views framed like 50mm. Soft even studio light. The same face, costume and proportions in every view, in the episode's exact style.
```

## STAGE 2: location image prompt

Start from the world prompt in `BUILD.md`. Rewrite it in this order:
```
[Style line from BUILD.md]. [The place in one line], [mood].
Three-quarter angle, the camera to one side looking diagonally into the depth, at [knee / waist / chest] height, a [wide / 35mm-style / 40mm-style] view.
In frame, foreground to background: [layers].
Palette: [main 60% / second 30% / accent 10% colours from the BUILD.md colour plan].
Light: [source, colour, direction, contrast].
Focus locked on [named object], one to three metres away; [foreground] melts into soft blur, [background] dissolves into soft blur.
[Real-film look: tall vertical oval highlights on [surface]; one gentle horizontal [blue / warm-orange] streak off [source]; soft focus fall-off and a slight bend toward the edges; real 35mm film grain.]
[Animation look: soft glows on [lights] in the style's own shape; [style texture].]
Realistic physics: [haze / dust / rain backlit in visible streaks].
The place shown by itself, ready for the characters. 16:9 widescreen.
```

## STAGE 3: the lighting lock (words only, never a lighting image)

**Never make lighting images (Sammy, Dec 6 2026).** They came out as copies of the place pictures, looked worse than the wide location strips, and wasted his credits. The light lives in the video prompt as words; the wide location strip is the only place picture attached.
- If a place truly changes look (for example a cockpit on fire, a room after a blast), make that state one more panel on the episode's location page, generated with the other panels. Or let the video carry the change from the prompt.
- If the story shows the same place at two times of day, put both on the location page from the start: the same place description as two panels, one "morning", one "evening" (other panels on the page add more of the environment). Never a separate or later picture for it, and never a version whose light matches another.
- Keep the wide landscape strip pages (several places stacked on one 16:9 page): Sammy's preferred place format.

**The lighting lock:** read the place picture, then write one short block: the main light's source and direction, colour temperatures, contrast, shadow depth, rim, haze, practicals, and, written positively, what the light always stays (for example "the light always stays cold blue moonlight with deep shadow"). Use it word for word in every video prompt for that place, and tighten whatever drifts after the first test clips.

## STAGE 4: the Seedance prompt layer

Add these to the scene prompt that seedance-director compiles. Keep the scene's own camera direction in full (Sammy's rule).
- **Reference lines.** Tag every image in attach order, each with one line saying exactly what to take from it:
  - @Image1, [character]: face and costume exactly as shown, throughout.
  - @Image2, location image: the set and the lens look; the framing follows this prompt.
- You can take one slice of an image: only the light, only the blocking, only the lens look.
- **Lens lock, real-film look:** vintage widescreen anamorphic character, tall vertical oval highlights, shallow focus with motivated focus pulls, soft edge fall-off, a slight edge bend, one gentle horizontal flare, organic film grain, the texture of real film.
- **Lens lock, animation look:** shallow staged depth with one sharp subject, soft glows on the lights in the style's own shape, motivated focus pulls, the episode's own texture throughout.
- **Lighting lock** from Stage 3, word for word.
- **Shadow-side block** when the scene calls for it (see the core rules), always keeping "faces stay readable".
- Busy scenes with lots of movement get fewer words per shot; a two-person scene on a steady frame can carry more detail.

## Fixes

- Everything sharp: name one focus point, put the camera one to three metres from it, write "wide open, soft background".
- Round highlights in the real-film look: write "tall vertical oval highlights" and name what they sit on.
- Flare too big: one source only, "gentle", and a dimmer source.
- Bent, fisheye look: add "straight, true lines" and use the 35mm-style view.
- Stretched face: the face was in a wide view. Use the 50mm or 85mm-style view.
- Flat, even shots: the lighting lock is missing or too soft. Name the light's direction and "deep shadow on the [side]".
- Light drifting warm between shots: add the "always stays" line to the lighting lock.
- Faces too dark: keep the shadow side and add "shadows hold texture, faces readable, a gentle bounce of light on the shadow side".
- Still flat after the lock: add the shadow-side block, and put the main light beyond the subject in the lock.
- Soft or blotchy sheet: too many edits. Go back to the earliest clean generation.
- A brand or logo appears: a product name crept in. Replace it with a description of the look.

## Output

One code block per prompt, titled with the episode, the stage and the image or shot it feeds. Say which look was used. Ask before moving to the next stage.

## Quick check before animating

| Check | Passes when | If it fails |
|---|---|---|
| Character sheet | the same face in every view, crisp texture | go back to the earliest clean generation |
| Sheet in motion | one or two short Seedance tests hold proportions and texture | redo the sheet before it's used |
| Location image | one named focus point, the right lens view, a small flare at most | name the focus point, cut to one light source |
| Lighting lock | the same light across the first test clips | add the "always stays" line |
| Shadow side | faces shaped by fall-off, readable in shadow | add "faces readable, gentle bounce" |
| Seedance prompt | every @Image line says exactly what to take | narrow the reference to one slice |