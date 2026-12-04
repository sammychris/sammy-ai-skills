---
name: "ui-refactor"
description: "Tactical UI design guide for fixing layouts, choosing colors and fonts, and making cluttered interfaces look professional. Use when asked to make something look better or build a design system."
---

# UI Refactoring and Design

Source: adapted from LovroPodobnik/refactoring-ui-skill (the five reference files are included below). Tactical rules that favor clarity, hierarchy and systems over artistic talent.

## Core workflow

1. **Feature first.** Do not start with a shell (nav bars, sidebars). Start with the specific feature (the search form, the contact card).
2. **Low fidelity.** Ignore color, shadows and fonts at first. Solve layout and spacing in grayscale.
3. **Define systems.** No arbitrary values. Set restrictive scales for spacing, type and color right away.
4. **Refine.** Apply the tactics below for hierarchy, depth and polish.

## Quick heuristics

- **Limit choices.** If you cannot decide between two options, constrain the input to a predefined scale.
- **Personality.** Serious/elegant: serif fonts, sharp corners, gold or blue, formal language. Playful/friendly: rounded sans-serifs, large radius, pink or orange, casual language.
- **Complexity.** Design the happy path first, then iterate for edge cases.

## Hierarchy and focus

- **Size is not everything.** Use weight (600/700 primary, 400 secondary; avoid below 400) and color (dark primary, grey secondary, lighter grey tertiary). Keep a date readable but light grey rather than tiny.
- **De-emphasize to emphasize.** If the primary element does not stand out, weaken competing elements: remove backgrounds from secondary sidebars, soften inactive nav items.
- **Labels.** Avoid "Label: Value". Combine ("12 left in stock") or drop the label when the format is obvious (email, phone, price). When labels are required, make them small, light, uppercase with letter-spacing and emphasize the data.
- **Visual vs document hierarchy.** h1/h2/h3 semantics do not dictate visual style. Section titles are often just small, subtle labels.
- **Balance weight and contrast.** Give icons a softer color next to text. If a 1px border is too subtle, make it 2px instead of darker.
- **Buttons by hierarchy, not semantics.** Primary: solid, high contrast. Secondary: outline or low contrast. Tertiary: link style. A non-primary Delete is a secondary or tertiary link; use big red styling only in the confirmation modal.

## Layout and spacing

- **Spacing system.** No arbitrary values. Use a scale where no two values are closer than about 25%: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. Need more space? Take the next value; not enough, jump two.
- **White space.** Start with too much, then remove. Space between groups must be larger than space within groups.
- **Sizing.** Do not fill the screen because you have 1400px; if a form needs 600px, use 600px. Grids are overrated: sidebars usually fixed width, main content flexes.
- **Responsive.** Use max-width, not percentages. Do not use em for layout widths. Large elements shrink faster than small ones on mobile.
- **Density.** Dense UIs (dashboards) are fine as a deliberate choice. If a form feels narrow, move supporting text to a side column instead of widening inputs.

## Typography

- **Hand-picked type scale**, no fractional pixels: 12, 14, 16, 18, 20, 24, 30, 36, 48, 60, 72. Use px or rem, not em, for font-size.
- **Fonts.** Safe bet: neutral sans-serif (system stack, Helvetica, Roboto). Choose fonts with 5+ weights. Avoid condensed fonts with short x-heights for body text.
- **Line height is inversely proportional to font size and line length.** Body about 1.5 to 1.7; large headings about 1.0 to 1.2. Optimal line length 45 to 75 characters.
- **Alignment.** Left-align by default. Avoid justified text on the web. Center only short headlines or 2 to 3 line blocks. Right-align numbers. Align mixed sizes on a row by baseline.
- **Letter spacing.** Tighten large display text slightly; add tracking to all caps.

## Color

- **Use HSL.** Hue 0 to 360, saturation = vividness, lightness 0 to 100.
- **Build a full palette.** 8 to 10 greys (tinted slightly cool or warm), 5 to 10 shades of the primary, and multiple shades of semantic colors (red, yellow, green) for backgrounds versus text.
- **Shade curves.** Do not only change lightness. Increase saturation at very light and very dark ends. Rotate hue slightly: darker shades toward blue/purple/red, lighter toward yellow/cyan.
- **Contrast.** WCAG 4.5:1 for normal text. If white on a colored background is hard to read, flip it: dark text on a light tint (light red with dark red for errors). Rotate hue to gain contrast rather than going to black.
- **Color blindness.** Never rely on color alone; add icons or text labels to status colors, graphs and alerts.

## Depth, images and polish

- **Light from above.** Raised elements: light top border, dark bottom shadow. Inset wells: dark top shadow, light bottom border.
- **Elevation system.** Define about 5 shadows: small and tight for buttons, medium for dropdowns, large and diffused for modals. Combine a large soft ambient shadow with a tight dark one.
- **Flat depth.** Overlap elements (a card half over a colored header). Lighter feels closer, darker feels farther.
- **Text on images.** Semi-transparent dark overlay, lower the image contrast, or desaturate plus multiply with a brand color.
- **Scaling.** Do not scale icons up (enclose small icons in a shape). Do not scale screenshots down (recreate simplified versions or crop to detail).
- **User content.** Control aspect ratios (object-fit: cover) and add a subtle inset shadow to prevent color bleed.
- **Finishing touches.** Replace default bullets with check icons, style link underlines, add a 4px colored accent border to bland cards, break large white areas with subtle patterns. Never leave an empty state blank: add an illustration and a primary call to action ("Create your first project").