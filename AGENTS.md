<!-- ATELIER-COCKPIT:BEGIN adapter=codex-repo hash=4bcf7d487fca091096db0626210745c11acecfc08dbf0d20c5d85e42dadfb797 -->
1. Before editing, run `atelierctl governance check-alarm`. Halt on `CRITICAL_ALARM` unless `override_confirmed: true`.
2. Run `atelierctl lint --repo .` and `atelierctl governance audit --repo .`. Resolve every failing rule and verify both exit 0.
3. Run project tests, record verified status with `atelierctl project sync` and obtain explicit approval before publishing or syncing external repositories.
<!-- ATELIER-COCKPIT:END -->

# PoloTheFirst — Agent Instructions

## Read First

Read README.md for entry points, docs/STATUS.md for the last verified status, and docs/maintainers/WORKFLOW.md and docs/maintainers/AUTHORING.md before updating project records. See docs/maintainers/VERSIONING.md and docs/maintainers/CHANGELOG_GUIDELINES.md for release identity and notes. Follow the selected web-and-static-sites playbook and the quick-prototype documentation matrix.

## Build & Verify

Run the locked build and test commands in README.md from the repository root. Run the same lint and type checks as CI. On a workstation with Atelier Cockpit, run `atelier-daemon scan-secrets --all` before release. Report the actual environments and any skipped device or service checks.

## Workspace & Worktree Discipline

For a parallel task, create a sibling worktree from the intended base with `git worktree add -b feat/task ../polothefirst-task HEAD`. Keep unrelated changes, including staged changes, with their owner. Read configuration examples for the names of settings; keep credential values out of output and checkpoints.

## Release & Changelog Rules

Use a single-current-release CHANGELOG.md for each release. The header, conclusion, seven bullet sections and BCM versionCode footer must agree with the canonical version. Publish the notes verbatim, using the tag as the release title. Preserve previous records in Git tags, GitHub Releases and docs/history/.

Run the following after editing a trusted checkout:

```sh
python3 tools/version_code.py --check
python3 tools/docs/manage.py refresh && python3 tools/docs/manage.py check
```

## Atelier Cockpit project status

At creation, milestone, release or handoff, run `atelierctl project sync --repo "$PWD" --status 'Short verified status'`. If the CLI is unavailable, commit one factual line to docs/ATELIER_STATUS.md.
