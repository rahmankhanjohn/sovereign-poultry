# sovereign-poultry

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python: 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)
![Offline-first](https://img.shields.io/badge/offline_first-yes-brightgreen.svg)
![Dependencies: 0](https://img.shields.io/badge/dependencies-0-brightgreen.svg)
![Tests: 41 passing](https://img.shields.io/badge/tests-41%20passing-brightgreen.svg)

Offline-first, air-gapped disease surveillance for live poultry markets in
Bangladesh. A field reporter records what they see; a deterministic, explainable
risk score answers back in Bengali or English; a per-market export summarizes
the evidence behind every alert. No internet egress is required for any core
function, and the data never leaves the laptop unless someone runs the sync
command with an explicit flag.

## How it works

- `report` records birds, sick, deaths, and symptoms for a market and prints the
  alert level with the score out of 100. The score is deterministic:
  mortality rate x 1.5 + morbidity rate x 0.8 + weighted symptom flags,
  clamped to 0..100, with every symptom weight visible in
  `sovereign_poultry/model.py`.
- `list` prints the stored records as JSON, one per line.
- `export` writes a per-market surveillance summary naming the reports behind
  it, the worst score, whether it is below the alert threshold, and its basis:
  local triage scores only; not a laboratory result. The title follows the
  evidence, so a market with disease present does not receive a disease-free
  title. `--records records.json` writes the market's raw records as the batch
  input for an offline model endpoint, and the summary carries `schema_version`,
  the count of model verdicts, and which model (name + sha256) produced them.
- `attach` merges an air-gapped model's verdicts back onto the records: the
  verdicts file names the model (name + sha256) and lists verdicts by
  `report_id`; unknown ids are rejected before anything is written, so a
  partial model run cannot pollute the store.
- `sync` only runs when the explicit `--online` flag is passed. Everything else
  works with the network cable pulled.

The triage model has not yet been validated against field data; it is pinned by
the 34-test suite, and every export carries the same honesty line.

## Exit codes

The CLI documents its exit codes so scripts and forms can rely on them:

| Code | Meaning |
| ---- | ------- |
| 0 | Success |
| 1 | Export requested for a market with no reports |
| 2 | Invalid observation (for example more sick birds than birds) |

## Quick start

```bash
git clone https://github.com/rahmankhanjohn/sovereign-poultry.git
cd sovereign-poultry

# report a market (English or Bengali alerts)
python -m sovereign_poultry.cli report --market Dhaka --birds 1000 --sick 40 --deaths 6 --symptoms "ruffled feathers,sudden death"

# list records, export a market summary
python -m sovereign_poultry.cli list
python -m sovereign_poultry.cli export --market Dhaka --out dhaka.json

# run the test suite
python -m pytest -v
```

## Why deterministic

The MVP deliberately ships explainable arithmetic instead of a model call: an
early-warning tool that field reporters trust has to show its work. The
[design document](docs/design-sovereign-poultry.md) records the risk formula,
the export contract, and the non-goals (no cloud dependency, no proprietary
BAHIS code, no general-purpose chatbot). The MVP plan is in
[docs/plan-mvp.md](docs/plan-mvp.md).

## Language

Alerts and export titles come in Bengali and English (`--lang bn` or `--lang
en`), with the Bengali strings written in Bengali script.

## Documentation

- [Design](docs/design-sovereign-poultry.md)
- [MVP plan](docs/plan-mvp.md)
- [Brainstorming notes](docs/brainstorming-sovereign-vertical.md)

## License

MIT License, see [LICENSE](LICENSE).

## Author

Rahman Khan, Products and Solutions at Pico Public Cloud.
[LinkedIn](https://linkedin.com/in/rahmankhanjohn) |
[GitHub](https://github.com/rahmankhanjohn)