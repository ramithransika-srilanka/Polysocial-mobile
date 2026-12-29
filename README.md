# Polysocial Mobile

Landing page for **Polysocial Mobile**, exported from Figma and served as a
conventional, file-based static site with an image/video optimization pipeline.

## Layout

```
site/                  deployable static site — Netlify publishes ONLY this folder
  index.html, *.html   one file per page; the URL is the filename without .html
  campaigns/<name>/    one self-contained folder per campaign page (/campaigns/<name>)
  assets/              generated, content-hashed images / video / fonts / js / svg
  robots.txt, sitemap.xml, site.webmanifest, favicons, og-share.png
src-assets/            raw originals the pipeline reads from — drop new media here
scripts/               build pipeline (paths shared via scripts/paths.mjs)
build/                 intermediate artifacts (page.raw.html, asset-manifest.json, …)
netlify.toml           publish dir + cache headers for polysocial.cc
.github/workflows/      deploy-netlify.yml - deploys site/ on push to release-* (see Release)
                         pages-preview.yml  - preview of develop on GitHub Pages (see below)
.claude/skills/release/ the /release command for Claude Code
```

| Path | What it is |
| --- | --- |
| `site/index.html` | The home page. References real, fingerprinted asset files (no base64 inlining). |
| `site/clipping.html` | The podcast clipping page, served at `/clipping` and linked from every footer as "Podcast clipping". Written for podcast owners: what clipping is, discovery stats, why it grows a show, what makes a clip work, the how-it-works chat and a creator CTA. Built on the LinkedIn UGC page's shell (nav, chat, contact pill, footer, desktop view); the hero's episode-to-clips visual is plain HTML/CSS with a small script. Photos are royalty-free Pexels images (ids in `src-assets/img/pexels/CREDITS.md`), cropped into `site/assets/img/clipping/`. |
| `site/campaigns/celeste/` | The Celeste campaign onboarding page, served at `/campaigns/celeste`. Vite build of [Campaign_onboarding](https://github.com/ramithransika-srilanka/Campaign_onboarding), built with `--base=/campaigns/celeste/` so assets resolve with or without the trailing slash. |
| `site/campaigns/carnage/` | The Carnage campaign onboarding page, served at `/campaigns/carnage`. A copy of the Celeste build with Carnage's logo, hero image and campaign copy swapped in (asset paths rewritten to `/campaigns/carnage/`). |
| `site/campaigns/pickme/` | The PickMe campaign page, served at `/campaigns/pickme`. Hand-written single page (no build). It opens with a dark welcome screen (collage of three PickMe rider photos in `campaign/rider-*.webp|jpg`, "Are you a PickMe bike rider?") and a phone number step (sent to Web3Forms), as on Celeste but without the splash or "how does it work" chat, then shows the campaign in the newer Polysocial app campaign design, with "About this campaign" at `#about`. The Join campaign button links to the creator app, https://creator.app.polysocial.cc/. The PickMe icon (`campaign/pickme-logo.png`) is the round badge; the hero is a CSS gradient; Inter is self-hosted in `fonts/`. |
| `site/campaigns/kixi/` | The Kixi campaign page, served at `/campaigns/kixi`. Hand-written single page (no build), modelled on the PickMe page for Kixi, a boutique café. It opens with a full-screen welcome photo (`campaign/welcome.webp|jpg`, someone holding an iced latte; original in `src-assets/campaigns/kixi/`) with "Collab with us" (Fraunces) at the top and, at the bottom, the community line, a Continue button and "Powered by Polysocial", whose Continue button goes straight to the campaign: there is no phone number step. The campaign ("Cozy corner campaign") uses the same Polysocial app campaign design as PickMe, with "About this campaign" at `#about` (a direct link to `#about` skips the welcome screen) and Join campaign linking to https://creator.app.polysocial.cc/. It is a photo carousel campaign (at least 10 photos, portrait 4:5), not Reels. The logo is `campaign/kixi-logo.png` (the KX smiley, cropped to its circle) and the hero is a photo of the café (`campaign/hero.webp|jpg`); originals in `src-assets/campaigns/kixi/`. Budget figures and follower counts are placeholders. Inter and Fraunces are self-hosted in `fonts/`. |
| `site/campaigns/spaceylon/` | The Spa Ceylon page, served at `/campaigns/spaceylon`. Hand-written single page (no build): a welcome screen copied from the Spa Ceylon NFC tap card, with the floral pattern (`bg.webp`) behind a round teal card with a purple ring, holding the logo (`logo.png`, cut from the card PDF), "Join our content creator community" in Trajan Pro (Cinzel stands in where Trajan Pro is not installed) and a Cormorant Garamond italic line. Continue is a link to the campaign in the Polysocial creator app (https://creator.app.polysocial.cc/j/rtiv7VVNxWjPZfo0W8oGRfb5NNJe60NM); the page has no campaign view of its own. "Powered by Polysocial" sits under the button as plain white Inter Medium. Cinzel, EB Garamond, Cormorant Garamond and Inter Medium are self-hosted in `fonts/`. |
| `site/campaigns/bayleee/` | The Bayleee campaign page, served at `/campaigns/bayleee` (the left "Earn up to Rs. 100,000" QR card points here). Hand-written single page (no build), a copy of the Kixi page for Bayleee's festive season creator campaign, "Worth Dressing Up For": a full-screen welcome photo (Bayleee's own collection shot, `campaign/welcome.*`; original in `src-assets/campaigns/bayleee/`) with "Earn up to Rs. 100,000" (Gloock) at the top and "Bayleee is inviting creators to its festive season influencer campaign…", Continue and "Powered by Polysocial" at the bottom, with no phone number step. Continue (and Join campaign) is a link to the campaign in the Polysocial creator app (https://creator.app.polysocial.cc/j/4FrVYg5hVnLJPU9EQ4WKvyEtyQsaDRmz); the page's own campaign view, in the same Polysocial app campaign design, is now reached only by a direct link to `#about`. That campaign is "Bayleee | Worth Dressing Up For": creators show a real plan they are dressing up for in a 30–60 second vertical Instagram video, tagging @bayleee.srilanka. Its About view follows the Polysocial brief format (message, brief, actions, requirements grid with duration/hook/language/captions, platforms, hook ideas, must show shots, call to action, restrictions), with the Bayleee bag as the brand visibility. The logo `campaign/bayleee-logo.png` recreates the round BAYLEEE avatar; the "joined" faces are Pexels photos; budget figures and follower counts are placeholders. Gloock and Inter are self-hosted in `fonts/`. |
| `site/campaigns/mimosa/` | The Mimosa campaign page, served at `/campaigns/mimosa` (the right "Send us snapshots of your lifestyle with Mimosa" QR card points here). Hand-written single page (no build), a copy of the Bayleee page with Mimosa's content. The welcome screen is Mimosa's own photo (a woman with blue Mimosa bags) on a matching wall colour, sized from the screen (`--s` in the page CSS) so she is as large as fits, with her head just under "Join our creators' community" in Gilda Display (the serif closest to Mimosa's creator card), with "This Christmas, send us lifestyle snapshots of you in Mimosa, and earn up to Rs. 100,000.", Continue and "Powered by Polysocial" at the bottom over a soft wall-coloured fade, just below the bags. The page's campaign view ("Mimosa | Christmas Lifestyle Snapshots": an Instagram carousel of 4–8 full-length lifestyle snapshots in festive places, modelled on the Lifestyle Snapshots section of mimosaforever.com, tagging @mimosa_clothing), in the Polysocial app campaign design; its About view at `#about` follows the Polysocial brief format, with the blue Mimosa bag as the brand visibility. Continue and Join campaign link to the Mimosa campaign in the creator app (https://creator.app.polysocial.cc/j/K876oZQKBmjL4eeJRQZEvhPGW7yJZsxZ); the page's own campaign view is reached only by a direct link to `#about`. Image notes are in `src-assets/campaigns/mimosa/CREDITS.md`; the logo recreates the bag wordmark; the "joined" faces are Pexels photos; budget figures and follower counts are placeholders. Gilda Display and Inter are self-hosted in `fonts/`. |
| `site/campaigns/astroid/` | The Astroid campaign page, served at `/campaigns/astroid` (the Astroid "Create content for us & earn Rs. 100,000" QR tag points here). Hand-written single page (no build), a copy of the Bayleee page in the Astroid tag's design: navy `#1A4567` and white, the white A mark (cut from the tag PDF, `campaign/astroid-mark.png`), "Create content for us & earn" in Barlow Condensed ExtraBold Italic with Rs. 100,000 in a slanted white box, the tag's faint diagonal bands, a white Continue button with the QR card's cut corner, and spaced Barlow "Powered by Polysocial". The welcome photo is Astroid's gym shot, cut around the woman in purple so she is centred on any screen (`campaign/welcome.*`; original in `src-assets/campaigns/astroid/`). Continue and Join campaign link to the campaign in the creator app (https://creator.app.polysocial.cc/j/G51zdnAJWSGZDnCzbtucscT-qOlzdZq3); the page's own campaign view ("Astroid \| Unwrap Your Festive Fit", the Christmas unwrap-to-wear Reel brief) is reached only by a direct link to `#about`. The avatar `campaign/astroid-logo.png` is the mark on navy; the "joined" faces are Pexels photos; budget figures, follower counts and the @astroid_sl handle are placeholders to confirm. Barlow, Barlow Condensed and Inter are self-hosted in `fonts/`. |
| `site/campaigns/arienti/` | The Arienti campaign page, served at `/campaigns/arienti` (the Arienti QR tag points here). Hand-written single page (no build), a copy of the Bayleee page in the Arienti tag's design: ivory `#F4EEE6`, charcoal `#3D3D3D`, the tag's thin arch outline, the script wordmark (cut from the tag PDF, `campaign/arienti-wordmark.png`), "Create content for us & earn *up to Rs. 100,000*" in Cormorant Garamond, and spaced Jost capitals on the Continue button and "Powered by Polysocial". The welcome photo is the red shirt dress panel of Arienti's collection shot, cut so she is centred, placed under the title and fading up into the ivory (`campaign/welcome.*`, shown 2x from a 310px-wide panel; original in `src-assets/campaigns/arienti/`). Continue and Join campaign link to the campaign in the creator app (https://creator.app.polysocial.cc/j/HsVKwnZPnv0C7QftcGqgNnrg3BLxhhll); the campaign view ("Arienti \| Unwrap Your Festive Look") is reached only by a direct link to `#about`. The "joined" faces are Pexels photos; budget figures and follower counts are placeholders, and the brief asks creators to tag Arienti's Instagram account (handle not confirmed). Cormorant Garamond, Jost and Inter are self-hosted in `fonts/`. |
| `site/campaigns/foa/` | The F.O.A landing page, served at `/campaigns/foa` (the F.O.A QR tag points here). Hand-written single page (no build) in the F.O.A tag's design: black and white, the F·O·A wordmark (taken from the tag PDF, `campaign/foa-logo.*`), Cormorant Light capitals and widely spaced Inter, with a hairline ring (the O of the wordmark) behind the offer. First screen: wordmark, "Create content for us · earn up to Rs. 100,000", one line, a white Continue button and "Powered by Polysocial"; below: How it works (Wear, Film, Earn), who we're looking for and a second button. Both buttons link to https://creator.app.polysocial.cc/j/88lUc5adDUbbtFwNwnOoypIEyM9keDsp. No photos. Cormorant and Inter are self-hosted in `fonts/`. |
| `site/campaigns/pepperstreet/` | The Pepper St. landing page, served at `/campaigns/pepperstreet` (the Pepper St. QR tag points here). Hand-written single page (no build) in the tag's streetwear design: black, white, heavy Montserrat capitals, "EST. 2020 · COLOMBO". The first screen fans out the three collection images (Acid Archive, Piped Up, Pepper Essentials; cut from a screenshot of pepperstreet.co supplied by the Polysocial team, the site's carousel arrow painted out; original in `src-assets/campaigns/pepperstreet/`) above "Create content for us & earn up to Rs. 100,000" and a white Continue button; below: How it works, the collections and where to shop. Both buttons link to https://creator.app.polysocial.cc/j/uUlxK5bnam_HIEBVJmuyS0wjJdG6q-PB. Montserrat is self-hosted in `fonts/`. |
| `site/campaigns/isleofgelato/` | The Isle of Gelato landing page, served at `/campaigns/isleofgelato` (the Isle of Gelato QR tag points here). Hand-written single page (no build) in the tag's design: white, the rounded mint frame, the cone logo (taken from the tag PDF, `campaign/isle-logo.*`), bold Montserrat capitals with the amount in green, Sacramento script ("Taste it. Film it. Share it.") and soft mint shapes. First screen: logo, offer, a mint Continue button; below: How it works, local flavours to look out for (with a note that the cabinet changes) and the address, 60A Pedlar Street, Galle Fort. Both buttons link to https://creator.app.polysocial.cc/j/RvTtes7HbZ8MyhwznPVnF-Pc6Fl5q-wu. Montserrat and Sacramento are self-hosted in `fonts/`. |
| `site/campaigns/wildore/` | The Wildoré Café & Bakery landing page, served at `/campaigns/wildore` (the Wildoré QR tag points here). Hand-written single page (no build) in its own layout, in the Wildoré tag's design: deep wine, the gold wordmark (taken from the tag PDF, `campaign/wildore-logo.*`), a thin double gold frame, Cormorant Garamond and Marcellus capitals. The first screen holds the wordmark, the café's own photo of its lantern-lit counter in a double gold frame that takes the remaining height (`campaign/cafe.*`, original in `src-assets/campaigns/wildore/`), "Create content for us & earn up to Rs. 50,000", a gold Continue button and "Powered by Polysocial". Below the fold: How it works (Visit, Film, Earn), ideas to film from Wildoré's menu, the address (65 Jawatta Road, Colombo 05) and a second button. Both buttons link to the campaign in the creator app (https://creator.app.polysocial.cc/j/GXco7NCqtXT8vDsPEptwba3ofj5HbK3I). Cormorant Garamond and Marcellus are self-hosted in `fonts/`. |
| `site/bio/` | The Instagram bio link page, served at `/bio`. Hand-written single page sized to fill the Instagram in-app browser (100dvh). The title reuses the home page hero avatars from `/assets/img/`; the buttons follow the design system (Inter Medium 14px, pill, `--shadow-button`, hover/pressed shades). "Tap here if you are a creator" goes to `/creators`, "…a brand" to `/brands`; the round buttons mail support@polysocial.cc and call +94 77 254 0134. The group photo always keeps a minimum gap (`--photo-gap`) under those buttons and is cut off from the bottom on short screens. Photo in `img/`, Inter self-hosted in `fonts/`. Marked `noindex`. |
| `site/truth/` | truth.polysocial.cc, a hand-written single page. This is the approved consumer flow: hero with 3D products, promise stripe, Check the truth button, This is how stripe with three cards, Shopping for yourself (product card), AI shopping for you (connector menu). After it, awaiting approval: the dark Polysocial platform section (`#polysocial`), one paragraph on a screen that stays put, read as you scroll (current part white, the rest grey), with small 3D icons (our own Blender models, sources in `tools/avatars/`). Once read, the dark screen's lower edge stretches down and pinches into a point on white, its letters fall along the curves into that point, short customer questions keep following them, and the sentence on the white under the point fades over to "Truth API for commerce." (plain transforms, no canvas, so phones can take it; with reduced motion everything is simply shown); a coral sheet for brands (`#brands`) that slides over it, with the Join the waitlist button; a white sheet that slides over that with one YouTube video and the footer, which has the same text and links as polysocial.cc and is kept in both pages. (`conversation-economy.html`, a draft essay, is not linked from anywhere now.) The player only loads when someone presses play, which keeps phones from running out of memory. The Contact button in the bar opens `contact.html`, a page that fits one screen. Join the waitlist opens an email field in place; sign-ups go to a Google Sheet through the Apps Script in `tools/waitlist/Code.gs` (its web app address is `WAITLIST_URL` in the page's script). From the cards on, one scroll moves one step: from the cards to the video the page takes swipes, wheel turns and keys itself and goes to the next step (the last script; each section adds its steps to `film.steps`). A swipe made while a step plays is kept, and the step plays on faster. With reduced motion the page scrolls as usual. Keep the consumer flow as it is when adding flows for other audiences. The pages are served at `/truth/`, and `site/_redirects` shows them at truth.polysocial.cc, a domain alias of the Netlify site. The Truth item in the top bar and mobile menu of every main page links to https://truth.polysocial.cc/. Search engines are pointed at the subdomain (`canonical`); the draft essay stays `noindex`. Model credits are in `img/objects/CREDITS.txt`. |
| `site/truth-connector-pitch/` | The Truth Connector pitch page, served at `/truth-connector-pitch`. Hand-written single page, built mobile first So far: the hero, the text "Truth needs to be visible" alone ("visible" comes into focus from a blur), pinned while the next slide rises over it from the bottom as you scroll. That slide is a full-screen photo of a phone in someone's hands, `img/phone-in-hand.*`, cropped from the sides only out of `src-assets/truth-connector-pitch/phone-in-hand.webp` (whose phone screen is transparent, filled white in the crop). The photo stays pinned for three screens of scroll while the text under the phone flips (3D card turn, line by line) through "Millions of brands / popping up every day", "Every brand is trying / to be creative" and "Very few trying / to be trustworthy"; scroll position only picks the statement, the motion is CSS transitions (with prefers-reduced-motion it just cross-fades). Then a pinned, text-only stretch on the light background where "Trust signals / are not visible / for the shopper" flips in as it arrives and then flips over to "Imagine this…", which later fades out in place instead of scrolling away (same flip; both sections use the `flipper()` helper in the page script). Then the shop section: the phone frame from /brands (`img/phone-frame.webp`) slides up with only its top 4/5 showing (the space above is kept for a heading), the stage pins, and the visitor's scroll drives a shopping trip inside the visible part of the screen: a made-up clothing shop scrolls until the Linen Relaxed Shirt is found and tapped, its product page pushes in and scrolls through the details and back, Add to cart is tapped (label cross-fades to "Added", cart badge pops), the cart icon opens a Checkout page and the finger hesitates at Pay (a blue pill with a white arrow disc): it hovers without pressing and grows slightly, a dark fill floods out from the disc and the label cross-fades to "Are you sure?", the button follows the finger a little (magnetic pull) and gives a small fading wiggle, then the finger lifts away, the fill shrinks back to blue "Pay" and the finger fades — a one-shot WAAPI sequence in `hesitate()` plus the `.is-unsure` / `.hovering` classes. Once that has played (it waits for it even on a fast scroll), the phone blurs and greys out and "That’s the uncertainty / about the product" rises in the centre of the screen, replacing the caption above. About 1.5 s later (it waits for that too), everything fades away and "What if there is an opening before every checkout / to check the truth about the product?" rises in its place. Captions above the phone follow the beats: "After hours of scrolling. / You finally found what you want.", "Checked all the product details", "Right before the checkout. / You hesitate." No bottom sheets. Every product image is a grey `.thumb` placeholder (put an `<img>` inside it to fill it); the beats are the `B` fractions in the shop script. Inter self-hosted in `fonts/`. Marked `noindex`. |
| `site/creator-map/celeste/` | The Celeste Daily creator community map, served at `/creator-map/celeste`. Self-contained page in the site's design system; the creator list lives in `data.js` (fields with no data yet are `null`); profile pictures go in `avatars/`. An optional `facebook` URL (with `facebookFollowers`) adds a Facebook link and count beside the Instagram handle (map and creator list), and an optional `tiktok` URL with `tiktokFollowers` adds a TikTok link and count (tiers and totals still count Instagram followers only). Its location options are US states only (California, Maryland, New York, North Carolina; a creator in a city goes under its state), and its lifestyle options add Upper-middle (between Premium and Middle-income) (the Sri Lankan bands and Diaspora were removed; parked creators keep their old values). Its line-up is Heshani Liyadipita, Elizabeth (@dolly.ootd), Lahiru Wahumpurage (@letsgo_dt), Sasvi and Dshani Bernard; the 16 creators it started with are kept in `parked`. Marked `noindex`. |
| `site/creator-map/pickme/` | The PickMe creator map, served at `/creator-map/pickme`. A copy of the Celeste map with its own `data.js`, avatars, reels and roster key (`polysocial.creatorMap.pickme.roster`). Its line-up is André Hamann alone; the 16 creators it started with are kept in `parked`. Its option lists add German (language), Overseas (location) and Upper-middle (lifestyle, between Premium and Middle-income). |
| `site/creator-map/moov/` | The Moov creator map, served at `/creator-map/moov`. A copy of the Celeste map with 5 of its 16 creators (the other eleven, including both momfluencers, are kept in `parked`), its own `data.js`, avatars, reels and roster key (`polysocial.creatorMap.moov.roster`). Individual creator prices are blurred everywhere on the page (chart labels and axis, median, tooltip, "Cheapest to priciest" tile, profile); only the total and average are shown. Marked `noindex`. |
| `site/brand-app-demo/` | The brand app tour, served at `/brand-app-demo`. Desktop only. A browser window runs a copy of the brand web app (`app/`, built from [brand-web-app](https://github.com/ramithransika-srilanka/brand-web-app) `main` by `scripts/build_brand_app_demo.py`) on a Patty Pop demo account, and the tour drives it in stages: Create a campaign (brief, design, budget, go live, then approval by the Polysocial team), Manage creators (invite-only tours: the creator list, profiles and, for flat fees, Negotiations), Review content (two weeks later: What’s new, approve and reject submissions, Approved content) and Review analytics (analytics, engagement, the daily chart, top creators, budget and cost). The jump to two weeks later is `demoLaunch()` in the build script, which adds a live campaign with many approved posts and new submissions. Creator posts, two campaign covers and the creator portraits are royalty-free Pexels photos in `src-assets/img/pexels/` (see `CREDITS.md` there), each used once; the creators are fictional. The campaign menu item of the current step stays lit above the dimmed app. A Select Demo Flow menu at the top left above the window picks the tour; Open · Performance fee and Join link · Performance fee are shown (`SHOWN` in the page; the two invite-only tours are built but hidden). The four tours are Open · Performance fee, Join link · Performance fee, Invite only · Flat fee and Invite only · Performance fee (also `#open-performance`, `#link-performance`, `#invite-flat`, `#invite-performance`). A join link campaign can only be seen and joined through its link or QR code, which Polysocial makes the day it goes live: it shows at the top of What's new and on its own Join link page, and Creators lists who joined through it. The blue card inside the window steps through the whole tour; under the window, the current main step is described, with Back / Next step and a progress bar that jumps to any step. Invite-only tours show the creator map (`/creator-map/celeste`) without changing its roster. The invite-only performance fee choice on the Budget step exists only in this demo copy, not in the real app. The demo's state lives in `demo.pattypop.*` local storage keys and resets on every load. Marked `noindex`. |
| `site/creator-list/` | The creator list, served at `/creator-list`: a profile card for every creator on the Celeste map, with search, language, persona and tier filters and sorting. Reads the same `/creator-map/celeste/data.js` (and avatars), parked creators included. Desktop only, like the map: below 768px it shows an "Open on desktop" notice. Each card has an Add to map / Remove from map button; `creator-map/celeste/roster.js` keeps those choices in the visitor's localStorage (data.js stays the default line-up for everyone else), and the map reads them, live across tabs. The list links to the map, but the map has no link back to the list. A creator with a `reels` file (`creator-map/celeste/reels/<name>.md`: a breakdown of their last 50 reels, topped by a "Persona tags" section citing the reels behind each tag) gets a "Reel breakdown" button that opens it in a side panel. Marked `noindex`. |
| `site/assets/` | **Generated, deployable.** Optimized, content-hashed images / video / fonts / JS. Safe to cache forever. |
| `src-assets/` | **Sources.** Raw originals (PNG/JPEG/MP4/GIF/woff2/SVG/JS) the pipeline reads from. Not deployed. |
| `scripts/optimize.mjs` | The image/video pipeline (sharp + ffmpeg). Re-runnable. |
| `scripts/build_html.mjs` | Rewrites `site/index.html` from the optimized assets (`<picture>`, `srcset`, posters, hashed URLs). |
| `scripts/build_seo.mjs` / `build_sitemap.mjs` | Per-page `<head>` SEO tags and `site/sitemap.xml`, driven by `scripts/seo-config.mjs`. |
| `scripts/extract_bundle.py` | One-time de-bundler that turned the original single-file Figma export into `src-assets/` + `build/page.raw.html`. |
| `scripts/release.sh` | Cuts the next `release-<version>(<build>)` branch and pushes it with `develop`/`main` (see **Release**). |
| `build/asset-manifest.json` | Generated map of every source → its optimized outputs (dimensions, sizes, variants). |

### Adding a campaign page

Put it in its own folder, `site/campaigns/<name>/index.html`; it is served at
`/campaigns/<name>`. Keep anything only that campaign uses (images, scripts)
inside the same folder so it can be updated or removed as one unit.

## How the optimization works

`scripts/optimize.mjs` reads `src-assets/{img,video,...}`, writes to `site/assets/` and, for every raster
image, emits:

- **AVIF and WebP** at responsive widths (480 / 960 / 1440 / 1920 + native),
- an optimized same-format **fallback** (mozjpeg / palette PNG),
- **content-hashed filenames** (e.g. `hero-1.960w.a1b2c3d4e5.avif`) so they can
  be cached forever,
- **metadata stripped** from every output,
- visually-lossless quality (AVIF q82 / WebP q84).

Animated GIFs become **animated WebP** (with the GIF kept as a `<picture>`
fallback). Every video is **re-encoded**, not just copied:

- **MP4 fallback** — H.264 **Main** profile, **CRF 26**, `+faststart` (playback
  starts before the full file downloads);
- **VP9 WebM** alternate (smaller still for browsers that accept it);
- a compressed **poster** (WebP + JPEG) from the first frame;
- **audio is stripped** (`-an`) — every video here is a silent, muted, looping
  background, so its audio track is dead weight;
- each rendition is **right-sized** to how big it renders on the page via the
  `VIDEO_TARGET_W` map in `optimize.mjs` (e.g. a 159 px card is encoded at 360p,
  not 720p). Videos not listed there default to `DEFAULT_VIDEO_W` (720p), so
  **new videos are optimized automatically**.

It prints before/after sizes and is idempotent — re-running only re-encodes new
or changed sources. The originals in `src-assets/video/` are never modified.

`scripts/build_html.mjs` then rewrites `build/page.raw.html` into `site/index.html`:

- every static `<img>` becomes a `<picture>` with AVIF → WebP → original
  fallback, `srcset` + `sizes`, intrinsic `width`/`height` (no layout shift),
  `decoding="async"`, and `loading="lazy"` for below-the-fold images;
- **hero** videos (listed in `HERO_VIDEOS` in `build_html.mjs`) get
  `preload="auto"`, a `poster`, WebM+MP4 `<source>`s, and a
  `<link rel="preload" … fetchpriority="high">`ed poster. The hero video is
  **buffered behind the dark loading screen** — the loader will not dismiss
  until it can play through (4 s minimum, 12 s safety cap);
- **every other** video gets `preload="none"` and is lazy: fetched and played
  only when it scrolls near the viewport. `#fanVideo` does this via its own
  fan-swap logic; any *future* below-the-fold video inherits the same behaviour
  automatically through the generic `_armLazyVideos()` observer — just drop it
  in with `preload="none"`. All decorative videos are `muted playsinline loop`.

### Adding a video

1. Drop the raw file in `src-assets/video/`.
2. Reference it in `build/page.raw.html` with a `<video>` tag (see `#fanVideo`).
3. (Optional) add its basename to `VIDEO_TARGET_W` to right-size it, and to
   `HERO_VIDEOS` if it's above the fold.
4. `npm run build`. It's re-encoded, right-sized, given a poster + WebM, and
   wired to the correct loading strategy with no further code.

## Re-running the pipeline

```bash
npm install
npm run build      # optimize assets + rebuild site/index.html
npm run serve      # http://localhost:8099  (serves site/)
```

To add a new image: drop it in `src-assets/img/`, reference it in the page
source (`build/page.raw.html`) like the others, then `npm run build`.

## Release

polysocial.cc is served by Netlify, and it only changes when a **release
branch** is pushed. Day-to-day work goes to `develop`; a release pins that
commit and deploys it.

### Branch model

| Branch | Purpose | Deploys? |
| --- | --- | --- |
| `develop` | Where work is committed. | No |
| `main` | Always the same commit as `develop`. | No |
| `release-<version>(<build>)` | One branch per release, cut from `develop`, e.g. `release-1.0.0(2)`. Old ones are kept for rollback. | **Yes**: every push deploys to Netlify production |

### Releasing with `/release` (Claude Code)

Open Claude Code in this repo and type:

```text
/release          # next build of the current version: release-1.0.0(1) -> release-1.0.0(2)
/release 1.1.0    # new version: release-1.1.0(1)
```

It then:

1. commits any uncommitted work to `develop` (it stops and asks if you're on another branch);
2. checks that every link/asset in `site/` resolves;
3. works out the next release name;
4. pushes the same commit to `develop`, `main` and the new release branch in
   one atomic push, so all three move together or none do;
5. waits for the **Deploy to Netlify (release)** workflow the push triggers;
6. checks the live site and reports the release name, commit, run link and result.

The command is defined in `.claude/skills/release/SKILL.md`.

### Releasing without Claude

The git part is a plain script. Commit your work to `develop` first:

```bash
scripts/release.sh --dry-run   # show what would be released and pushed
scripts/release.sh             # release-1.0.0(1) -> release-1.0.0(2)
scripts/release.sh 1.1.0       # release-1.1.0(1)
```

It refuses to release, and pushes nothing, when:

- the working tree has uncommitted changes;
- `main` has commits `develop` doesn't (merge them into `develop` first);
- local `develop` and `origin/develop` have diverged;
- nothing is new since the last release (to redeploy, see **Rollback / redeploy**).

### How the deploy works

- `.github/workflows/deploy-netlify.yml` runs on every push to a `release-*`
  branch and publishes `site/` to Netlify production, with the headers from
  `netlify.toml`. There is no build step: the committed HTML is what ships.
- `ignore = "exit 0"` in `netlify.toml` cancels every build Netlify would start
  from a git push, so pushes to `develop`/`main` never go live.
- Only `site/` is published. `scripts/`, `src-assets/`, `build/` and
  `package.json` are never served.

### Rollback / redeploy

Actions → **Deploy to Netlify (release)** → **Run workflow** → pick the release
branch (an older one to roll back, the current one to redeploy).

### One-time setup

A repo admin adds two **repository secrets** under Settings → Secrets and
variables → Actions (Secrets tab, not Variables, not an environment):

| Secret | Where to get it |
| --- | --- |
| `NETLIFY_AUTH_TOKEN` | Netlify → avatar → User settings → Applications → Personal access tokens → New access token |
| `NETLIFY_SITE_ID` | Netlify → the site → Site configuration → General → Site details → Site ID |

In Netlify's build settings, leave **Base directory** and **Build command** empty.

### Troubleshooting

- **`Missing repo secret NETLIFY_AUTH_TOKEN` / `NETLIFY_SITE_ID`**: the secrets
  above aren't set. Add them, then **Re-run jobs** on the failed run.
- **Push rejected**: someone pushed to `develop`/`main` in the meantime.
  Pull, then release again. The script never force-pushes.
- **`nothing new since release-…`**: `develop` has no commits since that
  release. Commit something first, or redeploy the existing release branch.

## Caching

All of `site/assets/` is fingerprinted, so those files are immutable — cached
for a year. HTML is not fingerprinted and is always revalidated so deploys
appear immediately.

- **Netlify** (polysocial.cc) — `netlify.toml` sets
  `/assets/*` → `Cache-Control: public, max-age=31536000, immutable`; HTML keeps
  Netlify's default `max-age=0, must-revalidate`.

## Verifying in the browser

Open DevTools → **Network** → filter **Img**, hard-reload (⌘/Ctrl-Shift-R):

- image responses should be **`avif`/`webp`** (Type column), not png/jpeg;
- scrolling should trigger below-the-fold images on demand (lazy loading);
- the **Size** column totals should be a fraction of the originals — image
  payload drops from **~13 MB to ~1.8 MB (≈86% smaller)**;
- switch the filter to **Media** to see the videos served as **WebM** with a
  poster showing instantly.

Total page transfer drops from the original **24 MB single file** (which blocked
rendering until fully downloaded) to **~4–5.6 MB** streamed on demand, with the
first paint after roughly half a megabyte.

## Preview on GitHub Pages

Every push to `develop` publishes a preview of unreleased work at
https://ramithransika-srilanka.github.io/Polysocial-mobile/
(`.github/workflows/pages-preview.yml`). GitHub Pages serves the repo under the
`/Polysocial-mobile/` folder, so `scripts/build_pages_preview.py` copies `site/` to
`_site/` and prefixes the site's root links (`/assets/...`, `/pricing`, `/`) with it.
`site/` is not changed, and the Netlify deploy of polysocial.cc is not involved.

One-time setup: Settings → Pages → Build and deployment → Source: **GitHub Actions**.
