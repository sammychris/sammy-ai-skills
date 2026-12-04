# SBE Blueprint Schema — locked reference

This is the single source of truth for how a blueprint is recorded. Every entry in `blueprints.json` conforms to this. Enums keep fields from drifting into fifty spellings of the same thing. When a real blueprint genuinely needs a value not in an enum, ADD it here deliberately (and note it) — never write an off-list value silently into an entry.

---

## Object shape (canonical order)

```json
{
  "id": "SBE-001",
  "title": "",
  "provenance": {
    "source_type": "",
    "source": "",
    "note": ""
  },
  "extraction": "",
  "emotional_core": "",
  "action_engine": "",
  "conflict_pattern": "",
  "stakes": "",
  "character_archetypes": [],
  "twist": "",
  "ending": "",
  "visual_promise": "",
  "emotional_payoff": "",
  "dialogue_mode": "",
  "runtime_range": "",
  "keyframe_range": "",
  "shot_range": "",
  "expansion_rules": "",
  "compression_rules": "",
  "transformation_rule": "",
  "difficulty": "",
  "continuity_risk": "",
  "tags": []
}
```

---

## Enum vocabularies

**provenance.source_type** — where the pattern was researched from:
`film` · `epic` (named literary/oral epic, e.g. The Iliad) · `myth` · `folktale_type` (ATU/Aarne–Thompson–Uther index) · `history` (a documented event or doctrine) · `real_pattern` (a recurring real-world pattern: rescue, aviation, medical) · `public_domain` · `original` (a Curve Studios original abstraction — allowed but must still cite the craft lineage in `note`)

**emotional_core** — the single driving feeling. Starter set (extend deliberately):
`sacrifice` · `courage` · `love` · `grief` · `loyalty` · `mercy` · `hope` · `fear` · `redemption` · `revenge` · `betrayal` · `guilt` · `ambition` · `duty` · `devotion` · `compassion` · `honor` · `justice` · `perseverance` · `selflessness` · `trust` · `faith` · `humility` · `growth` · `defiance` · `wonder` · `dread` · `shame` · `longing`
> NOTE FOR RESEARCH: the current seed data is heavy on sacrifice/courage/duty. Deliberately grow revenge/betrayal/guilt/ambition/dread/longing to widen the base.

**action_engine** — the kind of action that carries it:
`air_combat` · `aerial_rescue` · `ground_chase` · `vehicle_chase` · `naval` · `space` · `melee` · `armed_duel` · `assault_one_vs_many` · `war_scale` · `rescue` · `survival` · `infiltration` · `heist` · `pursuit` · `escape` · `standoff` · `investigation` · `chamber_drama` (contained, low-movement, dialogue-driven)

**conflict_pattern** — the shape of the struggle:
`protect` · `rescue` · `escape` · `defeat` · `discover` · `endure` · `deliver` · `hold_the_line` · `retrieve` · `reach_in_time` · `choose` (an impossible choice is the whole conflict) · `expose` · `survive`

**twist** — the turn (never omit; `none` is valid):
`none` · `reveal` · `reversal` · `irony` · `mercy` · `sacrifice_turn` · `betrayal_turn` · `identity` · `too_late` · `hollow_victory` · `enemy_is_kin`

**ending**:
`triumph` · `hopeful` · `bittersweet` · `tragic` · `tragic_but_inspiring` · `redemptive` · `ambiguous` · `quietly_triumphant` · `reflective`
> NOTE FOR RESEARCH: seed data is ~70% hopeful. Widen toward tragic/ambiguous/ironic for range.

**dialogue_mode**:
`none` · `optional` · `one_line` · `essential` · `voiceover_optional`

**difficulty** (production): `low` · `medium` · `high`

**continuity_risk** (how easily AI-video breaks it): `low` · `medium` · `high`

---

## runtime_range
A string of two bounds from this ladder (matches the SBE runtime system):
`5s` · `10s` · `15s` · `30s` · `45s` · `60s` · `90s` · `3min` · `5min`
Written low-to-high, e.g. `"10s-3min"`, `"15s-5min"`. The compression_rules serve the low bound; expansion_rules serve the high bound.

## keyframe_range / shot_range
Strings like `"2-4"` and `"4-10"`. Rule of thumb: ~2–4 shots per keyframe. Each keyframe = one emotional state change.

---

## Quality gate (must pass to enter)
1. one clear emotional_core
2. a memorable visual_promise (a single image, not a summary)
3. expansion_rules AND compression_rules both filled (proves it scales)
4. provenance present with a real source_type
5. passes the Dedup check — not a reskin of an existing architecture
   (dedup tuple = emotional_core + conflict_pattern + core of visual_promise)

## Field discipline
- `extraction` states the reusable PATTERN, abstractly — not the plot of one telling.
- `transformation_rule` names what SWAPS (setting, era, hero's trade) and what MUST NOT change (the emotional_core and the shape of the visual_promise).
- `stakes` is concrete and losable — "civilians die if he fails," not "things go badly."
