# Changelog

## [0.4.0] - 2026-12-19

### Added

- **Vault Seal (`Kasa Mührü`):** snapshot every case, note, evidence record,
  source, finding, event and relationship into a SHA-256 Merkle tree. Store
  the root and leaf manifest locally, verify the live vault against an old
  seal, and see added / removed / changed records separately.
- **Selective disclosure:** generate a Merkle inclusion proof for a single
  record so it can be shown to belong to a sealed snapshot without revealing
  the other records. Proofs can be downloaded as JSON.
- **Negative-Space Radar (`Sessizlik Radarı`):** an absence analysis that
  surfaces unsourced findings, unused sources, evidence without context,
  cases missing evidence/events/sources, dangling `[[wikilinks]]`, orphan
  notes, duplicate note titles, duplicate evidence digests, long timeline
  gaps, and stale open cases. Includes a transparent heuristic score plus
  Markdown/JSON reports.
- Core modules: `tracevault/seal.py`, `tracevault/analysis.py`,
  `tracevault/wifi.py`, `tracevault/timeutil.py`.
- Tests for Merkle proofs, seal verification, inclusion proofs, negative-space
  categories, `nmcli` terse parsing, and timezone conversion.

### Fixed

- **Note editor:** after pressing “＋ Yeni not”, selecting another note from
  the list now loads that note instead of leaving the blank editor stuck.
  Added a “Seçili nota dön” escape hatch.
- **Timeline:** the date/time input now uses a real IANA timezone
  (`Europe/Istanbul`, `UTC`, …) instead of mislabelling the host timezone.
  Invalid timezone names show a clear error, and event times are normalized
  to UTC before storage.
- **Wi-Fi Radar:** `nmcli -t` output is parsed with proper backslash-escape
  handling, so SSIDs/BSSIDs containing colons no longer shift fields or crash
  signal parsing.
- **Streamlit theme:** the `.streamlit/config.toml` palette now matches the
  dark green terminal UI instead of the old teal/navy defaults.
- **Deprecated API cleanup:** replaced `use_container_width=True` with
  `width="stretch"` across the UI and raised the Streamlit floor to 1.50,
  removing the 2026 deprecation warnings.
- **Action confirmation messages:** success messages shown right before a
  rerun (new case, note, evidence, source, finding, event, device, link,
  topology import, seal) are now queued and displayed after the rerun
  instead of vanishing immediately.
- **Metadata:** `requires-python` now matches the documented Python 3.11+
  requirement.

### Changed

- Version bumped to `0.4.0` across the UI, package metadata and changelog.
- CI compiles every module with `compileall` instead of a hard-coded file
  list, so new modules are always checked.
- Dashboard shows seal count and the latest Merkle root.
- README updated with the new modules, usage flow, security caveats and a
  Merkle-seal walkthrough.

## [0.3.0] - 2026-11-16


### Added

- **Integrity Sweep** (`Bütünlük Taraması`): re-hash all stored evidence across
  every case or a single case, classify results as verified / mismatched /
  missing, and export Markdown or JSON reports. The sweep is read-only.
- Core helpers: `verify_all_evidence`, `export_integrity_data`,
  `export_integrity_json`, `export_integrity_markdown`.
- Topology payload validation (`validate_topology_payload`) with clear errors.
- SECURITY.md and this changelog.
- Test coverage for evidence integrity, connection lifecycle, relationship IDs,
  input validation, and topology import.

### Fixed

- The “＋ New note / Yeni not” button now opens a blank editor instead of
  reloading the first note.
- SQLite connections are committed/rolled back and then closed. Previously the
  connection object leaked a file descriptor on every operation.
- Removing a Network Lab link or device now clears its stale link metadata.
- `add_relationship` returns the correct ID for both new and existing rows.
- Malformed topology JSON no longer crashes the app.
- Incomplete MIT license text; GitHub now detects the MIT license correctly.
- `pyproject.toml` version mismatch (0.1.0 vs the 0.2.0 UI build) and missing
  dependencies.

### Changed

- Evidence path verification uses `Path.is_relative_to` and rejects absolute
  paths outside `data/evidence/`.
- Database indexes added for case-scoped tables and note sorting.
- Runtime and development dependencies split into `requirements.txt` and
  `requirements-dev.txt`.
- CI runs on Python 3.11–3.13 with pip caching, read-only permissions, and a
  compile check.
