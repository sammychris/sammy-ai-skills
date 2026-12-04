# Style Director — Research Notes

These notes record the external production and AI-prompting evidence used to design the Style Director. They are not prompt text and should not be pasted into generations.

## 1. Walt Disney Animation — Layout & Final Layout
Source: https://www.disneyanimation.com/process/layout/

Key production finding:
- Layout uses characters, sets, props, and cameras to **stage, block, and shoot** the film shot by shot.
- Disney explicitly groups cinematography, staging, rough character animation, lighting, editing, composition, and camera use in this part of the filmmaking process.

System consequence:
- Style must be established early enough to constrain staging/blocking/camera decisions; it cannot be only a late render coat.

## 2. Walt Disney Animation — Story
Source: https://www.disneyanimation.com/process/story/

Key production finding:
- Story artists think about emotion, expression, timing, staging, and framing in alignment with the film's overall direction.

System consequence:
- Style/overall direction can legitimately constrain performance timing, staging, and framing while story still owns narrative intent.

## 3. Pixar RenderMan — Incredible Cinematography
Source: https://renderman.pixar.com/stories/incredible-cinematography

Key production findings:
- The production consciously protected a recognizable **visual/cinematic language**.
- Camera height, horizon placement, physicality of camera operation, and lighting were treated as authored stylistic choices.
- The film kept a **common language** while allowing different sequences/characters to modulate camera dynamism and lighting intensity.

System consequence:
- A Style Lock should define DEFAULT → ALLOWED RANGE → DRIFT GUARD, not force every scene to use an identical move.

## 4. Sony Pictures Imageworks — Spider-Man: Into the Spider-Verse
Source: https://www.imageworks.com/our-craft/feature-animation/movies/spider-man-spider-verse

Key production findings:
- The comic-inspired visual language forced multiple departments to reconsider the production pipeline.
- Animation cadence (including on-twos), pose clarity, linework, stylized rendering, alternative focus treatment, speed lines/smears, and hand-drawn/stylized FX were coordinated to serve one style.
- Complex camera motion had to be reconciled with the stylized animation cadence.

System consequence:
- Style can govern much more than texture/rendering: it may legitimately affect motion cadence, performance, camera/focus treatment, and FX — but only when supported by the specific style evidence.

## 5. ByteDance Seedance 2.0 — Official Launch
Sources:
- https://seed.bytedance.com/blog/seedance-2-0-official-launch
- https://seed.bytedance.com/en/seedance2_0

Key model findings:
- Seedance can reference **composition, motion, camera movement, visual effects**, and other elements from multimodal inputs.
- Official examples describe references to **visual composition, camera language, motion rhythm**, performance, lighting, shadow, and camera movement.
- The model can plan camera language from prompts, so vague prompts surrender more creative control to the model.

System consequence:
- Project style should explicitly own the dimensions that must stay consistent; otherwise the generator may fill them with its own generic choices.

## 6. Runway Gen-4 / Image-to-Video Prompting Guidance
Sources:
- https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide
- https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide

Key prompting findings:
- Start simple and focus on essential motion.
- Add subject motion, camera motion, scene motion, and style descriptors only as needed.
- Direct, concrete language is safer than abstract intent.
- Positive phrasing such as “locked camera” is preferable to long negative lists.
- For image-to-video, avoid redundantly redescribing what the source image already supplies; focus on motion.

System consequence:
- Maintain a detailed internal Style Profile, but compile it into one reusable GLOBAL STYLE block plus minimal per-shot deltas.

## 7. Google Cloud Veo Prompt Guidance
Sources:
- https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1/
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice

Key prompting findings:
- Cinematography, composition, lens/focus, lighting, action, context, and style are separately controllable prompt dimensions.
- Image-to-video guidance recommends using the source image for subject/scene/style and prompting primarily for motion to avoid redundancy/confusion.

System consequence:
- The Style Director should maintain separate domains internally but selectively emit only the domains the target generation actually needs.

## Research conclusion

The production and model evidence supports this architecture:

```text
STORY / SCENE INTENT
  → STYLE DIRECTOR creates or loads a PROJECT STYLE LOCK
  → downstream directors execute inside that lock
  → continuity/motion checks include style drift
  → final compiler emits one compact GLOBAL STYLE + shot-specific deltas
```

The evidence does **not** support pretending that every broad render label has one universal camera grammar. Therefore the Style Director must keep visual-family facts separate from project-specific cinematic choices and never hallucinate unsupported camera/motion rules.
