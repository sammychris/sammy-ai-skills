# HANDOFF: LocalLoop  (coding)

**Last updated:** 2026-10-24
**To continue:** upload this file to a new chat (or in Claude Code, say "continue from HANDOFF-localloop.md").

## 0. Repo findings (Claude Code, 2026-10-24)
- **Stack:** Expo SDK 57 + Expo Router + React Native 0.86 + react-native-web, TypeScript, TanStack Query, RHF + Zod, Supabase (pilot project, the only database). Web build has `web.output: "server"`, hosted on EAS Hosting at `EXPO_PUBLIC_WEB_URL` (sammychris-localloop.expo.app). `localloop.ng` isn't set up yet, so site links use that address for now.
- **Public route:** `src/app/[slug]+api.ts`. The Expo server matches app pages first and API routes second, so a root `[slug]` API route only gets links that aren't app pages. It returns server-built HTML (`src/features/websites/render-site.ts`), plus `/sitemap.xml` and `/robots.txt`.
- **Data:** the business is `business_profiles` (+ `business_photos`, `business_recommendations`). Offers are `posts` of type `service_available` with `price_amount`/`is_free` and `post_media`. WhatsApp is the owner's `contact_preferences.whatsapp_e164`. Signed-out people can't read numbers (A44), so the site reads everything through `get_public_site(slug)` (A50).
- **Rules + tests:** `src/features/websites/site-rules.ts` (slug, template mapping, free/Pro, contrast, WhatsApp). Jest tests in `src/__tests__/website-*.test.ts`. DB test in `supabase/tests/local/a50_business_websites.sql`. Project rules: `AGENTS.md`, `handoff/HANDOFF.md`.

## 0b. Phase 1 status (2026-10-24)
Done in code, all tests pass (27 Jest, 12 DB). **Numbers (Sammy, 24 Oct):** Call and WhatsApp show on the website only when the owner switches on "Show my Call and WhatsApp on my website" (`business_sites.show_contact`, off by default); the owner flow (phase 3) must ask this. Numbers appear only inside the buttons, never as page text. **Not live:** A50 needs Sammy's yes and a push, then one `[TEST]` site (Ada's business) to check it in a browser and in a WhatsApp preview.
Phase 1 shortcuts (to do later):
- no generated 1200×630 OG image (uses the cover photo);
- no static map image (a map box that opens Google Maps directions; provider still open, §14);
- no server image resizing or WebP;
- Reviews hidden (recommendations have no text yet);
- no offer category chips (offers have no category);
- photos show up to 3 (no full-screen gallery);
- open/closed text reuses the app's wording ("opens Mon 8am").

## 0c. Phase 2 status (2026-10-24)
Services, Food, Market and Repairs templates built in `render-site.ts`, from existing business data (offers become price rows, menu, prices or services; areas served become delivery / "we also come to" chips). Services: tap a price row to book that service on WhatsApp. Food and Market: (+) becomes a − 1 + stepper and "Order on WhatsApp (N)" sends the list. Market: "Ask for a bulk price". Repairs: Call now is the main button. Tests: 36 Jest, including a jsdom test that taps the buttons. Checked at 360 px with the designs' sample businesses.
Left for phase 3 (needs owner screens and new fields, one migration): today's special, "Available today", call-out fee and time to reach you, team, before/after work, menu groups and units, and `posts.updated_at` for "Prices updated" (now uses the newest price post's date).
Live web version: Sammy runs `npx eas-cli deploy --prod` (Claude Code blocks Claude from publishing to production).

## 0h. Pro payments and stats (2026-10-25, A54)
Upgrade screen `/profile/website/upgrade` (Yearly ₦50,000 / Monthly ₦5,000, perks that work today) → server function `website-pro/checkout` makes a pending payment and Paystack's page → Paystack webhook or `website-pro/verify` → `activate_site_pro`. No auto-renew; paying early adds time. Stats screen shows taps, sources and top offers on Pro (otherwise locked + See Pro). Website pages send a beacon on WhatsApp/Call/Directions/offer taps (POST /<slug>). Payment provider decided: Paystack. Not built: own domain, business email, booking/quote forms, expiry notice to the owner.
**To go live with test payments:** apply A54; deploy the function; Sammy sets `PAYSTACK_SECRET_KEY` and the webhook URL in Paystack.

## 0g. Pro looks (2026-10-25)
Company (brand hero + "Get a free quote" on WhatsApp, cover, service cards, photos as Our work, We come to you in, Contact rows) and Creative (dark, Space Grotesk wordmark, photo collage, package cards, Contact, "Check my date on WhatsApp") render only for active Pro; free sites fall back to the category look. Creative's colour is lightened to read on the dark page. Not yet: past-work titles, CAC number, custom email, Creative's free dates, the quote form.

## 0f. Free template details (2026-10-24, A53)
Food: today's special card (owner picks one of their offers on Your website; gone at midnight). Repairs: "Available today" pill (switch on Your website; gone at midnight), call-out fee and time to reach you (Edit details) as fact boxes. Market: "Prices updated" uses the last price edit. Still not built: team, before/after work, menu groups and units.

## 0e. Phase 4 status (2026-10-24)
Views counted by the website route (`site-visits.ts`: robots and WhatsApp previews skipped; daily one-way visitor code; source from the referrer) into `site_views` (A52). Owner screen `/profile/website/stats` (This week / This month, total, bar chart, locked Pro rows), opened from Your website. Taps and offer views aren't tracked yet (Pro, phase 5). The page is now cached only in the browser so every visit is counted.

## 0d. Phase 3 status (2026-10-24)
Owner screens built (app kit components): "Your website" row on the owner's business page → `/profile/website` (View, Share, Change look, Edit details) → `/profile/website/look` (step 1) → `/details` (step 2: colour, cover from business photos, tagline, link with live check, "Show my Call and WhatsApp" switch) → `/share` (step 3: copy, see it, WhatsApp, Instagram bio, share menu). A51 makes a website for every live business. Tests: `website-owner-flow.test.tsx` (2 flows) plus all earlier ones.
Not built yet (listed for later): colour picked from a logo (businesses have no logo), a separate website cover upload, QR code, WhatsApp Status picture, Pro preview of Company/Creative, the template-specific fields (today's special, available today, call-out fee, team, before/after, menu groups and units).

## 1. Snapshot
LocalLoop is Sammy's local community and marketplace app for Lagos neighbourhoods (Badagry, Agbara, Araja, Yaba and others): people post products, services, events, news, lost and found, and businesses get their own page.
The code lives on Sammy's Windows PC in VS Code (Claude Code extension). Stack: TODO, not seen in this session.
The UI redesign lives in the Design canvas "LocalLoop UI redesign" in Sammy's Claude artifacts (made in Cowork, 6 Oct 2026).

## 2. Current state (read this first)
- App is built but not properly tested with real users yet.
- New idea being designed: a business's LocalLoop page doubles as its website, opened from a shareable link without the app.
- Two new artboards are on the canvas for this (see Done). Not built in code yet.

## 3. Next step
**Immediate next action:** In Claude Code (VS Code), unzip `localloop-websites.zip` into the LocalLoop repo (e.g. `docs/websites/`), then say: "Read docs/websites/SPEC-business-websites.md and HANDOFF-localloop.md, inspect the repo, then start Phase 1." The spec has the build phases (§12) and all tests (§13). Then start building in code (public web route for business pages first).
Then:
0. Decide the paid plan (see 5c) and what stays free.
1. Design the owner side: a "Share my page" sheet (copy link, WhatsApp status, Instagram bio) and choosing the page link name.
2. Decide the link format (e.g. `localloop.ng/ada-fabrics`) and check the domain.
3. Build it in code: a public web route that renders the business page without sign-in.

## 4. Done — don't redo
- [x] 2026-10-24: Added row "Business website" to the canvas with two artboards: `project/BusinessWebPhone.dc.html` (phone browser, 360 wide) and `project/BusinessWebDesktop.dc.html` (laptop, 1280 wide, fluid). Both reuse the "Ada & Co. Fabrics" content from `BusinessFull.dc.html`.

- [x] 2026-10-24: Added row "Website templates" to the canvas (y 29400+): `WebShopV2.dc.html` (tabs, reviews, map, hours, footer), `WebSalon.dc.html` (prices first, Book on WhatsApp, plum brand colour), `WebCompany.dc.html` (services, past work, CAC, service area, custom email). Each has a brand-colour tweak.
- [x] 2026-10-24: Added `WebFood.dc.html` (menu, today's special, delivery areas, Order on WhatsApp) and `WebCreative.dc.html` (dark, photo-first, packages, free dates; Pro template) to the templates row.
- [x] 2026-10-24: Added `WebArtisan.dc.html` (mechanic: Available today, call-out fee, Call now main button, before/after) and `WebMarket.dc.html` (foodstuff: today's prices by bag/paint/derica, updated time, bulk, delivery). Both on the strict spacing/type scale.
- [x] 2026-10-24: Reviewed all templates with ui-refactor + screen-critique. Fix list is in the chat reply of 2026-10-24 (P1: auto-fix brand colour contrast; P2: off-scale spacing/type in first 5 templates, top bar should scroll away, per-row Book buttons compete with the sticky button; P3: too many bordered cards).
- [x] 2026-10-24: Applied review fixes to Shop v2, Salon, Company, Food, Creative: text on 12/14/16/18/24/30 scale, spacing on 4/8/12/16/24/32, grey backgrounds instead of borders, Salon per-row Book buttons replaced by tappable rows, red top bar 32px (scrolls away in the real app). SiteSetup now shows all 7 templates in 3 columns (5 Free, 2 Pro). SiteCustomize says the colour is checked for readability.
- [x] 2026-10-24: Rebuilt the 5 owner screens (SiteSetup, SiteCustomize, SiteShare, SiteStats, SiteUpgrade) on the original app kit (from `Settings.dc.html`): 56px header with divider + 22/28 title, 15px body, 13px grey helper text (.02em), black 2px selection outline, `.btn`/`.btn2`/`.sb`/`.fld`/`.lab`/`.lrow`/`.tile`/`.seg`/`.opt`/`.rad` styles. Templates keep their own look; all use Plus Jakarta Sans + Noto Sans (Creative also uses Space Grotesk on purpose).
- [x] 2026-10-24: Wrote `SPEC-business-websites.md` (full build spec: decisions, app kit + template tokens, all 7 templates, owner flow, free/Pro rules, WhatsApp messages, data model, SEO, phases, unit + E2E + visual tests). Bundled with all design source files in `localloop-websites.zip`.
- [x] 2026-10-24: Added row "Owner side" (y 32560+): `SiteSetup` (pick a look: Shop/Services/Food free, Company/Creative Pro), `SiteCustomize` (logo, colour picked from logo, cover, tagline, link with availability check), `SiteShare` (copy link, WhatsApp Status, WhatsApp, Instagram bio, QR code), `SiteStats` (free: weekly views; locked: taps, sources, top offers), `SiteUpgrade` (yearly ₦50,000 / monthly ₦5,000, perks list, "page stays live if you stop").

## 5. Decisions (and why)
- **The business page IS the website, not a separate website builder:** the existing page already has logo, description, hours, directions, delivery area, recommendations, offers and WhatsApp/Call. Local discovery is the advantage Wix/Shopify can't give.
- **Web page works without the app or sign-in:** people share links on WhatsApp and won't install an app just to look.
- **WhatsApp and Call stay pinned at the bottom on phones; on laptops a right-side contact card holds them.**
- **Every web page shows "More shops near <area>" and "Make one for your business":** each shared page advertises LocalLoop.
- **Possible paid extras later (not decided):** custom domain, removing the LocalLoop banner, view counts.
- Advice given: get a few real sellers testing the core app before building the website feature.

## 5b. Website recommendation (proposed 2026-10-24, NOT yet approved)
- One page with sections, not separate About/Contact pages. Sticky section tabs at the top that jump down the page.
- Any business can choose "I just want a website" at setup and skip posting to the local feed.
- Order: short hero (cover photo, logo, name, one-line tagline, main button) → main section by template → photos → reviews/recommendations → about → find us (small map + Directions) → small footer.
- Templates by business kind: Shop (products first), Salon/services (price list, gallery, Book on WhatsApp), Food (menu), Company (what we do, past work/clients, about).
- Owner can change: logo, cover photo, one brand colour from a fixed set, tagline, template, which sections show and their order, main button (WhatsApp/Call/Book/Order), link name, social links. NOT fonts or free layout (keeps every page neat).
- Map only for businesses with a fixed place; "comes to you" businesses show their service area instead.
- Footer: yes, small: name, address, hours, socials, "Made with LocalLoop · Make yours".
- Skip: blog, multiple pages, comment wall, contact form (WhatsApp does that job), post feed on the website.
- Research basis: BrightLocal 2019 (contact info, photos, prices matter most), one-page advice for local businesses, salon site must-haves, Bumpa 2024 report (website ~50% of orders on its stores), Google shut its free business.site websites in 2024.

## 5c. Paid hosting idea (Sammy's, 2026-10-24; Claude's advice added, NOT final)
- Sammy's plan: business pays LocalLoop to host; no cPanel/WordPress/plugins. When the plan expires, the website stays live, but analytics, custom domain, custom email and extra subdomains stop until they pay again.
- Claude's advice: free = page at localloop.ng/name forever. Paid = custom domain, custom email, full analytics, no LocalLoop banner, more products. On expiry, the custom domain redirects to the free link instead of breaking.
- Register customers' domains in THEIR name (or let them move it out) so it's trusted. Domain renewal is a yearly cost on top.
- Don't run your own email servers: resell or connect an existing email provider.
- Custom domains + automatic SSL can be done by the hosting platform's domains API (no cPanel).
- Show a free teaser of analytics ("X people viewed your page this week") to push upgrades.
- Charge monthly and yearly in naira through a Nigerian payment provider. TODO: pick provider and prices.
- **Sammy decided (2026-10-24):** 4-5 simple templates, free for everyone. Logo + template set the colour/style. Paid = custom domain, SEO and other extras. Wants pages findable on Google like posts on "Cura" (TODO: probably Quora, confirm).
- Sammy's price idea: ₦50,000/month. Claude's view: too high to start. Bumpa (Nigerian store builder) charges ₦10,000/month (Pro, free .com.ng domain) and ₦25,000/month (Growth, domain renewal included), with far more store tools. Suggested ~₦5,000-10,000/month for domain + analytics, ~₦20,000-25,000 for a bigger plan. Keep basic Google visibility FREE (it's how LocalLoop grows); paid SEO = custom search title/description, Google listing help, search stats.
- Possible template set: Shop, Services/Salon, Food, Company, Events/Creative.
- Template count advice (2026-10-24): about 8 clean templates max, all built from the same blocks. Now 7: Shop, Services, Food, Market, Artisan (free) + Company, Creative (Pro). Maybe 8th later: Organisation (church, school, association). Bumpa has only 4 themes and sells them for ₦100,000-150,000 each.
- **Decided 2026-10-24:** free users CAN change colour to match their logo. Free pages show LocalLoop in 3 places, all removed on Pro: slim red top bar ("More near <area> on LocalLoop · Open"), "More businesses near <area>" banner before the footer (LocalLoop's own ad space; other kinds of business, never rivals), footer badge "Made with LocalLoop · Make your own free website". No outside advertisers on business pages. Added to Shop, Salon and Food artboards.
- ~~Sammy's price idea: ₦50,000/month~~ (corrected 2026-10-24: he meant ₦50,000 PER YEAR).
- SEO/Google visibility: free for everyone (Sammy agrees).
- Proposed plans (Claude, not final): FREE = 1 page, 2-3 basic templates, link, Google, WhatsApp/Call, limited offers, LocalLoop banner. PRO ₦50,000/year (or ~₦5,000/month) = .com.ng/.ng domain included, all templates, forms (booking/quote), analytics, no banner, unlimited offers. Custom email and .com domains as paid add-ons so costs stay covered. Maybe a bigger Business plan later (email, branches).

- ~~Open (recommended B): default website for a new business.~~ **Decided 2026-10-24: Option B.** Every business gets a website automatically, template picked by category (Shop if unknown). In-app business page stays as is.
- **Decided 2026-10-24:** in-app screens must follow the original LocalLoop app kit exactly (fonts, sizes, buttons, fields). Only the business website templates may have their own look.

## 6. Tried and didn't work
None yet

## 7. Files changed
| Path | What changed |
|---|---|
| canvas `project/BusinessWebPhone.dc.html` | New artboard |
| canvas `project/BusinessWebDesktop.dc.html` | New artboard |
| canvas `project/canvas.json` | Added the two boards, a row title and two notes at y 26700+ |

## 8. How to run and test
Code: TODO, not seen yet. Design: open "LocalLoop UI redesign" from your Claude artifacts and scroll to the bottom row.

## 9. Open questions
- "I don't know if it's a good idea or if their page serves as a website already ... Or will it be their business page? How does it work?" (answered: same page, plus a public link)

- "What if it's just a company that wants to use it as a website? ... Should it have a hero banner? ... Should there be a Google Map on the website? ... Do we need a footer?" (answered in 5b, waiting for approval)

## 10. Session log (append only, newest at bottom)
- **2026-10-24:** Discussed giving businesses a website. Found the existing canvas; added phone and laptop versions of the business page as a public website.
- **2026-10-24:** Researched what business websites need; proposed one-page website with templates per business kind (section 5b).
- **2026-10-24:** Designed Shop v2, Salon and Company templates. Discussed Sammy's paid hosting plan (section 5c).
- **2026-10-24:** Sammy confirmed free templates + paid domain/SEO; discussed price (₦50k idea vs Bumpa's prices).
- **2026-10-24:** Price corrected to ₦50k/year. Designed Food + Creative templates and the 5 owner screens.
- **2026-10-24:** Added Artisan + Market templates, ran design review, applied fixes to all templates.
- **2026-10-24:** Rebuilt owner screens to match the original app kit.
- **2026-10-24:** Wrote the build spec + design bundle for the next Claude Code session.
- **2026-10-24:** Sammy chose Option B (default template by category). Spec updated.
