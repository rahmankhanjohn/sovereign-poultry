# Design: Sovereign Poultry Disease Surveillance (Air-gapped MVP)

## Goal
A laptop-runnable, offline-first MVP that demonstrates sovereign vertical AI for poultry disease early warning in Bangladesh. No internet egress required for core function. Data stays local. Bengali + English UI strings.

## Non-goals
- No cloud dependency for core triage
- No proprietary BAHIS code
- No general-purpose LLM chatbot

## Architecture
- `sovereign_poultry/` Python package
  - `model.py` — deterministic risk scoring from field inputs (no external model call in v1)
  - `store.py` — local JSON/SQLite store of reports, no network
  - `sync.py` — optional sync stub (only runs when online, explicit flag)
  - `cli.py` — command line interface: `report`, `score`, `list`, `export`
  - `i18n.py` — bn/en strings
- `airgap` wrapper: integrates with user's `airgap-ai-stack` for attestation later; v1 stays pure offline deterministic logic
- `tests/` — pytest, TDD

## Data model
Report: id, market, date, birds_count, sick_count, deaths, symptoms, reporter, synced

## Risk score
score = weighted sum of mortality rate, symptom flags, recent outbreaks nearby. Deterministic, explainable.

## Success criteria
- Runs offline on laptop
- Generates risk score and Bengali/English alert
- Exports compliance certificate JSON for exporters
- 100% tests passing
