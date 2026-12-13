---
name: casting-director
description: "Casts every new character from a numbered face bank (one generated sheet of 16 faces), so no newcomer ever borrows a lead's face. Writes the sheet prompt, cuts and face-checks the sheet, picks the best face number for a role, writes the Seedance PICTURES line with the changes described in words, and checks finished videos for borrowed faces. Use whenever a story needs a new person or a render shows look-alikes."
---

# Casting Director

**Helper split (Nov 2026):** you decide the cast, the style and which face fits. Running `bank.py`, `cast.py` and `face_check.py` goes to a Haiku helper through the **tool-runner** skill, which returns the output as-is.

**The problem:** video models copy faces. A person described only in words takes the face of the strongest picture in the scene. In Nemesis, the Henchman and then the Boss both got the Deadpan One's face.

**Sammy's fix, the face bank:**
1. Generate **one sheet of 16 different faces once** (men; later a women sheet and a children sheet).
2. Number the faces.
3. Every new character gets a face number, and his look for this film (clothes, weight, bald, glasses, scar, poor or rich) is **described in the Seedance prompt**.
4. There are no more per-character images and no image edits. This already works for us: the fat Henchman was reused bald, with glasses and with a scar, just from words.

A woman's face can be made younger in words to play a girl. Sixteen faces combined with descriptions gives unlimited characters, none of whom looks like the leads.

## Files
- `scripts/bank.py`: writes the sheet prompt, ingests the sheet, lists the bank, records castings.
- `scripts/face_check.py`: face-recognition measuring (InsightFace, open source) for pictures and finished videos.
- `scripts/cast.py` and `scripts/slots.json`: the face slots, the believable-person rules and the difference math used to write the sheet prompt.
- **The bank file** (`men.json`, `women.json`, `children.json`) plus the cut faces (`men-01.png` …) and `men-numbered.png`. They live in the project folder and are never deleted.
- **The leads file** (`leads.json`): the series leads' cards. Bank faces must never share a lead's beard or hairstyle.

## 1. Make the sheet prompt (once per sheet)
```
python3 scripts/bank.py prompt --bank men.json --kind men --cast leads.json --style "<series style>"
```
- It builds 16 faces that differ from each other and from the leads:
  - origins spread across the world;
  - ages from 20s to 70s;
  - different builds, hair and facial hair;
  - one natural feature each (freckles, big ears, a mole, a scar, tribal marks).
- Faces are plain and believable. Props like glasses, eyepatches or tattoos are left out, because those get added in words later.
- Everyone is bare-headed in a plain dark shirt, so clothes and hats are free to describe per film.
- It prints **one** image prompt. Sammy pastes it into ChatGPT and makes it as large as possible.

## 2. Ingest the sheet
```
python3 scripts/bank.py ingest sheet.png --bank men.json "THE NERVOUS ONE=nervous.png" "THE DEADPAN ONE=deadpan.png"
```
- Cuts the grid into 16 single faces, doubled in size: `men-01.png` to `men-16.png`.
- Measures every face against the leads' sheets and against the other 15 faces.
- Marks each face:
  - **SAFE**: under 0.30 against every lead.
  - **RISKY**: 0.30–0.45. Use only with strong visible changes.
  - **REJECT**: 0.45 or more. Never use it.
  - **TWIN**: the same face as an earlier number. Only the first one is kept.
- Saves `men-numbered.png`, a contact sheet with numbers and status, for Sammy to look at.

**Why single faces:** the video always gets **one cut-out face**, never the whole 16-face sheet. A reference picture with many people in it makes Seedance invent extra people and duplicates.

## 3. Cast a role
1. Read the bank: `python3 scripts/bank.py list --bank men.json`. It shows each face, its status and who it already plays.
2. Pick the face that best fits the role by age, build, face and origin, taken from the real film the story copies (Brick Top: small, old, sharp). It must be SAFE, or RISKY with strong changes, and not already used in this project.
3. Record it, and get the picture line:
```
python3 scripts/bank.py use 4 --bank men.json --as "THE BOSS" --project "Nemesis" --changes "slimmer, white combover, big round glasses, houndstooth three-piece suit, flat tweed cap"
```
4. In the Seedance prompt:
   - Attach `men-04.png` as its own picture, using the printed line ("use his face only; in this film: …").
   - Keep the changes in that person's own REFERENCES line (`state` in scene.json), nowhere else.
   - The leads' pictures come first.
   - Give the head count in the shot that shows the group ("N people and no one else").

**Rules:**
- **One face, one role per project.** Two roles from the same face look like brothers. `use` warns about this.
- **Signatures stay with their owners.** A newcomer never gets a lead's signature in words either: no thick black mustache next to the Deadpan One, and no light grey suit with a carnation next to the Nervous One.
- **Who needs a bank face:** anyone who speaks, gets a close-up, or appears in more than one shot. Background extras need no picture. Keep them small, in shadow, from behind or out of focus.
- **Every speaker needs his own voice:** his own voice file, or a clearly different voice described in words. Two speakers never share one voice description.

## 4. Check the video
```
python3 scripts/face_check.py video clip.mp4 "THE NERVOUS ONE=nervous.png" "THE DEADPAN ONE=deadpan.png" "THE BOSS=men-04.png" --every 0.5
```
- **WHO IS ON SCREEN:** when each face appears. Compare it with the shot plan. A lead's face in a shot where he shouldn't be means a borrowed face.
- **DUPLICATES:** the same face twice in one frame.
- **TOO CLOSE:** half-borrowed faces.

Faces under masks, stockings or heavy shadow score low, which is expected. Report anything wrong before the clip goes to editing.

## Face math (for reference)
Each face becomes 512 numbers (ArcFace), and two faces are compared on a 0-to-1 scale.
- **Different people:** below 0.30.
- **Same person:** 0.45 or more.

Calibrated on our renders: the Nervous One against the Deadpan One measured 0.13, and the rendered Henchman against the Deadpan One measured 0.56–0.61.

**First use:** `pip install --break-system-packages insightface onnxruntime opencv-python-headless`. The first check downloads the model (about 280 MB).