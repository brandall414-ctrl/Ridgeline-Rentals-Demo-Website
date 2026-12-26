# Trailside Rentals: design brief

December 26, 2026. This replaces the look of the current site. It keeps the content, the page order and the five booking steps.

Visual board: https://claude.ai/artifact/MCinPJtMcqwphwP9u27fo1

## The idea

**It looks like a trail sign and reads like a price tag.** Headings are deep blue, text is black, and the logo is the black mountain mark from the lockers. The headings use lettering based on routed wooden park signs. The one showpiece is a drawing of the real lockers, in their real colors, so people recognize them when they pull in.

## Research: 8 patterns that make outdoor brands feel premium

Seen on the live sites on December 26, 2026, unless a source is linked.

1. **One strong photo sets the tone.** Arc'teryx opens on a single skier's plume of snow with three short lines over it.
2. **The page stays quiet around the photos.** Patagonia uses black text on white, then one flat block of color beside the picture.
3. **One recognizable typeface does the branding.** Filson sets product names in huge condensed capitals. Snow Peak uses a book serif. You could name either with the logo covered.
4. **Square corners.** Patagonia, Filson, Arc'teryx and Black Diamond all use square photos. Rounded corners are rare and small.
5. **Gear is shown plainly.** Snow Peak puts each product on a flat, near-white background with only its name.
6. **Headlines are short and sound like a person.** Patagonia: "Get 'em anything they really want."
7. **Real people doing the real thing.** Black Diamond shows three people bent over a paper map on a table.
8. **Costs and rules are out in the open.** Patagonia and Snow Peak state their free-shipping minimum at the very top. Nielsen Norman Group lists upfront disclosure as one of four things that make a site trustworthy: https://www.nngroup.com/articles/trustworthy-design/

### The local competitor

Gorge Gear Co (gorgegearco.com) also rents kits from 24/7 lockers for Ashley Gorge. Two things follow:

- **Their lockers are in Roosevelt. Ours are at the trailhead.** That is the first thing our homepage says.
- **Their site is navy and burnt orange**, with a pill badge above the headline, one headline line in a second color, badge chips and 01 to 04 steps. We avoid all of it, so nobody mixes us up.

They have 13 reviews. We have none yet. The homepage has one small quote spot that stays hidden on the live site until a real one is added in `js/config.js`.

## Brand personality in 5 words

Local, plain, sturdy, prepared, friendly.

## Color

| Color | Hex | Where it is used |
|---|---|---|
| Trail Blue | `#18377C` | Headings, links, the location band, the Continue button. |
| Ink | `#171717` | Body text. The logo is pure black. |
| White | `#FFFFFF` | The page background. |
| Locker Tan | `#D0B084` | The lockers and the closing band. A screen match for RAL 1001. |
| Roof Brown | `#575044` | Captions, secondary text, footer. A screen match for RAL 7013. |
| Gate Yellow | `#F4C430` | "Book gear" buttons and the highlighted locker door. Nothing else. |

- Contrast: blue on white 11.2 to 1, blue on tan 5.4, blue on yellow 6.8, brown on white 8.0. All pass the 4.5 to 1 standard.
- Form errors use `#A3261B` with a written message. It is a warning color, not a brand color.
- No cream, no gradients, no dark mode.

## Type

Both fonts are free on Google Fonts. We host the files on our own site so pages load fast on weak signal.

- **Headings: National Park.** Based on the routed wooden signs in national parks.
- **Text: Public Sans.** The US government's web font. Plain, sturdy, and easy to read outside.

| Use | Computer | Phone | Weight |
|---|---|---|---|
| Main headline | 112 px | 60 px | 800 |
| Section headline | 60 px | 40 px | 700 |
| Small heading | 26 px | 23 px | 700 |
| Price | 44 px | 34 px | 700 |
| Body text | 18 px | 17 px | 400 |
| Captions and labels | 15 px | 15 px | 400 |
| Buttons | 20 px | 20 px | 700 |

Sentence case everywhere. Lines stay under about 70 characters.

## Layout

- **Grid:** 12 columns, 1280 px wide at most, 24 px gaps, 48 px side margins. On a phone, one column with 20 px margins.
- **Spacing steps:** 8, 16, 24, 32, 48, 72, 128 px. Sections get 128 px above and below on a computer, 72 px on a phone.
- **Alignment:** left. Nothing is centered except numbers in the calendar.
- **No cards and no ruled lines.** Everything is grouped with space, prices included.
- **Photos:** square corners, no shadow, no text on top. Color turned down about 12% so shots from different phones match. Each has a short, plain caption.
- **Buttons:** 56 px tall, 4 px corners, no shadow, no arrows. Yellow books, blue moves you to the next step, and everything else is an underlined link.

## Motion

- **What moves:** only what a person touches. Buttons change color in 120 ms. The menu and the FAQ answers open in 180 ms. A new booking step appears in 180 ms.
- **What never moves:** headlines, photos, prices, the lockers. Nothing fades in on scroll, sticks, tilts, counts up or plays by itself.
- **Why:** the current homepage hides sections until a scroll effect shows them. When I opened it, several areas were blank. On slow signal that looks broken.
- People who turn on Reduce Motion get no movement at all.

## AI tells to avoid

Drawn from current designer lists, including https://supercharge.design/blog/60-signs-of-ai-slop-in-ui-design

**Look**
- Purple or blue gradients, glow, frosted glass
- Cream background with a serif headline and a clay accent
- Near-black background with one bright accent
- Inter, or whatever font the tool picks first
- One headline word or line in a different color or italic

**Layout**
- Three matching cards in a row, cards inside cards
- The same rounded corner and gray shadow on everything
- Everything centered
- Small capital labels or pill badges above headlines
- "01, 02, 03" on things that are not steps (our booking steps really are steps, so they keep plain numbers)
- Arrows on every button, dots between words
- Dividers, rules and progress bars that repeat what spacing or a label already says
- Two of the same button on one screen

**Pictures**
- AI-made photos of the route, climbers or gear
- Emoji or stock icon sets
- Stock photos of other places

**Words**
- "Elevate," "seamless," "unforgettable," "your adventure awaits"
- "It's not just X, it's Y"
- Lines that would fit any rental shop
- Made-up reviews, counts or awards
- Too much text: explaining what a photo, price or heading already shows

### What the current site has from this list

The iPhone-style system font, rounded gray price cards, frosted menu bar, tilted 3D photo collage, scroll fades, and the moving lanyard down the left edge. All of it goes.

## What stays

- All prices, rules and policies in `js/config.js`
- The page order and most of the wording
- The five booking steps, and one decision per screen
- Ben's photos

## Status, December 26

Done in the preview: opening day March 15, 28 kits and 30 lanyards, permit line removed, county maps replaced with a link, no video outside the safety step.

Still to do:
1. Replace the Salewa gear pictures when the CAMP order arrives.
2. Replace the locker drawing with a photo once the lockers are in place.
3. Film the safety video.
4. Decide on lost-gear charges. The $80 lanyard charge is below the $100 each lanyard costs.
