# HANDOFF: Curve Studios working system (helpers / agents)  (creative)

**Last updated:** 2026-12-04
**To continue:** upload this file to a new chat and say "continue from my handoff."

## 1. Snapshot
How Sammy's one-person AI studio runs: the big model (Opus 5.5) is the BRAIN, small Haiku helpers (agents) are the HANDS, and Sammy's own tools (Clip Desk, Curve Studios scripts, Recap tool, casting/continuity/repair scripts) do the actual work for free. Sammy supervises and approves. Goal: save credits without losing quality, and share how the studio works on X (@sammychrise) as content.

## 2. Current state (read this first)
- New skill **tool-runner** is saved: one helper sheet for every tool, plus 4 rules (below).
- 13 skills now point to tool-runner (cards approved by Sammy on 2026-11-22; check they all show the "Helper split (Nov 2026)" line if anything behaves oddly).
- Last tool-runner card (Rule 3 browser line) was shown; confirm it was saved.
- X: all comments on the 7 bookmarked posts replied; davin's follow-up replied.
- Blocking: nothing.

## 3. Next step
**pyCapCut TEST PASSED (2026-11-22 night):** GitHub research → best fit = pyCapCut (GuanYixuan, sister of pyJianYingDraft). Installed in the device shell; created NEW project "pyCapCut Test" from nothing with Film Burn + Light Leaks transitions by name + yellow caption; Sammy confirmed it works. Next build: rebuild CapCut Edit on pyCapCut (transitions/filters/effects by name, no manual project making). Other finds: capcut-cli (backup, reads drafts directly), Freesound MCP (real sound library, needs free API key: later), skip VectCutAPI-based MCP servers (need a running server).
**Next (agreed 2026-11-22 night):** stop for today. Next session: practice CapCut Edit on a real scene; later build a precision Hollywood sound skill (sound library, frame-exact hits, separate voices).
**Earlier status 2026-11-22 (Sammy's verdict after testing):** CapCut sound + caption writing works, but it's PARKED as an optional "special occasions" tool (when Seedance's AI sound is unwanted). Normal work stays on the old pattern (Seedance sound + Clip Desk). Issues to perfect later: (1) the chest-device click landed off the real press: measure the press frame-by-frame (0.1s) before placing hits; (2) AI-made click sound wasn't convincing: get a real sound library (Pixabay etc.) over time; (3) muting Seedance also kills dialogue (the girl speaks): either generate voices separately or keep the original audio low under the new layers; (4) captions were too big: size cut from 12 to 7, border 0.10 (not re-checked yet). Test files: `Videos\CapCut Projects\Test sounds\` (4 sounds), scripts on the device VM `~/tools/write_sounds.py`, `~/tools/write_captions.py` (VM scratch, not on his PC; rebuild from this description if gone). Imagine Art sound credits used: 4 generations.
**Was the next action:** build the Hollywood sound workflow (new skill alongside Clip Desk) using Matt's CapCut writer: Seedance sound muted, sound-director plans the layers, Claude writes dialogue / foley / background / music tracks into a CapCut project, Sammy fine-tunes by ear. Need from Sammy: where his music and sound-effects files are.
After that: start the "studio system" content series: check which HANDOFF files Sammy has, then use x-post-gate HARVEST to pull a first batch of posts from them (wait for Sammy's go).
Then:
1. Watch the first few real runs of each tool through the helper; if a helper gets something wrong, move that step back to the brain or tighten its instruction.
2. Spot any helper job that repeats daily and suggest turning it into a plain script on his PC (first candidate: X comment collecting + posting approved replies).
3. **Hollywood sound / CapCut project idea (Sammy wants it):** Matt Loui video "Claude Edited My Entire CapCut Video" (youtube.com/watch?v=5N1moUCsVhI). Method: Claude writes the CapCut project files directly (no clicking CapCut), so the timeline stays editable. Plan for Sammy: mute Seedance audio; sound-director plans layers; Claude builds a CapCut project with dialogue, foley, background sound and music on separate tracks; Sammy fine-tunes by ear. FIRST: small test on his PC (blank CapCut project + 1 clip + 1 sound track) to check newer Windows CapCut doesn't lock the project file. Matt's free skill is in his Drive folder (drive.google.com/drive/folders/1vX3g7jnmRWjbBZPP2NRuUzaNjS-_6JKk) — not downloaded yet; ask Sammy before downloading. His prompts doc: docs.google.com/document/d/18Hdgc5FaFpKP2JWOrrV5-KoUuym5GrqoGh4HgZIHEYU. No Higgsfield needed. Read his setup guide (Drive file CapCut_Editing_Automation_setup_guide.txt): works on Mac AND Windows CapCut desktop; flow = user makes new CapCut project, imports media, QUITS CapCut, Claude writes the edit into the project files (backs up first to a _backup_before_cca folder), user reopens. CapCut must stay closed while writing (else it overwrites the timeline). Don't move/rename the media folder after import. Uses the user's own music/SFX folder. Skill zip (capcut-editing-automation.zip, Drive id 1Us9zU7ZNzb1uladgl8H0RxFJw0NQ5XS1) not read yet: direct download link was blocked in the built-in browser; next chat: download via Drive's Download button to his Downloads, read it before use (Sammy already said yes).
4. Decide whether to reply to Udoka ("Real") and DW13 (quote of a Superman/Steppenwolf post) — not answered yet.

## 4. Done — don't redo
- [x] Read comments on Sammy's 7 bookmarked posts (History → Bookmarks) with a Haiku helper.
- [x] Liked + replied to all 8 comments (helper, after Sammy's "go"):
  - @i_mika_el (AI disclosure): "Fair point. "Made with Seedance" says less than "every shot generated, story and edit by me." I'll start doing that."
  - @i_mika_el (CGI): "Exactly. A rubber monster still has weight. Bad CGI floats, and your brain catches it instantly."
  - @JanStigz: "The wobbly monster gets a pass because someone actually built it 😂 Bad CGI just feels lazy."
  - @i_mika_el (frame bug): "Already added. Every clip now gets its frames counted before and after. "It converted fine" lied to me once, never again."
  - @DavisNc9527: "True, the report alone isn't proof. That's why I check the real output files too. The report tells me where to look first."
  - @RedSpiceX: "Taste and patience. The tools let anyone start. Very few people finish a story."
  - @RitualAds: "Agreed on the point of view. Everyone has the same tools now, so your voice is the only real difference."
  - @helloZolzy: "Merging clips and adding subtitles. That used to take an hour per episode. Now it takes one click."
- [x] Post "Which AI tool should I test next for my scenes?" shows 1 reply but nothing loads (hidden/deleted) — nothing to reply to.
- [x] Replied to davin's follow-up ("Is the subtitle step a plain script too…") and liked it:
  > Bit of both.
  > Claude Opus writes the subtitle lines and checks the timing against the story.
  > A small Haiku agent then runs my script, which burns them in, same yellow style every episode.
  > I just supervise and approve.
  > Big model thinks, small model clicks, script does the work 😄
- [x] Built **tool-runner** skill (new).
- [x] Added helper split to: video-edit-director, curve-studios-workflow, casting-director, shot-repair-director, film-router, continuity-state-director, continuity-state-reference-director, post-desk, x-poster, generation-runner, movie-bank, movie-recap-director, x-reply-desk.
- [x] narrator-director and teaser-director hand Clip Desk work to video-edit-director, so they're covered through it.

- [x] Sound system (Dec 2): researched GitHub sound/score skills (best: calesthio/generative-media-skills — sound-design-foley, music-supervision-scoring, video-to-audio-foley, minimax-music; also Murch "sound-design-film", Badgids score-plan). Proposed sound-director update (spotting list, Murch layer budget, impact anatomy, material/distance, voice tags, Seed Audio prompt output, word budget 2–3 words/sec, fix table) + NEW score-director (cue map, act map, motifs, Dreamina AI Music/MiniMax prompts, rights, fix table). Awaiting Sammy's save on the card.

- [x] Dec 2: sound-director update proposed — new "Tension, Weight and Punctuation" section (drone, pulse, riser, stinger, braam, hit, sub drop, downer, stop-down, button; the fear build; sub-bass/LFE rules incl. phone pairing; budget per 30 s; Seed Audio wording; DS line in beat-by-beat). Research: calesthio cinematic-trailer-production + elevenlabs-sound-effects, trailer/suspense sound guides, Dolby LFE guidance.


## CONTINUE HERE (Dec 4 2026) — read this before the Dec 2 section below

**Next task (Sammy's order): RESEARCH, do NOT build yet.** Sammy (a director, not just an AI filmmaker) feels AI video is "too arranged, too neat" next to the real movie cut-scenes he posts. Research first (web + GitHub: AI-video prompting for natural performance, acting "behaviour/business", camera imperfection), then TEST on a real clip (A/B like the lens test), then decide whether to make a skill.
- Idea to test, possibly one "behaviour + imperfection" skill run on every Seedance prompt, style-dependent:
  - **Behaviour:** listening behaviour (the non-speaker blinks, looks away, swallows, fidgets), late reactions, face/hands mismatch, asymmetry (shoulder drop, weight on one leg, crooked smile), breath tied to voice, small "business" (wiping hands, fixing a headwrap), posture by status/culture (Lagos mum uses whole arm and hip; a queen barely moves her head).
  - **Imperfection:** off-centre framing, foreground blocking the view, pans that arrive late, handheld drift, natural motion blur, soft highlight roll-off ("sensor" feel is mostly motion, not resolution), cutting to the listener / overlapping lines (J/L cuts) instead of cutting exactly on each line.
  - Our own cause: prompts timed to the half-second with frame-left/right on every shot make every frame a posed "hero frame". Some stiffness is the model and won't go to zero.
  - Before building: check what emotion-director and life-director already cover.
- **Why the AI posts get ~600 views vs 9–10k for his movie clips** (Claude's read): movie clips ride famous characters; X autoplays muted and our stories live in dialogue; cute styles read as kids' AI content in a movie feed. Fix order: burned-in subtitles, a hook frame in the first 1–2 s that works on mute, then quality (1080p export + CapCut Enhance). Sammy: his account goes viral on movie scenes in general, so AI work must pass as "a scene from a movie you haven't seen". Post AI scenes with movie-clip-style captions (short lines describing the moment). Keep X's "Made with AI" label on. Hashtags don't matter for his reach. A Boondocks-style 2D clip (adult, sharp dialogue) went viral for him; the live-action confrontation clips do best.
- **Later test (Sammy: "later"):** one live-action confrontation scene, 30–45 s, two strong characters, power shift, savage last line, long held shots, real-film lens, full sound, burned-in subtitles, movie-clip caption.
- **4:3 for the old-film feel:** use 4:3 (not 1:1 or 5:4) for the dark 80s/90s fantasy stories.
- **Research done (Dec 4, later session):** notes in `side-session-notes\local_a2bf495c...\realism-research-dec4.md`. Main suspect for "too arranged": our half-second timing + frame-left/right on every shot. A/B/C test planned on a WRONG GUY dialogue beat (A = current, B = + behaviour & camera-imperfection layer, C = B with loose timing). Waiting on Sammy's go.
- **Sammy's idea (Dec 4): CHARACTER PERSONA layer**, one sheet per character used by BOTH the Seed Audio prompt and the Seedance prompt (and insert shots): temperament (sanguine, choleric, melancholic, phlegmatic, thoughtful…), status, culture and accent, voice (pitch, pace, texture, e.g. low, slow, raspy, quiet menace like a crime boss who never raises his voice), how they stand, walk and move their shoulders, their habits/business, how they listen. Style-dependent (2D/3D animation vs real film). Works for calm scenes and fights alike. No skill covers voice or persona today (checked character-bible, sound-director, casting, character-designer). Build after the A/B test, probably together with the behaviour layer.
- **BEHAVIOUR TEST (Dec 4):** pack in `Daily Post Content\BEHAVIOUR TEST` (Mama Titi market interview, A normal vs B persona+behaviour+handheld). Sammy generated both: **B WON**. Prompt C (B + one incident: mic bumps the tomatoes, boy yawns behind) is in the pack. Idea to post A|B side by side on X.
- **Sammy's idea (Dec 4): RANDOM INCIDENT dial**, separate from behaviour. Behaviour = who the character is (always on). Incident = 0–1 small unplanned event per ~10 s from ANYONE or the place (listener coughs, friend yawns in background, interviewer fumbles mic, okada passes, fly). Must be named concretely (Seedance does nothing with "random"; we roll it from a list), never on top of a spoken line, and if it makes a sound it goes into the Seed Audio prompt too. Test it as prompt C.
- **real-moment-director skill written (Dec 4):** `Desktop\Curve Studios\Skills\real-moment-director\SKILL.md` (persona card + voice line + one "real moment" paragraph per shot, with behaviour / camera / incident dials). Sammy saves it as a skill. Use on every pack from THE TASTER on. Prompt C (incident) still to be generated as a check.
- **real-moment-director v2 (Dec 4, second Claude account):** shown as a save card (superseded by v3 below). Changes, from Sammy: (1) persona card core = voice + personality + usual mood for every speaking character; body / walk / hands / culture ONLY for the one character who moves differently (often 1 in 4); personality and mood drive gestures; "consistent" (who they are) vs one "today" line per scene (mood, time of day, place). (2) Incident = only if it fits the place, moment and mood; up to 1 per ~10 s, default none; must have a cause (nobody falls on a good floor; on a bad road someone else may stumble). (3) NEW skip-time section: montage (start + end state, "Montage, multi-shot, don't use one camera angle or single cut", Seedance fills the middle) and ellipsis (show going in / fragments / coming out). Before-picture rule: place reference shows the START state (first frame), optional end frame. Not for dialogue. Researched, NOT tested: next = A (shot by shot) vs B (skip time) test, and prompt C (incident).
- **real-moment-director v3 (Dec 4, evening):** full update saved to `Desktop\Curve Studios\Skills\real-moment-director\SKILL.md` (v1 replaced) and shown as a save card. Adds to v2: "today" line now includes physical state (tired, sick, injured, carrying something) which changes walk and body; walk/body shaped by culture and event; NEW section 5 "Life isn't a straight line" (moment before, one detour before the point, subtext, overlap/interruptions, react don't recite, two things at once, one meaningful pause; guardrails: X hook still wins, story still lands) + a "straight line" dial. Research: screenwriting subtext/on-the-nose, overlapping dialogue (Sorkin, Baumbach), Meisner moment before. NEXT: test one 10-30 s conversation using section 5 (check whether Seed Audio handles overlapping speech).
- **real-moment-director v4 (Dec 4, Sammy's rules):** (1) No more Lagos: examples and culture are neutral; culture only when the story has one. (2) Talking over each other = occasional, mostly in confrontations, for a normal person standing their ground. (3) Skills and prompts are written POSITIVELY (what we want); anything to avoid goes only in the prompt's negative section. Saved to `Curve Studios\Skills\real-moment-director\SKILL.md` and shown as an update card. Next: test conversation (10-30 s, not set in Lagos).
- **THE BOXES (Dec 4, evening, account 2): first real-moment-director v4 test.** 30 s, 4:3, real-film, text-to-video: a daughter (Maya) comes home in the rain and finds her father packing her late mother's things; they shout over each other, then a quiet ending ("Then let me take the coat"). Pack: `Daily Post Content\THE BOXES\THE BOXES - prompts.md` (persona cards, Seed Audio prompt with written overlaps, Seedance prompt). Waiting on Sammy to generate the audio, then the video. Judge: real overlap in Seed Audio? yelling real? silence lands? Dad moves differently?
- **Account 2 set up (Dec 4):** all 77 skills installed; account 1's full memory imported; skills backed up in private repo sammychris/sammy-ai-skills; handoffs back up nightly at 9 pm (Desktop\handoff-backup).
- **Format decided (Dec 4):** everyday clips = 4:3 (movie-scene feel); 16:9 only for the series.
- **Accounts:** Sammy may run a second Claude account; any session continues from this handoff, so keep it current.

**Daily Post Content (new layout):** all test stories live in `Desktop\Curve Studios\Daily Post Content\<STORY>\` (Characters, Places, Scenes\<ID>\scene.json → `compile.py` ready pack, then Run Scene). Pictures were re-filed by what they actually show (the original zip names were wrong); `Daily Post Content\old` holds the wrongly named originals and can be deleted. `IMAGE PROMPTS - all stories.md` sits loose there.
- **FULL PERMISSION** (2D rat sitcom, Lagos, 49 s): FP1 (gate + classroom, 21 s) and FP2 (home, gate fight, slap, 28 s) generated; FP1_take2 and FP2_take2 are the keepers (lens on; take 2 of FP2 has the boy at the gate, parents planted, the boy's reaction to the denial). Original-voice versions made. Posted as the **Seed Audio campaign entry** (caption about Seed Audio doing Nigerian Pidgin).
- **SILENT PARTNER** (rat couple, generator, 29 s, SP1): generated; going to **Dreamina CPP** only ("Made with @dreamina_ai #DreaminaCPP"; ≤60 s pays 1,000 credits; CPP form within 7 days), not the Seed Audio campaign.
- **THE TASTER** (dark fantasy, 4:3): Seed Audio prompt written in `THE TASTER\Seed Audio prompt.txt` (leaf plant, "The musicians are flat", queen chokes, "I'll have the musicians changed", lute back in tune). Next: Sammy generates the audio → measure with Whisper (Clip Desk's .venv faster_whisper; decode to raw 16 kHz with ffmpeg first) → build pack in 4:3 with full lens.
- Remaining stories in order: THE ARM, WATCH THE HANDS, THE RETURN, PICK ME UP, THE RESCUE, THE GIFT, SOLD AS IS. Sammy has ~3 more Seed Audio posts planned.

**Rules learned (Dec 3–4):**
- Full **lens** skill on every pack (now in Curve Studios CLAUDE.md), never a short version.
- **Original Seed Audio voice** goes back on every final cut (Sammy does it in CapCut): Seedance mangles Pidgin.
- Measure audio first; each line on its speaker's own close shot; silent reactions only in silences.
- Plant every character/crowd that appears later (FP2: the boy and the parents vanished/appeared because the prompt never placed them).
- Look things up in this handoff first.

**Seed Audio campaign brief (read Dec 3):** at least 30 s; Seed Audio 1.5 watermark top-right all video + on the cover; end card with exact line "Made with Dreamina Seed Audio 1.5"; caption mentions Dreamina Seed Audio 1.5 and Dreamina AI, tag @Dreamina_ai (YouTube @Dreaminaofficial), #DreaminaSeedAudio15 #DreaminaAI visible (not cut off); post on 2+ platforms; deadline Dec 9 23:59 UTC+8 (16:59 Lagos); submission form after posting; only one video is paid ($300 + $800 bonus per platform that hits target, max 2, tracked to Dec 10); each missed rule −30%. Sammy adds watermark + end card in CapCut himself. Post the entry on its own, then reply under trending posts with its link.

**Run Scene fixes (Dec 3):** the Chrome extension and Run scene.bat no longer click "AI Video"/"Video" inside a session (that started a NEW Dreamina session); they only click it on the site's home page. Run scene.bat now keeps its window open (debug port 9333) and reuses the open site page. Sammy confirmed Dreamina now stays in the session.

**Credits:** Claude Pro weekly limit was at 92% on Dec 3 (resets Dec 7 ~06:00 Lagos). Keep sessions short; fewer picture checks.

## SEED AUDIO CAMPAIGN — (Dec 2 2026)
**Goal:** at least 10 strong 30-second videos made with Seed Audio 1.5, posted Dec 2–7 on X + YouTube Shorts (#DreaminaSeedAudio15 #DreaminaAI), 3–4 a day; submit the best performer's links in the campaign form before **Dec 9, 23:59 China time (16:59 Lagos)**. $300 guaranteed + up to $1,600 performance bonus. Read the Lark campaign brief before submitting.
**Also:** Great Pitch-Off contest (2M credits): 1 strong ad (everyday object made a must-have), post with @Dreamina_AI #DreaminaAI #DreaminaAIContest, submit via the Dreamina event banner form, by ~Dec 7–8. Give it Seed Audio sound so it can count for both.

**Mix of the 10:** real-film look (lens) fights; animation look (Arcane painterly 3D) fights/chases; 1–2 plain conversation (funny or tense, no fight); the Pitch-Off ad. Hook in the first 3 seconds (open on action, never a wait-then-run). Not rooftops every time; use creative places (anthology worlds are a good source).

**Done so far (3):**
1. Rooftop fight (Victor vs Eli), quick draft without skills. Voice slip at 7s ("every" vs "everything"). Plan: keep video's effects, replace voice + music with the original Seed Audio.
2. WRONG GUY (Kevin, 24-hour laundromat, 5 hooded thugs, "I'm here for my socks"): lens real-film + assault-director (surrounded stand). Version dreamina-2026-12-02-8758 (14:01) is the better one. Only the background music needs adding (step 1 of the audio workflow below).
3. GIRL RUNNING (Juno, Arcane undercity chase): lens animation + sound-director. Video dreamina-2026-12-02-1058; audio -2973. CapCut project "Girl Running" rebuilt: video muted, music whole, 4 voice lines moved onto mouths, original effects retimed (jump/landing -0.5s, crate crash -0.9s), plus the video's effects stem (-8067) as its own track. Weak spots: blurry frame ~9s, sign landing small, "Too slow" not grinning.

**How each new video is built (every time):** story → character sheets (Seedream 5.5, no lens drama, grey bg, hands empty) → location sheet (lens stage 2) → choreography skill (assault/mma/weapon) → sound-director (spotting, tension/sub-bass rules, Seed Audio prompt within 2–3 words/sec) → Seedance prompt (lens lock + lighting lock, reference lines @Audio1/@Image…). Make the AUDIO first, listen, then images, then video. 16:9; thin cinema bars for X; drama-stack tall version for Shorts.
**Lesson (Dec 2):** check physical logic — say what each hand holds in every beat (Juno carried the package in both hands while zipping/hanging: impossible). Props that must travel go in a strap/pouch.

**After-Seedance audio workflow (flexible, Sammy's rule):**
1. Light touch first: keep the video's own sound and just add our original background music. If it sits well, done.
2. If it clashes/overlaps: split the video's sound with Dreamina Audio separation; mute the video; rebuild = video's EFFECTS (most in sync) + our original VOICES (moved onto the mouths) + our original MUSIC (whole) + our original effects where stronger.
3. Weak or "AI-sounding" single effects: replace that one sound with an ElevenLabs sound effect (in Dreamina's audio section, describe material + force + distance) or a real recording (CapCut library, Pixabay, Freesound).

**Tools made Dec 2 (Desktop\Curve Studios\Tools\CapCut Edit):** realign_audio.py (moves pieces of stems in a CapCut project; plan json), add_audio_track.py (adds a whole audio file as a new track), restore_backup.py (restores a project from _backups\<time>). Sync is measured by matching our stem against the video's own audio (speech band) in ±2s. CapCut must be closed while writing (Sammy once had it open; redone after closing).

**Next step:** build video 4 (Sammy to pick: e.g. tense standoff/conversation, MMA street fight, sword duel, or the Pitch-Off ad) and fix the rooftop + Kevin audio with the workflow above, then post.

## 5. Decisions (and why)
- **Brain / hands / tools split:** Opus thinks, writes and judges; Haiku helper only runs tools, moves files, clicks; tools do the work. Saves credits, quality stays with the brain.
- **One shared helper sheet (tool-runner), not one per skill:** one place to fix, no inconsistency, new skills get it automatically.
- **Rule 1 — one helper for everything between two decisions** (Sammy's "go", Sammy's own step like Run Scene, or the brain judging). Example scene: brain writes → helper 1 saves files + compile → Sammy runs Run Scene → helper 2 review + frames → brain judges.
- **Rule 2 — skip the helper for quick jobs** (one short command, no browser): brain does it.
- **Rule 3 — side by side only in different places;** never two helpers in the same browser/site/account at once (they click over each other, can double a reply). A new list for the same browser waits.
- **Rule 4 — daily repeats become a plain script on his PC** that the helper starts. No browser extensions, no API setup; Sammy just asks in chat.
- **Model choice:** Haiku 5.5 = task runner (fastest, cheapest); Sonnet 5.5 = backup runner for tricky tool steps; Opus 5.5 = brain; Fable 5.2 = too much for running tasks. (The "Jarvis" Sammy remembered was "Jev", a non-Claude decision model — not needed.)
- **X content angle (agreed as an idea, not started):** posts about how the studio runs. Keep it true: Sammy supervises and approves; AI doesn't run alone. Quality over count (1–2 strong system posts a day mixed with videos, not a flood of 1,000).

- [x] **CapCut write test PASSED (2026-11-22).** CapCut draft location moved to `C:\Users\SAMMY\Videos\CapCut Projects` (projects land in `CapCut Drafts\`). Test project "Sound Test": draft_content.json is plain JSON (not locked). Claude backed it up (`_backup_before_test\`), muted the clip's own sound and added a music track (`Videos\CapCut Projects\Test sounds\test_music.wav`, test hum) using Matt's templates; patched both `draft_content.json` and `Timelines\<id>\draft_content.json`. Sammy opened it: second track shows, clip silent, hum plays.
- [x] Matt's skill downloaded to `Downloads\capcut-editing-automation.zip` and reviewed: safe (net only for Higgsfield images/pip; backs up before writing). Useful parts: `build_capcut.py`, `analyze_audio.py`, `scan_library.py`, `preview.py`, `install_to_project.py`, `assets/capcut_templates.json`, `references/capcut-edit.md`. Not needed: script, Higgsfield, stickman parts.

- [x] **CapCut Edit tool built (2026-11-22):** `Desktop\Curve Studios\Tools\CapCut Edit\capcut_edit.py` (+ config.json, templates\). Commands: `build <plan.json>`, `check <project>`, `learn <project>`. Writes clips (cuts, in/out, own-sound volume, zoom in/out), per-cut transitions, cut whoosh, sounds, music, captions into a CapCut project; backs up to `<project>\_backups\<time>`. Tested on "Sound Test": 3 shots, Flash Zoom + Cross Fade, whooshes, 4 sounds, 2 captions. 11 transitions learned: black_fade, blur, cross_fade, fast_swipe, flash_zoom, glitch, pull-in_flash, pull_in, whip-pan_streak, whip_smear, zoom_swipe. Skill card "capcut-edit" + tool-runner entry shown for saving.
- [x] Decision: Clip Desk = finished same-every-time files (memes, Stacks, subtitles, recaps); CapCut Edit = editable projects for zooms/transitions/sound layers on special episodes. Chain: CapCut Edit → Sammy fine-tunes/exports → Finish for posting / Clip Desk.

- **Sound first for new scenes:** sound-director plan → Seed Omni Audio makes full scene audio → audio goes to Seedance as reference. Old clips: mute → Seed Omni Audio video mode. (Dec 2026: a 30 s timed dialogue+fight+music prompt came out clean.)
- **Background score:** Dreamina AI Music (MiniMax) with Instrumental only ("Tense Ascent" test, Dec 1). Seed Audio Voiceover/TTS screen = speech only; use Seed Omni Audio for scenes/video upload.

## 6. Tried and didn't work
- In CapCut, clicking a transition in the list puts it on the selected (or first) cut; drag it onto the cut instead.
- First build copied a leftover transition from the template clip; fixed (transitions excluded from copied extras).
- Requesting access to `AppData\Local\CapCut` was blocked automatically (hidden system folder) — fixed by moving CapCut's draft location to Videos.
- First folder pick was inside the old draft folder → CapCut said "illegal path".
- Hidden reply on the "Which AI tool…" post: helper scrolled twice, nothing loaded.
- Idea of building X comment collecting into an extension — rejected by Sammy: he doesn't want to open extensions or set up an API.

- Seed Audio audio separation: failed because the generate mode was clicked, not "Audio separation"; retry in the right mode.
- Seed Audio long text: fails when the text holds more speech than the length allows; keep ~2–3 words/sec.

## 7. Formats, templates and prompts
- Helper brief shape: exact paths, exact commands, exact list/sheet; "do only this, never write your own words, stop after 2 failures and report".
- Multi-line X reply via helper: type each line, shift+Enter twice between lines, check box text, then click Reply (never insertText for multi-line).
- Economics terms for posts: "diminishing returns" (pushing past a point lowers quality), "optimal capacity" (the right level).

## 8. Idea bank
- Studio-system series for X: "AI runs my tools instead of redoing the work", "one brain, small helpers", "big model thinks, small model clicks, script does the work", diminishing returns / optimal capacity, one person running a studio (honest version).
- Source material: existing HANDOFF files via x-post-gate HARVEST.

## 9. Clips and assets
None yet.

## 10. Results
| # | Posted | Views (24h) | Likes | Reposts | Notes |
|---|---|---|---|---|---|
| 1 | "My AI video setup has one rule: Claude does the thinking…" (Nov 22) | 451 at time of reading | – | – | Drew davin's 2 follow-up questions |

## 11. Open questions
- "I think we can be able to get, if possibly, 1,000 posts, good posts on everything so far."
- "I can run an entire company with an AI, just as the way both of us are working… an agent that does marketing, everything for us."

## 12. Session log (append only, newest at bottom)
- **2026-11-22:** Replied to all comments on 7 bookmarked posts and davin's follow-up via Haiku helpers. Built tool-runner + 4 helper rules; pointed 13 skills to it. Agreed studio-system content angle for X.
- **2026-12-02:** Sound system: GitHub research done; sound-director update + new score-director proposed. Seed Omni Audio and AI Music (instrumental) tested and working.
- **2026-12-02 (later):** Seed Audio campaign plan: ~10 videos Dec 2–5 (real-film + animation fights, one plain conversation, Pitch-Off ad); video 2 "Wrong guy" (laundromat) prompts written with lens + assault-director. Sound-director tension/sub-bass section proposed.
- **2026-12-02 (evening):** Campaign videos 1–3 made; Girl Running audio rebuilt in CapCut; after-Seedance audio workflow agreed; CapCut audio scripts added. Next: video 4 of at least 10 in a new session.
- **2026-12-03/04:** Car wash ("Loud in Here") finished and posted. Daily Post Content folder built; all story pictures re-filed correctly. FULL PERMISSION made (lens A/B test: lens take clearly better) and posted as the Seed Audio entry; SILENT PARTNER made for Dreamina CPP. Run Scene session fix. Campaign brief read. THE TASTER audio prompt written (4:3). Next: research + test a behaviour/imperfection layer (no skill yet), then THE TASTER pack.
- **2026-12-04 (evening, second Claude account):** Set up account 2 (skills tool-runner, x-post-gate, post-desk with new X selectors, x-post-writer; x-reply-desk). Researched montage/ellipsis + context-fitting incidents; real-moment-director v2 proposed (persona core, incidents that fit, skip time). Next: save v2, then test skip time A/B and prompt C. x-virality-director: old copy in Downloads\Skills, newer one on account 1 (Monday).
- **2026-12-04 (night, account 2):** THE BOXES audio generated by Sammy (34.5 s): "one of the best audios", real overlap worked. Decided: audio is written as a story with no timer (Seed Audio performs freely); timing belongs to the video, cut to the measured audio. Audio split at 21.2 s inside the silence after the slam: part 1 21.3 s, part 2 13.3 s (files in THE BOXES). Image prompts written with LENS (real-film): Maya sheet, Dad (Robert) sheet, living-room location sheet (4 views). Next: Sammy generates the 3 images; then write video prompts part 1 and part 2 timed to the audio parts.
- **2026-12-04 (night, later):** THE BOXES images done and filed (Characters\Maya.jpg, Characters\Dad.jpg, Places\Living room.jpg; full audio saved). Maya sheet good; Dad came out fair-skinned (Sammy's call to keep or redo); room sheet good (map + 3 views, lamp right, door left, coat box centre; mum's photo is fair-skinned). Video prompts part 1 (21 s, argument to the slam) and part 2 (13 s, silence to "let me take the coat") written word-anchored with @Image1 Maya, @Image2 Dad, @Image3 room, @Audio1, lens + lighting locks, end-state handoff between parts. Next: Sammy generates both parts; merge in Clip Desk; judge overlap lip sync, slam, Dad's body, the join.
- **2026-12-04 (night, THE BOXES results):** both parts generated. Audio worked exactly (real overlap). Part 1 camera good. Part 2 camera weak because the draft skipped blocking-director: Dad's sit-down skipped, his close-up frontal with the lamp behind his head (flare over face), Maya's close-up from another side, eyelines not meeting. Part 2 v2 rebuilt with blocking-director (Seedance 2.5 profile, HOLD rhythm): 6 shots timed to the measured audio, matching reverse close-ups with dirty foreground shoulders on one axis (Maya left/door, Dad right/lamp), lamp beside not behind his head, Maya reaction hold in Dad's mid-line breath, one slow push saved for the last line. Lesson: always run blocking-director (and the film-router chain) before writing a video prompt.
- **2026-12-05 (account 2):** Posted Girl Running + THE BOXES; Shorts versions (drama stack, Whisper/script captions) made with Clip Desk via `video tool\tmp\shorts\Make Shorts.bat` into Ready to post, with caption files (YouTube titles under 100 chars: hook + "Dreamina Seed Audio 1.5 @Dreaminaofficial #DreaminaSeedAudio15 #DreaminaAI"). Tomato seller A/B/C comparison edited in CapCut (capcut_edit.py, copy run from $HOME with Drafts mapping). **Great Pitch-Off** rules read on the Dreamina page: post on X/IG/TikTok with @Dreamina_AI #DreaminaAI #DreaminaAIContest, submit via event banner + form https://wj.tiktokv-us.com/q/84690/65qa1i89/ba08/#/ ; closes Dec 6 midnight PST (Mon Dec 7 ~8 am Lagos); top 3 = 350k credits, 10 x 100k; rubric: visuals 25, audio-video 20, character & scene 20, plot & pacing 20, innovation 15. Research: "micro movie" ads (story first, product at the turn). Entry = **THE NOTEBOOK** (16:9 720p, ~30 s): story file `Daily Post Content\THE NOTEBOOK\THE NOTEBOOK - story.md`. Next: Seed Audio prompt, images (Walter, Claire, Lily, notebook prop, dining room), Seedance prompt with full chain.
- **2026-12-06 (account 2): THE NOTEBOOK (Pitch-Off, renamed "Christmas dinner" in prompts because "The Notebook" is a film title and Dreamina flagged "third-party content").** Folder is now a handoff-tool story (movie.json, Characters/cast.json + objects.json with BOOK, Scenes/NB1-NB3). Audio v2 (63 s) split: NB1 0-28.5, NB2 28.5-55.2, NB3 55.2-63.1. NB1 v1 generated and kept (book not closed at end -> NB2 opens on it). NB2 v1 rejected (no STAGE picture: Claire drifted, extra empty plate, eyelines missed, empty-table shot). NB2 rebuilt with STAGE (frame from NB1 at 4 s) + LAST FRAME (reference only) and first shot = insert. Lessons now rules: every next part carries STAGE + LAST FRAME (reference only); first shot of a new part is a different shot (insert); faces must face each other; "empty place" shots are tight close-ups. Next: NB3 ending + product hero shot + end card (brand name or line only - Sammy to decide); merge; post with @Dreamina_AI #DreaminaAI #DreaminaAIContest; submit banner + form before Mon Dec 7 ~8 am Lagos.
- **PLAN FOR THE NEXT PROJECT (agreed Dec 6): test two new continuity references.** (1) Attach a short piece of the previous clip as a VIDEO reference (Seedance R2V reads space, light and positions from it) on top of STAGE + LAST FRAME. (2) A LAYOUT picture: Seedream 5.5 top-down view (ceiling cut away / rooftops) showing where everyone is and faces, made from the STAGE frame, labelled "positions only; look and framing come from the shots". Must match STAGE exactly. Handoff tool already has a "layout" role + stagemap.py / layout_sketch.py. Test one scene with and one without, compare. Research: models hold no 3D memory; chaining the previous clip as a spatial reference is the proven method; flat images only imply 3D.
