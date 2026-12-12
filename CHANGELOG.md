## v1.0.1 (2026-12-12)

# Check release records for PoloTheFirst

The profile now has a CI test for its release identity and a SHA-256 pin for the maintenance brief.

### Added

- Added CI checks with Ruff, mypy and Taplo.
- Added regression tests for version codes, the active release and SHA-256 prompt verification.

### Changed

- Added a locked set of checks for the profile’s release records and documentation.
- Applied the shared project blueprint and updated the agent instructions for the lint and governance checks.

### Fixed

- Made missing prompt records and inconsistent release identifiers fail the local release checks.

### Removed

- Archived the previous changelog at `docs/history/profile/v1.0.0/release/reports/previous-changelog.txt`.

### Tests

- Check Python with `ruff check`, `ruff format --check` and mypy. Validate TOML with `taplo fmt --check`.
- Run `python3 -m unittest discover -s tools -p test_release.py -v` and `python3 tools/docs/manage.py check`.

### Verified

- The archived notes preserve the previous changelog bytes. The release registry pairs 1.0.1 with 1000100.

### Known limitations

- Local checks cover the checkout. Published tags, release notes and remote CI require separate verification.

**Version code/name: 1000100 / 1.0.1.**
