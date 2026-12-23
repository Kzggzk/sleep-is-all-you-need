#!/usr/bin/env bash
# Deterministic XeLaTeX build + audit + 180 DPI PNG preview pipeline
# Usage:
#   ./build.sh                  # compiles main.tex -> Sleep_Is_All_You_Need.pdf
#   ./build.sh main.tex         # explicit target file

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

INPUT_TEX="${1:-main.tex}"
BASE_NAME="${INPUT_TEX%.tex}"
PREVIEW_DIR="${PREVIEW_DIR:-/tmp/pdf_preview}"

if [[ "$BASE_NAME" == "main" ]]; then
  OUTPUT_PDF="Sleep_Is_All_You_Need.pdf"
else
  OUTPUT_PDF="${BASE_NAME}.pdf"
fi

if [[ ! -f "$INPUT_TEX" ]]; then
  echo "[ERROR] Input file not found: $INPUT_TEX" >&2
  exit 1
fi

for cmd in xelatex pdftoppm pdfinfo; do
  if ! command -v "$cmd" >/dev/null 2>&1; then
    echo "[ERROR] Required command not found on PATH: $cmd" >&2
    exit 1
  fi
done

echo "=== [1/5] XeLaTeX Pass 1: $INPUT_TEX ==="
xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$INPUT_TEX" > "${BASE_NAME}.pass1.out" 2>&1 || {
  echo "[ERROR] XeLaTeX Pass 1 failed! Tail of output:" >&2
  tail -n 45 "${BASE_NAME}.pass1.out" >&2
  exit 1
}

# Run BibTeX only if \bibdata appears in .aux (i.e., external .bib is used)
if [[ -f "${BASE_NAME}.aux" ]] && grep -q '\\bibdata{' "${BASE_NAME}.aux"; then
  echo "=== [2/5] Running BibTeX on ${BASE_NAME}.aux ==="
  bibtex "$BASE_NAME" > "${BASE_NAME}.bibtex.out" 2>&1 || {
    echo "[ERROR] BibTeX failed! Output:" >&2
    cat "${BASE_NAME}.bibtex.out" >&2
    exit 1
  }
else
  echo "=== [2/5] Embedded bibliography detected (skipping BibTeX) ==="
fi

echo "=== [3/5] XeLaTeX Pass 2 & Pass 3 (converging references & overlays) ==="
xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$INPUT_TEX" > "${BASE_NAME}.pass2.out" 2>&1 || {
  echo "[ERROR] XeLaTeX Pass 2 failed! Tail of output:" >&2
  tail -n 45 "${BASE_NAME}.pass2.out" >&2
  exit 1
}
xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$INPUT_TEX" > "${BASE_NAME}.pass3.out" 2>&1 || {
  echo "[ERROR] XeLaTeX Pass 3 failed! Tail of output:" >&2
  tail -n 45 "${BASE_NAME}.pass3.out" >&2
  exit 1
}

if [[ "${BASE_NAME}.pdf" != "$OUTPUT_PDF" ]]; then
  cp -f "${BASE_NAME}.pdf" "$OUTPUT_PDF"
fi

echo "=== [4/5] Log & PDF Geometry Audit ==="
LOG_FILE="${BASE_NAME}.log"

MISSING_CHARS=$(grep -E "Missing character:" "$LOG_FILE" || true)
UNDEFINED_REFS=$(grep -E "Warning: (Reference|Citation).*undefined|There were undefined references|Label\(s\) may have changed" "$LOG_FILE" || true)
OVERFULL_HBOX=$(grep -E "Overfull \\\\hbox" "$LOG_FILE" || true)
OVERFULL_VBOX=$(grep -E "Overfull \\\\vbox" "$LOG_FILE" || true)
UNDERFULL_VBOX=$(grep -E "Underfull \\\\vbox" "$LOG_FILE" || true)
HYPERREF_WARNS=$(grep -E "Package hyperref Warning:" "$LOG_FILE" || true)

MISSING_COUNT=$(printf "%s" "$MISSING_CHARS" | grep -c . || true)
UNDEF_COUNT=$(printf "%s" "$UNDEFINED_REFS" | grep -c . || true)
OHBOX_COUNT=$(printf "%s" "$OVERFULL_HBOX" | grep -c . || true)
OVBOX_COUNT=$(printf "%s" "$OVERFULL_VBOX" | grep -c . || true)
UVBOX_COUNT=$(printf "%s" "$UNDERFULL_VBOX" | grep -c . || true)
HREF_COUNT=$(printf "%s" "$HYPERREF_WARNS" | grep -c . || true)

echo "  Output PDF     : $SCRIPT_DIR/$OUTPUT_PDF"
pdfinfo "$OUTPUT_PDF" | grep -E "^(Title|Author|Subject|Keywords|Pages|Page size):" | sed 's/^/  /'
echo "  Missing glyphs : $MISSING_COUNT"
echo "  Undefined refs : $UNDEF_COUNT"
echo "  Overfull hbox  : $OHBOX_COUNT"
echo "  Overfull vbox  : $OVBOX_COUNT"
echo "  Underfull vbox : $UVBOX_COUNT"
echo "  Hyperref warns : $HREF_COUNT"

if [[ "$MISSING_COUNT" -gt 0 ]]; then
  echo "  [WARN] Missing characters detected:"
  printf "%s\n" "$MISSING_CHARS" | head -n 20 | sed 's/^/    /'
fi
if [[ "$UNDEF_COUNT" -gt 0 ]]; then
  echo "  [WARN] Undefined references/citations:"
  printf "%s\n" "$UNDEFINED_REFS" | head -n 20 | sed 's/^/    /'
fi
if [[ "$OHBOX_COUNT" -gt 0 ]]; then
  echo "  [INFO] Overfull hbox details:"
  printf "%s\n" "$OVERFULL_HBOX" | head -n 20 | sed 's/^/    /'
fi
if [[ "$OVBOX_COUNT" -gt 0 ]]; then
  echo "  [INFO] Overfull vbox details:"
  printf "%s\n" "$OVERFULL_VBOX" | head -n 10 | sed 's/^/    /'
fi
if [[ "$UVBOX_COUNT" -gt 0 ]]; then
  echo "  [INFO] Underfull vbox details:"
  printf "%s\n" "$UNDERFULL_VBOX" | head -n 10 | sed 's/^/    /'
fi
if [[ "$HREF_COUNT" -gt 0 ]]; then
  echo "  [WARN] Hyperref warnings:"
  printf "%s\n" "$HYPERREF_WARNS" | head -n 10 | sed 's/^/    /'
fi

echo "=== [5/5] Rendering 180 DPI PNG Previews -> $PREVIEW_DIR ==="
mkdir -p "$PREVIEW_DIR"
rm -f "$PREVIEW_DIR"/page-*.png
pdftoppm -png -r 180 "$OUTPUT_PDF" "$PREVIEW_DIR/page"

# Normalize single-digit page numbers (page-1.png -> page-01.png) for clean sorting
for f in "$PREVIEW_DIR"/page-[0-9].png; do
  [[ -e "$f" ]] || continue
  num="${f##*page-}"
  num="${num%.png}"
  mv "$f" "$PREVIEW_DIR/page-0${num}.png"
done

ls -lh "$PREVIEW_DIR"/page-*.png
echo "=== BUILD COMPLETE ==="
