# HANDOFF: Bloody Doors, Noir Memes  (creative)

**Last updated:** 2026-10-17
**To continue:** open Claude Code on the PC with the Curve Studios folder and say "continue from HANDOFF-bloody-doors.md".

## 1. Snapshot
Noir Memes scene copied from The Italian Job (1969): "You were only supposed to blow the bloody doors off." Two Seedance clips (Flova renders from 2026-10-09), black-and-white noir look. To be posted on X tonight or next.
Folder: `Desktop\Curve Studios\Noir Memes\Scenes\Bloody Doors\videos`

## 2. Current state (read this first)
- The merge is done. Only the captions in the final need redoing.
- The current `Bloody Doors - final 1080p subtitled.mp4` has the WRONG caption style (thin, small yellow, copied from Sea Bass). Replace it.
- Music: Sammy adds the sound himself in CapCut afterwards. No music in our files.

## 3. Next step
**Immediate next action:** with Clip Desk (run on the PC in Claude Code, `clipdesk.bat run job.json`), remake the final from part 1 + part 2 with Sammy's caption style: **bold yellow-orange text, thick black border** (the style on his posted memes). Ask him first if "keep the captions simple" means fewer words. Tell him how long it will take before starting.
Then:
1. Replace the old final (tell Sammy before deleting it).
2. Write a short X caption (hook) with x-post-writer, if he wants one.

## 4. Done — don't redo
- [x] Clips placed: `Bloody Doors - part 1.mp4` (setup, 28.06 s) and `Bloody Doors - part 2.mp4` (explosion, 21.06 s). Both 1918x1080, 30 fps, so no upscale is needed.
- [x] `Bloody Doors - clean 1080p.mp4`: both parts joined, no captions, 49.06 s. This is the backup.
- [x] Words spoken (checked with Whisper):
  - 0.00–1.55 "Practice run."
  - 2.20–2.95 "Just the doors."
  - 3.35–4.10 "Just the doors."
  - 42.70–45.30 "You're only supposed to blow the bloody doors off." (heard as "You're", although the movie line is "You were")

## 5. Decisions (and why)
- **New scene folder "Bloody Doors":** no folder or story-list entry existed for this scene.
- **Cut part 1 at exactly 28.0 s before joining:** part 1's sound runs 0.06 s longer than its picture, so a direct join put part 2's sound out of sync.
- **Video editing happens in Claude Code on the PC from now on:** the cloud chat's link to the PC is too slow (3-minute limit per command, 2 cores, 30 MB send limit).

## 6. Tried and didn't work
- Running Clip Desk through the cloud chat's link to the PC: old Python 3.10 there (Clip Desk needs 3.12, `render.py` line 98), no Whisper, deletes blocked, and the encode was killed at 3 minutes. Cost about 45 minutes.
- Captions in the thin Sea Bass/house style: Sammy rejected them.

## 7. Formats, templates and prompts
- Caption style: bold yellow-orange, thick black border, bottom centre.
- Suggested Clip Desk fixes (do them in Sammy's VS Code session):
  - add a "sammy subs" preset in that style and fix `style-notes.md`
  - auto-trim sound to the picture length before a direct join
  - ignore temp-file cleanup errors

## 8. Idea bank
None yet.

## 9. Clips and assets
| # | Title / moment | Source | Format | Status | File |
|---|---|---|---|---|---|
| 1 | Setup: dynamite on the van, "practice run" | Flova 2026-10-09 11:33 | 1918x1080 30fps | done | Bloody Doors - part 1.mp4 |
| 2 | Explosion + punchline | Flova 2026-10-09 12:04 | 1918x1080 30fps | done | Bloody Doors - part 2.mp4 |
| - | Joined, no captions | merge | 1080p | done | Bloody Doors - clean 1080p.mp4 |
| - | Final with captions | merge + captions | 1080p | REDO captions | Bloody Doors - final 1080p subtitled.mp4 |

## 10. Results
None yet.

## 11. Open questions
- "Keep the captions simple": fewer words, or the same lines in a plainer form? (ask Sammy)

## 12. Session log (append only, newest at bottom)
- **2026-10-17:** Found the scene (Italian Job), made the Bloody Doors folder, joined the parts, transcribed the lines. The final's captions came out in the wrong style. Decided video work moves to Claude Code on the PC.
