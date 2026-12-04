# HANDOFF: CapCut Helper  (coding)

**Last updated:** 2026-11-06
**To continue:** upload this file to a new chat and say "continue from my handoff."

## 1. Snapshot
A one-click helper for the **CapCut desktop app on Sammy's Windows PC**. For each clip it fills in the Seedance prompt, uploads all reference images and audio in order, and sets the exact clip length. Then it stops, and Sammy presses Generate. It uses no Claude credits per clip.

## 2. Current state (read this first)
**Built and working:** `Curve Studios/Tools/CapCut Desktop/Fill CapCut.bat`, listed in `Tools/TOOLS.md` section 2.
- Tested 2026-11-06 on pack WRONGWHERE S05B: the prompt was pasted, 8 pictures went in **in the right order**, and settings came out as 30s · 480p · 21:9 · x1. Generate was not pressed.
- The length slider was tested exactly at 17 s, 18 s and 30 s.
- Audio fixed and tested on EP17C (see session log): voices go through "Upload from device" with the pictures.
- **Not tested yet:** video references (.mp4), starting from a tab other than Omni reference, and Sammy running it himself from the .bat.
- EP17C (6 pictures + 2 voices) is filled in CapCut's box now, ready for Sammy to check and Generate.

## 3. Next step
Sammy runs `Fill CapCut.bat` on his next real clip (CapCut open on a project, generator box empty). Then check its audio upload on a pack that has a .wav.

## 4. Done — don't redo
- [x] Chose CapCut desktop over Web (custom lengths).
- [x] Install check: CapCut 9.7.0.4153 (auto-updates) = Qt6/QML + CEF (Chrome 121) + Lynx.
- [x] Windows accessibility: blind (only outer windows, even with `QT_ACCESSIBILITY=1`).
- [x] DevTools: `--remote-debugging-port=9333` works, but the generator is **not** a web page, so it's no use here. (Playwright connectOverCDP fails on CapCut's Chrome; a raw websocket works.)
- [x] Built the screen-reading helper, which reuses Run Scene's pack rules.

## 5. Decisions (and why)
- **CapCut desktop, not Web:** Web stops at 15 s; desktop's slider goes 0–30 s in 1 s steps.
- **Screen-reading helper (Sammy chose it):** no sturdier route exists. It finds landmarks by picture (opencv template match), not by fixed spots, so a moved window or a scrolled panel is fine.
- **Generator mode = Omni reference:** up to 30 images, 10 videos, 10 audio.
- **Never presses Generate.** It sets 1 generation every time, so it never runs x2–x4 by accident.
- **Settings per SERIES (Sammy, 2026-11-06):** `WRONGWHERE/movie.json` → `"generation": {"resolution": "720p"}`. compile.py now merges it into every ready/settings.json (scene wins). fill_capcut.py also reads it directly, so older packs get it. It asks only if neither the series nor the scene names a setting. Rejected: a 480p default borrowed from Run Scene, a hard-coded 720p, and asking every clip.
- **Shortcut (built and tested):** desktop shortcut "Fill CapCut" (`C:\Users\SAMMY\Desktop\Fill CapCut.lnk`) with **Ctrl+Alt+F** → `Fill CapCut.bat`. Its icon points at CapCut 9.7's exe, so it may go blank after an update (cosmetic only).
- Python (opencv, Pillow, ctypes), nothing installed.

## 6. Tried and didn't work
- Arrow keys on the duration slider do nothing; dragging works (verified by reading the handle position back).
- Esc doesn't close the Settings menu; clicking the Settings row again does.
- Closing CapCut: closing the editor goes to Home, and Home hides to the tray. Ending the process was needed for a restart.

## 7. Files changed
- New `Tools/CapCut Desktop/fill_capcut.py`, `Fill CapCut.bat`, `templates/` (ai_video, omni_tab, plus, placeholder, settings, duration .png).
- `Tools/TOOLS.md`: CapCut Desktop line in section 2.
- Each run writes `capcut_check.png` into the pack's ready folder.

## 8. How to run and test
- Sammy: open CapCut on a project, then double-click `Fill CapCut.bat` (or drag a scene folder onto it). Keep hands off the mouse about a minute.
- Claude test: `printf '\n\n' | python fill_capcut.py "<...>/Scenes/<ID>/ready"` from the tool folder, then look at `capcut_check.png`.
- **After a CapCut update breaks it:** take a full-res screenshot (3200x1800, 200% scaling), re-cut the 6 templates, re-check `OFFSETS` (measured from each template's top-left) in fill_capcut.py.

## 9. Open questions
- Should it prepare a whole scene's clips in a row? (Probably not: CapCut has one generator box.)
- Should it pick the model when settings.json names one other than Dreamina Seedance 2.5? (It only reports the model now.)

## 10. Session log (append only, newest at bottom)
- **2026-11-06:** Idea discussed. Desktop app chosen for custom lengths.
- **2026-11-06 (later):** Sammy found that audio didn't work. Cause: CapCut's "Add audio" opens its **own sound library** (Recordings/Sound effects/Music), not a file window, so the helper stopped. Fix: all files, audio included, go through "Upload from device" in one go (its file filter includes wav/mp3/m4a/aac/flac). Unnumbered audio is now picked up when there's no attachments.json. EP17C pack reads right (6 png + Sammy.wav + Grandfather.wav, 18 s, 16:9). **Tested (Sammy OK'd clearing his EP17C fill, which had 6 pictures + only 1 voice):** cleared the prompt (Ctrl+A, Delete) and the 7 items (hover a tile, then its ✕ at tile top-left +85,+24; the middle of a tile is a pencil = edit). The fixed helper refilled EP17C: 6 pictures in order, then **2 audio tiles** (00:03 each), 18s · 480p · 16:9 · x1, Generate untouched. Can't see the voices' names on the tiles; they go in typed order (Sammy.wav, then Grandfather.wav).
- **2026-11-06 (tags):** Sammy asked to learn CapCut's own naming. Found: after upload, CapCut's @ list names files **Image 1…N, then Audio 1…M** (upload order). Our typed `@Image1` / `Sammy.wav` stay plain text. A real tag = type "@" (list opens, nothing highlighted; keep the mouse away), press Down N times (Nth press = item N), Enter. Backspace removes a whole tag. Typing a name after @ doesn't filter (space picks the highlighted item). Helper now uploads FIRST, then types the prompt piece by piece, turning `@ImageN` / `@AudioN` / voice file names into tags (prompt.txt unchanged). Long prompts leave the box in its big view, covering Settings: added `templates/collapse.png` and the helper clicks it before settings. Tested on EP17C: 6 image tags with the right thumbnails, Audio 1 = Sammy.wav and Audio 2 = Grandfather.wav, 18s·720p·16:9·x1. Videos in the @ list order (assumed images, videos, audio) are not seen yet.
- **2026-11-06 (PC session):** Sammy chose "fill the generator". Checks: accessibility blind, DevTools works but the generator isn't a web page. Sammy chose screen-reading. Built `Tools/CapCut Desktop`. Tested on S05B: order, prompt, 30s/480p/21:9/x1 all right, and 17/18/30 s exact. Audio and video upload not tested yet.
