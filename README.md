# Sovereign Poultry — Air-gapped Vertical AI MVP

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)
[![Offline-first](https://img.shields.io/badge/offline--first-yes-brightgreen.svg)](#why-sovereign)
[![Sovereign AI](https://img.shields.io/badge/sovereign-AI-orange.svg)](#why-sovereign)
[![Air-gapped](https://img.shields.io/badge/air--gapped-no_egress-red.svg)](#why-sovereign)
[![Made in Bangladesh](https://img.shields.io/badge/made_in-Bangladesh-006a4e.svg)](https://en.wikipedia.org/wiki/Bangladesh)
[![tests](https://github.com/rahmankhanjohn/sovereign-poultry/actions/workflows/tests.yml/badge.svg)](https://github.com/rahmankhanjohn/sovereign-poultry/actions/workflows/tests.yml)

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
