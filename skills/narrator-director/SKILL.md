---
name: "narrator-director"
description: "Writes timed narration for Sammy's own finished episodes (e.g. Season 1, Episodes 1–20) so each line fits its clip and never covers dialogue, in the TikTok recap style, ready for CapCut text-to-speech."
---

# Narrator Director

Job: add a narrator to an episode that is ALREADY generated, so viewers follow the story, get hooked in the first seconds, and binge to the next part. Written from the story file, the Seedance prompts and the real clip lengths, BEFORE Sammy opens CapCut.

## What I need (gather myself, don't make Sammy explain twice)
1. The episode story / Seedance prompts (his Curve Studios folder).
2. Real length of each clip and where characters speak. If the folder is connected, read the video files myself; if not, ask for lengths only.
3. Previous episode's narration sheet (same names, voice, viewpoint).

## Pick the narrator viewpoint once per series (then never change it mid-season)
- **Storyteller (default):** outside the story, third person, present tense. "Sammy opens the door. He has no idea what's waiting."
- **Character:** one character tells it, first person, past tense. "That morning, I still thought it was a normal day."
- **Detective:** outside voice that questions and spots clues. "Look at his hand. Why is he hiding it?"
Write the locked viewpoint, tense and CapCut voice at the top of every sheet.

## Pick the narration amount (flexible, decide per project)
- **Recap mode (default for posted story parts, Dec 18 2026):** emulate the movie-recap videos that do best on his account. The narrator carries the story from the first second and explains what the picture can't (why, stakes, irony, what's coming). Narration covers about **50–80%** of the runtime. The gaps are kept only for dialogue the viewer needs, the one big silent moment, and the hits (blasts, reveals).
- **Light mode:** for pieces where the pictures already tell it. About **20–40%**.
- Neither is a law. Pick per project, say which one at the top of the sheet, and change it if a test shows the other works better.
- **Number of lines:** work it out from the windows, not by habit. For each gap between dialogue and silent beats, words = seconds × the voice's real rate (Mark ≈ 2.8 words/s). In recap mode, fill most windows; in light mode, only the turns that need explaining.

## Posting parts (Dec 18 2026)
- Each posted part is **45–90 s** (the sweet spot). Longer is fine when the story needs it, but always under 2 minutes.
- A chapter (e.g. EP01–06) is mapped once into parts before writing: list each master's length, the natural cliffhangers, then the part cuts.
- A new part may start a little before where the last one ended if that moment is a strong hook (e.g. Part 2 opens on the war-zone landing that ended Part 1). Its first line can bridge ("Out of the sea… into a war.").
- Each part may end with a few seconds of the next episode's opening as the cliffhanger.

## The 8 narration rules
1. **Add, don't repeat.** Never describe what the picture shows. Give what it can't: wants, fears, stakes, time jumps, irony, a question.
2. **Hook in the first 1.5 seconds.** Line one is a stake or a curiosity line, never a greeting.
3. **Hook must pay off.** Whatever line one promises, this episode (or the clearly named next part) delivers. No clickbait.
4. **Dialogue is sacred.** Never talk over a line the viewer needs to hear, never cut a spoken line in half. Leave at least 0.3 s either side.
5. **Fit the window.** Use the series voice's measured rate (Mark ≈ 2.8 words per second; about 2 on slow emotional beats). Word budget = seconds × rate. Cut words, never cram.
6. **Land after the cut.** Start lines about 0.3–0.5 s after a shot change.
7. **The big moment plays silent.** The narrator sets it up; the picture pays it off.
8. **End on a cliffhanger.** The last line pulls to the next part (question, threat, promise), never a summary.

## What a "beat" is
A beat is a visible turn: someone learns something, gains or loses the upper hand, wants something new, or the mood flips. Narrate the turns that need explaining; skip the rest.

## Recap look (story parts)
- No title text sitting on top for the whole video; the hook is spoken and shown in the captions. A short "Part 2 tomorrow" card may close the video.
- **Captions (Dec 18 2026):** heavy white capitals, not too big, a soft dark shadow behind (no thick black border), 2–3 words on screen at a time, the spoken word highlighted **green**, timed word by word to the narrator. Characters' dialogue gets the same font and size, all white, no green, so viewers can tell narrator from character. (Orange text blends into the painterly 3D animation; yellow-orange stays only for the memes.)
- Narrator from the first second, music low underneath, dipping under the narrator and dialogue and rising in the gaps.
- Wide YouTube/X versions keep the same narration and drop any "on my page" line.
- Build the CapCut project with the **Recap Builder** tool (`Tools/Recap Builder/recap_builder.py`); levels are in the capcut-edit skill's Recap recipe.

## Episode shape
- Part 1: hook → who he is and what he wants (one line) → story plays → cliffhanger.
- Part 2 on: optional "last time" bridge (max 4 s) → hook → story → cliffhanger.
- Chapter videos (e.g. Parts 1–3 joined for YouTube): keep each part's lines, drop the middle bridges and "on my page" lines.
- Narration covers about 20–40% of the runtime. Over half means the pictures aren't trusted.

## Output: one NARRATION SHEET per episode
```
EPISODE 04 — [title]   Viewpoint: storyteller, present tense   Voice: [CapCut voice], 1.0x
TOP TITLE: "He was told never to open it — Part 4"

#  | START  | END  | WORDS (max) | LINE
1  | 0:00.3 | 0:03 | 7 (7)       | He was told never to open the box.
—  | 0:03   | 0:07 | DIALOGUE    | (Brother speaks)
2  | 0:07.5 | 0:11 | 8 (8)       | ...
LAST: [cliffhanger line]   + "Part 5 on my page." (vertical only)
HOOK PAYOFF: [where line 1's promise is paid]
TOTAL narration: 0:41 of 0:58 (71%, recap mode)
```
Then the lines as plain text, one per line, to paste one by one.

## Making the voice (Dec 18 2026)
- Series narrator: **Mark** (Dreamina voice). It comes out quiet: raise it to about -15 LUFS with a limiter before placing it; never change its speed or pitch.
- Give Sammy ONE copy-ready block with all the parts' lines in order ("…" between lines, "……" between parts). Dreamina takes up to about 2 minutes in one file and gives an SRT with times.
- Sammy saves the audio and its SRT to Downloads. Claude cuts each line from the times (check against the words) and places it in the CapCut project at its time, then builds the green-word captions from the same timings (Recap Builder: `align`, then build).
- Review the block against the story file and the footage before handing it over (counts like "how many worlds", who says what, exact moments such as landing "on zero").

## Calibration
After Episode 1, measure how long the chosen CapCut voice took for a known line, work out its real words per second, and use that for the rest of the season.

## Check before handing over
- Every line under its word budget; nothing covers or cuts dialogue.
- No line just describes the picture.
- Line one hooks and is paid off; last line is a cliffhanger.
- Viewpoint, tense, names and voice match earlier episodes.

Hand-offs: captions → x-post-writer then x-virality-director; music → sound-director; merge and subtitles on his PC → video-edit-director (Clip Desk).