# Noir Memes: handoff for a new chat

Paste this whole file into a new chat (or attach it) and say: **"Continue the noir memes from this handoff."**

## The series
- **Characters:** THE NERVOUS ONE (thin, light grey suit and fedora, white carnation) and THE DEADPAN ONE (heavyset, thick black mustache, black overcoat and fedora).
- **Look:** film noir, black and white. Italian-American voices (nervous-voice.mp3, deadpan-voice.mp3).
- **Stories:** each one copies a famous movie scene and ends on one famous, quotable line as the punchline.
- **Standing rules:**
  - The Nervous One is always frame-left of the Deadpan One. In close-ups, the Nervous One is on the left looking right.
  - Hats stay on.
  - Cause, then reaction, then effect, each in its own shot.
  - Don't cut anything that fits the story.
  - Run every skill in full.

## Status

| # | Meme | Root film | Status |
|---|---|---|---|
| 01 | Royale with Cheese | Pulp Fiction | finished: full and subtitled |
| 02 | The Piano | Laurel & Hardy, The Music Box | finished: full and subtitled |
| 03 | Who Is on First | Abbott & Costello | package written; no finished video in outputs, so check |
| 04 | The Usual Suspects | The Usual Suspects | finished: full and subtitled |
| 05 | The Tip | Reservoir Dogs | finished: full and subtitled |
| 06 | Funny How? | Goodfellas | **waiting:** Sammy sends the upscaled clips, then the final join and subtitles |
| 07 | Leave the Gun | The Godfather | finished: full and subtitled |
| 08 | The Standoff | The Good, the Bad and the Ugly | finished: full and subtitled |
| 09 | Just the Doors | The Italian Job | **waiting:** Sammy sends both upscaled clips, then the final edit (4–6 frame shake on the blast, sound, subtitles) |
| 10 | Nemesis | Snatch | **finished:** nemesis-full.mp4 (58s, yellow subtitles). X caption still to write |
| 11 | The Wolf | Pulp Fiction | **in progress:** Clip 1 generated on Flova. Sammy says in the last shot both men stand *behind The Wolf, outside*; they should be inside, behind Jimmie. Review the downloaded clip, then fix that shot (a short fix clip or a cut). Then Clip 2 (prompt plan in 11-the-wolf.md, section 12) |
| 12 | Lie Low | In Bruges | next |
| 13–20 | — | — | **Sammy's original list of 20 stories:** please paste it into the new chat. It isn't in the saved files. |

Each meme's full package is in `NN-name.md` in the outputs: story, sense check, stage, dialogue, shots, timing, continuity, casting and prompts.

## How we make each meme (short)
1. **Story.** Use the full skill pipeline: story-director → story-sense-check → scene → staging → dialogue → blocking + emotion → tempo → continuity → element ledger → **casting-director** → seedance-director. Save the result as `NN-name.md`.
2. **New people.** Use casting-director and the face bank (`face-bank/men.json`, `men-01.png` … `men-16.png`).
   - Pick a SAFE face number and describe the changes in words.
   - Never two roles from one face in one meme.
   - Faces in use: #11 = Henchman and #13 = Boss (Nemesis); #08 = The Wolf, #15 = Jimmie, #07 = Marvin (The Wolf).
   - Women or children: write a new 16-face sheet prompt, and Sammy makes it in ChatGPT.
3. **Generate on Flova** with the generation-runner fast method in Chrome (Chrome must be in front).
   - Settings: Seedance 2.5, 480p, 16:9, duration 4–30s.
   - Upload the files in order, paste the prompt and check it matches.
   - **Ask "Generate?" and wait for yes.**
   - **Don't poll while it generates.** Sammy says when it's done and sends the downloaded clip.
4. **Review** with the downloaded file: edit-director's `inspect_clip.py` (one contact sheet), plus casting-director's `face_check.py video` for borrowed faces.
5. **Edit** with edit-director (`render_edl.py` + `check_seams.py`):
   - Audio comes from the main takes.
   - Cutaways hide bad moments.
   - **Yellow subtitles:** Nunito Black, yellow with a black outline, in the style of `nem-full.ass`.

## Skills (installed in Claude)
- **edit-director:** the editor, with the scripts above.
- **casting-director:** the face bank, sheet prompts, face check.
- **generation-runner:** running prompts on Flova and other sites.
- Plus the full director pipeline.

## Saving usage
- One new chat per meme, starting from this file.
- Send downloaded clips instead of having me screenshot Flova.
- Keep replies short.
