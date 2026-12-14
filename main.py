import os

ENTRY = """FORMULA (swap only the bracketed slots): Studio e-commerce photo, [PRODUCT: colour+material+item] filling 70% of frame, centred on [SURFACE], seamless [BACKGROUND], lit by [LIGHTING: source+direction+fill], [ANGLE: degrees+view+height], [LENS: mm+aperture], [STYLE: mood+palette], true colour, sharp focus, soft contact shadow, 1:1 crop, no hands/text/props.
EXAMPLE: Studio e-commerce photo, matte sage ceramic mug filling 70% of frame, centred on pale oak, seamless warm-white backdrop, lit by a large diffused 5500K softbox upper-left plus white reflector right, 45-degree three-quarter eye-level view, 85mm at f/8, minimalist premium warm-neutral style, true colour, sharp focus, soft contact shadow, 1:1 crop, no hands/text/props."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
