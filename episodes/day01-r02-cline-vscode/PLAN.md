# Day 1 — Reel 2: Cline (`cline/cline`)

## Brief
- **Topic**: Cline — autonomous coding agent inside VS Code that edits files, runs terminal commands, launches a headless browser to test UI, and asks approval before risky actions.
- **Improvements Applied from R01**:
  1. Continuous `0.05s–1.45s` hook motion (orbit + floating chip bob + cursor sweep) to push `hook_motion_delta >= 5.0`.
  2. Tighter `WordBoundary` anchors so every beat is `<= 2.2s`.
  3. Snappier `0.15s` beat entrance (`opacity: 0.8 -> 1`) to avoid dim mid-transition frames.
  4. Richer `380–460px` stage cards filling the mobile viewport cleanly.
- **CTA Keyword**: `CLINE`
