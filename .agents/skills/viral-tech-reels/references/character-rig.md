# Character Rig & Sprite Keying

## Default Presenter (`Pavan` / `@pvntypo`)
Canonical reference: `assets/character/pavan-character-sheet.jpg`.
Keyed transparent RGBA poses (`760×760`, anchored flush at bottom edge) in `assets/character/poses/`:
- `point_up.png` — hook, GitHub reveal, installs, DM CTA
- `shocked.png` — token waste / giant log problem beats
- `thinking.png` — root cause / amnesia / debugging beats
- `explain.png` — architecture flow / how-it-works beats
- `celebrate.png` — big `%` payoff, compatibility checklist, `$0` open-source beat
- `avatar.png` — `180×180` headshot for the Beat 15 iOS DM notification card

## Swapping in a New Creator Character
1. Generate or draw 5 waist-up poses matching your character sheet on a **completely flat, uniform solid `#00FF00` pure green background** (no floor shadows, no sparkles, no text, logo on consistent chest side, cropped cleanly at the bottom waist edge).
2. Run:
   ```bash
   python3 scripts/prep_character_sprites.py \
     --point-up path/to/point_up.jpg \
     --shocked path/to/shocked.jpg \
     --thinking path/to/thinking.jpg \
     --explain path/to/explain.jpg \
     --celebrate path/to/celebrate.jpg
   ```
3. Inspect the generated `work/character_key_qa.png` across Coral, Cream, and Dark tiles to verify zero green fringe or enclosed-hole artifacts.
