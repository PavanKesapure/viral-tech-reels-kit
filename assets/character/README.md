# Character Assets — Pavan (`@pvntypo`)

Canonical character sheet: `pavan-character-sheet.jpg`.

## Included Sprites (`poses/`)
All sprites are `760×760` transparent RGBA PNGs anchored flush at the bottom waist edge with anti-aliased edges and green-spill suppression:

- `point_up.png` — pointing up / presenting
- `shocked.png` — both hands up / surprised
- `thinking.png` — hand on chin / analytical
- `explain.png` — both hands open / explaining
- `celebrate.png` — double thumbs up / excited
- `avatar.png` — `180×180` headshot used in the Beat 15 iOS DM notification card

## Replacing with Another Character
Generate or export 5 waist-up poses on a flat solid `#00FF00` background, then run `scripts/prep_character_sprites.py` to key, despill, normalize, and regenerate `poses/*.png` and `avatar.png`.
