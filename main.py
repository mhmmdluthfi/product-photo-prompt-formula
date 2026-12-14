import os

TEXT = (
    "FORMULA: Studio e-commerce photo of [PRODUCT: matte black ceramic mug] "
    "on [SURFACE: pale oak table], [BACKGROUND: seamless warm-white backdrop], "
    "[LIGHTING: large softbox left, gentle fill right, soft shadow], "
    "[ANGLE: eye-level three-quarter view], [LENS: 85mm, f/8, sharp front-to-back], "
    "[FRAMING: centered, product fills 70% frame, square crop], "
    "[STYLE: clean minimal, true color, no props, no text].\n"
    "EXAMPLE: Studio e-commerce photo of matte black ceramic mug on pale oak table, "
    "seamless warm-white backdrop, large softbox left, gentle fill right, soft shadow, "
    "eye-level three-quarter view, 85mm, f/8, sharp front-to-back, centered, product "
    "fills 70% frame, square crop, clean minimal, true color, no props, no text."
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
