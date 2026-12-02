---
name: polysocial-doc
description: Design and produce Polysocial documents (company profiles, brand decks, proposals, one-pagers, reports) as A4 PDFs in the polysocial.cc design system - white pages, Inter, two-tone grey/black headlines, thin dividers, full-bleed photo strips, a centred copyright footer. Use when the user asks for any Polysocial PDF or printed/shareable document, types /polysocial-doc, or asks to make a document "look like the company profile".
---

# Polysocial document design

Documents are hand-written HTML rendered to A4 PDF with the pre-installed
Chromium. Start from `template/document.html` (every component below is in it)
and the finished example `docs/company-profile/profile.html`.

## Workflow

1. Read the source content (website pages in `site/`, the user's brief). Write
   for the document's reader: a document for brands speaks to brands ("you",
   "your brand", "your creators"), never from the creator's side.
2. Copy `template/` to `docs/<doc-name>/`, keep the CSS, replace the pages.
   `template/img/photo-1..3.jpg` are grey placeholders: replace them with real
   photos (see Photos below) or delete the strip.
3. Show the user **screenshots** of the pages you changed, one page at a time
   if they are reviewing page by page:
   `NODE_PATH=$(npm root -g) node .claude/skills/polysocial-doc/scripts/shots.cjs docs/<doc-name>/document.html <scratch-dir> 2 3`
   Look at every screenshot yourself before sending it: nothing may touch or
   overlap the footer, no orphaned one-word lines in headlines.
4. Make the PDF **only when the user asks for it**:
   `NODE_PATH=$(npm root -g) node .claude/skills/polysocial-doc/scripts/render.cjs docs/<doc-name>/document.html docs/<Doc-Name>.pdf`
   Then rasterise it (`pdftoppm -r 40 -png`) and check every page.
5. Commit the HTML, its `img/` folder (with `img/CREDITS.md`) and the PDF.

## Design rules (from the user's review of the company profile)

**Type and colour**
- Inter only. Body text is Inter Regular (400) everywhere; headings 600.
- No all caps anywhere: no uppercase eyebrows, labels or buttons.
- Headlines are two-tone, as on polysocial.cc: key words in ink `#121212`,
  connecting words in grey `#A0A0A0` (`<span class="g">`). Blue `#1548EB`
  (`.b`) only for one highlight per page at most (e.g. "It's free", "0%").
- Colours come from the site tokens in the template; coral `#FF6B4A` appears
  only in the cover avatars' context and diagrams, never as text.

**Layout**
- One column. Paragraphs run the full content width. Use two columns only for
  two genuinely parallel lists (e.g. "What you do" / "What your creators do"),
  and put them in one shared grid (`.steps.two`, items interleaved) so matching
  rows line up.
- No grey boxes, cards, coloured bands or blue pill tags. Group with thin
  `1px #E4E4E4` dividers and white space only.
- Simple and subtle: lists are `.rows` (grey label, ink value) or `.steps`
  (grey `01`-style numbers, title, one or two lines of text). No bullets with
  coloured dots, no chat bubbles, no icons, no emoji.
- Side-by-side items (e.g. a timeline of three periods, big numbers) are
  separated by thin vertical lines; centre the text in each column when they
  are short statements.
- Every page has the same footer, centred, and nothing else in it:
  `© <year> Hygge Industries (Pvt) Ltd, operator of Polysocial`.
  No page numbers, no wordmark, no logo in the footer.

**Cover**
- Mirrors the polysocial.cc home hero: "Welcome to the" (grey) / avatars +
  "creator" / "economy." centred, plus the footer. Nothing else: no logo,
  no button, no subtitle, no "company profile" tag. The avatars are the three
  home-page hero photos (`template/img/a1-a3.png`).
- Avatars: white ring, overlapping, **no box-shadow** - Chrome stores the
  shadow as a separate grey image that iPhone PDF viewers draw as grey squares.
  Avoid `box-shadow`, `filter` and translucent overlays on images anywhere in
  a PDF for the same reason.

**Photos**
- Inner pages may open with a full-bleed photo strip (`.strip` +
  `.page.has-strip`): 40 mm tall, across the full page width, photos touching
  edge to edge, square corners, 3 to 5 photos. Not every page needs one; the
  last pages (pricing, contact) usually have none.
- Photos must match the page's topic (e.g. people on their phones for a page
  about social media and trust, people excitedly eating at casual restaurants
  for a page about customers creating content). Never reuse a photo across pages.
- No visible third-party brand names or logos (packaging, cups, signage, app
  screenshots of other brands). Zoom in on each candidate before using it.
- Sources: content creator photos from the website (`src-assets/img/`), or
  royalty-free photos from Pexels (download from `images.pexels.com`, which
  this environment can reach; find photo IDs with a web search restricted to
  pexels.com). Record every external photo's source in `img/CREDITS.md`.
- Don't use rounded corners on photos; don't put a photo where it doesn't fit
  the topic - an empty, airy page is better than a mismatched image.

**Diagrams**
- Draw them as inline SVG in the document's style: thin lines, site colours,
  Inter labels placed beside the drawing with thin leader lines. Keep labels
  out of shapes and make sure leader lines don't cross photos or labels.

**Content**
- Facts only from the website or the user. Current pricing: free to create a
  campaign, no platform or processing fees for brands, one 15% commission
  taken from creator payouts. Don't add "not your budget"-style asides.
- Don't name other brands, campaign clients or partners unless the user asks.
- Contact: +94 772 540 134, support@polysocial.cc, polysocial.cc, Sri Lanka.

## Components (all in `template/document.html`)

| Class | Use |
|---|---|
| `.page`, `.page.has-strip`, `.foot` | A4 page frame, strip variant, centred footer |
| `.cover`, `.hero`, `.av` | Cover title with overlapping avatars |
| `.display`, `.h2`, `.h3`, `.g`, `.b`, `.body`, `.small` | Type scale and colours |
| `.strip` | Full-bleed photo strip at the top of a page |
| `.rows` | Label / value list with dividers (`.stack` puts name above details) |
| `.steps`, `.steps.two`, `.step`, `.step.plain`, `.step.label` | Numbered, unnumbered or labelled lists; `.two` aligns two lists |
| `.stats` | Big numbers separated by thin vertical lines |

If content runs into the footer, tighten in this order: section margins,
shorter copy, drop the least important row, smaller page headline (30pt).
Never shrink body text below 9pt.
