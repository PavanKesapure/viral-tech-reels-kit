# Character Rig & 1-Step Character Replacement

## Default Presenter (`assets/character/character.json`)
`assets/character/character.json` holds `name`, `handle`, and `sheet`. `scripts/reel_shell.py` reads `handle` automatically for Beat 15 DM CTAs.

Keyed transparent RGBA poses (`760×760`, anchored flush at bottom edge) in `assets/character/poses/`:
- `point_up.png`, `shocked.png`, `thinking.png`, `explain.png`, `celebrate.png`, `avatar.png`

---

## Simple Character Replacement (Non-Tech Friendly)

When a user drops an image in `assets/character/incoming/` or attaches a photo/character sheet in chat and asks to swap the character:

### Path A — Agent HAS an Image Generation Tool (Recommended for Full 5-Pose Quality)
Generate 5 waist-up 2D cartoon poses (`point_up`, `shocked`, `thinking`, `explain`, `celebrate`) from the user's reference image using this prompt:
> *"Waist-up 2D cartoon illustration strictly matching the character in `<user_image>`, bold clean black ink outlines, cropped cleanly flush at the bottom waist edge, `<POSE>` pose and `<EXPRESSION>` expression, on a completely flat uniform solid `#00FF00` neon green background with NO gradients, NO floor shadows, NO text, NO sparkles."*

Then run:
```bash
python3 scripts/swap_character.py --from-dir <generated_dir> --sheet <user_image> --name "<Name>" --handle "@<handle>"
```

### Path B — Agent Does NOT Have Image Generation (Single Image / PNG / Photo)
Run one command — it auto-keys transparent, `#00FF00` green-screen, or uniform studio backgrounds and updates `character.json` + all 5 pose slots + `avatar.png`:
```bash
python3 scripts/swap_character.py --single <user_image> --name "<Name>" --handle "@<handle>"
# OR if the user dropped file(s) into assets/character/incoming/:
python3 scripts/swap_character.py --auto --handle "@<handle>"
```

Always inspect `work/character_key_qa.png` across Coral, Cream, and Dark tiles before rendering.
