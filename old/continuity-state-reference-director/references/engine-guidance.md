# Engine Guidance for State-Only References

Use this reference only when a target video model is named or a continuity state image will be supplied directly to a generator.

## Table of contents

1. General model-neutral rules
2. Seedance 2.5 structural reference guidance
3. Seedance 2.0 / weaker role-isolation fallback
4. Prompt-binding pattern
5. Research basis and limits

## 1. General model-neutral rules

- Verify the target model's current reference types and slot limits from its active profile/interface. Do not hardcode limits from memory.
- Prefer explicit role binding: tell the model what to take from each reference and what not to take.
- Keep stable identity references separate from structural state references.
- When the state card comes from video, prefer source-locked neutralization/trace over a fresh generated reconstruction. Exact state geometry matters more than clay-render beauty.
- Keep stable environment/style references separate from current-state references.
- Do not make a state image the first/last keyframe merely because it depicts the previous clip's state.
- If the model strongly blends appearance across all image references, use the text ledger as authority and reduce or omit the state image rather than accepting identity/style contamination.
- If a new opening shot hides some subjects, preserve their world positions in the written state and avoid moving them until an authored action does so.

## 2. Seedance 2.5 structural reference guidance

ByteDance's July 31, 2026 Seedance 2.5 launch material describes upgraded multimodal referencing and specifically **clay render / white-model control** for spatial structure, character poses, motion paths, and camera angles. The same official example separates clay-render structure from another image supplying materials, lighting, color, reflections, and atmosphere.

That makes a neutral clay/white-model continuity state image a strong fit for **state-only structural control**, provided the prompt binds its role explicitly. For continuity use, prefer a clay/neutral treatment derived from the actual source frame so pose and placement are not re-staged. Because ByteDance also describes clay renders as capable of controlling camera angles/composition, this workflow intentionally **does not** ask the state image to control the next camera. Use a neutral documentation view and explicitly exclude camera/composition authority. If the target interface still follows that view too strongly, prefer `STATE MAP + text` or omit the image rather than letting it override Blocking Director.

Recommended role pattern:

```text
@Character... = appearance/identity only.
@Environment... = stable environment identity/materials/architecture only.
@State01 = continuity state geometry only: current placement, spacing, pose, orientation, elevation, contacts, attachments, current object/damage positions. Do not inherit appearance, materials, color, lighting style, or camera composition from @State01. @State01 is not the start frame.
```

If Blocking Director has authored a different opening angle, state it independently after the reference legend. The state image supplies world truth, not the opening camera.

Do not assume that a larger multimodal budget means more references are better. Use the smallest complete pack because extra references can introduce competing signals.

## 3. Seedance 2.0 / weaker role-isolation fallback

When the target interface/model does not expose structural/clay reference control:

- use the state text ledger first;
- add one source-locked neutral state card only when spatial drift risk exceeds appearance-contamination risk;
- keep the state frame extremely de-stylized;
- give each image an explicit role in the legend;
- never rely on image order to imply start/end roles;
- if the interface automatically treats a particular image slot as a start frame, do not put the state image in that slot;
- reduce complexity or split the next clip if multi-subject state remains unstable.

## 4. Prompt-binding pattern

```text
REFERENCE AUTHORITY
@NiaRef — Nia identity and approved costume/appearance only.
@DrakeRef — Drake identity and approved costume/appearance only.
@RoofRef — stable rooftop architecture/materials/environment identity only.
@State01 — CONTINUITY STATE ONLY. Use current world placement, relative spacing, elevation, body orientation, pose/support, contacts, active connections, object locations, and confirmed damaged geometry. Ignore @State01 for face, identity, hair, costume, materials, palette, lighting style, environment art direction, lens, depth of field, and camera composition. @State01 is NOT the starting frame.

OPENING SHOT
[Blocking/scene specialist's independently authored opening camera and action.]
```

If the model supports per-reference descriptions, put the firewall adjacent to the state reference rather than repeating it in every shot.

## 5. Research basis and limits

### Direct target-model evidence

ByteDance Seedance 2.5 launch article (2026-07-31):
https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5

Key relevant claim: clay render referencing can establish spatial structure, character poses, motion paths, and camera angles; a published example references clay structure separately from a different image for materials/lighting/color/reflections/atmosphere.

Seedance 2.5 product page:
https://seed.bytedance.com/en/seedance2_5

Key relevant claim: white-model control and professional performance blocking/reference capabilities are part of the production feature set.

### Film-continuity practice

StudioBinder, "Ultimate Guide to Script Supervisors" (2025-01-02):
https://www.studiobinder.com/blog/script-supervisor-forms-template/

Relevant production practice: script supervisors track action/props/set continuity and photograph frames as elements change so setups can be reconstructed later. This supports keeping a structured state record rather than relying on memory.

### Structural-conditioning analogies, not claims about Seedance internals

ControlNet (Zhang, Rao, Agrawala, 2023):
https://arxiv.org/abs/2302.05543

Shows that generative systems can use separate spatial conditions such as pose, depth, edges, and segmentation. This is conceptual support for separating structure from appearance; it does **not** prove Seedance uses ControlNet.

OpenPose (Cao et al., 2018):
https://arxiv.org/abs/1812.08008

Represents multi-person body state through keypoint relationships. This supports the design principle that pose/state can be encoded with minimal identity information; it does **not** imply the video model consumes OpenPose directly.
