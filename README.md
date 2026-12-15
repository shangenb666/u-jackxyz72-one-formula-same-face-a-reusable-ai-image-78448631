# u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631) [![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/shangenb666/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631) [![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/shangenb666/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

> SAME-FACE FORMULA: lock the person, swap the scene.
> CHARACTER (never edit): Mara Voss, 34, copper bob #B5502A, 1cm scar splitting left brow, grey-green eyes #5F7A6A, mole under right eye, gold hoop left ear only, palette #1F3A5F/#E8DCC8/#B5502A.
> TEMPLATE: "Mara Voss [anchors], [SCENE], [OUTFIT], [ACTION], 85mm f/2, key light camera-left 45deg, 3200K, palette above, editorial photo, no text."
> SLOTS: only [SCENE][OUTFIT][ACTION] change: 1) rainy Lisbon tram stop, navy coat, holding ticket; 2) desert observatory dawn, cream sweater, adjusting telescope; 3) neon Tokyo arcade, denim jacket, winning claw machine.
> GATES: reference sheet first (front/3-4/profile) or no generation. Negative: different woman, twins, scar right brow, blue eyes, extra earring, plastic skin, watermark. One variable/generation; max 4 seeds/scene. SELF-ELIMINATE unless 6/7 anchors match (scar, mole, eye hex, hair hex, hoop side, palette, light side). Verify: 50% overlay + grayscale; shadow camera-right always.

## Why it wins

Face consistency is anchored, not hoped for: seven named anchors with
hex colors, a fixed 85mm lens, fixed key-light side and color
temperature, and a locked palette. Only three slots ever change, and
the same Mara is proven in three unrelated scenes. The gate stack --
reference sheet, veto list, one-variable rule, 4-seed cost cap, 6/7
anchor self-elimination, overlay-plus-grayscale verification -- catches
likeness drift, light mismatch, and palette creep before they ship.
993 characters, just under the 1000 cap.

## How to run

```sh
python3 main.py
```

Prints the formula and writes it to `/output/entry.txt` when that
directory is writable. Standard library only; no dependencies.
The printed entry was counted after writing: 993 of 1000 characters.

MIT licensed — see `LICENSE`.
