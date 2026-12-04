---
name: project-handoff
description: Living HANDOFF file for real project work only (coding projects, the movie/AI video series), or when a HANDOFF file is uploaded. Not for quick questions, casual chat or one-off tasks.
---

# Project Handoff

Keep ONE living Markdown file per project that records where the work stands, so a fresh session (Claude, ChatGPT or anything else) can pick up exactly where the last one stopped without re-reading the old chat. This saves the user's credits: long chats are expensive, and a short handoff in a new chat is cheap.

The file is updated in place as work happens. It is never rewritten from scratch, and history is never deleted.

## When to trigger (and when not to)

**Trigger** only when one of these is true:
- The user uploads or pastes a HANDOFF file.
- The user is doing real, multi-step work on a **coding project** (building, fixing, changing code over several steps).
- The user is doing real, multi-step work on the **movie / AI video series** or another ongoing creative project (planning clips, reviewing videos, writing captions or prompts, tracking results).
- The user asks for a handoff ("make a handoff", "update the handoff", "I'm stopping").

**Do NOT trigger** for:
- Quick questions, explanations, advice, or casual chat.
- One-off tasks that end in one or two replies (one caption, one quick fix, one install question).
- Anything unrelated to an ongoing project.

**When unsure, wait.** Don't create a file on the first message. Create it at the first real project event: a decision, a new file, clip or code, or a plan with next steps. If that never happens, no file is made.

## Start of a session

- **A HANDOFF file was uploaded or pasted:** read it fully. Reply with a 3-line recap (where we are, the immediate next step, any open question), then continue. Don't re-ask anything the file answers.
- **No handoff yet and the trigger rules above are met:** create `HANDOFF-<project-slug>.md` and pick a mode:
  - **Coding mode** for software projects.
  - **Creative mode** for the movie series, videos, captions, content and other creative work.
  Ask once only if you truly can't tell which project or mode it is.

## Recording changes

Record everything the next session would need. Record when:
- a decision is made or changed
- a task is finished, started or dropped
- a file, clip, asset, prompt, caption or piece of code is created or changed
- a result, number, error or test outcome comes in
- something is tried and fails (keep the error text or the reason)
- the plan, goal or next step changes

Don't record small talk, thanks, or questions that change nothing.

**After recording, deliver the updated file:**
- **In the chat app:** send the updated file to the chat every time, with the same filename, and a caption of one line saying what changed (e.g. "Handoff updated: added Ep 2 caption"). If several changes happen in one reply, do one update and one send at the end of that reply. No other narration about the handoff.
- **In Claude Code (terminal, VS Code, desktop Code tab):** the file lives in the project root. Edit it in place; don't send it. End the reply with one line: "Handoff updated: <what changed>."

## Knowing when to start fresh

Watch for these signals:
- About **25–30 back-and-forths** of mostly text.
- About **10–15** once videos, images, large files, long documents, or heavy research (many searches, repos, big outputs) are in the chat.
- The user **switches to a different task or project.**
- You notice you're **losing earlier details**, repeating yourself, or contradicting the handoff.
- **Claude Code:** a context warning appears or auto-compact is close. Suggest it around 60–70% full.

When a signal fires: make sure the handoff is current, deliver it, and say ONE line:
- **Chat app:** "This chat is getting long. Start a new chat and upload this handoff to save credits."
- **Claude Code:** "Context is getting full. Run `/clear`, then say 'continue from HANDOFF-<slug>.md'."

Say it once. If the user keeps going, don't repeat it until about 15 more exchanges, or another signal.

## Update rules

- **Update in place:** "Current state", "Next step" and "Open questions" always show what's true NOW.
- **Add, never erase:** "Done", "Decisions", "Tried and didn't work" and "Session log" only grow. When a decision changes, keep the old line as `~~old decision~~ (changed YYYY-MM-DD: reason)` and add the new one.
- Bump **Last updated** every time.
- **Be concrete:** real names, numbers, file paths, exact commands, exact captions and prompts. "Worked on captions" is useless; paste the caption.
- **Only the truth.** Never invent progress.
- Capture the user's **unanswered questions word for word.**
- The user uses voice dictation. **Fix obvious mistranscriptions** of names, tools and handles, and mark unconfirmed spellings as TODO.
- **Never store** passwords, API keys, tokens, card or account numbers.
- **Keep it under ~250 lines.** Past that, move old session-log entries and finished details into `HANDOFF-<project-slug>-archive.md`, link it at the bottom, and never delete them.

## Template: Coding mode

```markdown
# HANDOFF: <Project name>  (coding)

**Last updated:** YYYY-MM-DD
**To continue:** upload this file to a new chat (or in Claude Code, say "continue from HANDOFF-<slug>.md").

## 1. Snapshot
What it is, the goal, the stack, and where it runs. 3-6 lines.

## 2. Current state (read this first)
What works, what's broken, what's blocking.

## 3. Next step
**Immediate next action:** <one exact action>
Then:
1. ...

## 4. Done — don't redo
- [x] <item, with file paths and evidence>

## 5. Decisions (and why)
- **<decision>:** <reason>

## 6. Tried and didn't work
- <approach> — <exact error or reason>

## 7. Files changed
| Path | What changed |
|---|---|

## 8. How to run and test
```
<exact commands>
```
Expected result: <what success looks like>

## 9. Open questions
- <verbatim>

## 10. Session log (append only, newest at bottom)
- **YYYY-MM-DD:** <1-3 lines>
```

## Template: Creative mode

```markdown
# HANDOFF: <Project name>  (creative)

**Last updated:** YYYY-MM-DD
**To continue:** upload this file to a new chat and say "continue from my handoff."

## 1. Snapshot
What the project is, the goal, the audience, the style. 3-6 lines.

## 2. Current state (read this first)
Where we stopped and anything blocking.

## 3. Next step
**Immediate next action:** <one exact action>
Then:
1. ...

## 4. Done — don't redo
- [x] <item>

## 5. Decisions (and why)
- **<decision>:** <reason>

## 6. Tried and didn't work
- <approach> — <what happened / what we learned>

## 7. Formats, templates and prompts
Caption templates, hook formulas, style rules, research prompts, checklists. Paste them in full.

## 8. Idea bank
Approved ideas, top picks, rejected ideas (with the reason).

## 9. Clips and assets
| # | Title / moment | Source | Format | Status | File |
|---|---|---|---|---|---|

## 10. Results
| # | Posted | Views (24h) | Likes | Reposts | Notes |
|---|---|---|---|---|---|

## 11. Open questions
- <verbatim>

## 12. Session log (append only, newest at bottom)
- **YYYY-MM-DD:** <1-3 lines>
```

Write "None yet" in any empty section rather than removing it.
