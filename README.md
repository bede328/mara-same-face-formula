# mara-same-face-formula

[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/bede328/mara-same-face-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/bede328/mara-same-face-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A deterministic program that writes one reusable AI image formula to
`/output/entry.txt`: a named character's face lock (shape, eye spacing, brow,
nose, lip, skin, hairline), a style and light lock (matte gouache, fixed
four-colour palette, paper grain, key and rim light at 4300K), a prompt
template with named slots and defaults for scene, pose, wardrobe and camera,
the same character in three scenes changing slots only, and a pass/fail
quality checklist for likeness drift, light direction, palette creep,
texture and hands. Swap the FACE block to reuse it for another character.

## Run it

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt`. Python 3 standard library only,
no network, byte-identical on every run.

Entered in make.fun's "One Formula, Same Face: A Reusable AI Image Recipe"
bounty: https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631
