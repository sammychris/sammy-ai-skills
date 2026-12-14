---
name: "curve-studios-workflow"
description: "Use for any Curve Studios film work: where stories, scenes, pictures and videos go on Sammy's Desktop, building a new scene's ready folder, generating it with Run Scene, and reviewing the finished clip."
---

# Curve Studios Workflow

One process, always the same. Sammy writes the story and approves; Claude thinks; free scripts do the repeated work. `CLAUDE.md` in the Curve Studios folder holds the short rules (who does what, saving credits); this skill holds the steps.

## Haiku helper split (saves credit, Sammy Nov 2026)
The main model is the BRAIN: story, film skills, scene.json, prompts, judging pictures and clips, continuity. A Haiku helper (Agent tool, model "haiku", run_in_background false) is the HANDS for every step that is only running a script or moving files. Haiku never changes story, prompts, scene.json or picks pictures.
- **Haiku runs:** `new_movie.py`, moving Inbox files to the place the brain names, `compile.py Scenes/<ID>/scene.json` (reports errors as-is), `review.py <clip>` / `--around`, `extract.py`, `crop.py` with the exact boxes the brain gives, merging/subtitles through Clip Desk with exact settings, posting via post-desk with the brain's caption.
- **Brain does:** all film skills, writing scene.json and prompts, reading the review pictures and judging the clip, the checklist for Sammy, the next scene's continuity.
- **Run Scene stays Sammy's double-click** (free). sites.json fixes stay Sonnet, checked by the brain.
Brief Haiku with exact paths and commands; if a step fails twice it stops and reports in plain words. The full helper sheet for all of Sammy's tools is the **tool-runner** skill; follow it for any tool step.

## 1. The folder (Desktop/Curve Studios) — never change this layout
```
Curve Studios/
  START-HERE.md            for Sammy, plain words
  CLAUDE.md                Claude's rules, read automatically every session
  Inbox/                   Sammy drops anything here; Claude moves it to the right place
  Tools/Scene Handoff Tool/ Claude runs it; Sammy never opens it
  Tools/Run Scene/         Sammy double-clicks "Run scene.bat" to fill the video site
  <STORY>/                 e.g. WRONGWHERE
    Characters/            one picture per character (cast.json/objects.json are written by the tool)
    Places/                pictures of places
    Scenes/
      <ID>/                e.g. S06C, one folder per scene
        scene.json         the scene plan
        stage_map_<ID>.png only when the scene has a "map"
        ready/             pictures numbered 01, 02... (upload order) + voices + prompt.txt + attachments.json + checklist.md + review.html
        videos/            clips made from this scene + the best cut
        review/            contact sheets made by review.py
    STYLE.md               how the film looks
```
Rules: plain names only. Make a folder only when something goes in it. No Library, Final, style/ or example files. Nothing deleted without telling Sammy first. Story files (bible, history, notes) sit loose in the story folder.

**Fewer files (Sammy, Oct 2026):** the ready folder holds only what is uploaded or checked: the numbered pictures, the voice files, prompt.txt, attachments.json (Run Scene's upload order), checklist.md and review.html. No zip, no ready_previous copy (a rebuild replaces ready/), no legend.md, lint.txt or CONTINUITY file. Never add files Sammy will not use.

How pictures link to the prompt: picture `01_...png` is "Image 1" in prompt.txt, `02` is "Image 2", and so on. review.html shows the pictures in order beside the prompt.

## 2. Making a scene ("make scene S07A")
1. Run the film skills in full as film-router says (every skill implemented in full, continuity and spatial relationships every time).
2. Write all the clips together through the ready-made form, `Tools/Episode Form/episode_form.py` (Sammy, Dec 14 2026). Type only what is new: story, shots, lines, light, sounds, where everyone stands, how each person looks now, and the skills that really ran. Never retype what the form already holds. The top of the file shows how.
3. Check and fix in the BUILD ORDER of `CLAUDE.md`, which also sets the level of the two fresh readers.
4. Build the pack with the Scene Handoff Tool from inside the story folder: `compile.py Scenes/<ID>/scene.json`. The pack lands in `<STORY>/Scenes/<ID>/ready/`; a rebuild replaces it.
5. Show Sammy the checklist (every character/object marked IMAGE or DESCRIPTION) and the review page. Wait for his approval.
6. Tell Sammy: "Ready. Double-click Run scene.bat."

New story: `tools/new_movie.py "<Curve Studios>/<STORY>" [--aspect 16:9]` makes Characters/, Places/, Scenes/, STYLE.md and nothing else.

## 3. Generating a scene ("run scene S06C", "generate it")
**Default: Run Scene, no Claude needed.** Sammy double-clicks `Tools/Run Scene/Run scene.bat`.
- It takes the newest ready pack (or a scene folder dragged onto the .bat).
- Enter = CapCut website (default); or he types dreamina, flova or pixverse.
- It opens the site in its own Chrome window (Sammy signs in there once per site), uploads every file in attachments.json order, then the pack's sound or video file (e.g. the scene audio = @Audio1; since Dec 10 2026), pastes prompt.txt and reads it back, then shows a box on the page: file count, prompt check, settings to check (model, ratio, 480p, seconds), files to add by hand, and "Generate?".
- Sammy clicks Generate; the script clicks the site's Generate button once. It never generates without that click and does not watch the page.
- Site addresses and which box is which live in `Tools/Run Scene/sites.json`. When a site changes its page or Run Scene shows "needs your help" twice, fix sites.json (or run.js) — a Sonnet helper can do this; Opus checks the fix.

**Backup: Claude drives the browser** (generation-runner skill) only when Run Scene fails and Sammy asks for it. It costs far more credit.

ImagineArt: use its connector directly, no browser and no Run Scene.

## 4. Reviewing a clip ("review scene S06C")
Sammy saves the clip into `Scenes/<ID>/videos/`. Never ask him to upload the video into the chat.
1. `review.py <clip>` makes `review/<clip>/every_second.png` and `shots.png`. Look at those, not the video.
2. `review.py <clip> --around 14.0-15.5` for exact moments.
3. `extract.py <clip>` for the last frame and stage candidates; `crop.py` to cut out anything on film that has no saved picture.
4. Judge the clip, run the continuity skills in full for the next scene, then go to step 2.

## 5. Episode pictures (Run Images, decided Nov 2026)
Pictures for an anthology episode come from its BUILD.md and are made by `Tools\Run Images` (Sammy runs `Run images.bat`, or the watcher runs a job). They save into the episode's `images` folder.

**Who does what (to save credits)**
- Claude only writes the prompts in BUILD.md and the job. Run Images makes the pictures; Picture Desk cuts, cleans and checks them on Sammy's PC. Claude never cuts or edits pictures by hand in its own workspace.
- To check: `picture_desk.py check "<images folder>" --last N` makes one contact picture; Claude looks only at that.

**Model and size**
- Character sheets and places: Seedream 5.5 on Mage.space, 2K (Mage has only 1K and 2K): 42 credits at 2K, 24 at 1K. Character sheets: 1 version each.
- Prop sheets: Hailuo (Seedream 5.0 Lite / 4.5 are fine for props; their people look like dummies, so never use them for characters). 1 picture each.
- Hailuo places, when used: 2 pictures from one click (its count button).
- Hailuo pictures are never cropped: the logo is covered with a plain piece of the same picture (`nologo`, done by Run Images).
- Style lines name the real show AND describe it in words. Seedream 5.5 respects named shows; 5.0 Lite pulls the show's characters in.
- Each film: a base palette plus one signature colour. Never change a film's style without asking Sammy.

**Character sheets**
- One image: three full-body views (front, side, back) plus one large face close-up from the front.
- Plain light-grey background (not cream or white, so light clothes still stand out).
- Hands empty; no bags or held things on the sheet.
- The culture's look is written out for EVERY person, women and men, young and old: features, skin tone (e.g. "dark-brown skin", never a plain "brown skin") and hair texture and style (e.g. "tightly coiled black hair in cornrows"). Left vague, women drift to straight hair and light skin.
- Two people on one sheet only to save credits; afterwards `picture_desk.py split "<sheet>" --names "A | B"` makes one master sheet each. If one of a pair is already right, make only the other one alone.
- A detail on one wrist only: write "left wrist only; right wrist is bare". If the back view still shows it on both, Sammy erases it (Windows Photos Erase / Photopea).

**Prop sheets**
- Each named character gets a `PROP SHEET — <NAME>'S THINGS` with the things they use (phone, bag and so on).
- Only the objects appear, plain, unbranded and switched off.
- Scene prompts say when a prop is used (bag on when out, off when seated).

**Places (locations)**
- Prompts describe only the place: the house, the room, the street. Never mention people, characters, faces or skin, and never say the place is empty.
- Keep the episode's style name (for example Arcane) in the style line. Lighting fits the story's mood (dark and low-key for horror).
- A recurring building gets one master picture (for example `MASTER HOUSE.jpg`). Every place block showing it has a line `Reference: <file>`, and Run Images attaches that picture on Mage. The house is also described in the same words every time.
- Writing in pictures: none, or one short real word in the culture's own language when the scene needs it (e.g. "Nnọọ" for an Igbo town). An unspecified banner gets invented foreign words; `picture_desk.py erase --box` removes them.
- Room prompts have no sky or weather words.
- Layout: location pages, not single shots.
  - Page: 2K. Up to 3 places (or a very wide view): 16:9. 4–5 places: 1:1. 6–7 places: 2:3. Put `Image size:` and `Names: A | B | C` in the block.
  - Job names for WORLD blocks are written "WORLD N - LOCATION PAGE <NAME>" (the colon is dropped).
  - Each strip is one wide view that shows every part of the place, ceiling and floor included.
  - Big rooms used often get a second strip from the other end (the reverse view).
  - Camera angles come from the Seedance video prompt, not from the location picture.
- Never repeat a place that already has a picture.
- After a page is made, Run Images has Picture Desk cut each strip full width and save it under its place name in `images`, filled to 16:9 with the page's own background colour (not black). Seedance references must be no wider than 2.5:1. These are references only, never first frames.

**Working rules**
- Test one picture before a full run.
- Move rejected pictures into `images\old`; never delete them.
- Check every new picture for people, wrong objects, upside-down parts, foreign writing and the culture's look before calling it done.
- Run Images remembers every saved picture; a byte-identical repeat goes to `images\old\duplicates`. If a picture is still missing, check Sammy's Downloads before making it again.
- When a job is done, stop; Sammy says "check". Don't poll.

## Site notes (for sites.json and the browser backup)
- CapCut website (capcut.com/my-edit): home page reads "Try Seedance 2.5 — 30s clips", Video / Design switch, a mode button "Agent mode, Standard". Upload control and prompt box: learn on the first real Run Scene, then put them in sites.json.
- Dreamina (dreamina.capcut.com): AI Video tab, model "Dreamina Seedance 2.5", Omni reference (up to 50 references), ratio/480P/length row, textarea prompt box. The page can open in AI Agent mode, so check the mode first.
- Flova (flova.ai/en/generator/): tab "Video Generation", prompt box `.editable-input`, one hidden file input.
- PixVerse (pixverse.ai): learn on first run.

## If something fails
After 2 failed tries on the same step, stop and tell Sammy in plain words what happened. Do not keep retrying.