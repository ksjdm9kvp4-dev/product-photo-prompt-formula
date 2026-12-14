# SPDX-License-Identifier: MIT
"""Write one reusable product-photo prompt formula to /output/entry.txt.

The formula locks every photographic decision as a named slot (product,
surface, background, lighting, angle, lens, style) so a seller swaps a
few words and pastes it into any image tool, then shows one filled
example where the slots resolve into a shootable scene.
"""

import os

FORMULA = (
    "Formula: Studio product photo of [PRODUCT] on [SURFACE], "
    "[BACKGROUND] seamless backdrop, [LIGHTING] softbox light from the "
    "upper left with gentle fill, shot at [ANGLE] on [LENS], [STYLE] "
    "e-commerce style, product centered and fully in frame, square crop, "
    "crisp focus, true colors, soft natural shadow, no hands, no text, "
    "no extra props."
)

EXAMPLE = (
    "Example: Studio product photo of a matte ceramic mug on pale oak, "
    "warm-white seamless backdrop, diffused daylight softbox light from "
    "the upper left with gentle fill, shot at a 45-degree three-quarter "
    "angle on an 85mm lens at f/8, clean minimalist e-commerce style, "
    "product centered and fully in frame, square crop, crisp focus, "
    "true colors, soft natural shadow, no hands, no text, no extra props."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n" + EXAMPLE + "\n")


if __name__ == "__main__":
    main()
