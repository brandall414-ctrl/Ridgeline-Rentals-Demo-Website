# Trailside Rentals — website

Self-serve via ferrata gear rentals at the Ashley Gorge trailhead, Vernal, Utah.
A Randall Ventures LLC brand.

Plain HTML, CSS and JavaScript. No framework and no build step: open `index.html`
or deploy the folder as-is to Netlify.

## Pages

| File | What it is |
|---|---|
| `index.html` | Home: hero, what a via ferrata is, how it works, trailhead location, the kit, before you go, photos, contact |
| `rates.html` | Forwards to the prices on the homepage |
| `agreement.html` | The rental agreement and liability release, readable and printable |
| `book.html` | Booking demo: calendar with availability, 1–2 day rentals, gear, climbers, safety video, e-signed agreement per adult, review |

## Where to edit things

- **Prices, stock, season dates, closures, contact info:** `js/config.js`. The rates page, booking page and agreement all read from it.
- **Agreement wording:** `js/agreement.js`. Bump `VERSION` whenever the text changes so signed records show which version was agreed to. The Word copy is `assets/Trailside_Rentals_Rental_Agreement.docx`.
- **Booking logic:** `js/booking.js`.
- **Look and feel:** `css/site.css` (colors and fonts at the top) and `css/book.css` for booking. Rules are in `plan/design-brief.md`.
- **Page text:** `tools/pages.py` writes the home, guide and agreement pages so the header and footer always match.
- **Reviews:** add real ones to `reviews` in `js/config.js`. Empty means nothing shows on the live site.

## Demo vs. live

The booking page is a working front end with no backend yet:

- Availability is simulated (`demoBookings: true` in config). Replace `demoBooked()` with a call to the real availability API.
- No payment is taken. Stripe Checkout goes where `confirmBooking()` is.
- Signatures are captured with the signer's typed name, drawn signature, each confirmed statement, e-sign consent, timestamp, time zone, agreement version and a SHA-256 hash of the exact text shown. In the demo they're kept in the browser only and can be downloaded on the confirmation screen. Live, they need to be saved server-side and emailed to each signer.
- Locker doors and codes come from a mock adapter in `js/locker.js`. When the real lockers arrive, write an adapter with the same three functions (assignDoors, createAccessCode, revokeCode) that calls the supplier API from the server, and swap it in. The confirmation page shows a pass with the door and code that can be saved to a phone for use with no signal.
- Return rule: 1-day rentals are due back within 24 hours of pickup, 2-day rentals within 48 hours.
- Pricing: `price` is the 1-day rate and `extraDay` is added for the second day (kit $45/$60, lanyard $30/$40, helmet or harness $12/$17).
- Safety video: must play to the end (scrubbing allowed) before the agreement unlocks. The clip in `assets/video/` is a placeholder; swap the files named in `config.js` when the real video is ready.
- Signatures: each signer can adopt a signature generated from their typed legal name, or draw one. The record notes which method was used.
- Hero image (`hero-canyon-wide.jpg` / `hero-canyon-tall.jpg`) is a Gemini-generated view of the gorge. Swap in a real photo from the trailhead when you have one.

## Brand

- Fonts: Oswald (headings) and Work Sans (body), from Google Fonts. Legal text uses Times New Roman. Auto signatures use Homemade Apple.
- Colors: paper `#F1F1EF`, black, graphite `#3B3D3F`, glacier blue `#9FCBE6` / `#2B6A91`, juniper green `#4C6B4F` (used for "available").
- Logo: `assets/logo/trailside-black.svg` and `trailside-white.svg`. Icons are `favicon.ico`, `apple-touch-icon.png`, `assets/icon-512.png`.
