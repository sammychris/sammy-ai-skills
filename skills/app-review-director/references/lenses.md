# The nine lenses: full question list

Go through every lens for every screen. A question that doesn't apply to a screen is skipped silently; a question you can't answer from the evidence goes under "Not checked".

## Contents
1. First-time user
2. Goal fit
3. Business and conversion
4. Hierarchy and spacing
5. Material 3 and mobile conventions
6. States and edge cases
7. Words
8. Lagos reality
9. House rules
Cross-screen consistency
Code checks (when the repo is available)

---

## 1. First-time user
- In 5 seconds, can a stranger say what this screen is for?
- Is there one obvious next action? Where does the thumb go first?
- The four-question test: What app is this? What screen am I on? What can I do here? How do I go back? (Grade "what app" only on entry screens like tab roots, the first launch, or a shared link landing.)
- Does anything need explaining that the screen doesn't explain (icons with no labels, jargon, unexplained badges)?
- Would the user trust it enough to act (real names, real places, real activity)?
- Does the screen feel alive: recent activity, real people, fresh content? Or dead: old posts, zero counts, empty space?

## 2. Goal fit
- What is this screen's job in the product (see the project profile)? Does the layout serve that job first?
- Is the thing people came for (the post, the business, the answer) the most visible thing?
- Does anything work against the product goal (like making the community look empty, hiding who posted, or burying the way to post)?
- Is anything on the screen that doesn't serve a user goal (developer notes, placeholder text, duplicate information)? Remove it.
- Does the screen push the user toward the core loop (post → get a response → come back)?

## 3. Business and conversion
See `business-conversion.md` for the full checks. In short:
- Exactly one primary action per screen, visually stronger than everything else.
- Count taps from opening the app to reaching the goal (post, reply, contact a business). Every extra tap loses people.
- What would stop someone at this step: fear, confusion, effort, cost?
- Offers and businesses: is contact one tap away (WhatsApp)? Are there trust signals (real name, area, Helpful count, how long they've been on the app)?
- Empty screens are invitations with a clear action, never apologies.

## 4. Hierarchy and spacing
- **Priority:** List the elements from most to least important for this screen's job, then check that visual weight (size, darkness, position) follows the same order. Content beats labels, and values beat their labels (for example, "Yaba" matters more than "Home community").
- **Chrome before content:** Count the separate rows (date line, name, location, tag, status) that sit before the actual content. More than two on a feed card is too many; merge them onto one line.
- **Spacing scale:** Every gap should be on the 4/8dp scale (4, 8, 12, 16, 24, 32). Estimate from the screenshot (pixels ÷ ~2.75 on a 1080-wide Android screenshot).
- **Grouping:** Related things sit closer together than unrelated things. A gap between groups should be roughly twice the gap inside a group.
- **Rhythm:** Are equal things spaced equally (list items, cards, action icons)? Does the same element keep the same spacing on every card?
- **Text comfort:** Letter spacing at 0 or the Material default (never squeezed), and line height about 1.4–1.5× the font size. Look for cramped words and lines touching.
- **Type discipline:** At most about four text sizes and two weights per screen. Headings use one font family.
- **Empty space:** Are there big dead gaps (like between text and the action row) while other areas are cramped?
- **Borders and lines:** Is each divider or border doing a job? Are borders the same thickness and colour everywhere?
- **Alignment:** Is there a shared left edge? Is centred content only used for short empty or error states, with their buttons centred too?

## 5. Material 3 and mobile conventions
See `material3-mobile.md` for the numbers.
- Touch targets are at least 48×48dp, including small icons (use padding or hit area, not bigger icons).
- Component sizes are standard: buttons 40dp high, chips 32dp, text fields 56dp, FAB 56dp, bottom nav 80dp, top app bar 64dp.
- Side margins are 16dp on phones.
- Bottom navigation has 3–5 destinations, always shows labels, and has a clear active state.
- The main action sits in the thumb zone (lower half).
- Time formats follow social-app convention: "now", "5m", "3h", "2d", then a date ("Aug 9"), with the year added for past years.
- Singular/plural are correct.
- Android back and swipe-back behave; each screen has a visible way out.
- Lists can be pulled to refresh, and long lists load more as you scroll.
- Content stays clear of the notch, status bar, and system navigation bar (safe areas).

## 6. States and edge cases
For each data screen, check which of these are designed:
- **Loading:** skeleton shapes for content (not only a spinner), shown after about 300ms.
- **Empty:** says what goes here and gives the action to fill it.
- **Error:** honest cause, a retry button, and no blame on the user's connection unless it really is the connection.
- **Offline:** shows cached content with an "offline" banner where possible.
- **Very long text:** long names, long places, long posts, and huge numbers don't break the layout.
- **Counts of 0, 1, and many:** grammar and layout still work.
- **Expired or closed content:** the state is clear, the colour matches its meaning (grey or amber, not green), and reply boxes explain why they're closed.
- **Large system font** (Android font size set to large): nothing clips or overlaps.
- **First-ever use:** what a brand-new user with no community activity sees.

## 7. Words
- Every label is plain English a student would use. There's no developer-speak on screen ("provider not configured", "coordinates", "distance order unavailable").
- Capitalisation is consistent ("Answered" and "Expired", not "expired").
- Plurals are correct ("1 answer").
- Error messages say what happened and what to do, in one sentence.
- Button labels are verbs ("Post request", "Message on WhatsApp"), not "Submit" or "OK".
- Page titles match the tab names ("News" tab → "News" title).
- Nothing states something false (fake counts, fake urgency, "Check your connection" when the connection is fine).

## 8. Lagos reality
See `lagos-reality.md`.

## 9. House rules
- Compare against DESIGN.md: colour tokens, type scale (body 15), one shared PostCard, product vs service offer rules, truthful counts (Helpful and Answers shown; contact attempts and active members hidden), real post ages, and demo data kept out of the real feed.
- Compare against the project profile's closed decisions (never re-argue them; see the SKILL.md closed-decisions rule).

## Cross-screen consistency
Put every screen in the review side by side and check:
- The page header pattern is the same (title, community selector, sub-label).
- Heading font family and weight are the same.
- Chips share one style; cards share one style; buttons share one style.
- Status colours mean the same thing everywhere (green = good or done, amber = attention, grey = inactive or expired, red = error or brand action).
- Dates use one format everywhere (cards, replies, profile).
- Empty and error states share one design.
- Title alignment is the same on every screen, and so are icon style and weight.

## Code checks (when the repo is available)
Run these from the app folder, triage every hit, and give each dismissed hit a one-line reason:

```bash
# colours typed straight into screens instead of design tokens
grep -rnE "#[0-9a-fA-F]{3,8}\b" app src --include=*.tsx | grep -v -i "theme\|token\|colors"
# squeezed text
grep -rn "letterSpacing: *-" app src --include=*.tsx
# font sizes not from the type scale
grep -rnE "fontSize: *[0-9]+" app src --include=*.tsx | grep -v -i "theme\|token\|typography"
# fixed widths that break on small phones
grep -rnE "width: *[0-9]{3}" app src --include=*.tsx
# hand-made top padding instead of safe areas
grep -rnE "paddingTop: *(4[0-9]|5[0-9])|StatusBar.currentHeight" app src --include=*.tsx
# long lists that don't recycle rows (slow on cheap phones)
grep -rn "ScrollView" app src --include=*.tsx
# pop-up alerts used for normal messages
grep -rn "Alert.alert" app src --include=*.tsx
```
Adjust the folder names (`app`, `src`) to the project. Code checks support findings; they never replace looking at the screen.
