import os

TEXT = (
    "FORMULA (swap PRODUCT only): E-commerce studio photo of "
    "[PRODUCT=name+material+colour, e.g. matte black ceramic mug] "
    "on [SURFACE: oak table], [BACKGROUND: seamless white backdrop], "
    "[LIGHTING: 2:1, softbox 45° left, fill right, soft shadow], "
    "[ANGLE: eye-level three-quarter, 30° turn], [LENS: 85mm f/8, sharp front-to-back], "
    "[FRAMING: centered, fills 70%, square crop], "
    "[STYLE: minimal, 5500K true colour, no hands/props/text/watermark].\n"
    "EXAMPLE: E-commerce studio photo of matte black ceramic mug on oak table, "
    "seamless white backdrop, 2:1 lighting, softbox 45° left, fill right, soft shadow, "
    "eye-level three-quarter, 30° turn, 85mm f/8, sharp front-to-back, centered, "
    "fills 70%, square crop, minimal, 5500K true colour, no hands, props, text or watermark."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
