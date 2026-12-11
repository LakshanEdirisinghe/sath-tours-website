#!/usr/bin/env python3
"""Generate responsive WebP photos. Requires Pillow; run after adding or replacing images."""
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
IMAGE_DIR = ROOT / "assets" / "img"
RESPONSIVE_DIR = IMAGE_DIR / "responsive"
WIDTHS = (480, 800, 1200)


def save_webp(image, path, width):
    if image.width > width:
        height = round(image.height * width / image.width)
        resized = image.resize((width, height), Image.Resampling.LANCZOS)
    else:
        resized = image.copy()
    resized.save(path, "WEBP", quality=78, method=6)


def main():
    RESPONSIVE_DIR.mkdir(parents=True, exist_ok=True)
    for source in IMAGE_DIR.glob("*.jpg"):
        with Image.open(source) as opened:
            image = ImageOps.exif_transpose(opened).convert("RGB")
            for width in WIDTHS:
                save_webp(image, RESPONSIVE_DIR / f"{source.stem}-{width}.webp", width)

    background = IMAGE_DIR / "thilina-alagiyawanna-Xtbof2fGlH8-unsplash.jpg"
    with Image.open(background) as opened:
        image = ImageOps.exif_transpose(opened).convert("RGB")
        for width in (1200, 1920):
            save_webp(image, RESPONSIVE_DIR / f"hero-background-{width}.webp", width)


if __name__ == "__main__":
    main()
