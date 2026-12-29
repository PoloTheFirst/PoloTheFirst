## v1.0.3-dev.1 (2026-12-30)

# Trace the profile updates

The profile archive now records the version, build and date of each request.

Release details
---------------

### Added

- [Original v1.0.2 release notes](docs/history/v1.0.2/CHANGELOG.md) are available in the history directory.

### Changed

- Run profile checks in the local pre-push hook. Manual release checks and the contribution publisher remain available.
- Updated the shared checkout instructions used by Codex, Antigravity and DSH.
- The archive indexes show versions and build codes together.

### Fixed

- The profile archive now records the version, build and date of each request.

### Removed

- No application features were removed.

### Tests

- Validate contribution graph links, banner and local badge paths in the profile before pushing.
- Check archive membership, status, build codes and the original file digests.

### Verified

- The v1.0.2 changelog matches the tagged file byte for byte.

### Known limitations

- This is a source preview. The installation guide still covers v1.0.2.

**Version code/name: 1000201 / 1.0.3-dev.1.**
