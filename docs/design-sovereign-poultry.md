# Design: Sovereign Poultry Disease Surveillance (Air-gapped MVP)

## Goal
A laptop-runnable, offline-first MVP that demonstrates sovereign vertical AI for poultry disease early warning in Bangladesh. No internet egress required for core function. Data stays local. Bengali + English UI strings.

## Non-goals
- No cloud dependency for core triage
- No proprietary BAHIS code
- No general-purpose LLM chatbot

## Architecture
- `sovereign_poultry/` Python package
  - `model.py` — deterministic risk scoring from field inputs, plus input validation (no external model call in v1)
  - `store.py` — local JSON store of reports, atomic write, no network
  - `sync.py` — optional sync stub (only runs with the explicit `--online` flag)
  - `cli.py` — command line interface: `report`, `list`, `export`, `sync`
  - `i18n.py` — bn/en strings, Bengali in Bengali script
- `airgap` wrapper: integration with `airgap-ai-stack` for attestation is planned but not built. v1 stays pure offline deterministic logic.
- `tests/` — pytest, TDD

## Data model
Report: id, created_at, market, birds, sick, deaths, symptoms, score, synced

## Risk score
score = mortality rate x 1.5 + morbidity rate x 0.8 + weighted symptom flags, clamped to 0..100.
Deterministic and explainable. The weighted symptom table is
`model.SYMPTOM_WEIGHTS`, with an unknown symptom scoring 5.

## Export
The export writes a surveillance summary: the market, the number of reports,
their ids, the worst score, whether that score is below the alert threshold,
the generation time, and a basis line saying it is triage output and not a
laboratory result. The title follows the evidence, so a market with disease
present does not receive a disease-free title. No sovereignty claim is made,
because nothing in the run would establish one.

## Success criteria
- Runs offline on laptop
- Generates risk score and Bengali/English alert
- Exports a surveillance summary naming the reports behind it
- 100% tests passing

## Not built in v1
- `score` as a standalone command. Scoring happens inside `report` and the
  score is stored on the record.
- Location or nearby-outbreak context. The score has no spatial input.
- A `reporter` field and a separate observation date. Records carry
  `created_at`, which is when the report was written, not when the birds
  were observed.
- Real network sync. `sync --online` marks records synced and persists that
  flag; it does not transmit anything, because there is no endpoint yet.
