# Current AI Usage checkpoint

As of 2026-12-12, standalone `main` is the canonical source. The local
December repair addresses all 29 audit findings and matches the installed
32-file bundle. Standalone GitHub `main` remains at the November continuity
checkpoint `f9b34f0`. Use Git and `PROJECT_LOG.md` to verify the current heads.

## Repositories and paths

- Standalone: methos28/AI_usage_widget_ryoku_shima, main.
- Optional integration: methos28/ryoku, ai-usage-dashboard, 6ad0fd211 at the last
  verified publication. Widget destination below a chosen Ryoku checkout:
  ryoku/shell/quickshell/inir/defaults/widgets/ai-usage/.
- Local source: ai-usage/. User install on a Ryoku host:
  ~/.config/inir/widgets/ai-usage/. Private runtime caches: ~/.cache/ai-usage/.
- Original upstream: Ryoku-dev/ryoku. PR #779 and #881 are merged. The motion
  delta was published on the fork; the agent did not open a new motion PR.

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

## Validation and remaining work

Both test targets passed 256 cases without skips. The live install refreshed
all three agent caches, and all 29 pre-existing daily price dictionaries were
unchanged. The desktop uses the signed Ryoku build based on `b508a1e4d`.
The December repair is complete for the live widget and the Ryoku branch.
Standalone GitHub publication was outside the approved scope.

## Publication verified

The complete continuity payload 71383fa is published on standalone main, including the four earlier approved application commits. A documentation completion commit may follow it; use current Git HEAD. GitHub verified four bundled skills, 18 original project memory snapshots and the complete current application/tests. There is no pending checkpoint push. A new session should verify its checkout and ask for the next user goal.
