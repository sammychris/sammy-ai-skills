# Material Design 3 and mobile conventions: the numbers

Material Design 3 (Google's design system for Android) is the rulebook underneath the project's DESIGN.md. DESIGN.md wins wherever the two differ (for example, LocalLoop's body text is 15, not Material's 16). Use Material to settle anything DESIGN.md doesn't cover. Units are dp (density-independent pixels, the same physical size on every phone). On a 1080-pixel-wide Android screenshot, 1dp ≈ 2.75 pixels.

## Spacing
- Everything is built on a 4dp base and an 8dp rhythm: 4, 8, 12, 16, 24, 32, 48.
- Screen side margins are 16dp on phones (under 600dp wide).
- Padding inside components is 4, 8, 12, 16 or 24dp.
- Related items sit 4–8dp apart, separate groups 16–24dp, and separate sections 24–32dp.

## Type scale (Material defaults: size / line height, in sp)
| Role | Size / line | Weight | Typical use |
|---|---|---|---|
| Headline small | 24 / 32 | Regular | Page titles on phones |
| Title large | 22 / 28 | Regular | Large section or screen titles |
| Title medium | 16 / 24 | Medium | Card titles, names |
| Title small | 14 / 20 | Medium | Small headings |
| Body large | 16 / 24 | Regular | Main reading text, text field input |
| Body medium | 14 / 20 | Regular | Secondary text |
| Body small | 12 / 16 | Regular | Captions, metadata |
| Label large | 14 / 20 | Medium | Buttons, chips, tabs |
| Label medium | 12 / 16 | Medium | Small labels, nav bar labels |
| Label small | 11 / 16 | Medium | Tiny labels |

- Line height is about 1.4–1.5× size for reading text.
- Letter spacing is never negative on body text. Material's default body tracking is slightly positive.
- Use at most about four sizes and two weights on one screen.
- Text must scale with the phone's font-size setting, so layouts cannot depend on exact text heights.

## Touch and components
| Thing | Standard |
|---|---|
| Minimum touch target | 48 × 48dp (even if the icon is 24dp; add padding or a hit area) |
| Gap between touch targets | at least 8dp |
| Button height | 40dp; one filled (primary) button per screen area |
| Floating action button (FAB) | 56dp; extended FAB 56dp high with icon + label |
| Chip | 32dp high, 8dp corner radius |
| Text field | 56dp high, label above or floating (never placeholder-only) |
| Bottom navigation bar | 80dp high, 3–5 destinations, labels always visible, icon 24dp |
| Top app bar (small) | 64dp |
| List item | one line 56dp, two lines 72dp, three lines 88dp |
| Icons | 24dp standard, 20dp inside dense rows or chips |

## Shape (corner radius)
- 4dp: chips, snackbars
- 8dp: text fields, menus
- 12dp: cards
- 16dp: FABs, large sheets
- Fully round: pills and search bars. Use one radius per component type everywhere in the app.

## Colour roles
- Colour carries meaning, used the same way on every screen: the primary brand colour for main actions and the active state; green for success or done; amber for attention or time-limited; grey for inactive, disabled or expired; red for errors (in LocalLoop, red is also the brand, so errors need an icon and words, never colour alone).
- Text contrast is at least 4.5:1, or 3:1 for large text and for icons and borders.
- Colour is never the only signal; pair it with an icon or a word.

## Navigation conventions
- Bottom nav for 3–5 top-level destinations. The active tab is filled or tinted, and page titles match tab labels.
- Tapping the active tab scrolls its list to the top.
- Every screen below a tab has a back arrow top-left, and Android system back works.
- The main creation action is a FAB or a clearly primary button in the thumb zone.
- Page titles are left-aligned on Android (centred titles are an iPhone habit). Pick one and keep it everywhere.

## Social and feed conventions users already know (X, Instagram, WhatsApp)
- Time: "now", "5m", "3h", "2d" up to 6 days, then "Aug 9", then "Aug 9, 2025" for past years.
- Post header on one line: name · handle or place · time, with a menu (⋮) at the right.
- The content column starts beside the avatar, and the text is the dominant element.
- The action row is compact under the text, with icon and count; a count of 0 shows no number.
- "More" appears only when text is actually cut off.
- Pull to refresh at the top; older content loads as you scroll.
- Tapping a post opens its full thread; the reply box sits fixed at the bottom.
