---
name: "generation-runner"
description: "Backup only: use when Run Scene fails and Sammy asks Claude itself to run a finished prompt and its reference images on his generator site through the browser."
---

# Generation Runner (backup)

**Helper split (Nov 2026):** the finished prompt and pictures are already decided. Filling the site in the browser goes to a Haiku helper through the **tool-runner** skill; you only step in if it fails twice.

The normal way to generate is **Run Scene** (`Curve Studios/Tools/Run Scene/Run scene.bat`): a free script that fills the site and asks Sammy "Generate?" on the page. Use this skill only when Run Scene fails and Sammy asks Claude to do it in the browser, because every browser step costs credit. If Run Scene failed because a site changed, also offer to fix `Tools/Run Scene/sites.json` so next time is free again.

This method takes a finished generation package (prompt + reference files) and fills it into Sammy's generator site for him. Claude does every step; Sammy gives one "yes" before Generate. Goal: about 7 steps per run, not 30.

## Hard rules
- Never press Generate / Create / Submit without Sammy's clear yes in chat for THIS run. Approval does not carry to the next run.
- Never enter passwords. If a site is signed out, ask Sammy to sign in himself, then continue.
- Never delete anything on the site (past creations, assets, canvases). Removing a test file from the unsent prompt box is fine.
- The prompt goes in exactly as approved. Do not reword, shorten, or add negative lists. If the prompt came from seedance-director, it is already final.
- No cap on the number of reference files. Upload every file the package lists.
- Never approve a sign-in or app-access (OAuth) screen for Sammy; he approves it himself.
- Speak in plain words. No terminal steps for Sammy.

## The generating window (all sites)
- Keep one Chrome window just for generating, visible on screen (it can be small, but not minimized and not behind other windows). When Chrome is hidden, it freezes the page: pages stay black, scripts time out and every step slows down.
- If a page reports itself hidden, stays black, or a script times out, ask Sammy to bring that Chrome window to the front, then continue.

## Fast method (all sites)
1. Do things in one call where possible. Use javascript_tool to read and set several controls at once, and browser_batch for click sequences, instead of click, screenshot, click.
2. Inside scripts, avoid setTimeout waits (a hidden or slow page can stall them). If the page must re-render between two actions, split them into two short calls.
3. Find controls by their text and labels (button text such as "Ratio:", aria-labels, role=slider), never by remembered pixel positions. Sites change their layout.
4. Check the current settings first and change only what differs. Many sites remember the last model, resolution, ratio and length.
5. Sliders: arrow keys are unreliable. Send pointerdown and pointerup on the slider track at the position for the wanted value, or type into the number box if the site has one. Always read the value back.
6. Upload all files in ONE file_upload call, in checklist order. Max 10 MB per call; split only if bigger. Check the file counter or thumbnails after.
7. Prompt boxes: focus the box and insert the whole prompt with document.execCommand('insertText', false, prompt) (works for textareas and contenteditable boxes). Never type a long prompt key by key; Enter can submit. Read it back in the same call.
8. Take one screenshot only, at the end, before asking "Generate?".

## Which browser
- Use **Claude in Chrome** (mcp__claude-in-chrome__*) for any run with uploads. It is Sammy's real Chrome, already signed in, and it has the file_upload tool. The built-in browser cannot upload files.
- Built-in browser is fine for text-only runs and checking results.
- Read the chrome-browser skill before the first Chrome step. Load all Chrome tools in one ToolSearch call, including browser_batch, file_upload, find, form_input, javascript_tool.

## Where the files come from
- file_upload only takes files this session may read: files Sammy attached in chat, files in a folder he connected (Curve Studios on his Desktop), or files in Claude's working directory. In a cloud session, copy files into the working directory (for example /home/claude/) and upload from there; paths under the outputs folder or the raw attachment cache can be refused.
- Sites cannot fetch files from ImagineArt links (blocked), so files must be uploaded, not linked.
- Before uploading, show Sammy the checklist: every file that will go up, in order, with its role (character sheet, voice, STAGE image, LAST FRAME, location, prop).

## Run steps (every site, about 7 tool calls)
1. Confirm the package: site, prompt text, file list, aspect ratio, resolution, duration. Defaults for Sammy: Seedance 2.5, 16:9, 480p unless he says otherwise.
2. tabs_context, then navigate the generating tab to the site's generator page. Check it is signed in (credits visible, no Sign in button). If not, ask him to sign in.
3. One script: confirm the video mode and model, read resolution / ratio / duration, fix any that differ.
4. find the file input, then file_upload all files in one call.
5. One script: insert the prompt, read it back, report the settings and the file count.
6. One screenshot. Tell Sammy: site, model, settings, files uploaded, prompt length, credit cost if shown. Ask: "Generate?"
7. On yes: press Generate once. Report that it started.
8. Optional, if Sammy asks: wait for the render, then download it into his connected folder (ask before downloading, give the file name).

## New site, or a site that changed its layout
- Do the first run carefully: read the page, note the mode switch, model picker, ratio/resolution/duration controls, file input, prompt box, Generate button and where the cost shows.
- After the run, tell Sammy what was found and propose adding a recipe for that site below, and put the same boxes into Run Scene's sites.json.

## Site routing
- **ImagineArt**: use the ImagineArt connector (mcp__Imagine_Art_MCP__*) directly. No browser needed. Check balance first; a failed run for low credits still uses up the uploaded sheets.
- **CapCut website** (www.capcut.com): browser. Seedance 2.5 on the home page (30-second clips). Default site.
- **Flova** (flova.ai): browser.
- **Dreamina** (dreamina.capcut.com): browser.
- **PixVerse** (pixverse.ai): browser.
- Command-line tools, checked and not used: the Flova CLI only talks to Flova's own AI agent (project chat) and cannot lock our exact prompt and settings. The Dreamina CLI signs in to Jimeng, the China version of Dreamina, so it does not use Sammy's Dreamina account or credits.

## Site recipes
- **Flova**: generator page flova.ai/en/generator/, tab "Video Generation". Settings buttons read "Model: Seedance 2.5", "Resolution: 480p", "Ratio: 16:9", "Duration: 28s" and are remembered between runs. Ratio: click the Ratio button, then click the option whose text is exactly "16:9" (it can default to 21:9). Duration: the Duration button opens a slider (4 to 30 seconds, aria-label "Duration:"); send pointerdown and pointerup on the track (the slider thumb's grandparent) at x = left + width*(seconds-4)/26, then read the button text back. References: "Add" tile with a counter like "4/50" and one hidden file input; one upload call with several files keeps order. Prompt box: contenteditable div with class editable-input. No credit cost before Generate; a 28-second 480p Seedance 2.5 clip cost 336 credits (420 before discount). After Generate, the run appears in the history with its files and settings.
- **Dreamina**: Generate view has tabs AI Agent / AI Image / AI Video / AI Audio; pick AI Video (the page can start in AI Agent mode). Model picker shows "Dreamina Seedance 2.5" (also a cheaper "Seedance 2.5 (for preview)" at 480p). Reference mode "Omni reference" takes up to 50 references mixing images, video and audio. Settings row: ratio and resolution in one popup (16:9, 480P), length in a popup with a slider and a number box (type the seconds in the box). Seedance 2.5 at 480p costs about 17 credits per second (28 seconds = 476); the cost shows next to the send button.
- **CapCut website**: home page reads "Try Seedance 2.5 — 30s clips", with a Video / Design switch and a mode button "Agent mode, Standard". Learn the upload control and prompt box on the first run, then add them here.
- **PixVerse**: learn on the first run, then add here.

## If something fails
- After 2 failed tries on the same step, stop and tell Sammy what happened and what you see on the page. Do not keep retrying.