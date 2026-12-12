# Reproducibility guide for the Krisps paper

Goal: a reviewer with a clean machine reproduces every number, table and
figure in the paper from one tagged commit, without contacting the authors.

## What a reviewer runs

```bash
git clone https://github.com/medtechnelson/Krisps && cd Krisps
git checkout v1.0.0-paper           # the tag cited in the paper
uv sync --frozen --extra studies    # exact versions from uv.lock
make reproduce                      # fetch → run → verify → figures
```

`make reproduce` runs, for each study `S1`…`S4`:

1. `fetch.py`: downloads raw data to `data/raw/<study>/`, checks SHA-256
   against `DATA.md`, stops on mismatch.
2. `run.py --config config.yaml`: writes `results/` and `manifest.json`.
3. `verify.py`: compares the new results with the committed ones (exact for
   integers and counts; `rtol=1e-9` for floats) and fails loudly.
4. `paper/Makefile`: rebuilds every figure and table from `results/`.

Expected time and hardware are listed per study in `studies/README.md`.

## Rules every study follows

| Rule | How it is enforced |
|---|---|
| Hypotheses written before results | `HYPOTHESES.md` committed in an earlier commit than `results/`; the paper cites both SHAs. |
| No re-tuning on test data to win | Configs are frozen in `config.yaml`; any change after first results is a new study ID or a logged deviation. |
| Every constant written down | Nothing numeric inside `run.py` except through `config.yaml`; the config hash goes in `manifest.json`. |
| Seeds fixed | One `seed` in the config; `numpy.random.default_rng(seed)` passed down; no global RNG. |
| Model families kept together | Group splits (`GroupKFold` by base model) declared in the config and checked by a test. |
| Losses reported | The results table includes ties and losses against every baseline. |
| Environment pinned | `uv.lock` plus Python version in `manifest.json`; `BLAS` threads set to 1 for bit-stable runs. |
| Data provenance | `DATA.md`: source URL, retrieval date, revision or version, licence, SHA-256, whether it may be redistributed. |

## manifest.json (written automatically by run.py)

```json
{
  "study": "S3-llmdrift",
  "git_commit": "<sha>",
  "git_dirty": false,
  "config_sha256": "<hash of config.yaml>",
  "data": [{"path": "data/raw/S3/ARC_EVAL.csv", "sha256": "<hash>"}],
  "python": "3.12.x",
  "packages": {"krisps": "1.0.0", "numpy": "2.x", "scipy": "1.x"},
  "seed": 20261211,
  "started_utc": "...",
  "finished_utc": "..."
}
```

## Data sources and what may be shipped

| Study | Source | Licence | Ship raw data? |
|---|---|---|---|
| S1 Route-2 pilot | Synthetic, generated from seed 42042 | Yours | Yes (generated) |
| S2 Open LLM pairs | Hugging Face Open LLM Leaderboard "contents" dataset | Not stated | **No**: fetch script with pinned dataset revision |
| S3 LLMDrift | Chen, Zaharia and Zou, GPT-3.5/GPT-4 March vs June 2023 | Apache-2.0 | Yes, with the licence and notice |
| S4 GPT-4o time series | OSF project PFYQ4 | Not stated | **No**: fetch script; ask the authors for permission to mirror |
| Planned | Epoch AI benchmark data | CC BY 4.0 | Yes, with attribution |

If a source disappears, the Zenodo deposit holds your derived tables (scores
and verdicts), which are enough to rebuild every figure, though not to rerun
from raw data.

## Archiving

| What | Where | When |
|---|---|---|
| Code at the paper's tag | Zenodo via GitHub release (software DOI) | At submission |
| Derived results, manifests, figures | Same Zenodo deposit, or a separate data deposit | At submission |
| Pre-registrations | Commit SHAs cited in the paper; optionally OSF registration | Before running each study |
| Manuscript | arXiv, with code and data DOIs in the availability statement | At submission |

## Checklist before submission

- [ ] `make reproduce` passes on a clean macOS and a clean Ubuntu runner (CI job `reproduce`, manual trigger).
- [ ] Every number in the paper has a `% source: studies/Sx/results/<file>` comment in the LaTeX.
- [ ] `EQUATION_REGISTER.md` shows every equation in the paper as approved.
- [ ] Every study has `HYPOTHESES.md` older than its `results/`.
- [ ] Data licences confirmed; unlicensed data not redistributed.
- [ ] Software DOI and data DOI in the paper's availability statement and in `CITATION.cff`.
- [ ] Negative results (S1 accuracy tie, S4 tie, Route-2 not beating the healthy average in the source paper) stated in the paper.
