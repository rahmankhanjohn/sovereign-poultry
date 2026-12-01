# Implementation Plan: Sovereign Poultry MVP

## Task 1: Project skeleton + tests (TDD)
- Create `sovereign_poultry/` package
- Create `tests/test_model.py` with failing tests for risk scoring
- Implement `model.py` until green

## Task 2: Local store
- `tests/test_store.py` failing tests for add/list reports
- Implement `store.py` (JSON file based, atomic write)

## Task 3: CLI
- `tests/test_cli.py` failing tests for report/score/list/export
- Implement `cli.py` with argparse

## Task 4: i18n
- bn/en strings for alerts and certificate

## Task 5: Sync stub + airgap attestation hook
- `sync.py` no-op offline, explicit `--online` flag
- README with airgap-ai-stack integration note

## Task 6: Verification
- Run pytest, run CLI end-to-end offline, produce sample certificate
