#!/bin/bash
# Build a single-file, self-contained HTML image gallery for sharing.
# Resizes each source image to a target width fraction, embeds the
# resized bytes as base64 data URLs, and emits one HTML file that
# can be sent to anyone without needing the original image files.
#
# Gallery UX: one image at a time, prev/next via on-screen < > buttons,
# left/right arrow keys, or clicking the left/right half of the stage.
#
# Designed for macOS (uses ``sips``). On Linux, swap the resize step
# for ImageMagick ``convert``.
#
# Usage:
#
#   build_gallery.sh \
#     --dir   /path/to/images \
#     --glob  'Screenshot*2026-05-27*' \
#     --out   /path/to/output.html \
#     --title "Product preview — 2026-05-27" \
#     [--scale 0.6]          # default 0.6 → resize to 60% original
#     [--from-time HH.MM.SS] # macOS Screenshot only; cutoff in 24h
#     [--debug]

set -eu

SCALE=0.6
FROM_TIME=""
DEBUG=0
DIR=""
GLOB=""
OUT=""
TITLE=""

while [ "$#" -gt 0 ]; do
  case "$1" in
    --dir)       DIR="$2";        shift 2 ;;
    --glob)      GLOB="$2";       shift 2 ;;
    --out)       OUT="$2";        shift 2 ;;
    --title)     TITLE="$2";      shift 2 ;;
    --scale)     SCALE="$2";      shift 2 ;;
    --from-time) FROM_TIME="$2";  shift 2 ;;
    --debug)     DEBUG=1;         shift 1 ;;
    -h|--help)
      sed -n '2,28p' "$0" | sed 's/^# \?//'
      exit 0
      ;;
    *)
      echo "Unknown arg: $1" >&2
      exit 2
      ;;
  esac
done

[ -z "$DIR" ]   && { echo "--dir required" >&2; exit 2; }
[ -z "$GLOB" ]  && { echo "--glob required" >&2; exit 2; }
[ -z "$OUT" ]   && { echo "--out required" >&2; exit 2; }
[ -z "$TITLE" ] && { echo "--title required" >&2; exit 2; }

[ "$DEBUG" = 1 ] && set -x

if ! command -v sips >/dev/null 2>&1; then
  echo "ERROR: sips not found (macOS only)." >&2
  exit 3
fi
if ! command -v base64 >/dev/null 2>&1; then
  echo "ERROR: base64 not found" >&2
  exit 3
fi

LIST_TMP=$(mktemp)
WORK=$(mktemp -d)
trap 'rm -f "$LIST_TMP"; rm -rf "$WORK"' EXIT

for f in "${DIR}"/${GLOB}; do
  [ ! -f "$f" ] && continue
  bn=$(basename "$f")
  if [ -n "$FROM_TIME" ]; then
    # macOS Screenshot timestamps are 12-hour with AM/PM separated
    # from the time by a U+202F narrow no-break space. Pull the time
    # via grep; pull AM/PM via perl (handles the non-ASCII space);
    # convert to 24h and lex-compare against the cutoff.
    hms=$(echo "$bn" | grep -oE '[0-9]{1,2}\.[0-9]{2}\.[0-9]{2}' | head -1)
    [ -z "$hms" ] && continue
    ampm=$(echo "$bn" | perl -CSDA -pe 's/\x{202f}/ /g' \
                     | grep -oE '[AP]M' | head -1)
    hh=${hms%%.*}
    rest=${hms#*.}
    if [ "$ampm" = "PM" ]; then
      if [ "$hh" = "12" ]; then h24=12; else h24=$(printf "%02d" $((hh + 12))); fi
    else
      if [ "$hh" = "12" ]; then h24=00; else h24=$(printf "%02d" "$hh"); fi
    fi
    hms24="${h24}.${rest}"
    if [ "$hms24" \> "$FROM_TIME" ] || [ "$hms24" = "$FROM_TIME" ]; then
      echo "${hms24}|${f}"
    fi
  else
    mt=$(stat -f%m "$f" 2>/dev/null || echo 0)
    echo "${mt}|${f}"
  fi
done | sort | sed 's/^[^|]*|//' > "$LIST_TMP"

COUNT=$(wc -l < "$LIST_TMP" | tr -d ' ')
echo "Found $COUNT image(s)"
[ "$COUNT" -eq 0 ] && { echo "Nothing to do" >&2; exit 1; }

i=0
SLIDES_TMP="${WORK}/slides.txt"
: > "$SLIDES_TMP"
while IFS= read -r src; do
  i=$((i + 1))
  idx=$(printf "%02d" "$i")
  ext="${src##*.}"
  dst="${WORK}/slide-${idx}.${ext}"
  w=$(sips -g pixelWidth "${src}" | awk '/pixelWidth:/ {print $2}')
  if [ -z "$w" ]; then
    echo "  WARN: no width for ${src}, skipping" >&2
    continue
  fi
  new_w=$(awk -v w="$w" -v s="$SCALE" 'BEGIN{printf "%d", w * s}')
  sips --resampleWidth "${new_w}" "${src}" --out "${dst}" >/dev/null
  bytes=$(stat -f%z "${dst}")
  echo "  [${idx}] $(basename "${src}") → ${new_w}px (${bytes} bytes)"
  echo "${dst}" >> "$SLIDES_TMP"
done < "$LIST_TMP"

mime_for() {
  case "$1" in
    png|PNG)         echo "image/png" ;;
    jpg|jpeg|JPG)    echo "image/jpeg" ;;
    gif|GIF)         echo "image/gif" ;;
    webp|WEBP)       echo "image/webp" ;;
    heic|HEIC)       echo "image/heic" ;;
    *)               echo "image/png" ;;
  esac
}

{
  cat <<EOF
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${TITLE}</title>
  <style>
    body {
      margin: 0;
      padding: 0;
      background: #111827;
      color: #e5e7eb;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI",
                   Helvetica, Arial, sans-serif;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
    }
    header {
      width: 100%;
      padding: 14px 24px;
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      box-sizing: border-box;
      background: rgba(0,0,0,0.25);
      border-bottom: 1px solid #1f2937;
    }
    h1 {
      font-size: 16px;
      font-weight: 600;
      letter-spacing: -0.01em;
      margin: 0;
    }
    .counter {
      font-size: 13px;
      color: #9ca3af;
      font-variant-numeric: tabular-nums;
    }
    .stage {
      position: relative;
      flex: 1;
      width: 100%;
      display: flex;
      align-items: flex-start;
      justify-content: center;
      padding: 20px;
      box-sizing: border-box;
    }
    .stage img {
      display: block;
      max-width: 100%;
      max-height: calc(100vh - 100px);
      height: auto;
      width: auto;
      background: #fff;
      box-shadow: 0 8px 24px rgba(0,0,0,0.4);
      border-radius: 4px;
      user-select: none;
      -webkit-user-drag: none;
    }
    .nav {
      position: fixed;
      top: 50%;
      transform: translateY(-50%);
      font-size: 28px;
      font-weight: 300;
      color: #9ca3af;
      background: rgba(0,0,0,0.35);
      width: 44px;
      height: 44px;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      line-height: 1;
      transition: color 0.12s, background 0.12s;
    }
    .nav:hover { color: #fff; background: rgba(0,0,0,0.6); }
    .nav:disabled { opacity: 0.25; cursor: default; }
    .nav.prev { left: 16px; }
    .nav.next { right: 16px; }
    .tap {
      position: absolute;
      top: 0; bottom: 0; width: 50%;
      cursor: pointer;
    }
    .tap.prev { left: 0; }
    .tap.next { right: 0; }
  </style>
</head>
<body>
  <header>
    <h1>${TITLE}</h1>
    <span class="counter"><span id="idx">1</span> / <span id="total">${COUNT}</span></span>
  </header>
  <div class="stage">
    <div class="tap prev" onclick="prev()" aria-label="previous"></div>
    <div class="tap next" onclick="next()" aria-label="next"></div>
    <img id="slide" alt="">
  </div>
  <button class="nav prev" onclick="prev()" aria-label="previous">&lsaquo;</button>
  <button class="nav next" onclick="next()" aria-label="next">&rsaquo;</button>
EOF
  echo "  <script>"
  echo "    const slides = ["
  while IFS= read -r slide; do
    ext="${slide##*.}"
    mime=$(mime_for "$ext")
    b64=$(base64 < "$slide")
    printf '      "data:%s;base64,%s",\n' "$mime" "$b64"
  done < "$SLIDES_TMP"
  cat <<'EOF'
    ];
    let i = 0;
    const img = document.getElementById('slide');
    const idxEl = document.getElementById('idx');
    const prevBtn = document.querySelector('.nav.prev');
    const nextBtn = document.querySelector('.nav.next');
    function render() {
      img.src = slides[i];
      idxEl.textContent = (i + 1).toString();
      prevBtn.disabled = (i === 0);
      nextBtn.disabled = (i === slides.length - 1);
    }
    function prev() { if (i > 0) { i--; render(); } }
    function next() { if (i < slides.length - 1) { i++; render(); } }
    document.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft' || e.key === 'PageUp') { prev(); }
      else if (e.key === 'ArrowRight' || e.key === 'PageDown' ||
               e.key === ' ' || e.key === 'Enter') { next(); }
      else if (e.key === 'Home') { i = 0; render(); }
      else if (e.key === 'End') { i = slides.length - 1; render(); }
    });
    render();
  </script>
</body>
</html>
EOF
} > "${OUT}"

echo ""
echo "Wrote ${OUT} ($(stat -f%z "${OUT}") bytes)"
