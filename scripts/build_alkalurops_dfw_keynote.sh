#!/usr/bin/env bash
# Build DFW deck as native Keynote on david@alkalurops.org Drive (via File Provider).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DRIVE="/Users/david/Library/CloudStorage/GoogleDrive-david@alkalurops.org/My Drive"
PPTX="$DRIVE/Alkalurops - Booth Products (DFW).pptx"
KEY="$DRIVE/Alkalurops - Booth Products (DFW).key"
KEYNOTE_APP="Keynote Creator Studio"

if [[ ! -d "/Applications/${KEYNOTE_APP}.app" ]]; then
  echo "Install Keynote from the App Store, then re-run." >&2
  exit 1
fi

python3 "$ROOT/scripts/build_alkalurops_dfw_deck.py"

osascript <<APPLESCRIPT
set pptx to POSIX file "$PPTX"
set outKey to POSIX file "$KEY"

tell application "$KEYNOTE_APP"
    activate
    repeat with d in documents
        try
            close d saving no
        end try
    end repeat
    set theDoc to open pptx
    delay 1
    save theDoc in outKey
    close theDoc saving yes
end tell
APPLESCRIPT

echo "Wrote: $KEY"
open -a "$KEYNOTE_APP" "$KEY"