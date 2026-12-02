#!/usr/bin/env python3
"""Apply red-markup edits to emc² Google Slides template graphic."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SRC = Path(
    "/Users/david/.cursor/projects/Users-david-github-ixamal-ix/assets/"
    "image-647256fc-2593-463d-a9c4-95b6a58bdef7.jpg"
)
OUT_ASSETS = Path(
    "/Users/david/.cursor/projects/Users-david-github-ixamal-ix/assets/"
    "alkalurops-emc2-template-v3.jpg"
)
OUT_DESKTOP = (
    Path.home() / "Desktop" / "Alkalurops-booth-deck-images" / "alkalurops-emc2-template-v3.jpg"
)

CYAN = (34, 211, 238)  # match diagram accent
WHITE = (240, 245, 255)
MUTED = (180, 192, 210)


def _patch(dst: Image.Image, box: tuple[int, int, int, int], source_box: tuple[int, int, int, int]) -> None:
    """Paste resized source region over dst box (inpaint with local nebula)."""
    x0, y0, x1, y1 = box
    patch = dst.crop(source_box).resize((x1 - x0, y1 - y0), Image.Resampling.LANCZOS)
    dst.paste(patch, (x0, y0))


def main() -> None:
    im = Image.open(SRC).convert("RGB")
    w, h = im.size

    # Remove top-left logo + tagline (red X) — wide patch into nebula field
    _patch(im, (0, 0, 250, 105), (480, 100, 900, 190))
    # Soften seam: navy tint over old logo corner
    overlay = Image.new("RGB", (250, 105), (9, 18, 44))
    im.paste(Image.blend(im.crop((0, 0, 250, 105)), overlay, 0.35), (0, 0))

    # Remove bottom footer strip (red scribble) — keep legend box at bottom-right
    _patch(im, (0, h - 78, w - 200, h), (320, 400, 820, 468))

    draw = ImageDraw.Draw(im)
    font_bold = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 20)
    font_reg = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 15)

    title = "ARKit FACS · vibing intro"
    sub = "Prerecorded combo library → /vibe/rgb on the wash · BlackHole → /audio/* pulse"

    tw = draw.textlength(title, font=font_bold)
    sw = draw.textlength(sub, font=font_reg)
    tx, ty = (w - tw) / 2, 22
    sx = (w - sw) / 2
    sy = ty + 28

    draw.text((tx, ty), title, fill=CYAN, font=font_bold)
    draw.text((sx, sy), sub, fill=MUTED, font=font_reg)

    OUT_ASSETS.parent.mkdir(parents=True, exist_ok=True)
    im.save(OUT_ASSETS, quality=94)
    OUT_DESKTOP.parent.mkdir(parents=True, exist_ok=True)
    im.save(OUT_DESKTOP, quality=94)
    print(f"Wrote {OUT_ASSETS}\n      {OUT_DESKTOP}")


if __name__ == "__main__":
    main()