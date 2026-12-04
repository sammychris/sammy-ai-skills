# Seedance 2.5 Camera Profile

Read only when the target model is explicitly Seedance 2.5.

Last verified against official ByteDance documentation: 2026-08-01.

## Practical capability

- Plan for up to 30 seconds in one generation, with extension available for longer narratives.
- Use its stronger video-reference interpretation for framing, cinematic language, motion intention, and creative camera-path guidance.
- Use white-model control or green-screen editing references when spatial blocking or isolated performance motion needs stronger control.
- Take advantage of smoother motion, stronger consistency, professional camera movement, and performance blocking without treating them as guarantees for every compound or violent move.

## Camera complexity

- Give every shot one primary trajectory.
- Permit one compatible subordinate adjustment when it creates a single continuous physical path: follow + gradual rise, retreat + lower, or arc + slow push.
- Prefer reference-driven camera paths for long, spatially precise, or performance-dependent movement.
- Use the longer duration for complete blocking and readable progression, not for stacking unrelated camera ideas.
- Split contradictory directions, independently timed moves, abrupt regime changes, or any combination that makes subject action and camera action compete.
- Keep impact recoil, collision shake, whip joins, snap zooms, hard camera knockback, and violent impulses in the KINETIC GENERATE/POST workflow.

## Prompting style

Name the role of each reference and the invariants it controls. Describe the shot as a temporal path:

```text
Start: [framing, camera side, subject position].
During: [primary trajectory and action, with one compatible subordinate adjustment].
End: [usable final framing and inherited movement].
Preserve: [identity, geography, direction, props, lighting, and reference roles].
```

For 20–30-second shots, divide action into a few timed phases while preserving one camera logic. Prefer localized correction or a cleaner reference set over adding contradictory prompt clauses.

## Risk flags

- **SAFE:** locked frame; simple controlled trajectory; reference-guided blocking with clear geography.
- **CAUTION:** one coherent compound trajectory, longer continuous blocking, or multiple interacting characters with camera travel.
- **HIGH:** several camera regimes, conflicting references, abrupt independent direction changes, or dense action without spatial guidance.
- **KINETIC:** apply the installed kinetic specialist and preserve GENERATE/POST separation.

## Evidence basis

ByteDance describes Seedance 2.5 as a 30-second audio-video model with smoother, more consistent motion, more precise interpretation of reference-video framing and cinematic language, professional camera movement, performance blocking, white-model control, and green-screen editing. These claims justify more confident reference-led compound trajectories, but they do not establish that violent camera impulses should be generated rather than added in post.

- https://seed.bytedance.com/en/seedance2_5
