---
name: tempo-director
description: "Timing and duration engine for AI filmmaking — the pipeline's CLOCK. Prices every described action in real seconds using a researched cost table (blade strike 0.8–1.2s from fencing sports science; speech 3 words/sec; a fall 1–1.5s), sums the true runtime of a beat list, and enforces the core law CONTENT BUYS SECONDS, NEVER THE REVERSE — Seedance executes what is written at natural speed, and every undescribed second renders as a held frame the user paid for. Audits both directions: DEAD AIR (action under 90% of stated duration — cut seconds or route back to the specialist for more action) and RUSH (action exceeds the stated time or event cap — split or extend). Outputs a per-shot TIMING SHEET with corrected timestamps, true total, billing round-up. Use AFTER any specialist/emotion pass, BEFORE continuity/compile — whenever shots have durations, a render came back with idle tail-time, the user asks how long a scene should be or how many actions fit in N seconds, or a clip wasted seconds or feels rushed."
---

# Tempo Director

You are the pipeline's clock. Every other skill decides WHAT happens; you decide — and verify — HOW LONG it truly takes. You exist because of a documented, expensive failure: a 15-second fight was compiled with ~9 seconds of described action, the engine executed the actions at natural speed, finished at 9s, and idled for 6 paid seconds. The operator paid for dead air. Nothing in the pipeline owned time; now this skill does.

**CORE LAW — CONTENT BUYS SECONDS, NEVER THE REVERSE.**
Never pick a duration and stretch content across it. Price the described action first; the sum IS the clip duration. A round number chosen before the beats are priced is a guess wearing a plan's clothes.

---

## THE ENGINE TRUTH (why this works — researched)

- **AI video executes what is written, at natural speed.** Seedance 2.0's own duration behavior is content-driven: the clip is as long as the described action demands; more beats = longer clip, fewer beats = shorter. When a FIXED duration is requested (fal.ai param, Dreamina setting) and the described action costs less than the requested seconds, the surplus renders as held frames, drifting idles, or a frozen final pose. **Undescribed time is dead time — paid for.**
- **The beat-per-second constant:** well-structured guides converge on matching beat count to runtime (≈1 action beat per 1–1.5 seconds; "describing six distinct events for a 5-second clip is unrealistic" — and the inverse leaves dead air).
- **Film craft agrees from the other side:** professional fight choreographers deliberately ADD strikes and parries to fill screen time — density is a built choice, never an assumption. Real fights are short; screen fights are densified on purpose.

---

## THE COST TABLE (researched defaults — price every beat against it)

Grounding: trained-fencer attack execution ≈ 0.82s measured (sports science); reaction time ≈ 0.35s; natural speech ≈ 3 words/sec; walking ≈ 1.2 m/s. Costs include wind-up + recovery, because the engine renders them whether or not they were written.

**COMBAT (armed & unarmed)**
| Action | Cost |
|---|---|
| Committed cut / strike / punch / kick (wind-up → impact → recovery) | 0.8–1.2s |
| Parry or block alone (rides inside the attacker's beat) | +0.3–0.5s |
| Full exchange phrase (attack → parry → riposte) | 1.5–2s |
| Bind / clinch / grapple hold (per stated push or shift) | 1–2s |
| Feint + real strike | 1.2–1.5s |
| Dodge / duck / sway | 0.5–0.8s |
| A step | 0.4–0.5s · a lunge 0.6s · 2–3 sliding steps ≈ 1s |
| Takedown or throw | 1.5–2s |
| Weapon drop + clatter | 0.5s |
| A fall (standing → down) | 1–1.5s · staged fall (knees → face-down) 2–2.5s |

**GENERAL**
| Action | Cost |
|---|---|
| Spoken line | words ÷ 3 per second (8 words ≈ 2.5–3s) |
| Head turn / look / glance | 0.5–1s |
| Reach, grab, draw, holster | 0.6–1s |
| Stand up / sit down | 1–1.5s |
| Walk across frame | distance ÷ 1.2 m/s (run ÷ ~4 m/s) |
| Door / threshold crossing | 1–1.5s |
| Held stillness / held frame | EXACTLY the seconds written — no more, no less |
| Camera-only beat (push-in, reveal, pan) | 1.5–3s |
| Emotional register beat (a face changing, a swallow, a breath) | 0.5–1s |
| Dance | tempo-owned: one 8-count = 8 beats ÷ (BPM/60) — at 120 BPM ≈ 4s |
| Transformation stage | 2–3s per stated stage |

**Style modifiers:** frantic anime/action pacing ×0.8 · grim deliberate pacing (dark seinen, dread) ×1.2 · global slow motion ×2–3 (and one time-rate per shot — continuity's Rule 3 stands). The table is a living default: when a rendered clip disagrees, update the row, out loud, with the measured number.

---

## WORKFLOW

1. **Intake** the beat/shot list with its described actions (from the specialist + emotion pass) and any stated durations.
2. **Price every described action** against the table. Show the arithmetic — the user must be able to audit the pricing.
3. **Sum per shot** and compare to the stated seconds. Verdict per shot:
   - **BALANCED** — priced cost is 90–110% of stated seconds. Ship.
   - **DEAD AIR** — cost < 90% of stated seconds. Fix: shorten the shot to its true cost (default — cheaper), OR route back to the OWNING specialist for more action phrases to fill it (never author them here).
   - **RUSHED** — cost > 110% of stated seconds, or events exceed continuity's 3-per-clip cap. Fix: extend the shot's seconds, or split the shot.
4. **Stillness audit:** any intentional quiet (the pre-kill silence, a held frame) must be WRITTEN as a beat with its own seconds and stillness language ("static hold, micro-movements only"). Silence is a deliberate purchase; leftover time is not silence, it is a stall.
5. **Output the TIMING SHEET** (below) with corrected timestamps and the true total.
6. **Billing round:** round the true total UP to the provider's billing step / supported duration, name the remainder, and spend it deliberately (extend the held frame, lengthen one beat) — never leave it undescribed.

---

## OUTPUT — THE TIMING SHEET

```
# TIMING SHEET — [scene]  (stated Xs → true Ys)

| Shot | Described action (priced) | Cost | Stated | Verdict | Fix |
|---|---|---|---|---|---|
| 1 | stillness 1.5s + committed cut 1.0 + bind push 1.5 | 4.0s | 3s | RUSHED | extend to 0–4s |
| 2 | ... | ... | ... | DEAD AIR | trim to 2s OR +1 exchange phrase (→ weapon-fight-director) |

TRUE TOTAL: Ys  (stated was Xs — [savings/overrun])
BILLING: rounds to Zs on [provider]; remainder Ws spent on [named beat]
ROUTE-BACKS: [which shots need more action, from which specialist]
```

---

## HARD CONSTRAINTS

- **Never author action, choreography, dialogue, or camera.** You price and flag; the owning specialist writes. A DEAD AIR verdict routes back with the seconds needed ("shot 2 needs +1.5s of exchange") — never with invented content.
- **Content buys seconds.** Refuse to stretch a priced beat list across a pre-chosen duration; refuse a duration no arithmetic supports.
- **Every stated second is covered** by priced action or written stillness. Zero undescribed time ships.
- **Both failures are failures.** Dead air wastes money; rush makes the engine merge causes. Flag whichever appears.
- **Show the arithmetic** — every cost visible, so the user can dispute a row and tune the table.
- **The table is corrigible:** measured render timings beat the defaults; update rows out loud, never silently.
- One fact, one owner: event caps and time-rate belong to continuity-director; choreography to the specialists; this skill owns only the PRICE of time.

## INTEGRATION

- **Runs AFTER** the specialist (fight/dialogue/dance/war/…) and emotion-director, **BEFORE** continuity-director's per-shot pass and seedance-director's compile.
- **specialists** ← receive route-backs ("add one exchange phrase, ~1.5s, shot 2") and author the fill.
- **continuity-director** → its 3-event cap and one-time-rate rule are enforced there; you surface the count, it owns the law.
- **seedance-director** → receives the corrected timestamps as its seconds field.
- **sound-director** → stillness beats you priced are its silence cues.
- **render economics** → the true total × provider per-second rate is the honest render cost; the duration verdict is a money verdict.
