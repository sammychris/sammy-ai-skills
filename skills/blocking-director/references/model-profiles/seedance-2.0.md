# Seedance 2.0 Camera Profile

Read only when the target model is explicitly Seedance 2.0.

Last verified against official ByteDance / BytePlus documentation: 2026-08-12.

## Practical capability

- Support text, image, audio, and video inputs.
- Support reference-driven composition, motion, camera movement, visual effects, audio, and text-based storyboards.
- Support prompt-driven camera planning and professional combinations of camera movement and narrative pacing.
- Plan around high-quality output up to 15 seconds per generation.
- Treat complex multi-subject consistency, fine detail stability, and complex editing effects as remaining risks.

## Camera complexity

- Prefer one primary trajectory.
- Permit one gentle subordinate adjustment when it is continuous and causally unified: rear follow + gradual rise, retreat track + gradual lower, or slow arc + slight push.
- Use reference video or a clear storyboard when camera path or motion rhythm is important.
- Split independently timed direction changes, long orbits, complex crowd action with moving camera, and multiple camera regimes into separate shots.
- Keep impact recoil, collision shake, whip joins, snap zooms, and violent camera impulses in the KINETIC GENERATE/POST workflow.

## Prompting style

State references by role instead of listing them loosely:

```text
Use Image 1 for character identity, Image 2 for location and spatial layout,
Video 1 for motion rhythm and camera path, and the storyboard for shot order.
```

Specify subject, action, camera side, screen direction, primary trajectory, start framing, end framing, and duration. For multi-shot work, number the shots and keep each required camera transition explicit. Current official Seedance 2.0 guidance uses standard filmmaking language, including direct edit wording such as cutting to a close-up; preserve `CUT TO` / `CUT BACK TO` when the edit itself is mandatory. Keep descriptions concise and avoid redundant or conflicting camera instructions.

## Risk flags

- **SAFE:** locked frame; slow push/pull; simple rear, lead, or lateral track.
- **CAUTION:** one coherent compound trajectory; quick pan with clean geography; several interacting subjects.
- **HIGH:** multiple independently timed moves, fast orbit with action, dense crowd plus moving camera, or long prompt containing several visual regimes.
- **KINETIC:** apply the installed kinetic specialist and preserve GENERATE/POST separation.

## Evidence basis

ByteDance describes Seedance 2.0 as supporting multimodal references, camera movement control, prompt-driven camera planning, 15-second high-quality multi-shot output, and professional camera-movement combinations, while noting remaining detail, multi-subject, and complex-editing limitations.

- https://seed.bytedance.com/en/seedance2_0
- https://seed.bytedance.com/en/blog/official-launch-of-seedance-2-0
- https://docs.byteplus.com/en/docs/ModelArk/2222480
