# HANDOFF: Repost Tool  (coding)

**Last updated:** 2026-10-13 (session 3)
**To continue:** in Claude Code, open `Desktop\video tool` and say "continue from HANDOFF-repost-tool.md".
Related: HANDOFF-noir-meme-series.md (the video series this tool serves).

## 1. Snapshot
A small desktop tool on the user's **Windows PC** that turns a finished AI clip into a ready-to-post social video: vertical reframe, hook text, credit line, big auto-captions, optional background music. It runs fully offline with **no Claude and no credits**. Stack: Python (3.14 on this PC), FFmpeg, faster-whisper (local speech-to-text), Gradio GUI. The user works in VS Code with the Claude Code extension and uses **voice dictation**, so the GUI must need little typing.
Project folder: `C:\Users\SAMMY\Desktop\video tool`, pushed to https://github.com/sammychris/repost-tool (branch `main`).

## 2. Current state (read this first)
Working on this PC: CLI engine (`render.py`), captions (`captions.py`), GUI (`app.py`, Gradio), `run.bat`. Layout matches the reference stills for standoff and who's-on-first. First real GUI export by the user (the-usual-suspects-subtitled) rendered fine (50s clip, 2m43s); showing the result failed on a Gradio allowed_paths error, now fixed. Framing preview added (session 3, later): source still with gold crop box (drag or Left/right slider), live result preview (Pillow) with guides, scrub bar, size icons 9:16/4:5/1:1/16:9 (all export), zoom 1 (Fit width)–1.5, emoji warning. Not built: presets.
Blocking: nothing.

## 3. Next step
**Immediate next action:** first Clip Desk job from Claude Desktop (edit-director skill): "add Slow Smoky to this clip, original", then "stack it, meme, with these lines". See CLIPDESK_PLAN.md section 6.
Then:
1. User checks the framing preview: drag on the source still has NOT been tested in a real browser (headless only); the Left/right slider is the fallback.
2. Presets (save/load JSON).
3. Speed: export takes ~4 min for a 47s clip (`-preset slow`). Consider `medium` if that's too slow.

## 4. Done — don't redo
- [x] Layout and FFmpeg filter chain proven manually (chat session 2026-10-13). Reference outputs: spaghetti_vertical.mp4, standoff_vertical.mp4, whos_on_first_vertical.mp4.
- [x] Fonts: `fonts/InterDisplay-{Black,ExtraBold,Medium}.ttf` + `LICENSE.txt` from Inter-4.1.zip (2026-10-13).
- [x] `captions.py`: faster-whisper words → lines (≤32 chars, ≤2.5s, split at punctuation and pauses >0.6s, ends clamped) → editable `.captions.txt` (`1.20-2.85 | text`). Self-check: `python captions.py` prints "captions ok".
- [x] `app.py`: Gradio page (video + music drop, hook/credit, Transcribe → editable caption box, Preview frame, Export, Open output folder). Exports go to `%USERPROFILE%\Videos\Repost Tool\<name>_vertical.mp4`. Launches and serves at http://127.0.0.1:7860.
- [x] `run.bat` (creates `.venv` and installs `requirements.txt` on first run) + `requirements.txt` (faster-whisper, gradio).
- [x] Tests 2026-10-13: standoff preview still matches `standoff_vertical.mp4`; who's-on-first with Whisper captions matches `whos_on_first_vertical.mp4`; full export with Sneaky Comic music (duck, blur bg) = 1080×1920 H.264 High + AAC, 46.9s, −14.4 LUFS.
- [x] `render.py`: CLI engine for 9:16 — landscape crop (16:10, width = source/zoom, burned-subs band 2.5–86%) or portrait fit, hook/credit/captions via ASS, black or blur background, music duck/replace with start, fades, loop; `--preview SEC` renders one PNG.

## 5. Decisions (and why)
- **Local tool, not a full editor or Claude plugin:** FFmpeg editing is free; only Claude's frame-checking cost credits. A Claude tool would still use credits every run.
- **Captions come from the audio (Whisper), not OCR:** OCR of burned subtitles was noisy and slow in testing.
- **Captions must be editable before export:** Whisper can mishear names. CLI: `--captions auto` writes `<name>_vertical.captions.txt`; edit it, re-run with `--captions <that file>`.
- **GUI over CLI:** the user dictates and doesn't want to type commands. Keep a CLI too, for testing.
- **Fonts bundled in a `fonts/` folder**, passed to FFmpeg with `ass=tmp/<id>.ass:fontsdir=fonts` (relative; FFmpeg runs with the tool folder as working folder because `C:` breaks filter syntax).
- **Answers to the open questions (2026-10-13):** GUI = Gradio (browser page). Music = MP3. Dreamina CAN export clips without burned-in subtitles, so the "burned-in subtitles" switch defaults to **OFF**. Code goes in its own new public GitHub repo `sammychris/repost-tool`, not the Circles repo.
- **Build on the user's own PC, not in a cloud session (2026-10-13):** the cloud container can't reach Hugging Face or rsms.me.
- **Landscape crop is always 16:10 into a 1080×675 box at y=565** (2026-10-13, session 3): one rule instead of per-source numbers. Zoom 1.35 on 1708×960 gives 1264×790 at y=24 (proven recipe: 1280×800 at y=25).
- **Whisper audio is decoded with FFmpeg, not PyAV** (2026-10-13): the PyAV that pip installs with Python 3.14 fails in faster-whisper (`TypeError: open() got an unexpected keyword argument 'metadata_errors'`).
- **GUI output folder = `Videos\Repost Tool`** (2026-10-13): Gradio uploads land in temp, so "next to the input" is impossible from the GUI. Not confirmed by the user yet.
- **Portrait hook band:** `drawbox` black@0.55, y=200–540, only when a hook is set.
- **Draft design ideas from the cloud session (not yet confirmed by the user):**
  - Output folder for the GUI: a fixed folder (e.g. `Videos\Repost Tool`) with an "Open folder" button, since Gradio copies uploads to temp. CLI saves next to the input.
  - Landscape clip into a 16:9 frame: "keep framing" (fit) mode.

- **Layouts per size live in `render.SIZES`** (2026-10-13): 9:16 = proven numbers; 4:5 hook 190/credit 320/box 360/captions 1060; 1:1 text ×0.75, hook 95/credit 185/box 212/captions 900; 16:9 = fit mode (whole frame, hook on dark band, captions at 860). Portrait clips are always fit mode. Not checked by the user yet.
- **One `render.geometry()` feeds both export and live preview** so they can't disagree. Zoom 1 = "Fit width": the video box gets shorter rather than cropping sides. `pan` −1..1 moves the crop.
- **Live preview drawn with Pillow, not FFmpeg** (instant). Matches the FFmpeg render in all 4 sizes (side-by-side check). Wrap mimics libass (balanced, lower line wider). "Exact preview" button still renders with FFmpeg.
- **Guides:** blue shade top 150 / bottom 350 / right 120 px (scaled by H/1920), centre lines, red band = source 86–94% height, drawn on the result only where the crop actually includes it.

## 6. Tried and didn't work
- Tesseract OCR on burned subtitles: noisy on busy backgrounds.
- Padding cue times by ±0.05s caused overlapping cues, and libass stacked them (a line jumped lower). **Clamp each cue's end to just before the next start.**

## 7. Spec
Unchanged from session 2; see `HANDOFF-repost-tool-archive.md` if needed. Key numbers live in `render.py` (constants at the top and `write_ass`).

## 8. How to run and test
GUI: double-click `run.bat` (opens the browser page).
```
cd "C:\Users\SAMMY\Desktop\video tool"
.venv\Scripts\python captions.py
.venv\Scripts\python render.py "C:\Users\SAMMY\Downloads\the-standoff-final.mp4" --burned-subs --hook1 "..." --hook2 "..." --credit "Inspired by Pulp Fiction (1994)" --captions auto --music "C:\Users\SAMMY\Downloads\Noir - Slow Smoky.mp3"
.venv\Scripts\python render.py <clip> --preview 3      # one still: <name>_preview.png
```
Test files (all in `C:\Users\SAMMY\Downloads`): `who-is-on-first-subtitled.mp4`, `the-standoff-final.mp4`, `Noir - Slow Smoky.mp3`, `Noir - Sneaky Comic music only.mp3`. References: `standoff_vertical.mp4`, `whos_on_first_vertical.mp4`. The spaghetti clip was not found.
Expected: 1080×1920 H.264 + AAC; hook/credit/caption positions match the references; no burned subtitles visible; captions don't overlap; music audible in pauses but under dialogue.

## 9. Open questions
- GUI output folder `Videos\Repost Tool`: OK with the user?
- Where is the spaghetti clip (1024×576)?

## 10. Session log (append only, newest at bottom)
- **2026-10-13:** Spec written from the manual chat session. Nothing built yet.
- **2026-10-13 (session 2, cloud):** Open questions answered (Gradio, MP3, Dreamina can export clean, own public repo `repost-tool`). Repo creation failed (403, no permission). Draft not kept. "Ponytail skill" in the request was probably a dictation slip for the project-handoff skill. TODO: confirm.
- **2026-10-13 (session 3, local PC):** Built in `Desktop\video tool`. Installed FFmpeg (winget Gyan.FFmpeg 9.0.2), venv with faster-whisper + gradio, fonts. Wrote `captions.py` (self-check passes), `render.py`, `app.py`, `run.bat`, `requirements.txt`. Tests in section 4. Whisper `small` model downloaded; transcribing 47s took ~45s. Export ~4 min per 47s clip.
- **2026-10-13 (session 3, later):** GUI fix: `launch(allowed_paths=[OUT_DIR])` (Gradio's InvalidPathError when showing the export). Export with captions on and an empty box now transcribes automatically instead of erroring.
- **2026-10-13 (session 3, later):** Framing preview: `render.py` rewritten around `geometry()` + `SIZES` (+ `--size`, `--pan`, zoom default 1.35 box / 1 fit); `app.py` live source/result previews, scrub, drag JS, size icons (CSS), zoom labels, emoji warning; `captions.parse()` added. Output names: `_vertical`, `_4x5`, `_1x1`, `_16x9`.
- **2026-10-13 (session 3, Clip Desk):** Did CLIPDESK_PLAN.md Part A. New: `clipdesk.py` + `clipdesk.bat` (probe, subs-detect, coldopen-suggest, preview, run, presets, inspect, render-edl, check-seams), `presets.json`, `style-notes.md`, `TOOL_GUIDE.md` v1.0.0, `story/` from clipdesk-story-pack.zip (Windows font path, utf-8-sig, `--native-size`). `render.geometry()` got `stack=` (plain reframes use fit mode). All commands tested on standoff / who's-on-first / usual-suspects copies in a scratch folder: music job picture bit-identical (md5), matching clips joined by direct copy, Stack from cues.json, fade merge with image, auto cold open, 9:16 reframe, mix, copy-quality refusal, script timing within ~0.3s. subs-detect counts only bright pixels with a dark outline (a white cake gave false cues before). PowerShell 5.1 writes JSON with a BOM: all reads use utf-8-sig.
- **2026-10-13 (session 4):** README (Windows setup) + .gitignore; git init, first commit, pushed to github.com/sammychris/repost-tool. Kept out of git: HANDOFF files, CLIPDESK_PLAN.md, story-pack zip, .venv, tmp, media files. After a code change: commit + push.
- **2026-10-13 (session 4, later):** CLIPDESK_PLAN Part A steps 7–9 (plan copied in from Downloads). `report.py` writes `<name>_report.txt` (LENGTH/SYNC/FROZEN/BLACK/LOUDNESS/STREAMS/SIZE) for `run` and `render-edl`; freeze/black/sync compared against the sources, freeze/black only inside the video box for Stack/9:16. Report caught a real bug: lossless `.mkv` intermediates dropped the last frame in the overlay pass → now `.mov`. `clipdesk pack` → `clipdesk-pack.zip` (23 files, 0.7 MB). Linux: tested in Docker `python:3.12-slim` (probe, music, Stack, render-edl, pack all PASS; Whisper missing → clear error). WSL Ubuntu has no ffmpeg and needs a sudo password. TOOL_GUIDE 1.1.0. Note: the `meme` preset turns on Whisper subtitles.
- **2026-10-17 (session 5):** Fixed the tool problems from the Claude Desktop "45 minutes" report (Bloody Doors job). (2) render.py nested f-string needed Python 3.12: rewritten; all 8 .py files compile on Python 3.10.21 (uv). (3) Cloud install was `pip install -r requirements.txt`, which pulls Gradio; now the pack says `pip install numpy Pillow faster-whisper`. (4) `render.remove_quietly()`: temp cleanup never crashes. (5) Joins follow picture length: `info()["vduration"]`; direct join writes `outpoint` when sound > picture; assemble uses picture length (no held frame); report LENGTH checks picture. Tested with synthetic clips (sound 5.06 vs picture 5.00, flash+beep at part 2): old join put part 2 at 5.08 s, now 5.02 s direct / 5.00 s re-encode, flash and beep together. (8) New subtitle style `sammy` (#FFE54C = &H004CE5FF, outline 4.5, size 64 at 1080p, lowercase, bottom centre) + preset "sammy subs"; matched against Sea Bass final. style-notes.md corrected (the old "house style" line was wrong). TOOL_GUIDE 1.2.0. Not tool issues: (1) remote link is a 2-core Linux box with a 3-minute cap; (6) 30 MB transfer limit; (7) scene folders.
