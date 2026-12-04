---
name: "screen-critique"
description: "Run a seven-part visual critique of a screen and return a prioritized P1/P2/P3 fix list. Use when asked to review, critique or audit a UI screen or screenshot."
---

# Screen critique

Source: workflow adapted from the critique-screen command in Owl-Listener/designer-skills (a much larger suite that installs as a Claude Code plugin; this is a one-skill condensation, not the whole suite).

## Steps

Look at the screen, then check each dimension in turn:

1. **Visual hierarchy.** Where does the eye enter, how does it flow, and do weight and emphasis match importance?
2. **Brand consistency.** Do mood, voice and tokens match the product's brand?
3. **Composition.** Balance, white space, rhythm, grouping (gestalt: proximity, similarity, common region).
4. **Typography.** Scale, readability, consistency, line length, use of a defined scale.
5. **Color.** Contrast ratios, palette coherence, semantic use of color, accessibility (never color alone).
6. **Affordance.** Do clickable things look clickable? Are states visible? Is the main call to action obvious and are actions discoverable?
7. **Information density.** Cognitive load, content priority, scanning patterns, progressive disclosure.

## Prioritize

Collect every issue and rank it:
- **P1 Critical:** breaks usability, accessibility or brand compliance. Fix before shipping.
- **P2 Important:** degrades the experience or creates inconsistency. Fix soon.
- **P3 Polish:** minor refinement for when there is capacity.

## Output

One fix list grouped by priority. Each item has:
- **Issue:** what is wrong
- **Dimension:** Hierarchy, Brand, Composition, Typography, Color, Affordance or Density
- **Fix:** the specific change

End with one paragraph naming the strongest and weakest dimension.