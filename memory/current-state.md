# Current AI Usage checkpoint

As of 2026-12-17, standalone `main` is the canonical source. The December audit
repair and Shima 3.0.0 theme adaptation are installed locally as a 31-file
bundle (the obsolete `AiUsageGlassPane.qml` was removed). Use Git and
`PROJECT_LOG.md` to verify current heads.

## Repositories and paths

- Standalone: methos28/AI_usage_widget_ryoku_shima, main.
- Ryoku fork: methos28/ryoku, ai-usage-dashboard. Synced to latest
  Ryoku-dev/ryoku:unstable-dev at `1a396adc9`. Upstream removed the bundled
  Shima tree, so this branch no longer carries the old AI usage mirror path.
- Local source: ai-usage/. User install on a Ryoku host:
  ~/.config/inir/widgets/ai-usage/. Private runtime caches: ~/.cache/ai-usage/.
- Original upstream: Ryoku-dev/ryoku. PR #779 and #881 are merged. Shima 3.0.0
  ships as a Ryostore item; user-installed widget copies take precedence.

## Approved features and invariants

All three agents are selectable. Collectors are bundled; no shared Rashin
service is required by this widget. Saved Codex titles come from the native
session index. Old titles fall back to the user prompt or directory.

Usage merging preserves distinct native IDs and promotes learned IDs on
previously anonymous rows. Future requests wait for their timestamp. Account
quota caches track observable login context without opening credential-file
contents and expire after a reset. Rollouts provide history but do not supply
account limits. The UI labels retained stale quota as last known.

API Value is local estimated work, with frozen historical daily rates and
explicit incomplete coverage. Native running state requires lifecycle/process
evidence; stale caches do not prove execution.

Motion uses 360-ms bars, 380-ms numbers and 180-ms fades with gentle easing.
First/context values snap; normal updates animate; hidden/reduced motion stops.
Switches mask old agent fields until matching data lands. Immutable read
snapshots, generation checks and latest-pending preference prevent flashes.

Shima 3.0.0 presentation uses `IrisStyle` surfaces, radii, fills, chips and
available width. Cards are quiet translucent fill groups; the agent picker is
an `IrisChip` and the open menu is a raised `IrisSurface`.

## Validation and remaining work

Both test targets passed 256 cases without skips before the theme pass. The
Shima 3.0.0 theme pass passed `bash test/lint.sh` and was installed and
inspected live. The Shima Settings option rows still have upstream item errors
to fix later. `Ryoku-dev/ryoku` no longer carries Shima source; do not re-add
the old bundled mirror to a synced fork branch.

## Publication verified

Standalone `main` carries the December audit repair and Shima 3.0.0 theme
adaptation; verify the exact head with Git and GitHub. The fork branch
`ai-usage-dashboard` is synced to upstream unstable-dev `1a396adc9`. Old fork
refs remain in local backup branches recorded in `PROJECT_LOG.md`.
