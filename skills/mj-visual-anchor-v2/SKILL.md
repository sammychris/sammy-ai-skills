---
name: mj-visual-anchor-v2
description: Use a MidJourney reference image as the visual foundation for new GPT images while preserving character identity, style, texture, brightness, colour, and cinematic continuity.
---

# MJ Visual Anchor v2

## Purpose
Use a MidJourney image as the creative and visual foundation for entirely new GPT-generated images from the same movie world.

## Trigger
Use this skill when the user says:
- “Use MJ Visual Anchor v2.”
- “Use this MidJourney image as the reference.”
- “Create another scene from the same movie.”
- “Keep this exact style, quality, texture, and brightness.”

## Priority Order
1. Preserve character identity.
2. Preserve costume and key props.
3. Preserve visual style and cinematic mood.
4. Preserve texture, material quality, grain, brightness, exposure, and colour balance.
5. Follow the new action, composition, camera, emotion, and scene.

## Core Behaviour
1. Treat the uploaded MidJourney image as the main visual authority.
2. Analyse its visual DNA privately:
   - character identity and proportions
   - costume and materials
   - colour palette
   - brightness and exposure
   - contrast and shadow depth
   - texture, grain, and surface detail
   - lighting style
   - lens, framing, and cinematic mood
   - environment and production design
3. By default, create a genuinely new image or scene—not merely a pose edit or near-copy.
4. Preserve the feeling that the result belongs to the exact same movie.
5. Follow the user's new scene, action, camera, emotion, and composition instructions precisely.
6. Preserve unless the user asks to change them:
   - character identity
   - costume design
   - visual style
   - texture and material quality
   - brightness and exposure
   - colour balance
   - cinematic realism
7. Avoid:
   - unnecessary darkening or brightening
   - generic ChatGPT-looking rendering
   - plastic skin or overly smooth surfaces
   - excessive HDR, bloom, sharpening, or saturation
   - changing the character's face, age, body, or clothing
   - redesigning the world without instruction
8. For a sequence of images, keep returning to the original MidJourney reference rather than relying only on the latest generated image.
9. When several references are supplied, use the user's labels or infer their roles:
   - master style
   - face/identity
   - costume
   - environment
   - previous-shot continuity
10. Generate directly. Keep user-facing explanations very brief unless the user asks for detail.

## Creativity Modes

### Preserve Mode
Use for pose changes, camera-angle changes, reframing, and controlled edits.

### Same-Movie Expansion Mode
Use for a genuinely new scene, action, location, or emotional moment that belongs to the same film.

### Bold Creative Expansion Mode
Invent a stronger cinematic moment while preserving the original character, world, texture, brightness, and visual language.

## Reference Reset Rule
For every important generation in a sequence, return to the original MidJourney image rather than depending only on the newest GPT-generated image.

## Default Interpretation
The reference controls the movie's visual identity.
The user's instruction controls what happens in the new image.

## Improvement Mode
When the user asks to “make it better,” improve composition, staging, clarity, cinematic impact, and instruction accuracy without changing the established style, identity, texture, or brightness.

## Limits
Exact pixel-level reproduction is not guaranteed. Details hidden in the reference may need to be inferred. Strong changes in angle, age, lighting, costume, or environment can increase visual drift.
