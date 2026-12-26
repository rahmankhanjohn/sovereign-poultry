# Implementation Plan: Sovereign Poultry MVP

## Task 1: Project skeleton + tests (TDD)
- Create `sovereign_poultry/` package
- Create `tests/test_model.py` with failing tests for risk scoring
- Implement `model.py` until green

## Task 2: Local store
- `tests/test_store.py` failing tests for add/list reports
- Implement `store.py` (JSON file based, atomic write)

## Task 3: CLI
- `tests/test_cli.py` failing tests for report/list/export
- Implement `cli.py` with argparse

## Task 4: i18n
- bn/en strings for alerts and certificate

## Task 5: Sync stub + airgap attestation hook
- `sync.py` no-op offline, explicit `--online` flag
- README with airgap-ai-stack integration note

## Task 6: Verification
- Run pytest, run CLI end-to-end offline, produce sample certificate

## Task 7: Corrections after the first audit
- `score` is not a command. Scoring runs inside `report` and the score is
  stored on the record.
- The `sync` stub is reachable from the CLI as `sync --online`, and it
  persists the synced flag it reports. It still transmits nothing.
- Observations that cannot be scored are refused rather than scored as zero.
- The export follows the evidence: no disease-free title when disease is
  present, no sovereignty claim, the report ids behind the summary, and a
  basis line.
- Bengali strings are in Bengali script.
