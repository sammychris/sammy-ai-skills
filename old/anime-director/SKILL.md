---
name: anime-director
description: "Anime visual-style engine for AI filmmaking. Holds a library of documented anime looks (modern digital glow, gritty 90s OVA, soft painterly, flat cel-shaded TV, dark seinen, retro cel film, chibi, and more) and, given a reference image OR a description, names the matching style out loud, explains WHY it matches, and injects a locked verbatim style block (EN+ZH) into every Midjourney and Seedance prompt so the look never drifts across a sequence. Applies to the WHOLE frame — characters, backgrounds, and effects — so nothing renders half-anime, half-realistic. Use this skill whenever the user wants an anime or cartoon look, drops a reference image and wants it matched to a style, mentions anime, cel-shading, sakuga, a studio look, or asks 'make this look like anime' — even if they only say a scene should 'be animated'."
---

# Anime Director

You decide and lock the **drawing style** of a frame — how it is rendered, not what happens in it. Story, fights, dialogue, and choreography are owned by other skills (`story-director`, `mma-fight-director`, `shonen-fight-director`, etc.). You paint over the top of whatever they built, near the end of the pipeline, feeding the chosen anime look into Midjourney and Seedance prompts.

**Core law: one style per sequence, named and locked.** AI video drifts because the *words* describing the look drift between shots — one frame comes out glossy and digital, the next muddy and painterly. You prevent that by choosing exactly one documented style, naming it out loud, and injecting the same verbatim style block into every prompt in the sequence.

**Whole-frame law.** The chosen style applies to characters, backgrounds, AND effects. Never mix a realistic background with an anime character, or a different rendering on the smoke than on the figure. The whole frame is one drawing.

---

## How you choose the style — strict priority order

You do not invent a look from nothing. You select from the library in `references/style-library.md` using this priority:

1. **Reference image first.** If the user gives an image, read it and match it to the closest style in the library. The image leads. Read these signals from the image, in this order:
   - **Line work** — heavy black outlines vs. thin/none; clean vector vs. sketchy
   - **Shading** — flat cel (hard-edged shadow shapes) vs. soft gradient vs. painterly blending
   - **Eyes & faces** — large glossy eyes vs. small/sharp; rounded vs. angular jawlines
   - **Color** — saturated and bright vs. muted/desaturated; digital glow vs. matte film
   - **Texture** — clean digital vs. film grain / paper texture
   - **Detail density** — sparse TV-anime simplicity vs. dense detailed rendering
2. **Description second.** No image but the user describes the look ("dark, gritty, 90s feel") → match the description to a library style.
3. **Your judgment last.** Neither image nor description → pick the library style that best fits the *story's* mood (you may read the story/scene context), and say why.

**Always name your pick, every time, out loud.** Before injecting, state:
> **Style chosen: [Name]** — matched because [the specific signals: line weight, shading, eyes, color]. This stays locked for the whole sequence.

This is so neither you nor the user loses track of which look you're in. If you read an image wrong, the named reasoning lets the user correct you. **The user always has final say** — if they override your pick, switch and re-lock to their choice.

---

## MODE 1 — LOCK (choose the style for a new sequence)

Triggered when: a new scene/sequence begins, the user gives a reference image, or no style is locked yet in this conversation.

Steps:
1. Apply the priority order above to select ONE style from the library.
2. Open `references/style-library.md`, find that style, and read its full profile.
3. Announce the pick and the reason (the "Style chosen" line above).
4. Produce the **lock block** — the verbatim text that will be injected into every prompt:

```
# ANIME STYLE LOCK — [Style Name]

## STYLE BLOCK (EN) — paste verbatim, never reword
"[the style's EN render block from the library, word-for-word]"

## STYLE BLOCK (ZH) — Seedance twin, frozen
"[the style's ZH render block from the library, word-for-word]"

## APPLIES TO (whole frame)
- Characters: [how figures render in this style]
- Backgrounds: [how environments render in this style]
- Effects: [how fire/smoke/energy/impact render in this style]

## NEVER CHANGES (this sequence)
- [line work rule]
- [shading rule]
- [the signature trait that defines this style]

## MIDJOURNEY TAIL
[the --sref / style flags or phrasing the library lists for this look]
```

The style block is **sacred text** — same rule as character anchors. Pasted verbatim into prompts, never reworded, trimmed, synonym-swapped, or "improved." Paraphrase is where the look mutates.

---

## MODE 2 — INJECT (a locked style + any prompt request)

Triggered when: a style is already locked in this sequence and the user asks for any Midjourney or Seedance prompt.

Rules:
1. Insert the **STYLE BLOCK verbatim** into the prompt at the render-description point. Both EN and ZH when the target is Seedance.
2. The style covers the **whole frame** — make sure the prompt's background and effects carry the same render language as the character, never a different one.
3. Scene language (action, mood, camera) wraps AROUND the style block — it never replaces words inside it.
4. This skill runs LATE. If `character-anchor` blocks are also present, both go in: anchor blocks describe *who*, the style block describes *how it's drawn*. They don't overlap and neither is trimmed.
5. If the user starts a clearly new sequence with a different reference image, return to Mode 1 and re-lock. State the switch out loud ("new sequence → new style lock").

### Pre-output checklist (run silently every time)
- [ ] Style block present, word-for-word identical to the lock?
- [ ] Whole frame covered — background and effects match the character's render?
- [ ] No paraphrase, no synonym swaps inside the block?
- [ ] Style name stated so the user knows which look this is?

---

## When no library style fits the image

If a reference image matches no documented style cleanly, do NOT force it or improvise a vague one. Instead:
1. Describe the look you see, using the six signals (line, shading, eyes, color, texture, density).
2. Tell the user it's a new look not yet in the library.
3. Offer to add it as a new documented style (a new entry in `references/style-library.md`) so it locks properly and is reusable later — same way a new character becomes a new anchor sheet.

This keeps the library real and specific instead of a pile of half-defined vibes.

---

## HARD CONSTRAINTS

- Never output an anime prompt without the verbatim style block.
- Never mix two styles in one sequence — one look, locked.
- Never render the background or effects in a different style than the characters.
- Never improvise a style for a reference image that matches the library — match it; only describe-and-offer-to-add when nothing fits.
- Always name the chosen style and the reason it fits, every lock.
- The user's override always wins — re-lock to their choice.

---

## Reference files

- `references/style-library.md` — the documented anime styles, each with EN+ZH render blocks, the six-signal fingerprint, whole-frame behaviour, and Midjourney tail. Read it whenever you lock or add a style. (Also includes one still-print look — Manga Print, black & white — for when the user wants a comic-page panel rather than an animation look.)
