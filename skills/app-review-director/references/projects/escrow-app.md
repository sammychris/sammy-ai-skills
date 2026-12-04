# Project profile: Escrow app (paused; name to be decided)

## What it is
Safe payments between Instagram/WhatsApp sellers and buyers in Nigeria. It will later become the "Pay safely" button inside LocalLoop.

## Core flow
The seller creates a deal and a link → the buyer pays by bank transfer to a one-time account number (no app needed) → the buyer gets a release code by SMS → on delivery the code is entered → the seller is paid instantly, minus a 1–2% fee. Includes delivery deadlines, auto-release, a dispute process, and fraud protection (the app and official site are the only proof, never messages or screenshots).

## Closed decisions
- Build on a licensed escrow or payment partner (for example, Vesicash's escrow API, Paystack or Flutterwave); register with CAC; consult a fintech lawyer before real money.
- Avoid the names "PayScro" (a Lagos company called PayScrow exists) and "SecurePay".
- Validate first with 20 Instagram/WhatsApp sellers in test mode.

## Review emphasis for this app
Trust is everything. For every screen, check: Is it obvious whose money is where right now? Is the next step and its deadline clear to both buyer and seller? Could a scammer fake this screen in a screenshot? (Official status must be checkable on the site or app itself.) Are fees shown before payment? Can a buyer use it with no app and no account? Is the dispute path easy to find?
