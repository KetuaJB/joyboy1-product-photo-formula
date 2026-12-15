import os

ENTRY = """FORMULA (swap only [PRODUCT]): "Studio e-commerce photo of [PRODUCT: material+colour], label to camera, centred, 80% of square frame, on [BACKGROUND: seamless warm-white sweep], [ANGLE: three-quarter, eye-level], [LENS: 85mm, f/8, sharp front-to-back], [LIGHTING: softbox 45° left, bounce right, rim behind, glare flagged off gloss/metal/glass], [STYLE: clean premium catalogue], exact shape, true colour, soft grounded shadow; no props, hands, extra text or distortion."
EXAMPLE: "Studio e-commerce photo of a matte-black earbud case, label to camera, centred, 80% of square frame, seamless warm-white sweep, three-quarter eye-level, 85mm f/8, softbox left, bounce right, rim behind, no glare, clean premium catalogue, true colour, soft shadow, no props/hands." """

assert 1 <= len(ENTRY.strip()) <= 780, len(ENTRY.strip())

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())

if __name__ == "__main__":
    main()
