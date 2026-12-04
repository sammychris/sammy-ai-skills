# HANDOFF: WRONGWHERE reach test  (creative)

**Last updated:** 2026-11-15
**To continue:** in Claude Code, open `C:\Users\SAMMY\Desktop\Curve Studios` and say "continue from WRONGWHERE/HANDOFF-wrongwhere-reach.md".
Related: `WRONGWHERE/HANDOFF-wrongwhere-narrator.md` (the narrator scripts).

## 1. Snapshot
Sammy's WRONGWHERE episodes get little reach: TikTok and Instagram flopped (he deleted those posts and stopped), YouTube Shorts sit at 1,200-1,500 views each. This thread finds out why and tests fixes, without changing the story.

## 2. Current state (read this first)
- Test videos are made and waiting for Sammy to watch. **Nothing has been posted.**
- Sammy said (2026-11-15) he did not fully understand what was done. **Start tomorrow by explaining it simply, one thing at a time, before doing anything new.**
- The EP15 short is ready in `Ready to post`.

## 3. Next step
**Immediate next action:** walk Sammy through the EP15 short (what it is, why 22 s), then he posts it on YouTube Shorts.
Then:
1. 2-3 days after posting: read its numbers in YouTube Studio (app browser; Sammy signs in himself) and compare with section 10.
2. If it beats about 65% stayed and 80% watched: cut more 20-30 s standalone pieces from finished episodes.
3. Sammy watches the EP01, EP07, EP12 recuts and says keep or drop.

## 4. Done - don't redo
- [x] Watched the openings of EP01-05, 07, 09, 10, 12, 13, 15 (frames only). Not opened: EP06, 08, 11, 14.
- [x] EP01 recut: `Scenes/EP01/recut test/EP01 RECUT TEST wide.mp4` and `tall.mp4`. Opens on the glowing door (11.0-13.5 s of the episode), narrator "Sammy can open a door to anywhere." at 0.1 s, two more narrator lines, captions, -16 LUFS. Voice cut from the old `EP01_narration_StyleB_MovieNarrator.mp3`.
- [x] EP07 and EP12 recuts in each `recut test` folder: black time card cut out (EP07 4.383-6.183 s, EP12 2.2-3.2 s), its words shown as a caption over the next shot, -16 LUFS. Made by `Scenes/recut_cards.py`.
- [x] EP15 short: 0:00-0:22.38 of `EP15_master.mp4`. In `Ready to post`: `WRONGWHERE_EP15_short_TikTok.mp4`, `_X.mp4`, `.caption.txt`.
- [x] Bridge beats written into the story and approved by Sammy 2026-11-14 (section 5).
- [x] Read every Short's numbers in YouTube Studio (section 10).

## 5. Decisions (and why)
- **Don't change the story for the trend.** Learn its shape only: someone is wronged in the first 3 s, payback inside the same clip, works with no homework.
- **EP01 cold open is the door, not the wedding.** Clip Desk rule: a drama cold open never shows the ending.
- **Bridge beats, approved:** EP45 scene 1b: she waits on the bridge and tapes a note, "Friday. Six." EP49 scene 0: he comes back, reads it, writes "It was an emergency. A real one." EP57: she has his reply folded in her hand. Timing added to `SEASON PLAN.md` (EP45 +6 s, EP49 +10 s).
- **The girl stays "will they, won't they", not a couple** (Claude's advice; Sammy did not object). Sammy would love her on screen more.

## 6. Tried and didn't work
- Four bridge beats: the story sense check cut two (EP44 broke the night timing and the hug-to-glove ending; EP52 cut away mid-climax) and three silent waits repeated.
- Note text "I know you're real. Come back.": wrong, they met in EP22 (Sammy caught it).
- EP12 tall hook "HE STOLE A REMOTE FROM THE REAL WORLD": too long for the stack; used "HE ROBBED THE REAL WORLD" (Sammy has not approved it).
- Bash commands joined with `&&` or loops are often refused here: run one command at a time, or put the steps in a small Python script.

## 7. Formats, templates and prompts
EP15 short text (`Ready to post/WRONGWHERE_EP15_short.caption.txt`):
- On video: THE BULLY PICKED THE WRONG KID
- Shorts: He went back in time just to slap his friend's bully 💀 #ai #animation #cartoon
- TikTok: Would you go back for your friend? 👀 #animation #aianimation #wrongwhere
- X: He went back in time for one reason: to slap the boy who scarred his best friend 💀

## 8. Idea bank
Not written into the story yet, only listed to Sammy:
- The girl: 3-5 s end shots of her pinning photos on her wall (ends of EP29, 33, 35), paying off EP39's wall.
- The sister ("the one who notices"): EP21 sees Sammy's face; EP23 the dog goes to her; EP24-25 "Who is she?"; EP36 only she sees Grandpa grab his wrist; EP41 warns about Brother; EP54 in the doorway.
- A bigger picture on the tall version (cropping the sides). Sammy chose 21:9 before, so only if he says so.

## 9. Clips and assets
| # | Title | Source | Format | Status | File |
|---|---|---|---|---|---|
| 1 | EP01 recut | EP01_enhanced | wide + tall | waiting for Sammy | Scenes/EP01/recut test/ |
| 2 | EP07 recut | EP07_master | wide + tall | waiting for Sammy | Scenes/EP07/recut test/ |
| 3 | EP12 recut | EP12_master | wide + tall | waiting for Sammy | Scenes/EP12/recut test/ |
| 4 | EP15 short, 22 s | EP15_master | wide + tall | ready to post | Ready to post/WRONGWHERE_EP15_short_* |

Not checked by ear on any of them. EP07 and EP12: the sound may jump where the card was cut. EP15 short: Clip Desk flagged a 0.5 s still (likely a held shot in the film). EP12 and EP15 have no dialogue captions (subtitles not checked yet).

## 10. Results
YouTube Studio, lifetime, read 2026-11-15. Channel: 18,630 views, 23 subscribers, 51.8% stayed to watch, 90% of views from the Shorts feed.

| Short | Length | Views | Stayed | Watched |
|---|---|---|---|---|
| EP1 "He could've walked to the kitchen" | 0:34 | 1,412 | 56.8% | 0:25 (75.5%) |
| "He tried to run…" | 0:50 | 1,386 | 65.4% | 0:29 (58.9%) |
| EP6 | 0:40 | 1,370 | 54.4% | 0:23 (59.4%) |
| EP7 | 1:04 | 1,225 | 33.6% | 0:20 (32.7%) |
| EP8 | 1:25 | 1,393 | 58.8% | 0:41 (49.1%) |
| EP9 | 1:05 | 1,298 | 62.1% | 0:25 (39.5%) |
| EP10 | 1:08 | 916 | 59.3% | 0:26 (38.7%) |
| Fight test | 0:16 | 1,401 | 55.4% | 0:16 (102.2%) |

Reading: every Short gets the same ~1,200-1,500 (YouTube's test batch, none has passed it); about half swipe at the start; people watch about 25 s whatever the length. TikTok and Instagram numbers not seen.

## 11. Open questions
- Sammy: "I didn't really know what you did actually. I don't understand what you did." Explain first tomorrow.
- Keep or drop each recut (EP01, EP07, EP12)?
- EP49: the bridge is now the first shot. Keep it first, or move it to the middle?
- Write in the wall photos and sister additions (section 8)?

## 12. Session log (append only, newest at bottom)
- **2026-11-13:** Watched the episodes, found slow openings (EP01, black cards in EP07/EP12). Recut EP01, EP07, EP12 as tests.
- **2026-11-14:** Trend talk (wronged, then payback). Cut the EP15 22 s short. Read Season Plan and EP21-23. Bridge beats written, sense-checked from four down to two, approved.
- **2026-11-15 (later):** Sammy's idea: open on the best moment (cold open), 5-7 s not 3 (EP1 = arriving at the wedding, EP2 = the fall through the portal). He dislikes episode numbers looking out of order ("EP15" removed from the short's X2 caption line). Web research (vendor blogs, no official numbers): Shorts under ~30 s hold a higher share (about 78% at 28-35 s vs 61% at 45-58 s); viewers decide in about 2 s; good "stayed" is 70-80% (his: 52%); nothing found on how long a cold open should be. Claude's proposal, NOT yet approved: Shorts/TikTok/Reels = one best moment, 15-30 s, no number on the video, posted in story order; full episodes and the combined movie = 5-7 s cold open, strong picture in its first 2 s.
- **2026-11-15:** Read YouTube Studio: test batch ~1.2-1.5k, ~52% stay, ~25 s watched. EP15 short and captions put in Ready to post. Sammy stopped for the night, not yet clear on what was done.
