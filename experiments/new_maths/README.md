# New multiplicity maths: experiments

All maths is in `docs/NEW_MATHS.md`; the pre-registration is
`docs/PREREG_NEWMATHS.md`; results are in `docs/RESULTS_NEWMATHS.md`.
Everything here is tagged **NEW** (not RSR-derived) unless a docstring says
otherwise. Core functions live in `src/krisps/verdict.py`.

| Script | What it does |
|---|---|
| `check_lemma2.py` | Grid check of Lemma N3 (run before the pre-registration) |
| `check_holm.py` | Monte Carlo family error at boundary configurations (Prop. N2) |
| `sim_study.py` | Pre-registered simulation study → `sim_results.json` |
| `llmdrift_data.py` | Pre-registered item scorers for LLMDrift |
| `run_llmdrift.py` | Pre-registered LLMDrift analysis → `llmdrift_results.json` |

LLMDrift is not vendored. Clone `https://github.com/lchen001/LLMDrift` and
pass its `generation/` folder as the first argument to `llmdrift_data.py`
(the default path is `/tmp/ext/LLMDrift/generation`). Run from this folder
after `pip install -e .` at the repo root. Seed: 20261212.
