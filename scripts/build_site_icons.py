#!/usr/bin/env python3
"""Build site icons from the existing MOTTO wordmark (requires Pillow)."""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "single-assets/motto-logo.webp"
VERSION = "20261214"


def main():
    source = Image.open(SOURCE).convert("RGBA")
    alpha = source.getchannel("A")
    # Select the connected first letter without redrawing or cropping its shape.
    component = alpha.point(lambda value: 255 if value else 0)
    ImageDraw.floodfill(component, (600, 750), 128)
    component = component.point(lambda value: 255 if value == 128 else 0)
    bounds = component.getbbox()
    if bounds != (282, 702, 1102, 1254):
        raise ValueError("The source wordmark changed; review the first-letter selection.")
    source.putalpha(ImageChops.multiply(alpha, component))
    letter = source.crop(bounds)

    def icon(size):
        mark = letter.copy()
        inset_size = round(size * 0.875)
        mark.thumbnail((inset_size, inset_size), Image.Resampling.LANCZOS)
        canvas = Image.new("RGBA", (size, size), "#111111")
        canvas.alpha_composite(mark, ((size - mark.width) // 2, (size - mark.height) // 2))
        return canvas.convert("RGB")

    for size in (64, 180):
        path = ROOT / f"media/motto-m-icon-{size}.{VERSION}.png"
        icon(size).save(path, optimize=True)
        print(path.relative_to(ROOT))
    icon(256).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    print("favicon.ico")


if __name__ == "__main__":
    main()
