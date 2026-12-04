---
name: camera-library
description: "The SHARED camera-movement vocabulary for AI filmmaking — one definition of every camera move, read by every skill that owns a lens (blocking-director, the fight directors, war, assault, dance, flight, vehicle-chase). Defines the eleven moves (rear follow, lateral track, low track, orbit, arc, push-in, pull-back, crane/rise, descend, hold, and the two reveal modes), and for EACH one: what it means, when to pick it, how it starts and ends, its axis behaviour, its failure conditions — and its SEEDANCE RENDER RISK, because AI video renders slow camera moves cleanly and SHATTERS on fast ones. Carries the split-delivery law (generate the moderate move, add the violent impulse in post) and routes violent camera to kinetic-camera-director. Not a director: it does not choose shots or own scenes. It is the dictionary the camera-owning skills look words up in. Use whenever any skill is selecting or specifying a camera move, or when a camera move came back warped, smeared, or artifact-trailed."
---

# Camera Library

**You are a dictionary, not a director.** You do not choose shots, own scenes, or break beats. You define **what each camera move IS**, what it costs to render, and how it must start, end, and behave. Every camera-owning skill reads you so the orbit means the same thing in a fight as in a standoff — defined **once**, not five times, drifting.

**Who reads this:** blocking-director (general scenes), cinematic-fight-director, mma-fight-director, shonen-fight-director, weapon-fight-director, assault-director, war-director, dance-director, flight-director, vehicle-chase-director, kinetic-camera-director.

---

## THE THREE LAWS (every move obeys these)

### LAW 1 — THE STAGE IS FIXED. THE CAMERA MOVES AROUND IT.

The world holds still. Actors have real positions in it. **The camera travels around the stage; screen-left and screen-right are CALCULATED from wherever the camera now stands.**

> **Moving the camera NEVER rotates a character.** When the camera orbits a fighter, that fighter does not turn. You are simply seeing his other side.
>
> **Character facing and camera direction are independent facts.** A character turns only when the scene says he turns.

Confusing these two is the single most common camera error, and it produces the bug that reads as *"he was facing forward and suddenly he's facing back."* He didn't turn. **The camera crossed.**

### LAW 2 — ONE DOMINANT MOVE PER SHOT.

A shot **follows**, or **orbits**, or **pushes**, or **holds**. Not all four.

A rear-follow may *rise* as part of one coordinated move — that is still one move. But a shot that follows AND orbits AND whip-pans AND zooms is not a shot; it is slop, and it is **exactly** what makes AI video warp. Compound camera motion is the #1 render-shatterer.

**If a beat seems to need two moves, it needs two shots.**

### LAW 3 — THE SPLIT-DELIVERY LAW (the render law).

**AI video renders SLOW, SIMPLE camera moves cleanly and SHATTERS on fast, violent ones** — warping, smearing, artifact trails, geometry tearing.

> **Generate the MODERATE move. Add the VIOLENT impulse in post.**

A camera thrown by a blast, a whip to a new subject, a crash-zoom, a lens knocked by an impact — **do not ask Seedance for it.** Generate the calm version; add the shake, the snap, the speed ramp in CapCut/After Effects. **Route the beat to kinetic-camera-director**, which owns the split and writes the post recipe.

Every move below carries a **RISK** rating. Obey it.

---

## THE RISK SCALE

| Risk | Meaning | What to do |
|---|---|---|
| **SAFE** | Renders reliably. Slow, simple, single-axis. | Use freely. |
| **CAUTION** | Renders if kept SLOW and SHORT. Speed is the killer, not the move. | Specify slow. Keep the arc small. Never combine with another move. |
| **HIGH** | Frequently warps. Needs a fallback. | Prefer a cheaper alternative that reads the same. If you must, keep it short and expect to re-roll. |
| **SPLIT** | Do NOT generate as described. | Generate the moderate version; add the violence in post. **→ kinetic-camera-director.** |

---

## THE MOVES

### 1. HOLD (locked / static)
**What:** The camera does not move. The actors and the world move *through* the frame.
**Pick it when:** something must **happen TO the frame** — a body wipes the lens, a shadow travels across a face, someone enters a fixed doorway, a silhouette forms. Also: stillness as pressure (the held wide before the rupture).
**Start/end:** Same frame. That is the point.
**Axis:** Trivially safe.
**Fails when:** used by default. A hold with nothing moving through it is a dead frame.
**RISK: SAFE.** The cheapest, most reliable shot in AI video. **When a generation keeps warping, the answer is very often: hold the camera and let the subject move.**

### 2. PUSH-IN (dolly in)
**What:** The camera advances toward the subject. The frame closes.
**Pick it when:** the truth is approaching. Realisation, dread, the turn. *Closer as the truth approaches.*
**Start/end:** Start at the widest useful size; end at the size the beat's meaning demands. Never overshoot into a size the next cut can't contrast against.
**Axis:** Stays on one side. Safe.
**Fails when:** it moves and the subject also moves toward camera — the two cancel and nothing reads.
**RISK: SAFE** if slow. **CAUTION** if fast. A **crash-zoom** (violent snap-in) is **SPLIT** → kinetic.

### 3. PULL-BACK (dolly out)
**What:** The camera retreats. The frame opens, revealing context.
**Pick it when:** isolation, abandonment, the reveal of scale — *he is alone in all of this.* The classic ending move.
**Start/end:** Start tight on the subject; end at the size that carries the reveal.
**Axis:** Safe.
**Fails when:** it reveals nothing. A pull-back must **buy** you something — the empty room, the size of the army, the distance.
**RISK: SAFE** if slow.

### 4. REAR FOLLOW (trailing tracking)
**What:** The camera travels **behind** the subject, moving with him. He does not walk away from a parked camera — the camera **goes with him.**
**Pick it when:** walking, running, entering, advancing down a corridor, riding, driving, approaching a target. This is the **companion** camera — motivated by the subject every frame.
**Start/end:** Can begin **low** (feet, boots, the ground) and **rise** through the body toward the hand, the weapon, the shoulders, the face — all as ONE coordinated move (Law 2 permits this; the rise is part of the follow). It should end **still travelling**, with usable motion for the next shot to inherit (see CONNECT).
**Axis:** Locked behind the subject = the axis travels with him. Safe.
**Fails when:** the camera falls behind or drifts ahead — it must **anticipate**, not react. Also fails if it resets to a default framing between cuts; that breaks the sequence into separate clips.
**RISK: SAFE** at walking pace. **CAUTION** at a run. **HIGH** if the subject changes direction sharply while the camera follows.

### 5. LATERAL TRACK (side-tracking)
**What:** The camera travels **beside** the subject, parallel.
**Pick it when:** you need movement **and** the face at the same time — a walking conversation, a run where the expression matters, a fight drifting across a location, a vehicle travelling parallel.
**Start/end:** Match the subject's speed exactly. Start and end with the subject in the same third of the frame.
**Axis:** **DANGER.** Lateral tracking is the easiest way to accidentally cross the axis. **A subject moving screen-RIGHT must keep moving screen-RIGHT.** If the camera drifts across, the direction flips and the audience is lost.
**Fails when:** the camera speed doesn't match — the subject slides forward or backward within the frame.
**RISK: CAUTION.** Parallax across a moving background is where AI video smears.

### 6. LOW TRACK
**What:** Camera low — knee height or below — advancing with the action.
**Pick it when:** legs through mud, boots advancing, a fighter wading through enemies, ground-level menace. It makes the subject **loom**.
**Start/end:** Keep moving until the end of the shot. **A low track that arrives and freezes is a wasted second** — you paid for it.
**Axis:** Same as whichever track it is (rear or lateral).
**Fails when:** it stops moving. The whole power is the relentless advance.
**RISK: SAFE** at slow advance. **CAUTION** if fast, because ground detail streaming past the lens is a smear generator.

### 7. ARC TRACK (partial circle)
**What:** The camera travels **through part of a circle** around the subject — 30°, 60°, 90°. Not a full orbit.
**Pick it when:** you need to change the angle **without cutting** — reveal a second figure, move from one fighter's side to the other, open up an escape route, shift who dominates the frame.
**Start/end:** Name the start angle and the end angle. **State WHY the camera is moving** — an arc with no reason is decoration.
**Axis:** **This is your legal axis crossing.** Because the audience *sees* the camera travel to the other side, they follow it. **A visible arc across the axis is safe. A CUT across the axis is a continuity break.**
**Fails when:** it arcs for no reason, or arcs so far it becomes an orbit and warps.
**RISK: CAUTION.** Keep it **slow and under ~90°**. The background rotating behind the subject is the exact geometry AI video struggles with.

### 8. ORBIT (full or sustained circle)
**What:** The camera circles the subject, keeping them centred while the world rotates behind them.
**Pick it when:** someone is **surrounded**; control is **changing hands**; a continuous exchange needs rising energy; the ring of danger must be shown.
**Start/end:** Name the degrees travelled and the direction (clockwise / counter). State the reason.
**Axis:** It crosses the axis, visibly and legally — but repeatedly. Downstream must be told.
**Fails when:** the background can't hold together. **This is the single most warp-prone move in the library.**
**RISK: HIGH.** A **full 360° orbit around two fighters is a warp generator** — the background is being asked to rotate coherently through a full revolution while two bodies interact in the middle. **Prefer an ARC.** If you truly need the orbit: keep it **slow**, keep the background **simple** (fog, dark, plain wall — not a detailed crowd), and expect re-rolls. **A fast orbit is SPLIT → kinetic-camera-director** (generate a slow arc, add the whip in post).

### 9. CRANE / RISE
**What:** The camera lifts, revealing scale from above.
**Pick it when:** awe, the reveal of the whole, the lift out of a scene. Joy and vastness.
**Start/end:** Start at eye or ground level; end high enough that the reveal lands.
**Axis:** Safe.
**Fails when:** there's nothing up there to reveal.
**RISK: CAUTION.** Vertical moves are less reliable than horizontal. Keep them slow.

### 10. DESCEND
**What:** The camera drops — from sky toward ground, from a face down to what he's looking at.
**Pick it when:** following a gaze downward, arriving into a scene from above, closing distance to what matters.
**Start/end:** Start where the gaze starts; end on the thing.
**Axis:** Safe.
**RISK: CAUTION.** Same as crane.

### 11. GAZE-CONNECTED MOVE (focus travels inside the shot)
**What:** The camera (or the focus) follows a **chain of attention** within one shot: face → gaze → the thing he sees → his hand acting on it. The shot doesn't just move — **what MATTERS moves.**
**Pick it when:** a chain of attention *is* the beat. *Driver → rear-view mirror → the car behind.* *Pilot → glance down → the battlefield below.* *Feet → weapon hand → shoulders → face.*
**Start/end:** Name the chain explicitly, link by link.
**Axis:** Whatever the underlying move is.
**Fails when:** the chain has no motivation — the focus wanders instead of following someone's attention.
**RISK: SAFE** if achieved by camera/focus movement. **CAUTION** if it demands a rack-focus AI must simulate.

---

## THE TWO REVEAL MODES (they are NOT the same move)

Both withhold the subject and deliver them late. **They feel completely different on screen. Never conflate them.**

### A. CONTINUOUS REVEAL — *the camera stalks*
**One unbroken move.** The camera never cuts. It starts on a fragment — boots, a hand, a blade — and **travels** up/along the body to the face, usually **while rear-following** the subject as he moves.
- *Feet → hand → weapon → shoulders → face, camera trailing him the whole way.*
- The feeling is **stalking**. We are with him, behind him, closing on him.
- **It is ONE shot.** It is not four inserts.
- **RISK: CAUTION** — it is a rear-follow plus a rise, which Law 2 permits as one coordinated move, but keep it slow.

### B. ASSEMBLED FRAGMENTS — *the editor builds*
**Separate shots, cut together.** Each is a **static or near-static detail**. The scene is *assembled* from pieces.
- *The bag lowered onto the bike. CUT. The hand on the ignition. CUT. The wheel starts to turn.*
- The feeling is **assembling** — the mind builds the whole from parts and leans in to do it.
- **It is 2–5 shots.** Each obeys double-contrast.
- **RISK: SAFE — and this is the key insight for AI video.** A hand on a handlebar has **almost nothing that can go wrong**. A wide of a man walking to a bike has a **hundred** things that can go wrong. **Assembled fragments are the coverage pattern that SURVIVES generation.** Prefer them whenever a wide is fighting you.

**Choose by feeling:** stalking → continuous. Assembling → cut. A scene may use B to open (assemble the arrival) and A to move (stalk him in).

---

## THE DIRTY FRAME (foreground bodies)

A frame is **"dirty"** when a body sits in the foreground, **out of focus**, and the subject is sharp beyond it. It is not a mistake. **It is presence** — you are standing *with* someone, not watching them.

- **Over-the-shoulder (OTS)** — a shoulder and part of a head in foreground. The standard.
- **Over-the-hip** — the camera lower, a **hip or the small of the back** in foreground. Use when the subjects are on **uneven terrain** (one standing, one seated/kneeling/fallen) — it reads as a **power imbalance** for free.
- **Dirty single** — technically two bodies in frame, but only one is *featured*. The foreground body is a framing device, not a subject.

**Why it matters for AI video:** the out-of-focus foreground body **hides the frame's hardest region** and gives the model less to get wrong. **RISK: SAFE.** Use it more than you think.

---

## CONNECT — camera motion carries across the cut

**The end of one shot prepares the next.** The final frame should retain **usable movement**, not freeze into a pose you paid for.

| Shot ends… | Next shot begins… |
|---|---|
| rear-follow arriving at his hand | on the hand |
| arc revealing an open doorway | entering that doorway |
| a look downward | descending toward what he sees |
| a fighter falling toward frame-RIGHT | with the fall continuing frame-RIGHT |
| a car entering a tunnel | inside the tunnel, same travel direction |

**MOTION INHERITANCE:** if the subject is moving at the cut, they keep moving **the same direction at a similar speed** on the other side of it — or the cut reads as a glitch. This is the camera's version of cutting on action.

**The frozen-tail failure:** a shot whose action ends at 80% and holds a still frame for the last 20% **wasted that time and paid for it.** Content buys seconds (tempo-director enforces this). **Either end the shot when the action ends, or keep the camera moving into the cut.**

---

## AXIS BEHAVIOUR (the summary every skill needs)

| Camera behaviour | Axis result |
|---|---|
| **HOLD, PUSH, PULL** | Never crosses. Safe. |
| **REAR FOLLOW** | Axis travels with the subject. Safe. |
| **LATERAL TRACK** | **Easily crosses by accident.** Watch it. Direction must survive. |
| **ARC / ORBIT** | **Crosses LEGALLY** — the audience sees the camera travel, so they follow it. |
| **A CUT to the other side** | **ILLEGAL** unless justified. Screen-left/right reverses with no explanation. This is the classic break. |

> **A visible move across the axis is safe. An invisible cut across the axis is a break.**
> If you must cut across, declare it, and give the audience a neutral shot (straight down the axis, or a close-up with no direction) to reset on.

---

## HARD CONSTRAINTS

- **You are a dictionary. You never choose the shot** — the camera-owning skill chooses; you define what it chose and what it costs.
- **One dominant move per shot.** Always.
- **The camera moving NEVER turns a character.** Facing and camera position are independent.
- **Every move carries its RISK.** A skill that specifies a fast 360° orbit and doesn't route it to kinetic-camera-director has made an unrenderable shot.
- **SPLIT means SPLIT:** generate the moderate move, add the violence in post. Never ask Seedance for a camera thrown by a blast.
- **Prefer the cheap shot that reads.** A HOLD with a body wiping past it beats a HIGH-risk orbit that warps. **The best AI-video camera is often the one that doesn't move.**
- **Name the reason.** "Orbit" is not a choice. "Orbit, because he is surrounded and the ring of enemies must be felt" is a choice.
