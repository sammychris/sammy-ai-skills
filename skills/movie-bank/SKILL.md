---
name: "movie-bank"
description: "Use when Sammy says find the movie names, title the clips, work on the movie bank or needs-title list, or schedule movie clips from the bank on X."
---

# Movie Bank

**Helper split (Nov 2026):** you decide the titles and write the post words. Reading pages, asking Grok, and scheduling in the browser go to a Haiku helper through the **tool-runner** skill.

Finds the real movie title for each borrowed movie clip in Sammy's bank, writes a caption, and schedules it on X.

## Files (his PC)
Folder: `C:\Users\SAMMY\Desktop\x-scheduler-operator`
- `bank/movie-clip-bank.csv`: every clip. Fill `movie_title`, `new_caption`, `scheduled`.
- `bank/needs-title.csv`: clips still without a title (work highest views first).
- `bank/skits.txt`, `bank/ask_later.txt`: set-aside clips (not movies, or ask Sammy).
- `plans/`: schedule plan files, one per date range.

## Finding the title (in this order, stop when found)
1. His own caption on the clip often already names the movie. Check it first.
2. Read ALL comments on the original post: page through every cursor and open nested reply threads (any reply with replies). People post the title there. Don't stop at the first screen.
3. Existing Grok replies under the post.
4. Only if still nothing: ask Grok under the post ("Grok, what's the name of this movie?" or similar, varied wording), about 12 s apart. Wait for the answer, then compare it with what commenters say.
5. When Grok and commenters disagree, trust a consistent commenter answer and flag it to Sammy. Grok has been wrong before (Night Swim vs Terra, Star Knight vs ХБ 2, M3GAN vs Finley).
6. Not a movie (skit, ad, AI clip) → `skits.txt`. Unsure → `ask_later.txt` and ask Sammy.

If Sammy gives names himself, use them and don't ask Grok again.

## Speed
- Read by GraphQL `TweetDetail` replay, not by opening pages one by one.
- If X returns 429, wait 15 minutes and continue.
- Tell Sammy up front how long a batch will take; he wants batches in about 5 minutes.

## Caption and scheduling
- Caption: his own short opinion or a true fact about the movie, X line-break format, no hashtags. Use x-post-writer and x-virality-director.
- Post as a new post with the clip's `/video/1` link, never a quote.
- Schedule with X's own scheduler. Add the batch to a plan file in `plans/` and mark `scheduled` in the bank.

## Rules
- Show the title list and captions, and get "go" before scheduling.
- Never delete his old movie clips.
- Report in 1-2 lines: how many titled, scheduled, set aside.