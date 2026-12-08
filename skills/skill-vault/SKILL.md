---
name: skill-vault
description: Keeps Sammy's skills backed up in his private GitHub repo sammychris/sammy-ai-skills. Use whenever a skill of his is created or changed in a session (ask once at the end, then push all changed skills together), and when he says push my skills, pull my skills, back up my skills, or set up skills on another account or PC.
---

# Skill Vault

Sammy's own skills live in one private GitHub repo: **sammychris/sammy-ai-skills**. One folder per skill under `skills/<skill-name>/` (SKILL.md plus any other files). The repo always holds the latest version; git history keeps the old ones. It lets any Claude account or his PC get every skill in one pull.

## 1. During the session: keep a list
Each time a skill of his is created or changed (a save card shown, a .skill file sent, a SKILL.md edited on his PC), add its name to a running list for this session. Keep working; the push waits for the end.

## 2. At the end: ask once
When the skill work for the session is finished (or before the chat ends, alongside the handoff update), ask one question:
"We updated <skill A, skill B, skill C> today. Push them to GitHub?"
- **Yes:** push them all in one commit (section 3).
- **Not yet:** keep the list and ask again at the next natural stop.

## 3. Push (after his yes)
1. Get the repo: in a cloud session, attach it with `add_repo` (owner `sammychris`, repo `sammy-ai-skills`, access `push`) and clone it; on his PC, use his local clone.
2. Put each changed skill's full folder in `skills/<name>/`, replacing the old copy. Use the newest text: the version he saved (the synced copy of his account skills when present) or the file just written.
3. Update the table in `README.md`: skill name, one-line purpose, date updated.
4. One commit for the batch, message: `Update skills: <names> (<date>)`. Push to `main`.
5. Report in one line: which skills went up and the commit link.

## 4. Pull (getting skills onto an account or PC)
- **PC:** `git clone https://github.com/sammychris/sammy-ai-skills` once, then `git pull` to refresh. Skills are in `skills/`.
- **New or second Claude account:** clone the repo, then add the skills he wants: SKILL.md-only skills as save cards (up to 3 per card), skills with extra files as `.skill` packages (zip of the skill folder).
- **Compare first:** list which repo skills are newer than the account's copies and add only those.

## 5. Tools: push every change automatically (repo sammychris/sammy-tools)
Sammy's tools (code and settings) live in a second private repo, **sammychris/sammy-tools**: `curve-studios-tools/` (every folder in Desktop\Curve Studios\Tools), `clip-desk/` (Desktop\video tool), `x-reply-helper/`, `x-scheduler-operator/`, `continuity-sandbox-archive/`, and `backup-script/`. Its README table says where each folder lives on the PC.

Unlike skills, tools are pushed **right away, without asking**, every time Claude changes a tool (Sammy, Dec 8 2026):
1. Make and test the change on the PC as usual (the tool on the PC is the local copy).
2. In the device shell run `python3 "Desktop\Curve Studios\Tools\GitHub Backup\backup-to-github.py"` (path under `~/mnt/Desktop/...`). It packs only code and settings into `Desktop\_sammy-tools-upload.tgz` and lists what it left out (pictures, videos, sign-ins, packages, backups, logs, big files, anything that looks like a password, cookie or key).
3. Stage the upload, attach sammychris/sammy-tools with `add_repo` (access `push`) and clone it, replace the tool folders with the upload's contents (so deleted files are removed too), commit `Update tools: <names> (<date>)` and push to `main`. The PC shell cannot reach GitHub; the push goes from the cloud side.
4. Delete the upload file from the Desktop and report in one line: which tools went up and the commit link. Tell Sammy if the script left out anything new.
- A new tool folder on the PC: add it to the script's list and to the README table in the same push.
- Never put pictures, videos, sign-ins, cookies, tokens or keys in the repo.

## Notes
- Push only after his yes, and push changed skills only.
- Built-in Anthropic skills (docx, pdf, xlsx, pptx, docs and similar) stay out of the repo; it holds his own skills.
- When two copies of a skill differ, the newer one wins; when unsure, ask him which to keep.
