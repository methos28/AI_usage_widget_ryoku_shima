# Continue this project from any checkout

This repository is the standalone source of truth for the AI Usage Shima
module. Start from the repository root, regardless of the PC or username.

## Latest checkpoint: December 12, 2026

The December repair addresses all 29 audit findings. The 32-file standalone
bundle was installed and all three live collectors refreshed. Standalone and
Ryoku-targeted test runs passed 256 cases each. The runtime mirror was published
on `methos28/ryoku:ai-usage-dashboard` at `6ad0fd211`. The standalone repair
commit is local; its GitHub `main` still has the November continuity checkpoint.
See `PROJECT_LOG.md` for the evidence.

## Read first

Read `AGENTS.md`, `memory/current-state.md`, `PLAN.md`, and the complete
`PROJECT_LOG.md`. The project skill is
`.agents/skills/ai-usage-development/SKILL.md`. Bundled communication and Ryoku
skills are under `.agents/skills/`; no copy of the original home directory is
needed to recover the instructions.

## Verify the checkpoint

```bash
git status -sb
git log -5 --oneline
git remote -v
git fetch origin main
git rev-list --left-right --count HEAD...origin/main
```

Expected standalone origin:
`https://github.com/methos28/AI_usage_widget_ryoku_shima.git`, branch `main`.
The November hosted checkpoint includes approved work through source revision
`24b6db3`. Use local and remote Git refs to distinguish it from later work.

## Current approved behavior

- All three agents, private bundled collectors, local history and API Value.
- Saved Codex session titles, mixed-store deduplication with identity promotion,
  login-bound quotas, future-time filtering and malformed-data recovery.
- Gentle 360/380/180-ms bar/number/fade transitions, correct first values,
  reduced motion, hidden-state stopping and smooth mid-animation retargeting.
- All six agent switch directions are guarded: matching snapshot ownership,
  neutral loading, old read generations and newer queued cache versions.
- The optional Ryoku feature branch is `ai-usage-dashboard`. The latest
  verified publication is `6ad0fd211`, based on upstream `b508a1e4d`.
  Fetch fresh refs before future synchronization.
- PRs #779 and #881 are merged. No new motion PR was created by the agent.
  The local title/body drafts describe the motion and switch-handoff delta.

The motion preview was approved and published. Earlier instructions to wait
before committing that preview are superseded. Do not interpret completed
publication approval as permission for unrelated future work.

## Work on another PC

Follow `docs/continuing-development.md` for dependencies, optional language
servers, test commands, Ryoku mirror discovery and installation boundaries.
Full GUI checks require compatible Ryoku imports and Quickshell. Source work
and non-GUI checks can run in a POSIX development environment without changing
that PC's desktop. Never import the original PC's boot or account configuration.

## Where we left off

There is no active preview hold or outstanding item from the recorded November
and December audit repair passes. The older checkpoint and host notes are
historical; use the December checkpoint and current host status to identify
the live module.
When making new changes, preserve the source-first workflow and append evidence
to the project log.

The portable continuity payload was published as 71383fa. A subsequent
documentation commit records that verification. Clone/update main for the
current checkpoint; there is no outstanding export or preview hold.
