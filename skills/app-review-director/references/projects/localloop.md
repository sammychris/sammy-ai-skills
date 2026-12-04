# Project profile: LocalLoop (working name)

Update this file whenever Sammy makes a decision. It's the reviewer's memory of what the product is for and what's already settled.

## What it is
An Expo React Native community app for neighbourhoods and institutions in Lagos. Built with Codex (Sol for big tasks, Luna for small ones). Sammy decides; Codex builds; this skill reviews.

## Product goal
Help people in the same area or institution ask, request, offer and find local businesses, and make the area feel alive and useful from the first visit. The core loop: someone posts → neighbours respond → the poster gets value → both come back.

**Biggest current risk (Sammy's own words):** the app feels "dead": text-only, old demo posts, oversized text, no visible activity. Every review should ask: does this screen make the place feel alive or dead?

## Structure
- **Communities:** local ones (auto-assigned by location via Google Maps, one change per 30 days) and private ones users create (university, estate, church), with sub-communities inside. There's one official community per institution, claimed by a verified admin; duplicates become sub-communities.
- **Post types (4):** General, Question ("Ask the area"), Request, Offer (product or service).
- **Home tabs:** For You and the selected community tab (e.g. "Yaba ▾"; tapping it opens the community picker). There is no Around You tab: Claude recommended removing it because it did the same job as Discover, Sammy agreed, and Codex removed it.
- **Bottom nav:** Home, Requests, Discover, News (renamed from Alerts), Profile. News is for community announcements and alerts; the bell at the top is for personal notifications. They are different features.
- **Discover:** the one place for finding things: search, category chips, map (placeholder now; Google Maps with Sammy's key later) and a nearby-businesses list with Call and WhatsApp buttons.
- **Contact:** WhatsApp handoff: a prominent "Chat on WhatsApp" button on the post detail page for Offers and Requests, plus a small WhatsApp icon in the card action row for Offer and Request posts only. There are no payments in the MVP; the escrow app will later become a "Pay safely" button.

## Closed decisions (never re-argue; see SKILL.md Step 5)
- Five-tab bottom nav as listed above.
- Home has two top tabs only (For You, community ▾). Around You was removed because it duplicated Discover (Claude's recommendation).
- WhatsApp icon on Offer and Request cards; people open the full post first, like on X.
- The bell and News are separate features and are not duplicates.
- The floating grey gear is Expo's developer button; ignore it in reviews.
- Free for users and businesses now; paid later for appearing in other areas, boosts, verified badges and targeted ads.
- The feed uses a guaranteed-visibility queue, and posting is free.
- WhatsApp handoff instead of in-app payments or chat for the MVP.
- Launch at UNILAG first, starting with one hall or faculty, with student ambassadors and hall/class reps as admins.
- DESIGN.md: colour tokens, type scale (body 15), truthful counts only (Helpful and Answers shown; contact attempts and active members hidden), real posts show their real age, and a screenshot checklist. Its old PostCard section is replaced by the reference PostCard; its demo-data rule is paused until launch (pilot database used for testing).
- Material Design 3 is the rulebook underneath DESIGN.md for anything DESIGN.md doesn't cover.
- Only approximate areas are shown, never exact home locations.

## Filling empty areas (intended features, check that screens support them)
Google results when an area is empty, residents adding businesses they know, "Ask the area", and a "New here?" screen.

## Before flagging anything as missing
The handoff note can lag behind decisions made in chat. If a screen differs from this profile, search past chats for the decision before calling it a finding.

## Source of truth (from 28 Sep 2026)
The design pack in the project is the standard. Read it before reviewing, when available:
- `docs/UI_RULES.md`: all layout rules, the change log, and "Later upgrades" (never flag parked items as missing)
- `docs/PRODUCT.md`: what the product is for and the settled decisions
- `docs/BUILD_PLAN.md`: the build order (Tags 0–11); review only what the current tag covers
- `docs/reference-screens.html` and `docs/screens/01–27`: how each screen must look
- `docs/reference-code/PostCard.tsx`: the approved card
For layouts, UI_RULES and the reference screens win over DESIGN.md; for colours and fonts, DESIGN.md wins, plus `lostFound` (purple) and `event` (teal).

## Decisions made on 28 Sep 2026 (never re-argue)
- Post types (max 6): General, Question, Request, Offer (Product / Service; price bold; Free; Sold), Lost & found (Lost / Found; Returned), Event (date and time, place, entry). The + button opens a post type list; the composer shows a type pill.
- Offer labels stay "Product" and "Service".
- Home: "LocalLoop" wordmark, For You / community tabs, chips All, Questions, Requests, Offers, Lost & found; Trending in [community]; urgent alert banner; one-time "New here?" card.
- Discover: Near me / In Yaba, Viewing centre category, "This weekend near you" events, compact business rows, map, "Offers near you".
- Business page: Recommend (one per person), "Showing this weekend", Call + Chat on WhatsApp.
- Pilot database is used for all testing until launch; it is cleaned before UNILAG testers (Tag 11). Example data must read like real UNILAG/Akoka/Yaba posts.
- Sign-up by email and password. Delete account already exists in the code.
- The floating grey gear is Expo's developer button; ignore it.

## Open items (check whether done; don't raise unprompted)
- Tag 11 tasks: pilot data cleanup and hall reps as moderators.
- Not designed yet: Notifications, Settings (beyond Log out and Delete account), Edit profile, Report, Moderator tools, Terms and Privacy pages.
