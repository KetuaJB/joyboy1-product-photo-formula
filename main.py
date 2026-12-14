import os

ENTRY = """FORMULA (swap only [PRODUCT]): "Studio e-commerce photo of [PRODUCT: material + colour], centred, filling 80% of frame, on [BACKGROUND: seamless warm-white sweep], [ANGLE: three-quarter, eye-level], [LENS: 85mm, f/8, tack-sharp label], [LIGHTING: softbox key 45° left, white bounce fill right, thin rim light behind], [STYLE: clean premium catalogue], true colour, soft shadow, no props, hands or text, square crop."
EXAMPLE: "Studio e-commerce photo of a matte-black wireless-earbud case, centred, filling 80% of frame, on a seamless warm-white sweep, three-quarter eye-level, 85mm f/8, tack-sharp logo, softbox key 45° left, white bounce fill right, thin rim light behind, clean premium catalogue style, true colour, soft shadow, no props, hands or text, square crop." """

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())

if __name__ == "__main__":
    main()
