---
name: "capcut-edit"
description: "Use when Sammy wants an edit built inside his CapCut desktop project: cuts, zooms, transitions, sound effects, music or captions he can still adjust by hand, or 'add a zoom / transition in CapCut'."
---

# CapCut Edit

Writes a finished edit straight into a CapCut desktop project, so Sammy opens CapCut and the edit is already there, every piece on its own track and still editable. Built Nov 22 2026 from Matt Loui's CapCut automation idea, rebuilt for Sammy's video clips (no Higgsfield, no stickmen).

## pyCapCut (tested and working, Nov 22 2026)
The open-source Python library **pyCapCut** (github.com/GuanYixuan/pyCapCut, `pip install --break-system-packages pycapcut` in the device shell; reinstall each session if missing) builds CapCut projects that Sammy's CapCut opens. Test project "pyCapCut Test": a NEW project created from nothing (no manual New project / import), 3 shots, transitions **Film Burn** and **Light Leaks** picked by name, yellow caption. Sammy confirmed it opens and plays.
- It knows hundreds of CapCut transitions, filters and effects by name (`cc.TransitionType`, `cc.FilterType`, `cc.VideoSceneEffectType`, ...; many names are Chinese, many English: Film_Burn, Light_Leaks, Whip_Tear, White_Flash, Flash, Snap_Zoom, Zoom_Transition, Lumin_Flash, Jerky_Camera, ...).
- Paths: the device shell sees files as `~/mnt/...`; after `save()`, replace those prefixes in the project JSON with the real Windows paths (e.g. `~/mnt/Downloads` → `C:/Users/SAMMY/Downloads`), or CapCut shows missing media.
- Use: `df = cc.DraftFolder(<CapCut Drafts folder>)`, `s = df.create_draft(name, w, h, allow_replace=True)`, add tracks, `VideoSegment(path, target_trange, source_timerange=...)`, `seg.add_transition(cc.TransitionType.X)`, `TextSegment(...)`, `s.save()`.
- **Plan:** rebuild `capcut_edit.py` on pyCapCut (same plan.json, transitions/filters/effects by name, no need to make projects by hand). Until then the current tool still works (and its 11 learned transitions).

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
CapCut must be **fully closed** while the tool writes. If CapCut is open it overwrites the edit when it quits. Always ask "Is CapCut closed?" before building; if Sammy says it was open, rebuild after he closes it. Every build backs up the project first into `<project>\_backups\<time>\`.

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
    {"file": "C:/.../clip.mp4", "in": 0.0, "out": 4.0, "sound": 1.0, "zoom": "in", "transition": "flash_zoom"}
  ],
  "transition": "cross_fade",
  "cut_sound": {"file": "C:/.../whoosh.wav", "volume": 0.6, "lead": 0.2},
  "sounds": [{"file": "C:/.../hit.wav", "at": 1.3, "volume": 1.0, "fade_in": 0, "fade_out": 0}],
  "music": [{"file": "C:/.../music.wav", "at": 0, "volume": 0.45, "fade_in": 1.5, "fade_out": 1.5}],
  "captions": [{"text": "Don't move.", "from": 9.0, "to": 11.5}],
  "caption_style": {"size": 7.0, "border": 0.10, "y": -0.78}
}
```
- `sound`: the clip's own (Seedance) volume, 0 = muted, 1 = full. Keep it up (e.g. 0.6–1.0) when characters speak; mute only when voices are replaced.
- `zoom`: "in", "out" or leave out. Slow 6% zoom over the shot.
- `transition` on a clip = the transition after that clip; the top-level `transition` is the default for every cut.
- Captions: Sammy's yellow-orange, thick black border; size 7 was the last setting (12 was too big).

## Teaching new transitions
CapCut can't add a transition by name alone. To learn more: build a practice timeline with many short shots (e.g. 10 shots → 9 cuts), Sammy DRAGS a different transition onto each cut (clicking in the list puts it on the selected/first cut), quits CapCut, then run `python3 capcut_edit.py learn "<project>"`. Each is saved under its CapCut name.

## Known limits (Nov 22 test)
- Sound hits must be timed from close frames, not the 1-per-second sheet (the device click landed off).
- AI-made sound effects are not always convincing; a real sound library (Pixabay etc.) is the plan over time.
- Muting Seedance also kills dialogue: generate voices separately or keep the clip's sound low under the new layers.
- No CapCut store effects/filters yet beyond learned transitions.

## Report
1–3 plain lines: project written, length, clips/cuts/sounds/captions/transitions, backup folder, and "open it in CapCut".