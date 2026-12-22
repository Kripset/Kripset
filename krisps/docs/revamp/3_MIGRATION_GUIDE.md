# Krisps migration guide

Ordered and reversible. Each step is one branch and one pull request, so any
step can be undone with `git revert <merge-commit>` without touching the
others. Nothing here has been done yet; each step needs the owner's go-ahead.

**Gate before step 1:** the real-data studies and proof audit in the other
thread must be finished or paused, and its files saved somewhere durable.
Moving files under someone's feet causes merge pain.

## Step 0. Save the evidence (urgent, outside the repo)

The study scripts, specs and 91 MB of downloaded data sit in a temporary
scratch folder that macOS can clear on reboot.

```bash
SRC=/private/tmp/assistant-501/-Users-medtechnelson-Virtual-Machines-localized-Krisps/43405801-f77a-5d35-bd35-ac535cc0994d/scratchpad
DEST="$HOME/Research/krisps-evidence-2026-12-11"
mkdir -p "$DEST" && rsync -a --exclude venv "$SRC/" "$DEST/"
shasum -a 256 $(find "$DEST/data" -type f) > "$DEST/data/SHA256SUMS"
```

Undo: delete `$DEST`. Nothing in the repo changes.

## Step 1. Settle the open branches

1. Discard the placeholder `AGENTS.md` and the `ASSISTANT.md` symlink change:
   `git restore AGENTS.md ASSISTANT.md` (or write real rules; template provided).
2. Keep `.codex/` out of git: add it to `.gitignore` in step 3, and do not use
   the hook until its two blockers are fixed.
3. Merge PR #1 (`codex/readme-usage`) into `main`.
4. Rebase `codex/rsr-grounded-monitoring` on `main`, resolve the `README.md`
   overlap, open its PR, merge.
5. Tag the result `v0.1.0-pre-revamp` so there is a fixed point to return to.

Undo: the tag marks the old state; `git revert` either merge.

## Step 2. Record the maths that is already decided

Branch `docs/decisions`. Docs only, no code moves.

1. Add D9 (static Route-2 form, approved), D10 (paired-item SEs and direct
   three-way verdict test, approved), D11 (robust EBCI average coverage,
   rejected) to `RESEARCH_DECISIONS.md`, with dates and evidence.
2. Create `docs/theory/EQUATION_REGISTER.md` (template provided): one row per
   equation with status, decision, code path and tests.
3. Commit `RSR_NOVELTY.md` marked "provisional" if Definition B is still
   awaiting approval.
4. Commit `PROTOCOL.md` and the `.docx` (once supplied) under `docs/source/`.

Undo: revert the merge.

## Step 3. Packaging and hygiene

Branch `chore/packaging`.

1. Replace `pyproject.toml` with the template (hatchling, numpy-only core,
   extras, SPDX licence, dynamic version). Delete `__version__` literal and
   read it from `importlib.metadata`.
2. Add `LICENSE`, `CITATION.cff`, `.zenodo.json`, `CHANGELOG.md`,
   `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`.
3. Replace `.gitignore` with the short template (keeps `.venv`, caches,
   `data/raw/`, `.codex/`, `.assistant/settings.local.json`; stops ignoring
   `studies/*/results`).
4. Delete `requirements.txt`; run `uv lock` and commit `uv.lock`.
5. Remove `pythonpath = ["src"]` from pytest settings.
6. Add `.pre-commit-config.yaml`.

Check: `uv sync --all-extras && uv run pytest` passes; `uv build` makes a
wheel; `pip install dist/*.whl` in a clean venv then `python -c "import krisps"`.

Undo: revert the merge.

## Step 4. Tests for `rsr.py` before anything moves

Branch `test/rsr-core`. Write the tests while the code is still in its old
place, so the restructure in step 5 is checked by them.

| Test | Asserts |
|---|---|
| Route-1 on an exactly linear trajectory | Recovers the start state to `1e-10` |
| Norm-bounded set, zero alteration | Set collapses to the healthy equilibrium |
| Route-2 centred, shared fraction 1, no noise | Point estimate equals the target |
| Route-2 offset-aware, known offset | True reference inside the set |
| `finite_sample_upper_quantile` | Rank `ceil((n+1)(1-α))`; raises for α out of range |
| Split-conformal coverage (hypothesis, 500 seeds) | Empirical coverage ≥ 1-α minus a binomial margin |
| `is_hurwitz` | True for stable, False for marginal and unstable matrices |
| Input validation | Non-finite, wrong shape, non-symmetric shape matrix raise `RSRModelError` |

Target: 90% line coverage on `rsr.py` and `monitoring.py`; CI fails below it.

Undo: revert (tests only).

## Step 5. Restructure the package

Branch `refactor/package-layout`. Pure moves plus re-exports, no behaviour change.

1. Split `rsr.py` into `sets.py`, `routes/route1.py`, `routes/route2.py`,
   `routes/route3.py`, `calibration.py`, `errors.py`. Keep `krisps/rsr.py` as
   a shim that re-exports everything with a `DeprecationWarning`, for one
   minor release.
2. Split `monitoring.py` into `monitoring/validity.py`, `evolution.py`,
   `continuity.py`; mark provisional parts in `krisps.experimental` if they
   are still unapproved.
3. Move tolerances into `_numerics.py` with a docstring per constant.
4. Move the generic simulator (`baselines`, `domain`, `evaluation`,
   `experiment`, `interventions`, `system`, `workload`, `reporting`, `cli`)
   to `studies/S0-generic-simulator/` with its own tests; drop the
   `krisps-monitor` entry point.
5. Add `py.typed`; get `mypy --strict src/krisps` clean.

Check: every step-4 test still passes unchanged (imports via the shim).

Undo: revert the merge; the shim means outside code never broke.

## Step 6. Studies as locked folders

Branch `studies/import`. One commit per study.

1. `S1-route2-pilot`: move `rsr_benchmark.py`, `configs/rsr_route2.yaml`,
   `results/route2_pilot/`; rerun and confirm the CSVs match byte for byte
   (seed 42042).
2. `S2-openllm-pairs`, `S3-llmdrift`, `S4-gpt4o-timeseries`: copy scripts,
   specs and `HYPOTHESES.md` from the saved evidence; write `DATA.md` with
   licence and checksums; `fetch.py` downloads, never commits, unlicensed data.
3. Add `studies/README.md` mapping each study to its paper table or figure.

Check: `uv run python studies/S3-llmdrift/run.py` reproduces the reported
0.4% error and 58% decided rate from fetched data.

Undo: revert per study.

## Step 7. CI, docs site, templates

Branch `ci/github`.

1. Add `.github/workflows/ci.yml`, `docs.yml`, `release.yml`.
2. Add issue forms, PR template, `CODEOWNERS`, `dependabot.yml`.
3. Build the MkDocs site; move docs into `docs/theory/`, `docs/decisions/`,
   `docs/roadmap/`; fix the `../../Reference-State-Recovery/` link to the
   public GitHub repo at a pinned tag.

Undo: revert; disable a workflow from the Actions tab in one click.

## Step 8. GitHub settings (needs owner, partly irreversible)

| Setting | Value | Reversible? |
|---|---|---|
| Description | "Reference State Recovery: set-valued baselines and capability-continuity verdicts for evolving AI systems." (fixes "Krips") | Yes |
| Topics | `reference-state-recovery`, `model-monitoring`, `drift-detection`, `conformal-prediction`, `llm-evaluation`, `python` | Yes |
| Merge | Squash only; delete branch on merge | Yes |
| Visibility | Public, when ready for the first release | **Effectively no**: once public, forks and caches may persist |
| Branch protection on `main` | Require PR, CI green, linear history | Yes (needs public repo or GitHub Pro) |
| Pages | Source: GitHub Actions | Yes |
| Secret scanning, Dependabot alerts | On | Yes |

## Step 9. First release (irreversible: PyPI and DOIs are permanent)

1. On pypi.org, add a pending trusted publisher: project `krisps`, owner
   `medtechnelson`, repo `Krisps`, workflow `release.yml`, environment `pypi`.
2. On zenodo.org, log in with GitHub and switch the `Krisps` repo on.
3. Update `CHANGELOG.md`, bump version to `0.2.0`, tag `v0.2.0`, publish a
   GitHub release. The workflow publishes to PyPI; Zenodo mints a DOI.
4. Put the DOI badge in `README.md` and the DOI in `CITATION.cff`.

Try it on TestPyPI first (the workflow has a manual switch). A PyPI version
number can never be reused, even after deletion.

## README outline

1. **Title and one-line claim**: what Krisps does, in plain words. Badges:
   CI, coverage, PyPI, Python versions, licence, DOI.
2. **Status box**: research software, `0.x`; which equations are approved and
   which are provisional (link to the register). Honest scope: tested on LLM
   benchmark data; no evidence yet for cloud or agent telemetry.
3. **What problem it solves**: reference validity, controlled reference
   evolution, capability continuity, in three short paragraphs with one
   diagram.
4. **Install**: `pip install krisps`; extras `[studies]`, `[cli]`.
5. **Quick start**: 15 lines that build a reference set from a cohort and get
   a three-way verdict for a new model version, with printed output.
6. **Concepts**: reference set, route 1/2/3, miscoverage budget, verdict
   classes (continuous, degraded, undecided), each linked to its equation.
7. **Results at a glance**: the three studies in one table (wins, ties and
   losses as reported), linked to `studies/`.
8. **Reproduce the paper**: three commands; link to the reproducibility guide.
9. **Documentation**: link to the MkDocs site.
10. **How it relates to other methods**: SPC, CUSUM, change-point, ADWIN,
    Page-Hinkley, conformal prediction; what Krisps adds and does not.
11. **Citing**: BibTeX from `CITATION.cff`, software DOI, paper DOI.
12. **Contributing and maths-first rule**: link to `CONTRIBUTING.md`.
13. **Licence**: code licence; data sources keep their own licences.
14. **Acknowledgements and related repo**: link to `reference-state-recovery`.
