# LocalLoop — handoff for the next Claude session

Written 2 Oct 2026 at the end of a long Claude Code session (desktop app, Code
tab), so work can continue in another Claude app or session. **Read this
whole file first**, then `AGENTS.md`, then the docs it points to.

---

## 1. Who you're working with and how

**Sammy (Samuel, GitHub `Sammychris`) is the owner.** He's not a developer. He
tests on his Android phone and wants the app to work like popular apps
(Instagram, Facebook, WhatsApp, Nextdoor).

How he wants the work done (he said all of this himself):

1. **Build and test like a real user.** For every feature or fix:
   - find the real cause first and explain it in one plain sentence;
   - build the fix;
   - test it end to end with the test accounts: the normal case, the wrong
     cases and edge cases, and both sides of any two-person action (Ada does
     it, Tunde sees it and gets the notification);
   - check the database result too;
   - keep going until it all works. Don't leave things for him to discover.
2. **Review one page at a time, recursively.**
   - On each page, tap every button, chip, tab, card and menu.
   - Judge it against `DESIGN.md`, `docs/UI_RULES.md` and `docs/PRODUCT.md`.
   - Fix what fails.
   - Go into every page it opens and do the same there before coming back.
   - Compare with conventional apps.
   - Only then report, and ask "Is there anything we're missing?"
   The written method is in `docs/REVIEW_METHOD.md`.
3. **Go ahead with your recommended option.** When you have options, pick the
   best one, do it, and say in one line what you chose and why. **Still ask
   first** before:
   - applying any database change to the pilot;
   - deleting or reseeding any data;
   - spending money;
   - anything public or that can't be undone.
4. **Step-by-step instructions.** When Sammy has to do something himself:
   - give numbered steps, one command per step;
   - say where to type it, what he'll see when it works, and what to send
     back if it fails;
   - never hand him an either/or list to choose from;
   - for dashboards, describe what he'll see (which icon in the sidebar,
     which button), not just a link.
5. **Plain words.** Short sentences, no jargon, and no file paths in summaries
   meant for him.
6. **Push straight to `main`.** (Except the UI v2 update: it stays on the
   `ui-v2` branch until Sammy says to merge; see `docs/UI_V2_PLAN.md`.) He pulls locally. `gh` isn't installed, so
   there are no PRs. Commit before each task and end commit messages with the
   attribution line your app asks for.

## 2. Rules that must not be broken

- **One database, the pilot:** Supabase project `localloop-pilot`, ref
  `ppswoufjqydjdlcbeail`. Web and phone both use it, and there is no
  separate test database until launch.
  - Never reseed, delete or bulk-edit records. List any data change and get
    his yes.
  - Only touch `[TEST]` data and the test accounts.
  - Log every test record you create in `docs/TEST_LOG.md`, for the cleanup
    before launch.
- **Database changes** (migrations in `supabase/migrations/`, named A1…A30 in
  `docs/DATABASE_PLAN.md`; the next one is **A31**):
  1. Back up first:
     `npx supabase db dump --linked -f pilot-backup-<timestamp>.sql`, and the
     same with `--data-only -f pilot-data-<timestamp>.sql`. Both go in the
     project root and are git-ignored.
  2. Write a local test file `supabase/tests/local/aNN_<name>.sql` that covers
     every rule and edge case, and run it on a throwaway database (section 5).
  3. Dry run: `npx --no-install supabase db push --dry-run`. It must list only
     the new migration.
  4. **Ask Sammy for a yes**, then run `npx --no-install supabase db push --yes`.
  5. Check it on the live app.
  6. Update `docs/DATABASE_PLAN.md`.
- **Secrets:**
  - Test passwords live only in `.env.testaccounts.local` (git-ignored).
    Never print them in chat, never commit them.
  - The Supabase service-role key must not be read (that was blocked).
    Don't try to get around that.
  - Never type Sammy's real password; signing in as Sammy is his job.
- **Signing in on the phone or emulator:** that sends a password to the hosted
  Supabase server, so **Sammy signs in himself** (as Tunde or Ada) by typing
  the details from `.env.testaccounts.local`. The session then stays saved.
- **Delete account** may only be tested on a dedicated, throwaway test
  account.
- **WhatsApp test numbers** are in the toll-free range +23480000000NN, which
  can't be reached on WhatsApp.
- Everything in `AGENTS.md`:
  - screens never import Supabase;
  - repositories (mock and Supabase) share the same contracts;
  - shared UI lives in `src/design-system/`;
  - TanStack Query; React Hook Form + Zod;
  - 48dp hit areas and an accessible name on every control;
  - no in-app chat, payments or AI in the MVP.

## 3. Where we are (2 Oct 2026)

Stack: Expo SDK 57, Expo Router, React Native **0.86.3**, react-native-web,
TanStack Query, React Hook Form + Zod, Supabase.

**Done in the page-by-page review**, all tested live in the web build with
Ada and Tunde. Details in `docs/TEST_REPORT.md`, newest first.

| Page | Main fixes |
|---|---|
| Home and Create post | Posts directly (no preview page), photo upload progress, "Add details" for every type, request topic and "Needed by" date, a single photo keeps its shape |
| Post page | Replies to replies, edit and delete a reply, Sold/Returned confirmation, Save wording (database A25, A26) |
| Requests | Topics now match, deadline and expiry, "Mark as answered" |
| News | Admins and moderators can post updates; urgent banner with notification; "Mark resolved"; Sammy is Yaba admin (A27) |
| Discover and Business | 8 test businesses, search by every word plus area plus small typos (A28), Map/WhatsApp/Call now open on Android, opens on "In Yaba" unless location is on |
| Profile and Edit profile | Profile photo upload works (avatars bucket) |
| Notifications | Compact rows in one panel |
| Settings | Block / Unblock from a profile or a post, "You blocked X" view, only real notification switches |

**Also done on 2 Oct:**
- Set up the Android emulator and Maestro (section 6).
- Updated the Expo packages, because Expo Go crashed on start-up (commit
  `4ec9837`).

## 4. What's left, in order

1. **Phone checks.** Done on the emulator (2–3 Oct, see `docs/TEST_REPORT.md`):
   pull-to-refresh, offline, posting photos, Turn on location / Near me, and
   the Map, WhatsApp and Call buttons. Still to check:
   - on a real phone: swiping between photos and dragging a zoomed photo (the
     emulator can't do fast gestures reliably);
   - tapping a map pin and its "Open" link;
   - guest browsing on the phone (same code as the web, checked there);
   - push notifications, including quiet hours (needs the development build
     or the APK; Expo Go on Android can't receive remote push; see
     `docs/ANDROID_BUILD.md`);
   - then Maestro flows (section 6).

   Expo Go's "Cannot connect to Expo CLI" bar (shown while offline) covers the
   bottom tabs: close it with its X first.
2. ~~**Guest browsing.**~~ Done 3 Oct (A29).
3. ~~**Invite web link.**~~ Done 3 Oct: web version at
   https://sammychris-localloop.expo.app; invites use it. Android App Links are
   set up: the https invite opens the installed app after the next build.
4. ~~**Older failing tests.**~~ Done 3 Oct: the full suite passes (246/246).
5. **Location:** ~~a real map~~ done 3 Oct (OpenStreetMap). Left: adding a
   place by searching a map (Google's place search needs a Google Cloud
   account with billing; Sammy to decide). Also for Sammy: what Near me shows
   when someone is far from their community (e.g. travelling).
6. **Later:** working the same way in the cloud, including a container recipe
   (Docker) so a cloud machine has the same setup.

~~**Waiting for Sammy's yes** a–d~~ Done 3 Oct (A30 applied, push sender
version 5): push follows the category switches and quiet hours; author photos
on posts and replies; WhatsApp on someone's profile; WhatsApp hidden for
people who don't accept contact. Still to see on a phone: a real push during
quiet hours (needs the development build).

**Before real UNILAG testers:**
- email sent from his own domain (Gmail-sent mail through Brevo can land in
  spam);
- the Terms and Privacy text;
- "Confirm email" switched on in Supabase.

## 5. How we test

### 5a. Jest (unit and flow tests)

```
npx jest --testPathIgnorePatterns='[.]claude' --testPathPattern '<file-name-part>'
```

- Always keep the ignore option, because old copies under `.claude/worktrees`
  would run too.
- Run only the tests for the files you changed (AGENTS.md).
- The first run after a package update can time out (cache rebuild). Run it
  again.
- `npx tsc --noEmit -p .` and `npx eslint <files>` before committing. The
  React Compiler lint is on.
- `expo-image-picker` is imported dynamically and fails in Jest, so mock it
  with `mock`-prefixed variables (see `src/__tests__/post-photo-flow.test.tsx`).

**Known older failures** (from guest browsing not being built, unless noted):
- home-feed (4)
- request-flows "browses status-safe…"
- alert-flows (2)
- alert-repository share test
- discovery "keeps filters mounted…"
- post-flows "opens a post for reading…"
- safety "opens the authenticated report flow"
- plus the 3 in section 4, item 4, which are not about guest browsing

### 5b. Web build in the browser (main way pages were reviewed)

- Dev server: `.claude/launch.json` → "web" (`npx expo start --web --port 8081 --clear`).
  - In the Claude desktop app, start it with the preview tool, not Bash.
  - On this PC a rebuild after edits takes 30–60 s, and a cold start several
    minutes.
- Browser size **360x720** (phone width).
- **Signing in as a test account without typing a password:**
  1. `node tools/testing/make_session.js TUNDE` writes `tools/testing/tmp_session_TUNDE.js` (git-ignored).
  2. `node tools/testing/serve_once.js TUNDE` serves it once on `localhost:8799`.
  3. In the page, run
     `eval(await (await fetch('http://localhost:8799')).text())`, then reload.
  4. Delete the `tmp_session_*.js` file afterwards.
- **Photo-picker test hook:** `tools/testing/photo_hook.js` (paste it into the
  page, then `await __preparePhotos([...])`). Block the chooser's `cancel`
  event with a capture listener, or the edit form resets.

### 5c. Acting as a test account from the command line

These scripts are in `tools/testing/`. They read `.env` and
`.env.testaccounts.local` and call Supabase exactly as the app does. Run them
from the project root.

| Script | What it does |
|---|---|
| `as_user.js <WHO> join\|post\|rpc\|get …` | Any action as ADA or TUNDE |
| `reply_as.js` | Write a reply as an account |
| `patch_reply.js`, `patch_post.js` | Change a reply or post (also used for security checks) |
| `offer_as.js` | Make a test product offer |
| `page_check.js <WHO>` | Page through the feeds and report duplicates or missing posts |
| `media_check.js` | Check stored photo sizes |
| `owner_signup.js` / `owner_finish.js` + `owners.json` | How the BIZ1–BIZ8 test business owners were created |

The scripts have Sammy's project folder written into them as `root`; change
that if the project moves.

### 5d. Database tests on a throwaway local copy

```
bash tools/testing/dbtest.sh a25_reply_threads a28_discovery_search_words
```

- This builds a throwaway database inside the local Supabase Docker container
  (`supabase_db_LocalLoop_Master_Build_Pack_Compact`; Docker Desktop must be
  running), applies every migration, runs the tests, then drops it.
- "migration failed: …unilag_private" (A15) is expected.
- Membership roles are `resident`, `moderator` and `community_admin`.
- On Supabase, pgcrypto is in the `extensions` schema, so security-definer
  functions need `search_path = public, extensions`.

## 6. Android emulator and Maestro

**PC:** 32 GB memory, but only 4 processor threads and Intel HD 520 graphics,
so it's slow. Be patient: the first app load takes about 4 minutes.

**Virtual phone:** `Medium_Phone_API_37.0` (Android 17, x86_64, with Play
Store).
- Its settings use **software graphics** (`hw.gpu.mode=swiftshader_indirect`)
  and 4 GB of memory.
- The graphics chip setting made it hang; the old settings are backed up in
  `~/.android/avd/Medium_Phone.avd/config.ini.bak`.
- The first start may show "System isn't responding": tap **Wait**.

Installed: Android Studio (Java is its bundled `jbr`), the Android SDK in
`%LOCALAPPDATA%\Android\Sdk`, and **Maestro 2.11** in `%USERPROFILE%\maestro`.
Windows user variables are set (ANDROID_HOME, JAVA_HOME, PATH). A shell that
was started earlier may not have them, so in Bash export them per command:

```
export ANDROID_HOME="$LOCALAPPDATA/Android/Sdk" JAVA_HOME="/c/Program Files/Android/Android Studio/jbr"
export PATH="$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$JAVA_HOME/bin:$USERPROFILE/maestro/bin:$PATH"
```

**Start the virtual phone:** from Android Studio → Device Manager → ▶, or:

```
emulator -avd Medium_Phone_API_37.0 -gpu swiftshader_indirect -no-snapshot-load -no-boot-anim
```

It's ready when `adb shell getprop sys.boot_completed` prints `1`. If Android
Studio says it's "already running", don't start a second copy.

**Run LocalLoop on it with Expo Go** (no native build needed):

```
npx expo start --go --port 8082
adb shell am start -a android.intent.action.VIEW -d exp://10.0.2.2:8082 host.exp.exponent
```

- The web build stays on 8081 and the phone build uses 8082.
- `10.0.2.2` is the PC as seen from the emulator.
- **If Expo Go crashes on start-up** (logcat shows SIGSEGV in
  `libworklets`/`libhermes`), the project's packages are behind the SDK.
  1. Run `npx expo install --check`; it must say nothing about app packages.
  2. Update with `npx expo install --fix`.
  3. npm needs `--legacy-peer-deps` for a React Native patch update.
- jest-expo 57.0.5 needs `@react-native/jest-preset` (already added).
- Sammy's own phone also needs the latest Expo Go from the Play Store.

**Seeing and driving the phone:**
- `adb exec-out screencap -p > shot.png` takes a screenshot.
- `adb shell input tap X Y`, `input text`, `input swipe` and `input keyevent`
  tap, type, swipe and press keys. Screen coordinates are 1080x2400.
- `adb logcat -d -b crash` shows crashes.
- Sammy watches the emulator window live on his screen.

**Maestro** (installed, no flows written yet):
- Put flows in `.maestro/` at the project root, one YAML file per check, for
  example `.maestro/pull-to-refresh.yaml`.
- Start them with `- launchApp: { appId: host.exp.exponent, clearState: false }`
  and open the app with `- openLink: exp://10.0.2.2:8082`.
- **Never use `clearState`.** It signs Tunde out, and only Sammy can sign him
  in again.
- Run with `maestro test .maestro/<flow>.yaml`.
- First flows to write:
  1. Home pull-to-refresh;
  2. airplane mode on → offline banner → off;
  3. Create post with a photo (pick from the gallery);
  4. photo viewer pinch and swipe;
  5. Discover → Turn on location (grant the permission dialog) → Near me
     distances (set the emulator's location with `adb emu geo fix 3.3792 6.5158`
     for Yaba);
  6. a business → Map opens Google Maps; WhatsApp opens wa.me; Call opens
     the dialer.
- Record the results in `docs/TEST_REPORT.md`.

## 7. Test accounts and test data

Details are in `docs/TEST_LOG.md`; passwords are in `.env.testaccounts.local`.

- **Ada Okafor** (`ADA_`):
  - Yaba resident, tailor; owns the business "[TEST] Ada & Co. Fabrics";
  - admin of the "[TEST] Hall 3" private community;
  - has a profile photo.
- **Tunde Bakare** (`TUNDE_`): Yaba resident. He's the main viewer account.
- **BIZ1–BIZ8:** owner accounts with one [TEST] business each in Yaba.
- **Sammy's real account:** Yaba `community_admin`.

Test content always starts with "[TEST]", and every record created goes into
`docs/TEST_LOG.md`.

## 8. Which docs to update after a fix

| What changed | Update |
|---|---|
| Every page fixed or tested | `docs/TEST_REPORT.md`: a new section at the top saying what was compared, tested, found and fixed, plus what's not done |
| Data created | `docs/TEST_LOG.md`, one table row |
| Database change | `docs/DATABASE_PLAN.md` (A-number, what, why, applied date) |
| A new layout or wording rule | `docs/UI_RULES.md`, plus `docs/PRODUCT.md` if it's a product decision |
| Blocked on something | `handoff/DECISIONS_CHANGELOG.md` |

## 9. Small things that cost time before

- Python heredocs turned `\n` inside TypeScript strings into real line
  breaks. Use `String.fromCharCode(10)` or `.join`.
- On the web, a card's root must not have the button role when it contains
  buttons (nested `<button>`).
- On Android 11 and later, `Linking.canOpenURL` returns false without manifest
  `<queries>`. Call `openURL` inside try/catch instead
  (`src/services/external-linking.ts`).
- `Image.getSize` in `useEffect` crashed Jest, so it's only used in `onLoad`.
- A slow full rebuild makes the web app look frozen (blank page). Wait for
  the bundle; it isn't the code.
- The usage allowance (Pro plan) runs out fast on this slow PC. Long waits for
  builds count, so batch the checks.
