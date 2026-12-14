#!/usr/bin/env bash
# Re-extract the slide text (local only) and rebuild the tree. Never overwrites generated
# content.md / questions.md / answers.md.
set -euo pipefail
cd "$(dirname "$0")/.."
PDF=$(ls ./*Slides*.pdf 2>/dev/null | head -1 || true)
if [ -n "$PDF" ]; then
  mkdir -p _sources/slides
  pdftotext -layout "$PDF" _sources/slides/slides-v50.txt
fi
python3 scripts/build.py
python3 scripts/status.py
