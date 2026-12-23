---
name: image-gallery
description: >
  Build a single-file, self-contained HTML image gallery for sharing.
  Takes a directory + glob of source images, resizes each to a target
  width fraction (default 60%), embeds them as base64 data URLs, and
  emits one shareable HTML file. Gallery UX: one image at a time, prev/
  next via on-screen < > buttons, arrow keys, or clicking the left /
  right half of the stage. Has special handling for macOS Screenshot
  filenames — a ``--from-time HH.MM.SS`` cutoff parses the in-filename
  12-hour timestamp (including the U+202F narrow no-break space macOS
  uses), converts to 24h, and filters. Trigger when the user wants a
  "shareable gallery / slideshow / deck of screenshots", a "single
  HTML file of screenshots", or asks to share a series of images via
  one file. Don't use for: full presentation deck authoring (use a
  slides tool), or persisted multi-file websites (this is one-file
  share by design).
---

# image-gallery

If `local.md` exists in this skill's folder, read it first (the owner's usual folders).

Turn a directory of images into one self-contained, scrollable HTML
file — no separate image files needed to share. The whole gallery
lives inside one ``*.html`` you can email, drop in Slack, or AirDrop.

## Why this skill exists

Screenshot batches (one-off product previews, bug walkthroughs, demo
walks) often need sharing. Pasting 12 PNGs into a
chat is awkward; a slide deck is overkill. One static HTML file is
the right unit — opens in any browser, no install, no server, no
"can you re-share that?" round-trip.

Built for the most common shape: macOS Screenshot dir + a time cutoff.
General enough for any image dir + glob.

## What it produces

One HTML file. Each image is base64-embedded so the file is
self-contained — open it offline, send it to anyone, no broken
``<img src>`` links. Gallery UI:

- One image at a time, max-width fit-to-viewport.
- ``<`` / ``>`` buttons floating left/right.
- Click left half of stage → previous, right half → next.
- Keyboard: ``ArrowLeft`` / ``ArrowRight`` / ``Space`` / ``Enter`` /
  ``Home`` / ``End`` / ``PageUp`` / ``PageDown``.
- Counter ``3 / 12`` in the top-right.
- Dark slate background; minimal chrome.

Per-image resize is via macOS ``sips`` (built in). The default scale
is ``0.6`` (60% of original width); pass ``--scale`` to override.

## Invocation

```bash
<this skill's folder>/scripts/build_gallery.sh \
  --dir   /path/to/images \
  --glob  'Screenshot*2026-05-27*' \
  --out   /path/to/output.html \
  --title "My title — 2026-05-27"
```

Required: ``--dir``, ``--glob``, ``--out``, ``--title``.

Optional:

- ``--scale 0.6`` — width scale factor (default 0.6).
- ``--from-time HH.MM.SS`` — macOS Screenshot filter. Pulls the
  12-hour time + AM/PM from each filename, converts to 24-hour, and
  includes only files at or after the cutoff. Without this flag the
  list is sorted by mtime (creation order).
- ``--debug`` — ``set -x`` trace.

## Typical recipe

For "build me a deck of today's screenshots starting from
10:44 AM":

```bash
<this skill's folder>/scripts/build_gallery.sh \
  --dir   ~/Desktop/screens \
  --glob  'Screenshot*2026-05-27*' \
  --out   ~/Desktop/screens/preview-2026-05-27.html \
  --title "Product preview — 2026-05-27" \
  --from-time 10.44.26
```

Output: one HTML file, ~8 MB for 12 ~1MP screenshots at 60% scale.
File size scales linearly with image count + bytes; base64 inflates
by ~33%.

## Gotchas

- **macOS Screenshot timestamp format**: the filename is
  ``Screenshot YYYY-MM-DD at H.MM.SS<U+202F>AM.png``. The space
  between time and AM/PM is U+202F NARROW NO-BREAK SPACE, not a
  regular ASCII space. Plain ``${var%% *}`` doesn't see it. The
  script uses ``perl -CSDA -pe 's/\x{202f}/ /g'`` to normalise
  before grepping the AM/PM marker.
- **12-hour AM/PM ordering**: ``12.10 AM`` (= 00:10) lex-sorts after
  ``11.59 PM``, so a naive sort would put it last. The script
  converts every timestamp to 24-hour before sorting / comparing.
- **bash 3.x on macOS**: no ``mapfile``; old awk has no ``match``-
  with-array. Script avoids both.
- **No ``--out-dir``**: by design — one HTML file, intended to be
  written next to the source images for easy locate.

## When NOT to use

- Presentation decks with speaker notes, transitions, build animations
  → use a slides tool (Keynote, Slidev, Reveal.js).
- Persistent gallery websites with deep links per image → multi-file
  site, not this skill.
- Image albums for end-users to download originals → ship a zip.

This is for one-shot share-with-someone galleries where the unit is
"a single file I can drop anywhere".
