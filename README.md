# Sovereign Poultry — Air-gapped Vertical AI MVP

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)
[![Offline-first](https://img.shields.io/badge/offline--first-yes-brightgreen.svg)](#why-sovereign)
[![Air-gapped](https://img.shields.io/badge/air--gapped-no_egress-red.svg)](#why-sovereign)
[![Made in Bangladesh](https://img.shields.io/badge/made_in-Bangladesh-006a4e.svg)](https://en.wikipedia.org/wiki/Bangladesh)
[![tests](https://github.com/rahmankhanjohn/sovereign-poultry/actions/workflows/tests.yml/badge.svg)](https://github.com/rahmankhanjohn/sovereign-poultry/actions/workflows/tests.yml)

Offline-first poultry disease surveillance for Bangladesh. Data stays local. No internet egress for core triage.

Follows the same offline-first principle as `airgap-ai-stack`: core triage runs with no cloud dependency. Bundle verification and attestation are that project's job and are not wired in here yet.

## Run

```
python -m sovereign_poultry.cli --db data.json report --market Dhaka --birds 100 --sick 30 --deaths 20 --symptoms respiratory,sudden_death
python -m sovereign_poultry.cli --db data.json list
python -m sovereign_poultry.cli --db data.json export --market Dhaka --out cert.json
python -m sovereign_poultry.cli --db data.json sync --online
```

Exit codes: 0 success, 1 nothing to export for that market, 2 an observation
that cannot be scored. `sync` only touches the network when you pass
`--online`; without it the command reports that it stayed offline.

## Test

```
python -m pytest tests -q
```

## Why sovereign
- Field data stays on the machine unless you explicitly run `sync --online`
- Deterministic, explainable risk score, no black-box model call
- Bengali and English UI, with the Bengali in Bengali script
- Export a surveillance summary that names the report ids behind it

## What this is not

The export is a surveillance summary built from local triage scores. It is not
a laboratory result, not a regulatory certificate, and not a claim about a
market's disease status. Nothing here has been validated against field data
from an outbreak in Bangladesh. The risk score is a hand-written weighted
formula over mortality, morbidity and a small symptom table, not a trained
model.
