#!/usr/bin/env python3
"""Build Alkalurops DFW booth deck (16:9) with site brand colors; writes PPTX to Workspace Drive."""
from __future__ import annotations

from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

# alkalurops.org slide field (sampled from brand swatch PNG)
NAVY = RGBColor(0x09, 0x12, 0x2C)
NAVY_DEEP = RGBColor(0x09, 0x12, 0x2C)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
MUTED = RGBColor(0xB8, 0xC5, 0xD9)
CYAN = RGBColor(0x00, 0xD4, 0xFF)
MAGENTA = RGBColor(0xE0, 0x4F, 0x9F)
ORANGE = RGBColor(0xFF, 0x8C, 0x42)

FONT = "Helvetica Neue"  # closest system match to site geometric sans

DRIVE_ROOT = Path(
    "/Users/david/Library/CloudStorage/GoogleDrive-david@alkalurops.org/My Drive"
)
LOGO = DRIVE_ROOT / "Alkalurops/design/icons/alkalurops_chrome.png"
HERO_SCREEN = Path(
    "/Users/david/.cursor/projects/Users-david-github-ixamal-ix/assets/image-a477f3b1-69d8-4bcd-ab2f-946944d0ea3f.jpg"
)
HERO_SPLASH = DRIVE_ROOT / "Alkalurops/design/icons/splashchars.jpg"
ASSETS = Path("/Users/david/.cursor/projects/Users-david-github-ixamal-ix/assets")


def _pick(name: str) -> Path:
    for ext in (".jpg", ".png"):
        p = ASSETS / f"{name}{ext}"
        if p.is_file():
            return p
    return ASSETS / f"{name}.jpg"


DIAG_EMc2 = _pick("alkalurops-emc2-wiring-v2")
DIAG_STEMIT = _pick("alkalurops-stemit-flow-v2")
DIAG_CRATE = _pick("alkalurops-crate-sync-v2")

BRAND_BG_RGB = (0x09, 0x12, 0x2C)
FLAT_CACHE = ASSETS / "deck-flat"

OUT = DRIVE_ROOT / "Alkalurops - Booth Products (DFW).pptx"


def _flatten_on_brand(src: Path) -> Path:
    """Letterbox diagram onto exact brand swatch (#09122c) for seamless slide BG."""
    FLAT_CACHE.mkdir(parents=True, exist_ok=True)
    out = FLAT_CACHE / f"{src.stem}-flat.jpg"
    W, H = 1920, 1080
    canvas = Image.new("RGB", (W, H), BRAND_BG_RGB)
    im = Image.open(src).convert("RGB")
    im.thumbnail((W, H), Image.Resampling.LANCZOS)
    canvas.paste(im, ((W - im.width) // 2, (H - im.height) // 2))
    canvas.save(out, quality=92)
    return out


def _solid_bg(slide, color: RGBColor = NAVY) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def _add_logo(slide, left=Inches(0.35), top=Inches(0.25), height=Inches(0.55)) -> None:
    if LOGO.is_file():
        slide.shapes.add_picture(str(LOGO), left, top, height=height)


def _textbox(
    slide,
    left,
    top,
    width,
    height,
    text: str,
    size: int = 18,
    bold: bool = False,
    color: RGBColor = WHITE,
    align=PP_ALIGN.LEFT,
) -> None:
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    run = p.runs[0]
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color


def _bullets(slide, left, top, width, height, lines: list[str], size=16) -> None:
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.level = 0
        p.font.name = FONT
        p.font.size = Pt(size)
        p.font.color.rgb = MUTED if line.startswith("•") else WHITE


def slide_title(prs: Presentation, title: str, subtitle: str = "") -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _solid_bg(slide)
    _add_logo(slide)
    _textbox(slide, Inches(0.6), Inches(0.95), Inches(8.8), Inches(0.9), title, 36, True, WHITE, PP_ALIGN.LEFT)
    if subtitle:
        _textbox(slide, Inches(0.6), Inches(1.65), Inches(8.8), Inches(0.6), subtitle, 20, False, CYAN, PP_ALIGN.LEFT)


def slide_hero_title(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    hero = HERO_SCREEN if HERO_SCREEN.is_file() else HERO_SPLASH
    if hero.is_file():
        slide.shapes.add_picture(str(hero), 0, 0, width=prs.slide_width, height=Inches(3.35))
    # navy lower panel
    shape = slide.shapes.add_shape(1, 0, Inches(3.35), prs.slide_width, Inches(4.15))
    shape.fill.solid()
    shape.fill.fore_color.rgb = NAVY_DEEP
    shape.line.fill.background()
    _add_logo(slide, top=Inches(3.55))
    _textbox(
        slide,
        Inches(0.5),
        Inches(4.35),
        Inches(9),
        Inches(0.8),
        "Alkalurops",
        44,
        True,
        WHITE,
        PP_ALIGN.CENTER,
    )
    _textbox(
        slide,
        Inches(0.5),
        Inches(5.15),
        Inches(9),
        Inches(0.5),
        "Real-Time Visual Instruments",
        22,
        False,
        CYAN,
        PP_ALIGN.CENTER,
    )
    _textbox(
        slide,
        Inches(0.7),
        Inches(5.85),
        Inches(8.6),
        Inches(1.2),
        "Booth products for working DJs — emc² · STEMIT · Crate\nDFW · December 2026",
        16,
        False,
        MUTED,
        PP_ALIGN.CENTER,
    )
    _textbox(
        slide,
        Inches(0.7),
        Inches(6.85),
        Inches(8.6),
        Inches(0.8),
        "Visuals serve a music performance as symbiotically as music serves a film.",
        14,
        False,
        WHITE,
        PP_ALIGN.CENTER,
    )


def slide_image_section(prs: Presentation, title: str, body_lines: list[str], image: Path) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _solid_bg(slide)
    _add_logo(slide)
    _textbox(slide, Inches(0.55), Inches(0.35), Inches(9), Inches(0.55), title, 28, True, ORANGE)
    if image.is_file():
        flat = _flatten_on_brand(image)
        slide.shapes.add_picture(str(flat), Inches(0.45), Inches(1.05), width=Inches(5.5))
    _bullets(slide, Inches(6.1), Inches(1.0), Inches(3.4), Inches(6.0), body_lines, 13)


def slide_text_only(prs: Presentation, title: str, bullets: list[str]) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _solid_bg(slide)
    _add_logo(slide)
    _textbox(slide, Inches(0.55), Inches(0.35), Inches(9), Inches(0.55), title, 28, True, MAGENTA)
    _bullets(slide, Inches(0.7), Inches(1.15), Inches(8.7), Inches(5.8), bullets, 17)


def slide_wiring_ascii(prs: Presentation, title: str, diagram: str, notes: list[str]) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _solid_bg(slide)
    _add_logo(slide)
    _textbox(slide, Inches(0.55), Inches(0.35), Inches(9), Inches(0.55), title, 26, True, CYAN)
    _textbox(slide, Inches(0.5), Inches(1.0), Inches(9), Inches(3.2), diagram, 11, False, WHITE)
    _bullets(slide, Inches(0.6), Inches(4.35), Inches(8.8), Inches(2.8), notes, 14)


def main() -> None:
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    slide_hero_title(prs)

    slide_text_only(
        prs,
        "Three Mac tools · one booth",
        [
            "Peer conversation — local latency, no cloud crate.",
            "",
            "emc² — Master audio pulses lights; mood tints USB DMX PARs.",
            "Today: wiring + BlackHole tap spec. Next: combo library + daemon.",
            "",
            "STEMIT — Drop a folder → .stem.m4a beside mixes for RB / Traktor remix.",
            "Today: batch factory in ix. Next: Finder droplet app.",
            "",
            "Crate (ix) — One stems_audio tree across Music, Traktor NML, rekordbox.xml.",
            "Today: CRATER / BABYLON nights. Next: control-plane polish, not a separate SKU.",
        ],
    )

    slide_image_section(
        prs,
        "emc² · signal flow",
        [
            "USB DMX King → 4× RGB PAR (DMX 1, 8, 15, 22).",
            "BlackHole analyzer → OSC /audio/* + /vibe/* → mapper → universe.",
            "FLX10 not in DMX path.",
        ],
        DIAG_EMc2,
    )

    slide_wiring_ascii(
        prs,
        "emc² · audio tap (Traktor vs Rekordbox)",
        """Traktor (S8 rig)
  Master 1/2 → speakers    Monitor 3/4 → cue headphones
  Record 7/8  → BlackHole 16ch 3–4 → emc² + Maschine tap (11a)

DJ mode: device = Traktor Kontrol S8 only · Record = not connected (cue works)
Lighting mode: Record 7/8 on S8+BlackHole aggregate (live tap · cue tradeoff)

Rekordbox (11b): FLX10 PC MASTER → BlackHole 2ch → emc² (not 16ch aggregate)""",
        [
            "One layer at a time — snapshot Audio MIDI Setup before aggregates.",
            "OSC + HTTP bind 127.0.0.1 only (ix discipline).",
        ],
    )

    slide_image_section(
        prs,
        "STEMIT · batch stems",
        [
            "Folder in → local factory → .stem.m4a next to each mix.",
            "Guards: 45 min cap, skip DRM, skip existing stems.",
            "Prep for a crate you bought — not whole-library BABYLON.",
        ],
        DIAG_STEMIT,
    )

    slide_image_section(
        prs,
        "Crate · library sync",
        [
            "stems_audio/ hardlinks — one truth, three front-ends.",
            "CRATER: genres, STEMIT rows, xml prune, MiK playlists.",
            "BABYLON: hygiene + CRATER + optional phone HUD.",
        ],
        DIAG_CRATE,
    )

    slide_text_only(
        prs,
        "Real · December 2026",
        [
            "emc² — Product spec on Workspace; DMX cart spec'd; daemon not shipped.",
            "STEMIT — Factory proven; droplet designed (APP_DEV.md).",
            "Crate — Daily driver; not consumer-packaged yet.",
            "Hook vs SoundSwitch: crowd-tinted wash + any deck via BlackHole + local combo library.",
        ],
    )

    slide_text_only(
        prs,
        "DFW dinner · questions for a working DJ",
        [
            "Where does prep hurt — stems, playlists, or deck sync?",
            "USB wash + audio-follow for weddings — useful or toy?",
            "How do you batch stems today (NUO, embedded, outsourced)?",
            "One Mac for show + prep?",
            "What makes a local-only tool trustworthy on a gig laptop?",
            "",
            "Offer: BABYLON HUD + one CRATER metric — conversation, not pitch.",
        ],
    )

    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _solid_bg(slide, NAVY_DEEP)
    _add_logo(slide, left=Inches(4.25), top=Inches(1.5), height=Inches(1.1))
    _textbox(slide, Inches(0.5), Inches(3.0), Inches(9), Inches(0.6), "alkalurops.org", 32, True, WHITE, PP_ALIGN.CENTER)
    _textbox(
        slide,
        Inches(1),
        Inches(3.85),
        Inches(8),
        Inches(0.6),
        "Real-Time Visual Instruments",
        16,
        False,
        CYAN,
        PP_ALIGN.CENTER,
    )

    OUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT))
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()