# Brutal Pattern — Schema

Every pattern in `brutal_patterns.json` is one object with these fields. This is the fight-brutality counterpart to SBE's story schema: it stores the *architecture of on-screen brutality*, abstracted from real scenes, never the copied choreography.

```
id                  [req]  "BP-XXX" — zero-padded, stable, never reused
title               [req]  the pattern's reskinnable working name
provenance          [req]  { source_type, source, note } — the real tradition it was abstracted from
fight_type          [enum] mma | swordfight | gunfight | boxing_brawl | melee_crowd |
                           melee_environmental | melee_tactical | any
brutality_engine    [req]  the ONE thing that makes this pattern brutal (attrition, suffocation, economy…)
tempo_shape         [req]  how time moves across the clip — the pulse (the anti-dead-air spine)
impact_law          [req]  how hits are SHOWN to land — the craft rule that sells contact
signature_image     [req]  the one unforgettable frame the clip is built to deliver
the_turn            [req]  the single reversal/realization beat (even short clips have one)
reaction_focus      [req]  WHOSE reaction sells the brutality (usually not the obvious one)
core_tension        [req]  the one-line predicament that hooks the viewer (no escape / bad position / outnumbered / weapon mismatch / no footing / the clock) — the thing the caption can point at
duration_sweet_spot [req]  the runtime band this pattern renders best in
ai_video_risk       [enum] low | medium | high — how easily Seedance breaks it, + the mitigation
route_to            [req]  which existing fight specialist(s) build the actual choreography
camera_note         [req]  the lens/movement grammar this pattern needs
tags                [opt]  free search tags
```

## source_type enum
`film` (a scene tradition, named as a lineage not a single copyrighted work) · `craft` (a documented cinematography/editing principle) · `sport` (real combat mechanics).

## The quality gate (enforce on every ENTRY)
- one clear `brutality_engine` — if you can't name the single thing that makes it brutal, it's not ready
- a `tempo_shape` that fills its whole runtime (this is the anti-dead-air guarantee — every pattern must be wall-to-wall by design)
- a memorable `signature_image`
- a real `provenance` — abstracted from a tradition, NEVER copied choreography
- `route_to` names a real specialist in the library
- not a duplicate of an existing pattern's `brutality_engine + fight_type + signature_image` tuple

## The copy line — never cross it
A pattern stores STRUCTURE, TEMPO, and IMPACT GRAMMAR. It never stores a copyrighted scene's actual moves, shot list, or choreography. Provenance names a *lineage/tradition* ("the single-take corridor beatdown tradition"), not a scene to reproduce. If an entry can only be described by replaying one film's specific sequence, it fails the gate — abstract it or reject it.
