---
name: "x-post-gate"
description: "Sammy's quality gate for a batch of X posts about to be scheduled (KEEP / IMPROVE / REPLACE / NEEDS ASSET), and HARVEST of his handoff files into posts. Use before any x-scheduler-operator plan."
---

# X Post Gate

The one checkpoint between a list of posts and X's scheduler. Every post that goes into a plan file passes here first. Its job: **no vague post, no generic post, nothing a stranger can't place.**

Project: `C:\Users\SAMMY\Desktop\x-scheduler-operator\` — read its `CLAUDE.md`, `guides/hooks.md`, `guides/timing.md` before running. Voice rules come from the `x-post-writer` skill (conveying engine + Sammy voice); read it, don't duplicate it.

## Scope law
- Run on **the batch only**: the day's (or session's) text posts + every video caption, typically 15–30 items. Never sweep the whole bank.
- Be thorough on each item — it's a small batch, so accuracy beats speed.
- This gate replaces the per-post `x-virality-director` loop for scheduled text batches. **Video captions** still get the hooks.md rules applied in full here; send a caption to `x-virality-director` only if it's a launch post Sammy cares about most.

## JOB 1 — CHECK (filter, detector, decider)

### Step 1: Detect, per post
Mark each test pass/fail:

**Vague** (reader can't tell what exactly is meant)
- No concrete noun a stranger can picture: a named movie/show/scene, tool, character, place, number, or object.
- Abstract claim with no example ("Research says…", "most creators…", "the hero's journey…") and nothing that pins it down.
- Unnamed referent for a stranger: "my character", "this scene", "the new model" with nothing saying which.
- Question so wide it gets no answers ("Thoughts?", "What do you think?").

**Generic** (anyone could have posted it)
- **Swap test:** put any other movie/creator account's name on it — if nothing changes, it's generic.
- Motivational/proverb shape ("Done is better than perfect", "Your failing era is your second act") with no scene of Sammy's own.
- Debate that's been posted 10,000 times with no new angle (Marvel vs DC, "most overrated movie?") — needs a twist or a specific detail.
- States its own moral / tidy closer / rule-of-three cadence (x-post-writer self-check).

**No voice** (Sammy, 2026-12-07: every post is written as a person with a view, never as AI posting)
- No person behind it: the post only states a rule, a tip or a status update ("Every scene should change something.", "Full test suite passing."). It needs an opinion, a choice, a reaction or something Sammy lived.
- Film-craft point with no film: any craft claim (blocking, pacing, sound, cold opens, cuts) must name a film AND a real moment from it ("Batman walks into the interrogation room holding all the cards. He walks out having lost.").
- Reads like a report or a list of tips, not like a filmmaker talking to people.
- Fix shape: lead with the concrete moment or detail, then the view. Keep his format (line breaks, curly quotes, no long dashes).

**Standard checks** (from the analytics — `guides/hooks.md` is the authority; read it every run)
- **Video captions** must match one of the caption formulas in hooks.md §7 (odd-detail question, name-this, situation line, feeling + title, specific franchise take, own fight clip). 30–60 characters is the sweet spot; over ~150 fails. Movie clips need one reaction emoji that fits the feeling (😂 💀 best, 😭 💔 next; 🔥 alone is weak). Title goes after the hook.
- **Text posts**: the account's history says text alone rarely travels; personal + specific text gets the replies. Prefer posts with a real detail of Sammy's life/work, and suggest an image (film still, own clip frame, screenshot) wherever one would fit.
- For follows: Sammy's own feeling + the title ("One of my favorite movies ever… 🎬 Title").
- Short wins; over ~200 chars must earn it.
- Names the movie/show when it talks about one.
- Movie & clip posts: one strong reaction (😂 💀 😭 💔 🔥) is allowed and helps; Sammy's own reflective/text posts: emoji rare.
- Questions must be easy to answer in a few words.
- Tool names never as the hook (unless the tool is today's news).
- ≤ 280 characters (no Premium).
- Facts with numbers/dates: check they're still true (web search if time-sensitive or from a bank written >2 weeks ago). Mark `[verify]` if unsure.
- `before_posting` says "Personal" → Sammy must confirm it's true for him.
- Strangers can't know Sammy's characters: first mention needs "my detective Noir", "my character Sammy", "my series WRONGWHERE".

**Format checks — every post, text and video (Sammy, 2026-10-26)**
- Strongest line first. On a video post the hook stands alone on line 1 (it's what shows in the feed).
- Natural line breaks; never one block. Blank line between parts (hook / "Inspired by…" / tags).
- Curly quotes “ ” and ’ for dialogue and apostrophes, never straight " '.
- No long dashes (—). Use a full stop, a comma or "…" instead.
- Program tags (video posts only): **only when Sammy says which program the video is for** (Dreamina CPP, CapCut, ImagineArt, Flova, PixVerse…). Exact tag lines, rules and after-posting steps (e.g. the Dreamina form within 7 days) live in `C:/Users/SAMMY/Desktop/Curve Studios/PROGRAM-TAGS.md`; read it, use the format exactly, last line on its own. Format missing there → tell Sammy and ask. Text posts never get tags.
- AI label: not agreed yet — don't add it.

**Batch checks**
- No two neighbouring posts from the same category or with the same opener shape.
- Mix of formats across the day: takes, questions, this-or-that, micro-stories.
- Not more than ~1 in 4 posts about AI tools; the account is about movies + making them.

### Step 2: Decide, per post
- **KEEP** — passes everything.
- **IMPROVE** — fixable: rewrite it. Keep Sammy's idea; add the specific detail (a named scene, real number, real moment, a Lagos detail). Cut morals and tidy closers. Never invent facts or personal experiences — if the fix needs a real detail only Sammy knows, write the slot as `[your real number]` and flag it.
- **Plan-time rewrite:** bank posts are old drafts. When one is picked for a plan, rewrite it to pass every test above; the plan carries the new wording (the bank row can keep the old). Never schedule old wording just because it is in the bank.
- **Personal claims:** opinions in Sammy's voice are fine; invented experiences are not. No "I watched…", "my pick is…", "took me 6 hours and 37 tries" unless it comes from his handoffs, memory or his own words. Drop it or turn it into a question.
- **REPLACE** — generic at the core with no specific version worth having: pick a replacement from `bank/text-bank.csv` (unused, same slot type), then run it through the gate too.
- **NEEDS ASSET** — good post that needs an image to land (or `needs_image = yes`).

### Step 3: Image decision, per post
For every post say one of:
- **None** — text works alone.
- **Make it** (Sammy's own characters/scenes): one-line brief — subject, setting, mood, framing — plus filename `<id>_<short-name>.png`.
- **Find it** (movie stills, posters, real headlines): exact search query, what the frame should show, and note it's a still from the film. Filename as above.
- **Screenshot** (his tools, his timeline, his code, X analytics): what to capture; blur private info.
Only mark an image **required** if the post doesn't land without it.

### Step 4: Output (show Sammy before anything is scheduled)
One table, in schedule order:

| # | Time | Verdict | Final text | Image | Sammy to-do |
|---|---|---|---|---|---|

Then, below the table:
- **Changed** — for each IMPROVE/REPLACE: old → new, one line on why (vague / generic / moral / too long).
- **Sammy to-do list** — images to make or find (with filenames), facts to confirm, personal posts to confirm, `[slots]` to fill.
- **Film facts to check** — list every post that states a film fact (a number, who did what, a behind-the-scenes claim) with the claim in one line, so Sammy can soften any he's unsure of.
- Counts: kept / improved / replaced / images required.

Only after Sammy approves: write the plan JSON, set `used_on` in the bank for every bank post used, and log replaced posts as not used.

## JOB 2 — HARVEST (turn Sammy's work into posts)

Input: one or more HANDOFF files (e.g. `HANDOFF-*.md` in his project folders or Downloads) or a project folder.

1. Read the handoff: Snapshot, Current state, Done, Decisions (and why), Tried and didn't work, Session log.
2. Pull **real moments** only: a problem and how it got solved, a number (hours, clips, tries, files, views), a decision and its reason, a failure, a before/after, a funny or painful detail.
3. Write posts from them, mixing shapes: build-in-public update, note to self, lesson shown as a scene (not a sermon), question to other creators/devs, micro-story, before/after. Length varies: some one-liners, some up to 280. Each post rides on one detail that only exists in Sammy's work.
4. **Privacy filter — process only, never ideas** (Sammy, 2026-10-25). OK to share: challenges, how long things took, back-and-forth, what failed, tools used, lessons, small wins. Never share: story ideas, plots or upcoming episodes, app/product ideas or features (LocalLoop, Circles, etc.), business plans, clients, money, private people, API keys/passwords/emails. If a post needs an idea to make sense, drop it. Also never post anything that suggests automating AI sites (tools that fill or drive a generator site for him) — it reads like a policy violation. Never name a partner platform (Dreamina, CapCut, PixVerse, Flova, ImagineArt) in a negative light; say "an AI video site". If unsure → mark "confirm". Every harvested post is shown to Sammy before it enters the bank.
5. Image per post as in Step 3 (screenshots of the tool/app/clip frame are usually best).
6. Run every harvested post through JOB 1 before showing it.
7. With Sammy's OK, append approved posts to `bank/text-bank.csv` with `id` `H0001…` (continue the highest H number), `source = handoff:<file name>`, `category` (Build in public / Note to self / Making scenes / Software & AI coding / Creator life & X), `before_posting` blank, `used_on` blank.

## Never
- Never run on the whole bank.
- Never invent a fact, number, quote or personal experience.
- Never schedule anything — the gate ends at an approved list. The extension and Sammy do the rest.