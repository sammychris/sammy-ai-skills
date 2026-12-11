# HANDOFF: Movie Recap lane  (coding)

**Last updated:** 2026-11-17 (evening)
**To continue:** in Claude Code on Sammy's PC, say "continue from HANDOFF-movie-recap.md" (this file is in `C:\Users\SAMMY\Desktop\video tool`, gitignored). Also read `RECAP_GUIDE.md` (full plan.json format and rules). The routine for writing clips is the **movie-recap-director** skill in Sammy's claude.ai account.

## 1. Snapshot
Sammy (@sammychrise, X) is reviving his X account as a **movie account**: short movie clips (from TikTok / YouTube / X) made **his own** with a narrator giving his take (research-backed fact + opinion as a filmmaker). About 6 a day; he deletes the ones that don't go viral before applying for monetization, and mixes in his own AI films.
The **Recap tool** (add-on to his Clip Desk tool) does all the video work on his Windows PC (no AI credits). Claude only reads the sheets and writes plan.json + X captions.
Stack: Python + ffmpeg, faster-whisper "small" (listening), CapCut desktop 9.8 (voice, screen-driven), yt-dlp (downloads), edge-tts (backup only). Git branch `recap/capcut-voice` (nothing pushed).

## 2. Current state (read this first)
The whole chain is automatic and tested end to end:
1. **Collect**: Chrome extension "Movie clip queue" (Add / Download all / red Clear) or share a link to his private Telegram bot from the phone -> `Movie clips\queue.txt`.
2. **Download**: extension "Download all" or `0 Download.bat` (yt-dlp; login-only TikToks use `video tool\tiktok_cookies.txt`, sent by the extension; TikTok only, gitignored).
3. **Listen**: the **helper** (`recap_helper.py`, starts with Windows, window "Recap helper") writes `Sheets\<clip>.txt` + `.jpg` for each new clip.
4. **Claude writes** plan.json (skill routine: research, show lines, captions).
5. **Voice + Build**: helper sees the new plan.json -> 15 s warning box -> `capcut_voice.py` (Narrative Male via ★ Favorites; hands off the PC) -> `recap.py build`. Video lands in `Movie clips\Finished\<name>.mp4`.
6. **Clean up**: `3 Clean up.bat` (Recycle Bin, asks first).

**Speed (measured 2026-11-17, Endgame clip, 4 lines):** plan.json -> finished video in **~5 min** (30 s wait + warning, ~30 s per CapCut line, ~2 min build at 720p, ~4 min at 1080p/1:40).
**Log:** every helper step (and each step's own output) goes to `video tool\helper.log` with times. Read it first when Sammy says something was slow or failed.

Look of a video: glowing yellow word-by-word subtitles in the middle (Sammy's favourite), `"slow": true` (40% speed) on the one big line per clip, `"freeze": true` only when needed, never at the opening; movie sound ducks under the voice and fades around moments.

## 3. Next step
Nothing in progress. Sammy picks clips ("do today's clips" or names one); 18 waiting clips have sheets.
Known small issues / ideas:
- The first helper voice run of the Stannis clip stopped after 20 s for an unknown reason (worked when rerun). Now logged; check `helper.log` if it happens again.
- On bright, fiery frames the yellow subtitle is harder to read (seen in Doctor Strange); offered a thicker dark outline, not done.
- Estimated word timing for subtitles not yet checked by watching closely.
- Remote starts while away from the PC: open question.

## 4. Done — don't redo
- [x] `recap.py`: `prepare` (Listen) and `build` (cut, lines at `at` times, ducking, subtitles, hook, mute/music, slow/freeze moments, CapCut files copied by words via `capcut_voices`, skips clips already in Finished).
- [x] `capcut_voice.py` + `capcut_templates\`: CapCut voice automation (new project, paste lines, ★ Favorites -> Narrative Male with cyan-border check, Generate).
- [x] `recap_helper.py`: watcher + Chrome door on 127.0.0.1:47913 (only chrome-extension origin + X-Recap header; exclusive bind so only one helper runs). **A waiting plan goes before Listening new clips** (2026-11-17 fix: 22 waiting clips had blocked a build for hours). `HF_HUB_OFFLINE=1`: never downloads models (a stuck download had frozen it).
- [x] Builds save with x264 **veryfast** (2026-11-17: medium was ~4 s per video second on this 4-core PC, 10 min builds). `"best_quality": true` in a plan for the slow setting. Word times estimated (instant); `"exact_words": true` listens (~13 s a line).
- [x] `recap_queue.py` (Telegram + queue + download), `chrome-extension\` v1.2, `recap_cleanup.py`.
- [x] Skill **movie-recap-director** in the claude.ai account (old backup copy moved to `C:\Users\SAMMY\Old skill copies`, Dec 11; the live backup is GitHub sammy-ai-skills). All PC skill copies were compared with the account and removed: every skill lives once, in the account.

## 5. Decisions (and why)
- **Voice = CapCut "Narrative Male"**; Microsoft voices are "very robotic" to Sammy. Speed 1.36 on CapCut files (his choice). Never re-pitch.
- **No Curve Studios logo or end card** (other people's clips).
- **Every clip is a story or a take**, research-backed (sourced fact + opinion); X-sourced clips get heavier narration. Show Sammy the lines.
- **Slow motion for the big line, freeze rarely**: Sammy prefers the video to keep moving.
- **Builds must be fast** (he rejected 6+ min).
- **Not rigid about X's rules**: his call; he deletes non-viral posts before monetization.
- **Sammy picks clips; Claude never browses TikTok.**
- **Skills: Claude uploads to the account itself** (built-in browser, signed in: Customize > Skills > + Add > Upload skill, file set on the input with javascript, "Upload and replace"). Never ask Sammy to upload; never keep local copies.
- **Recycle Bin only**, never permanent deletes. Telegram token and TikTok cookies never committed.

## 6. Tried and didn't work
- Build from a cloud chat through the device link: cut off, broken file. Run on Windows.
- faster-whisper "base.en" download hung; only "small" is on the PC.
- Listening for exact word times on every line: ~31 s a line (model reloaded), made builds 7-10 min.
- CapCut: clicking voices by picture landed on wrong voices; Ctrl+A+Delete deleted the text clip.
- **Gotcha:** editing plan.json while the helper runs starts a helper build. Don't also run `recap.py build` by hand at the same time: two builds fight for the CPU and a `_2` duplicate is made.

## 7. Files
| Path | What |
|---|---|
| `video tool\recap.py`, `recap.bat`, `recap-settings.json` | the Recap tool |
| `video tool\capcut_voice.py`, `capcut_templates\` | CapCut voice automation (uses `Curve Studios\Tools\CapCut Desktop\fill_capcut.py`) |
| `video tool\recap_helper.py`, `helper.log` | the helper and its log |
| `video tool\recap_queue.py`, `chrome-extension\`, `telegram.json`, `tiktok_cookies.txt` | queue (last two private, gitignored) |
| `video tool\recap_cleanup.py` | Clean up |
| `Movie clips\0 Download`, `2 Voice + Build`, `3 Clean up`; `More\1 Listen`, `2 Build`, `Start helper`, `Set up Telegram` | Sammy's buttons |
| `%APPDATA%\...\Startup\Recap helper.bat` | starts the helper with Windows |

## 8. How to run and test
- Check the helper: `tail video tool\helper.log`. Restart: close the "Recap helper" window, double-click `Movie clips\More\Start helper`.
- By hand: `.venv\Scripts\python.exe recap.py build "<Movie clips>\plan.json"` (only when the helper isn't about to build the same plan). `recap.bat` is not on PATH from Git Bash.
- plan.json: see `RECAP_GUIDE.md` and the skill. Line files numbered on across the whole plan (line21.wav next).

## 9. Open questions
- Remote starts while away from the PC ("so that I can once in a while just go").

## 10. Session log (append only, newest at bottom)
- **2026-11-14:** Decided the narrated-recap lane; researched X's rules; built the Recap tool; voice tests.
- **2026-11-15:** Narrative Male chosen; speed, clearer sound, ready-made voice files; logo/end card removed.
- **2026-11-16:** Movie clips folder + buttons; Listen tested; first real video (Guardians 2) approved.
- **2026-11-17:** CapCut voice automation; helper; queue (Chrome + Telegram + TikTok login); Clean up; skills unified in the account; research step; slow/freeze moments; glowing middle subtitles; fast word timing. Evening: found builds waited for Listen on 22 clips and the medium encoder took ~10 min; fixed (plan first, no model downloads, veryfast, helper.log). Made Doctor Strange, Stannis meets Mance, Endgame - I am Iron Man (~5 min end to end).
