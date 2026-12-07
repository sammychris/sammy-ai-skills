# HANDOFF: WRONGWHERE + Meme Noir — publishing plan & end card  (creative)

**Last updated:** 2026-10-21
**To continue:** upload this file to a new chat and say "continue from my handoff."

## 1. Snapshot
Sammy's AI movie series. Goal: finish and publish all 120 WRONGWHERE episodes as a story library, not chase X engagement.
- **WRONGWHERE:** serialized story; the main character falls through dimensions ("wrong place, wrong time"). Episodes are 38s to 3 min, each ending on a cliffhanger. Episodes 1–6 are done (one complete story, 6–7 min total) and end with the glowing egg: his brother asks "What's in your pocket?"
- **Meme Noir:** standalone funny B&W noir moments, 45s–1min, with two bad-guy men, based on classic movie scenes.
- Production: about 6 episodes in 3–5 hours; generating at 720p now (480p + CapCut AI enhancer looked "plastic").

## 2. Current state (read this first)
- The publishing plan is decided (section 5).
- The end card is at **v5**, which is the current best version. Sammy hasn't reviewed v5 yet.
- None of the series has been posted to YouTube, TikTok or Instagram yet.

## 3. Next step
**Immediate next action:** Sammy watches the v5 EP02 end card (landscape + vertical) on his phone with sound and gives feedback.
Then:
1. Apply his feedback to `wrongwhere_endcard.py`.
2. Give the `fast_endings/` files + `HOW_TO_ADD_ENDINGS.md` to the editing-studio Claude; Sammy picks which clips get an ending.
3. Set up the YouTube channel and playlists, then launch Episodes 1–6 as Shorts, then the Chapter 1 compilation.

## 4. Done — don't redo
- [x] Publishing plan decided (section 5).
- [x] End card v1 (plain glitch text): rejected as too plain.
- [x] End card v2 (chrome text + HUD frame + glow): rejected as "not this."
- [x] End card v3 (standalone paper collage + turquoise portal on warm dark paper): liked the direction.
- [x] Compared Sammy's own EP02_endcard (A) and EP02_endcard_B (B). B is the better of the two (two-beat "WRONG… WHERE", B&W freeze).
- [x] Combined v4 (B&W freeze + portal + paper letters on the EP02 last frame), then a self-critique of all versions.
- [x] **v5 built** on the EP02 last frame: `WRONGWHERE_EP02_endcard_landscape.mp4` (1470×630, 60fps, 2.52s) and `WRONGWHERE_EP02_endcard_vertical.mp4` (1080×1920 stacked).

## 5. Decisions (and why)
- **YouTube is the home/library.** Every episode as a Short, plus long 16:9 chapter compilations. One playlist per series (WRONGWHERE, Meme Noir, "Shorts & Experiments").
- **TikTok and Instagram:** the same Shorts, posted the same day with the same title. TikTok uses playlists. On Instagram, pin the first episode of the current chapter and put the YouTube link in the bio.
- **X is the "workshop":** behind-the-scenes, learnings and episode posts, with the YouTube link in the first reply. X is no longer the platform to win.
- **Naming:** each episode is "WRONGWHERE – Episode X", numbered continuously. A group of episodes forming one story is a **Chapter**, with a name (e.g. "Chapter 1: Lost Between Dimensions", "Chapter 2: The Glowing Egg"). Not "season" or "scene."
- **Compilations by story arc,** not a fixed count. Chapter 1 = Episodes 1–6. Skip a compilation for very short chapters.
- **Launch order:** set up accounts, post the series first (Episodes 1–6, then Chapter 1), and only after that add good old clips to "Shorts & Experiments" (about 1 for every 3–4 series posts). Rough or 480p old clips go only to X.
- **Schedule:** WRONGWHERE starting at ~4 per week, keeping a 10–20 episode buffer, moving to daily if the buffer grows. Meme Noir daily.
- ~~Corner name tag on every video~~ (changed 2026-10-21: the end card + titles + playlists already brand it; focus on the story). **No corner logo for now.** Add a small faint one only if clips start getting reposted by other accounts. If added: top-left on vertical videos (bottom corners get covered by app buttons/captions); bottom-left on 16:9 compilations.
- **Captions on everything** (big, white with a dark outline).
- **End card on every episode;** on compilations, only one at the very end (with a title card at the start).
- **End card style (v5):** freeze the last frame and turn it to neutral B&W with the face kept bright; a slanted turquoise painted portal opens; white cut-paper letters (straight scissor cuts) jump out in **two beats**: "WRONG", then "WHERE" on the big hit. The N lands **backwards (И)** and card-flips right. A taped strip shows "EPISODE 02". Paper scraps fly out.
- ~~Tagline "WRONG PLACE · WRONG TIME"~~ (changed 2026-10-20: it said "wrong" three times and was too small) → replaced with "EPISODE XX".
- ~~Letters upside-down N~~ (changed 2026-10-20: an upside-down N looks identical to N, so it was invisible) → backwards N (И).
- **All letters white paper** (Sammy's choice).
- ~~Fade to black at 2.32–2.52s~~ (changed 2026-10-20: Sammy said the fade hides the name and episode info) → **no fade**, it ends cut on the full card with a ~1s readable hold. Length is now 2.85s.
- **End card is a tool in Sammy's editing studio** (2026-10-21): the studio Claude runs it with merge, only on the clip Sammy chooses. No transparent overlay: the freeze/B&W needs the real last frame.
- **End card is flexible per episode:** built from each video's own last frame, with the face position and text height set per episode.

## 6. Tried and didn't work
- 480p generation + CapCut AI enhancer: "plastic" faces.
- Chasing X reach with high-volume posting: didn't change results or how it felt.
- End card v1/v2 (digital glitch / chrome): too plain or the wrong vibe.
- v3/v4 problems found in self-critique: sandy letter edges, letters looked printed rather than pasted, fizzy portal edge, spins too fast with no motion blur, teal light staining the character, muddy dark sepia B&W, portal always dead centre, 30fps vs Sammy's 60fps clips.
- Sammy's A version: oversized slam crops to "RONGWHE", meaningless diagonal slash, muddy blurred colour frame, ~2s static hold. B: grey full-screen flash too heavy, ~2s static hold. Both use a plain Inter-style font.

## 7. Formats, templates and prompts
**End card tool:** `wrongwhere_endcard.py` (Python: numpy, opencv-python, scipy, Pillow + ffmpeg/ffprobe). It goes into Sammy's editing studio; the studio's Claude runs it **only on the clip Sammy picks**. Full usage notes are at the top of the script.
```
python wrongwhere_endcard.py --video EP03.mp4 --episode 03 --sound wrongwhere_sting.wav --merge --outdir OUT     # finished episode with the ending attached
python wrongwhere_endcard.py --video EP03.mp4 --episode 03 --outdir OUT             # ending clip only
python wrongwhere_endcard.py --video EP03.mp4 --episode 03 --layout stack --outdir OUT   # 1080x1920 stacked ending from a landscape clip
#   --face auto (default) or x,y fractions; --text-y F to move the title; --preview DIR for check frames
```
It grabs the clip's exact last frame and matches its size + fps (landscape or vertical). Auto face detection uses OpenCV's bundled face model (missing in the cloud workspace, normally present on Windows pip installs); it falls back to 0.5,0.25. On Windows, set the TITLE_FONT/TAG_FONT paths in the script.
Timeline (2.85s): 0–0.25s freeze to B&W; 0.12s slit opens; WRONG out from 0.42s (lands ~1.10s, medium hit); WHERE burst lands ~1.61s; portal closes + big hit 1.63s; N card-flip; EPISODE strip slaps ~1.79s; holds on the full card until 2.85s (no fade, hard end).
Fonts: letters = Inter Display Black polygonized into straight scissor cuts; label = Liberation Mono Bold. Sammy can send a .ttf if he wants a different font (fonts can't be downloaded in this workspace).
Colours: turquoise portal (0, 0.70, 0.80) with a white rim; warm dark paper background (0.15, 0.128, 0.112) for vertical.
**Sound (v6):** `wrongwhere_sting.wav` = sound A from Sammy's `just_testing_sounds.wav` (25.65–30.0s, 4.35s: swell peaking ~0.6s, dip, big hit ~1.1–1.35s, long ring). Chosen over sound B (3.95s steady roar, no clear landing moment). With a build-up sound the animation re-times itself: WRONG lands on the first swell, WHERE flies in during the dip, portal slam + N flip on the hit; portal glow pulses with the sound's loudness; shockwave ripple + scrap burst on the slam. Card ~2.95s. Earlier: ~~built-in synth only~~ (2026-10-22: Sammy said it's "too small", wants it full like the Meme Noir sting) → use `--sound FILE` with a real recording. A build-up sound (whoosh → boom) has its sharpest loudness jump aligned to the portal slam (HIT2); a sound that's loud from the start begins at the freeze. `--max-dur` default 4.0s. Fallback: synthesized in code (freeze drop, slit zing, portal whoosh + hum, paper taps, thwack, burst whoosh, closing suck, bass hit with an off-key ring, card flicks, strip slap). Claude can't listen to it, so Sammy judges by ear.
**Meme Noir end card:** `memenoir_endcard.py`, same studio rules (only on the clip Sammy picks). Plain dark noir screen with film grain/flicker; "Meme Noir" in a chancery script (TeX Gyre Chorus, Windows fallback Monotype Corsiva / Gabriola / Segoe Script) appears by a slanted soft reveal + focus pull (not pen-writing), then an underline flourish. ~~Jazz sting synthesized in code~~ (2026-10-21: Sammy said it sounds awful) → use a **real recorded sting** with `--sound sting.mp3` (first hit auto-synced to the reveal; card lasts 3.4–6s to let it ring). Old synth: brushes + swung ride, walking bass A2–B2–C#3 → D2, Dm9 electric-piano chord at 0.9s, vibraphone ding on the underline. 3.4s, no fade.
```
python memenoir_endcard.py --video CLIP.mp4 --sound meme_noir_sting.wav --merge --outdir OUT     # or --size 1920x1080 --fps 60 for card only
```
**Captions on X:** hook line, then "Inspired by [movie] ([year])", then "Made with [AI tool]" (from the earlier X workflow).

**FAST PIPELINE (2026-10-22, preferred for the studio, no Python):** folder `fast_endings/`. See `HOW_TO_ADD_ENDINGS.md` for the exact ffmpeg commands.
- `WRONGWHERE_overlay_1470x630.mov`, `_1080x1920.mov`, `_1920x1080.mov`: transparent ProRes 4444 overlays (portal, cut-paper letters + shadows, scraps, glow, glowing shockwave ring) with `wrongwhere_sting.wav` inside, 2.95s @60fps. Title row at 0.66H (landscape) / 0.68H (vertical). ffmpeg freezes the last frame, fades it to B&W, puts the overlay on top and joins it to the episode (~35s per episode here).
- ~~No "EPISODE XX" strip~~ (2026-10-22: Sammy wants it) → pre-made taped strips `labels/<size>/EP001–EP120.png` (from `make_episode_labels.py`, same look as the original), dropped in by ffmpeg at 1.5s. Positions: 1470x630 x586 y437 drop19; 1080x1920 x363 y1328 drop22; 1920x1080 x761 y737 drop24. The shockwave is a glowing ring (can't bend the scene) and the B&W is a plain conversion (no face lift).
- `MEMENOIR_endcard_1470x630.mp4`, `_1920x1080.mp4`, `_1080x1920.mp4`: finished cards with the jazz sting, joined after the clip (~13s).
- The Python scripts stay as the "source" for re-making these files if the design changes.

## 8. Idea bank
- Later: a 5–10s musical theme for WRONGWHERE (like the Game of Thrones motif), used on chapter openings and in compilations.
- ~~A separate end card sting for Meme Noir~~ → built 2026-10-21 (see section 7).
- Anthology series (12 episodes, "The Human Something", name unconfirmed, TODO) in the style of Love, Death & Robots.
- Long-term: AI film festivals; Netflix doesn't take direct creator submissions. Export at 1080p+ for anything submitted.

## 9. Clips and assets
| # | Title / moment | Source | Format | Status | File |
|---|---|---|---|---|---|
| E1–6 | WRONGWHERE Chapter 1 (ends "What's in your pocket?") | Sammy's production | 1470×630 @60fps | Done, not posted | Sammy's machine |
| EC-v6 | EP02 end card with `wrongwhere_sting.wav`, landscape + stack | wrongwhere_endcard.py --sound wrongwhere_sting.wav | 1470×630 + 1080×1920 @60, 2.95s | Awaiting review | WRONGWHERE_EP02_endcard_1470x630.mp4 / _stack_1080x1920.mp4 |
| EC-v5 | EP02 end card, landscape (superseded) | wrongwhere_endcard.py | 1470×630 @60, 2.85s, no fade | Awaiting review | WRONGWHERE_EP02_endcard_landscape.mp4 |
| EC-v5 | EP02 end card, vertical stacked | wrongwhere_endcard.py | 1080×1920 @60 | Awaiting review | WRONGWHERE_EP02_endcard_vertical.mp4 |
| EC-v3 | Standalone paper card (no freeze frame) | v3 script | 1920×1080 / 1080×1920 @30 | Superseded | WRONGWHERE_endcard_landscape/vertical.mp4 |
| MN-EC | Meme Noir end card with Sammy's sting | memenoir_endcard.py --sound meme_noir_sting.wav | 1920×1080 + 1080×1920 @60, 4.5s | Awaiting review | MEMENOIR_endcard_*.mp4 |
| A / B | Sammy's own EP02 end cards | Sammy | 1470×630 @60, 2.5s | Reviewed | EP02_endcard.mp4 / EP02_endcard_B.mp4 |

## 10. Results
None yet (nothing posted to YouTube, TikTok or Instagram).

## 11. Open questions
- Does v5 feel right on the phone, with sound? Is the length (2.85s, no fade) OK?
- Does Sammy have a font or logo he wants for the letters?
- Meme Noir card text: built as "Meme Noir" (Sammy's message said "meme Noah" / "my friend Noah", read as Meme Noir). Confirm.
- Chapter 1 name: "Lost Between Dimensions" (suggested, not confirmed).

## 12. Session log (append only, newest at bottom)
- **2026-10-20:** Shifted the goal from X engagement to publishing the stories. Decided platforms, episode/chapter naming, compilations, schedule, launch order and corner tag placement.
- **2026-10-20:** Built end cards v1→v5. Compared Sammy's A/B. v5 = B&W freeze + painted portal + cut-paper two-beat letters + backwards-N flip + EPISODE label, 60fps, landscape + vertical. Saved the reusable script `wrongwhere_endcard.py`.
- **2026-10-20:** Removed the fade-to-black at Sammy's request. The card now holds bright until a hard end (2.85s). Re-rendered EP02 landscape + vertical.
- **2026-10-21:** Dropped the corner logo for now. Upgraded the script for the editing studio: --video input (exact last frame, matches size/fps), auto face + title placement, --merge (handles clips without audio), --layout native/stack, usage notes in the header. Tested landscape-with-audio and vertical-no-audio merges: seamless join, 60fps.
- **2026-10-21:** Built the Meme Noir end card tool (`memenoir_endcard.py`): script-font reveal on a dark noir screen + jazz sting. Landscape + vertical rendered, merge tested.
- **2026-10-21:** Synth jazz rejected ("awful"). Added `--sound` to memenoir_endcard.py; tested with a dummy file. Waiting for Sammy to pick and attach a real sting.
- **2026-10-21:** Sammy supplied a real sting (`meme_noir_sting.wav`, 6.1s, loud from the start, rings out). The sting now hits at the cut to dark (0.05s), the name reveals over its opening, the card is capped at 4.5s (`--max-dur`) with a 0.8s eased sound tail, and there's no picture fade. Rendered landscape + vertical.
- **2026-10-22:** Added `--sound` / `--max-dur` to wrongwhere_endcard.py with auto sync (build-up vs loud-start detection). Tested both modes with dummy files. Waiting for Sammy's sound choice.
- **2026-10-22:** Sammy sent two test sounds. Picked sound A (two-beat shape matches WRONG…WHERE), saved as `wrongwhere_sting.wav`. Script now re-times the animation to the sound (set_timeline), the portal glow follows loudness, and there's a shockwave + scrap burst on the slam. Rendered EP02 landscape + stack; checked the audio peak lands on the slam (1.34s).
- **2026-10-22:** Sammy said the Python render is too slow on his studio and wants one reusable video. Built the fast pipeline: transparent overlay .mov files (3 sizes) + Meme Noir cards (3 sizes) + plain ffmpeg instructions. Tested both merge commands (WRONGWHERE ~34s, Meme Noir ~13s for a short test clip).
- **2026-10-22:** Added the episode strip back to the fast pipeline: 360 pre-made strip PNGs (episodes 1–120 × 3 sizes, in `episode_labels.zip`) + an updated ffmpeg command. Tested with EPISODE 07: the strip drops in after WHERE and sits under the name, ~35s per merge here.
