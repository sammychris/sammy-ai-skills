---
name: "capcut-edit"
description: "Use when Sammy wants an edit built inside his CapCut desktop project: cuts, zooms, transitions, sound effects, music, captions or mood shifts (slow-mo, silence drops, music lead-ins) he can still adjust by hand, or 'add a zoom / transition in CapCut'."
---

# CapCut Edit

Writes a finished edit straight into a CapCut desktop project, so Sammy opens CapCut and the edit is already there, every piece on its own track and still editable. Built Nov 22 2026 from Matt Loui's CapCut automation idea, rebuilt for Sammy's video clips (no Higgsfield, no stickmen).

## pyCapCut (tested and working, Nov 22 2026)
The open-source Python library **pyCapCut** (github.com/GuanYixuan/pyCapCut, `pip install --break-system-packages pycapcut` in the device shell; reinstall each session if missing) builds CapCut projects that Sammy's CapCut opens. Test project "pyCapCut Test": a NEW project created from nothing (no manual New project / import), 3 shots, transitions **Film Burn** and **Light Leaks** picked by name, yellow caption. Sammy confirmed it opens and plays.
- It knows hundreds of CapCut transitions, filters and effects by name (`cc.TransitionType`, `cc.FilterType`, `cc.VideoSceneEffectType`, ...; many names are Chinese, many English: Film_Burn, Light_Leaks, Whip_Tear, White_Flash, Flash, Snap_Zoom, Zoom_Transition, Lumin_Flash, Jerky_Camera, ...).
- Paths: the device shell sees files as `~/mnt/...`; after `save()`, replace those prefixes in the project JSON with the real Windows paths (e.g. `~/mnt/Downloads` → `C:/Users/SAMMY/Downloads`), or CapCut shows missing media.
- Use: `df = cc.DraftFolder(<CapCut Drafts folder>)`, `s = df.create_draft(name, w, h, allow_replace=True)`, add tracks, `VideoSegment(path, target_trange, source_timerange=...)`, `seg.add_transition(cc.TransitionType.X)`, `TextSegment(...)`, `s.save()`.
- **Plan:** rebuild `capcut_edit.py` on pyCapCut (same plan.json, transitions/filters/effects by name, no need to make projects by hand). Until then the current tool still works (and its 11 learned transitions).

## Recap recipe: narrated story parts (saved 2026-12-18)
For WRONGWHERE-style narrated parts use the **Recap Builder** tool (`Desktop\Curve Studios\Tools\Recap Builder\recap_builder.py`). Claude writes the job file; the tool builds the whole CapCut project in one run. The saved numbers (change them only in RECIPE at the top of the tool):
- **Narrator:** Mark (Dreamina), one voice file per batch, loudnorm -15 LUFS, volume 1.0. Lines cut from the file at their times (align step uses the SRT/word timings).
- **Characters' dialogue:** clip sound at 1.0, raised only while a line is spoken so it sits ~1 dB under the narrator (target -19 dB mean, boost max 3x, 0.15 s ramps).
- **Music:** one track the whole way through, no fade at the end, level 0.32, dips to 0.18 under every narrator and dialogue line (0.25 s down, 0.4 s up; gaps under 1 s merged).
- **Captions:** Arial Black size 5, white, soft dark shadow (no border), 2–3 words per card, spoken word green [0.24, 0.86, 0.18], y -0.68. Dialogue subtitles same style, all white.
- **Joins between two separate generations:** 0.6 s dip to black (alpha 1→0 over 0.3 s, 0→1 over 0.3 s).
- **Parts:** 45–90 s (under 2 min). Map the chapter into parts first; a part may open slightly before the last one ended if that moment hooks.
- **Traps:** a copied voice material keeps the template's length — set the real duration and new unique ids or CapCut plays the wrong words. The CapCut project (not the app) must be closed while anything writes to it.

## 9:16 version settings (Sammy approved, 2026-12-19)
Every 9:16 copy of a part (YouTube Shorts, TikTok, Reels) uses these. `Tools/Recap Builder/make_vertical.py` applies them by itself.
- Canvas 1080x1920; the 16:9 video sits in the middle at full width.
- Heading (hook): above the video at y 0.42, font size 6, scale 1.4, two lines, key words green.
- Captions: just under the video at y -0.36, font size 5, scale 1.3 (heavy white caps, spoken word green). Never lower: the app buttons cover the bottom fifth and the right edge.
- Tag "WRONGWHERE · PART N / @sammychrise": unchanged (size 2.5, top-left on the video).
- Music: one 9:16 project per part holds the TikTok/X song plus the YouTube song (Jazz In Paris, from the YouTube Audio Library) on its own muted track (`swap_music.py`). Sammy mutes one and exports.

## Ending rules (Sammy, Dec 19 2026: fixed rules, never skip)
1. **The cliffhanger plays to the end of the picture.** The end card never sits on top of the last shot: it kills the cliffhanger.
2. **The moment the picture ends, it cuts to black WITH the end card ("Part 2 tomorrow", "Part 3 on my page", @sammychrise) already on it.** No empty black gap before the card (Sammy, Dec 20 2026). The series tag stops when the video ends.
3. **The music never drops to silence on the cliffhanger or the last line.** It carries through the cliffhanger, over the black and the end card, and fades only at the very end.
4. Ducking under dialogue stays gentle (music level 0.32 down to about 0.22), so the music keeps its weight.
Tools: Recap Builder add_subtitles.py (black + end card) and add_music.py (music to the end) do this by default.

## When to use which tool
- **Clip Desk** (video-edit-director): finished files made the same way every time: memes, Stacks, merges, house subtitles, recap clips, quick posts.
- **CapCut Edit** (this skill): editable CapCut projects when Sammy wants to look and listen himself: zooms where he asks, transitions that fit the moment, sound layers, special story episodes.
- Chain: CapCut Edit builds the episode → Sammy fine-tunes and exports from CapCut → Finish for posting / Clip Desk add end card and subtitles.

## Where things are
- Tool: `Desktop\Curve Studios\Tools\CapCut Edit\capcut_edit.py` (+ `config.json`, `templates\`).
- CapCut projects: `C:\Users\SAMMY\Videos\CapCut Projects\CapCut Drafts\` (CapCut Settings → Draft → Save to).
- Learned transitions: `templates\transitions\` (Nov 22: black_fade, blur, cross_fade, fast_swipe, flash_zoom, glitch, pull-in_flash, pull_in, whip-pan_streak, whip_smear, zoom_swipe).
- Folders the tool can read are listed in `config.json` (Downloads, CapCut Projects, Curve Studios). Clips elsewhere: add the folder there and ask Sammy for folder access.

## The golden rule
Only the **project** must be closed while the tool writes: Sammy closes that project (back to CapCut's home screen). CapCut itself can stay open; never ask him to quit the whole app (Sammy, Dec 20 2026). If the project was open, it overwrites the edit when it closes, so ask once: "Is the project closed?" If he says it was open, rebuild after he closes it. Every build backs up the project first into `<project>\_backups\<time>\`.

## How a job goes
1. Sammy makes the project in CapCut (New project, import the clips, drop at least one clip on the timeline once, name it), then quits CapCut.
2. The brain watches the clips (1-per-second tile; for exact hits use 0.1 s frames around the moment) and writes `plan.json` (below). Sound and timing follow the story file's intention; the video gives the timing.
3. The helper (tool-runner) runs: `python3 capcut_edit.py build "<plan.json path>"` then `check "<project>"`, and returns the output as-is.
4. Sammy opens the project, fine-tunes, closes CapCut, gives notes; repeat.

## plan.json
```json
{
  "project": "<name as in CapCut>",
  "clips": [
    {"file": "C:/.../clip.mp4", "in": 0.0, "out": 4.0, "sound": 1.0, "zoom": "in", "transition": "flash_zoom",
     "slow": [{"from": 2.0, "to": 2.8, "speed": 0.5, "sound": 0.0}]}
  ],
  "transition": "cross_fade",
  "cut_sound": {"file": "C:/.../whoosh.wav", "volume": 0.6, "lead": 0.2},
  "sounds": [{"file": "C:/.../hit.wav", "at": 1.3, "volume": 1.0, "fade_in": 0, "fade_out": 0}],
  "music": [{"file": "C:/.../music.wav", "at": 0, "volume": 0.45, "fade_in": 1.5, "fade_out": 1.5,
             "dips": [{"from": 5.2, "to": 5.8, "volume": 0.0, "ramp": 0.1}]}],
  "captions": [{"text": "Don't move.", "from": 9.0, "to": 11.5}],
  "caption_style": {"size": 7.0, "border": 0.10, "y": -0.78}
}
```
- `sound`: the clip's own (Seedance) volume, 0 = muted, 1 = full. Keep it up (e.g. 0.6–1.0) when characters speak; mute only when voices are replaced.
- `zoom`: "in", "out" or leave out. Slow 6% zoom over the shot.
- `transition` on a clip = the transition after that clip; the top-level `transition` is the default for every cut.
- `slow`: slow-mo pieces inside a clip, in the clip's own seconds; `speed` 0.5 = half speed; `sound` = the clip's volume during the slow piece (default 0, a natural silence).
- `dips`: volume drops on a music or sound entry, in timeline seconds; `volume` 0 = silence; `ramp` = seconds to fade down and back (default 0.1).
- Captions: Sammy's yellow-orange, thick black border; size 7 was the last setting (12 was too big).

## Mood Shifts (the same section lives in video-edit-director)

The moment just before the mood changes is where an edit earns its weight: calm → fight, talk → gun draw, joy → grief, tension → release. The audience feels the change coming a beat before it lands. The story file decides the shift; the edit sharpens what the story intends. Run this on every story episode built here.

### Step 1. Find the shifts
Read the story file, then mark each shift on the timeline: the exact time it lands, from-mood → to-mood, and its size (small / big / the episode's biggest). Most scenes have one or two real shifts. The biggest move goes on the biggest shift.

### Step 2. The moves
- **The breath (hold):** stay on a face or a still moment 0.5–1.5 s longer before the change, then cut fast. Animators call it anticipation: the longer the wind-up, the harder the hit feels. For: the quiet before a fight, a decision, a gun draw.
- **Silence drop:** pull music and ambience down to near nothing for 0.3–1 s right before the hit, then the hit lands at full sound. For: impacts, gunshots, reveals.
- **Speed ramp:** normal speed → slow at the key instant → snap back to full speed on contact or the draw. One moment only. For: a draw, the peak of a jump, the strike landing.
- **Music lead-in (pre-lap / J-cut):** the next mood's music starts softly 1–2 s before the picture changes, then rises. For: into sadness, into action after calm.
- **Music cut-out:** the action music stops dead as the sad moment lands, ambience stays, and the sad music enters 2–3 s later. For: a death or loss mid-fight.
- **Riser into the hit:** a rising sound over the last 1–2 s, peaking exactly on the cut. For: calm → action.
- **Smash cut:** a hard cut from quiet to loud (or loud to quiet), no transition. For: shock.
- **Cut rhythm change:** longer shots before the shift and shorter after it for action; shorter before and longer after for sadness.

### Step 3. Recipes (starting points)
- **Calm → action:** breath on the face (about 1 s) → silence drop (about 0.5 s) → speed ramp on the first strike → action music hits on contact → shots get shorter.
- **Before a gun draw:** hold on the eyes or hand, ambience only, sound drops to near silence, the draw at full speed with a sharp sound hit; a brief slow-mo on the aim if it fits.
- **Action → sad:** music cuts out on the blow; hold or slow-mo on the reaction; only breath and ambience for 2–3 s; sad music fades in under the next shot; shots get longer.
- **Tension → release or joy:** hold a little longer than comfortable, then the music opens on the release.

### Rules
- Time every move to the frame: drops, hits and ramps land on the exact frame of contact (check close frames around the moment, not the 1-per-second sheet).
- AI clips are 24–30 fps, so keep in-edit slow-mo at 50% speed or faster and under about 1 s. A longer slow-mo is asked for in the Seedance prompt (tempo-director and blocking-director plan it), where it renders smooth.
- One big move per shift; small shifts get a small move (a hold or a music lead-in). Keep the moves for real shifts so they keep their power.
- Spoken lines stay fully audible: a silence drop sits between lines.
- Music comes from score-director and the music tool (Seed Audio makes no music); this section decides only where music enters, stops and drops.
- Report: one line per shift with its time and the move used.

### In CapCut
- Every move goes on its own track so Sammy can adjust it by hand.
- Silence drops, music lead-ins and cut-outs: use `music` and `sounds` entries with `at`, `volume`, `fade_in` and `fade_out`; risers and hits go in `sounds`.
- Holds: set the clip's `in` / `out` so the face stays on screen longer.
- Speed ramps and slow-mo: a clip's `slow` list (times in clip seconds). The tool cuts the clip into pieces (normal, slow, normal), each piece at its own speed, and prints where each slow piece lands on the timeline. Slowing a piece makes the timeline longer, so time later sounds, music dips and captions from the build's printed timeline (or run `check`).
- Silence drops and ducks: a music or sound entry's `dips` list (times in timeline seconds) lowers its volume with short ramps.

## Teaching new transitions
CapCut can't add a transition by name alone. To learn more: build a practice timeline with many short shots (e.g. 10 shots → 9 cuts), Sammy DRAGS a different transition onto each cut (clicking in the list puts it on the selected/first cut), quits CapCut, then run `python3 capcut_edit.py learn "<project>"`. Each is saved under its CapCut name.

## Known limits (Nov 22 test)
- Sound hits must be timed from close frames, not the 1-per-second sheet (the device click landed off).
- AI-made sound effects are not always convincing; a real sound library (Pixabay etc.) is the plan over time.
- Muting Seedance also kills dialogue: generate voices separately or keep the clip's sound low under the new layers.
- No CapCut store effects/filters yet beyond learned transitions.

## Report
1–3 plain lines: project written, length, clips/cuts/sounds/captions/transitions, backup folder, and "open it in CapCut".