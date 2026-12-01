# Sovereign Poultry — Air-gapped Vertical AI MVP

Offline-first poultry disease surveillance for Bangladesh. Data stays local. No internet egress for core triage.

Built on the same principle as `airgap-ai-stack`: pack, verify, attest — no cloud dependency.

## Run

```
python -m sovereign_poultry.cli --db data.json report --market Dhaka --birds 100 --sick 30 --deaths 20 --symptoms respiratory,sudden_death
python -m sovereign_poultry.cli --db data.json list
python -m sovereign_poultry.cli --db data.json export --market Dhaka --out cert.json
```

## Test

```
python -m pytest tests -q
```

## Why sovereign
- Field data never leaves the machine unless explicitly synced
- Deterministic, explainable risk score — no black-box model call
- Bengali + English UI
- Export certificate for trade compliance
