"""Same-face AI image formula, one reusable recipe.

Craft: consensus parameters first (named character with hex anchors,
fixed lens/light/palette), then the five-piece gate -- reference-sheet
data gate, negative-prompt veto list, one-variable dedup cap, 4-seed
cost cap, 6/7-anchor self-elimination -- plus an overlay+grayscale
verification step most entries skip.
"""

import os

# Measured, not padded: 993 characters, 993 UTF-8 bytes, just under
# the 1000-character cap so no gate has to be cut to fit. Verified
# 2026-12-15 by running this file and counting the printed entry.
ENTRY = """SAME-FACE FORMULA: lock the person, swap the scene.
CHARACTER (never edit): Mara Voss, 34, copper bob #B5502A, 1cm scar splitting left brow, grey-green eyes #5F7A6A, mole under right eye, gold hoop left ear only, palette #1F3A5F/#E8DCC8/#B5502A.
TEMPLATE: "Mara Voss [anchors], [SCENE], [OUTFIT], [ACTION], 85mm f/2, key light camera-left 45deg, 3200K, palette above, editorial photo, no text."
SLOTS: only [SCENE][OUTFIT][ACTION] change: 1) rainy Lisbon tram stop, navy coat, holding ticket; 2) desert observatory dawn, cream sweater, adjusting telescope; 3) neon Tokyo arcade, denim jacket, winning claw machine.
GATES: reference sheet first (front/3-4/profile) or no generation. Negative: different woman, twins, scar right brow, blue eyes, extra earring, plastic skin, watermark. One variable/generation; max 4 seeds/scene. SELF-ELIMINATE unless 6/7 anchors match (scar, mole, eye hex, hair hex, hoop side, palette, light side). Verify: 50% overlay + grayscale; shadow camera-right always."""


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
