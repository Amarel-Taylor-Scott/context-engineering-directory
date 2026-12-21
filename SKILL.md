---
name: context-engineering-directory
description: Curated, machine-readable directory and pure-stdlib CLI for discovering, filtering, and exporting LLM context-engineering tools across token counting, repo-to-context packing, prompt/context construction, and context compression.
---

# context-engineering-directory

Query, filter, export, and regenerate a curated registry of LLM context-engineering tools and epistemic context platforms using a zero-dependency Python 3.10+ CLI (`context-dir`).

## Guardrails

- Keep runtime code strictly pure-stdlib with zero third-party dependencies and zero vendored upstream code.
- Record verified SPDX licenses for open-source context tools (`open_source=True`) and `"Proprietary"` for hosted platforms (`open_source=False`).
- Regenerate `README.md` via `python3 main.py generate` whenever `data.py` or `report.py` changes so `README.md` matches `report.generate()`.
- Use continuous `0-100` Analog Confidence, Signal Strength, and Contention terminology when describing epistemic context packs and organizational context scoring.

## CLI Workflow

1. List all context-engineering tools or filter by category/source model:
   `python3 main.py list` or `python3 main.py list --category prompt_construction`
2. Search across names, organizations, notes, and tags:
   `python3 main.py search context`
3. Export machine-readable JSON or CSV snapshots:
   `python3 main.py export --format json > context-tools.json`
4. Regenerate `README.md` and run unit tests:
   `python3 main.py generate && python3 -m pytest -q`
