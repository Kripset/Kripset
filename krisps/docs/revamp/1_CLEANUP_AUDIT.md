# Krisps cleanup audit

Read-only audit of `medtechnelson/Krisps`, taken on 2026-12-11 from the local
checkout on branch `codex/rsr-grounded-monitoring` (commit `8ec7100`), plus
`main` (`cab5461`), `codex/readme-usage` (`02d1216`) and the GitHub settings.
Nothing in the repository was changed.

## Snapshot

| Item | State found |
|---|---|
| Tracked files | 32 (13 Python modules, 3 test files, 7 docs, 2 configs, packaging, decisions) |
| Code size | about 1,800 lines in `src/krisps`, 300 lines of tests |
| Tests | 19 pass in about 17 s (`.venv`, Python 3.12.16) |
| Lint | `ruff check src tests` passes on this branch |
| `.venv` | uv-managed, Python 3.12; numpy 2.5.5, pandas 3.1.2, scikit-learn 1.10.0, scipy, matplotlib, pytest, ruff all present. **The earlier "numpy missing" issue is fixed locally**, but nothing pins these versions. |
| Branches | `main`; `codex/readme-usage` (PR #1, open); `codex/rsr-grounded-monitoring` (current, no PR). Both feature branches carry the same ruff fixes to `cli.py`, `experiment.py`, `reporting.py`, `workload.py`. |
| Uncommitted | `AGENTS.md` rewritten to a placeholder template; `ASSISTANT.md` turned into a symlink to it; untracked `.codex/` hook folder; empty `.github/workflows/` |
| GitHub | Private; no licence; no topics; description misspells the name ("Krips"); no workflows; no releases; branch protection unavailable (needs public repo or GitHub Pro) |
| PyPI | The name `krisps` is free (checked 2026-12-11). |
| Real-data studies | Live only in a temporary scratch folder of another session (`/private/tmp/.../43405801.../scratchpad`): study1, study23, upgrade1, 91 MB of downloaded data. **A reboot can delete them.** |

## Keep (core of the package)

| Path | Why |
|---|---|
| `src/krisps/rsr.py` | The RSR estimator: Route-1 extrapolation, norm-bounded set, Route-2 centred and offset-aware sets, evidence channels, finite-sample quantile. Depends on numpy only. This is the library's heart. |
| `src/krisps/monitoring.py` | The monitoring layer (reference validity, update ledger, capability continuity). Depends on numpy and `rsr.py` only. It is labelled provisional under decision D8. |
| `tests/test_rsr_monitoring.py` | 226 lines of known-truth tests for the monitoring layer. |
| `RESEARCH_DECISIONS.md` | The audit trail of decisions D1 to D8. It becomes `docs/decisions/` and keeps every row. |
| `docs/RSR_SOURCE_AUDIT.md`, `docs/CANDIDATE_FORMALIZATION.md`, `docs/RSR_GROUNDED_MONITORING.md` | The maths that the code traces back to. They move to `docs/theory/`. |
| `pyproject.toml` | Kept, but rewritten (see Fix). |

## Move

| From | To | Why |
|---|---|---|
| `src/krisps/{baselines,domain,evaluation,experiment,interventions,system,workload,reporting}.py` | `src/krisps/sandbox/` (not part of the public API), or `studies/S0-generic-simulator/` | Decision D7 already says this generic simulator is not RSR. Keeping it at the top of the package invites people to cite it as the method. |
| `src/krisps/cli.py` (`krisps-monitor`) | `studies/S0-generic-simulator/run.py`; the name `krisps` goes to the new real CLI | The entry point `krisps-monitor` runs the generic simulator, not the RSR monitor. The name misleads. |
| `src/krisps/rsr_benchmark.py` | `studies/S1-route2-pilot/run.py` (library helpers it needs stay in `krisps`) | It is a study runner with frozen settings, not a library function. |
| `configs/rsr_route2.yaml` | `studies/S1-route2-pilot/config.yaml` | Config belongs beside the study it locks. |
| `configs/initial.yaml` | `studies/S0-generic-simulator/config.yaml` | Same. |
| `results/route2_pilot/` | `studies/S1-route2-pilot/results/` (committed, 1.3 MB) | `.gitignore` line 226 ignores `results/`, so the pilot that the README cites is **not on GitHub**. |
| `docs/RESEARCH_MANUSCRIPT.md` | `paper/` (archive the Markdown draft once the LaTeX manuscript lands) | The other thread is writing the LaTeX version. |
| `docs/MODEL.md` | `studies/S0-generic-simulator/MODEL.md` | It documents the generic simulator only (its own header says so). |
| `docs/EXPERIMENT_PLAN.md`, `docs/DELIVERABLE_GAP_REGISTER.md` | `docs/roadmap/` | Planning, not reference docs. |
| Real-data study scripts and specs in the scratch folder (`study1/`, `study23/`, `upgrade1/`, `research/RSR_NOVELTY.md`, `HYPOTHESES.md`, specs) | `studies/S2-openllm-pairs/`, `studies/S3-llmdrift/`, `studies/S4-gpt4o-timeseries/`, `docs/theory/` | They are the paper's evidence and must be in version control. Do this first, after the other thread finishes. |

## Delete (or never commit)

| Path | Why |
|---|---|
| `requirements.txt` | Duplicates `pyproject.toml` and already drifts (it lists pytest as a runtime need). Replace with `uv.lock` for exact study environments. |
| Uncommitted `AGENTS.md` placeholder ("Replace these bullets with your real rules") and the `ASSISTANT.md` symlink change | It deletes the real agent split and commands. Discard it, or replace it with real rules before committing. |
| `.codex/` (untracked hook) | A prior review found two blockers: it posts raw model output to PRs with no human check, and it re-triggers itself on every stop because it writes into the tree. Do not commit. Add `.codex/` to `.gitignore` or fix the hook first. |
| Empty `.github/workflows/` | Replaced by the real workflows in the target layout. |
| Local caches: `src/krisps.egg-info`, `.pytest_cache`, `.ruff_cache`, `__pycache__` | Already ignored; safe to delete locally any time. |
| Most of the 230-line generic `.gitignore` | Replace with a short project one (template provided) so the rules that matter are visible. |

## Fix

| Area | Problem | Fix |
|---|---|---|
| Dependencies | The core (`rsr.py`, `monitoring.py`) needs only numpy, but install pulls pandas, scikit-learn, PyYAML and matplotlib. | Core deps: `numpy>=1.26`. Extras: `[studies]` (pandas, scipy, scikit-learn, PyYAML, matplotlib), `[cli]`, `[dev]`. |
| Packaging metadata | No licence, authors, readme, classifiers, URLs; version duplicated in `pyproject.toml` and `__init__.py`; description still says "software-system transfer studies". | Use the template `pyproject.toml`: SPDX licence, single version source, honest description. |
| Test setup | `pythonpath = ["src"]` lets tests pass without installing the package, hiding packaging bugs. | Remove it; CI installs the wheel and tests that. |
| Tests | No test calls any `rsr.py` function directly (`route1_extrapolate`, `route2_*`, `norm_bounded_reference_set`, `finite_sample_upper_quantile`, `alteration_scores`, evidence channels). | Add `tests/test_rsr.py` with known-truth identities and coverage checks; set a coverage floor in CI. |
| Constants | Tolerances `1e-10` and `1e-12` are repeated inline in `rsr.py` and `monitoring.py` with no stated meaning; the Route-2 pilot constants (scale 0.18, miscoverage 0.10, cohort sizes) live only in config. | One `krisps/_numerics.py` with named, documented tolerances; each study's constants live in its locked config and are listed in its README. |
| Equations | Monitoring layer and Definition B are provisional (D8); the static Route-2 form and the paired-item three-way test were approved in chat but are not in `RESEARCH_DECISIONS.md`. | `docs/theory/EQUATION_REGISTER.md`: one row per equation with status (approved, provisional, rejected), decision ID, code location, tests. Code docstrings cite the equation ID. |
| Links | `docs/DELIVERABLE_GAP_REGISTER.md` links to `../../Reference-State-Recovery/`, which breaks on GitHub. | Link the public repo `github.com/medtechnelson/reference-state-recovery` at a pinned commit or tag. |
| Source documents | `PROTOCOL.md` and the original `.docx` are not in either repo or folder. | Ask the owner for them; commit under `docs/source/` with their licence, or cite them with a DOI. |
| Data licences | Open LLM Leaderboard contents and OSF PFYQ4 state no licence; LLMDrift is Apache-2.0; Epoch AI is CC BY 4.0. | Do not redistribute unlicensed data. Ship fetch scripts with pinned revisions and SHA-256 checksums; record licences in each study's `DATA.md`. |
| Branches | PR #1 and the current branch overlap on the ruff fixes and both edit `README.md`. | Merge PR #1 first, then rebase the monitoring branch on `main` (or close PR #1 and carry its README text over). |
| GitHub settings | Name typo, no licence, no topics; private blocks Zenodo and branch protection. | Fix description, add topics and licence; make public when ready to release (Zenodo only archives public repos). |
| Sibling repo | `reference-state-recovery` is public but GitHub detects no licence, and the local copy has stray `build/` and `UNKNOWN.egg-info` (its packaging metadata fails to name the package). | Push its MIT `LICENSE`; fix its `pyproject.toml`; tag a release so Krisps can cite it. |

## Known issues from the earlier review, with current status

| Issue | Status on 2026-12-11 | Action |
|---|---|---|
| No tests on `rsr.py` | **Still open.** The 19 tests import only `Ellipsoid`, `OffsetBoundedSet` and `RSRModelError` from it as fixtures. | Step 4 of the migration guide. |
| numpy missing from `.venv` | **Fixed locally** (numpy 2.5.5). Still unpinned, so it can break again. | Commit `uv.lock`; CI builds from it. |
| `PROTOCOL.md` and the `.docx` not committed | **Still open.** Not found anywhere in `Krisps`, `Reference-State-Recovery` or the parent folder. | Owner supplies them; commit or cite. |
| Undocumented constants | **Still open.** | `_numerics.py` plus study configs. |
| Unapproved equations | **Partly resolved.** Static Route-2 and the paired-item three-way verdict test were approved; Definition B and the monitoring layer have no recorded approval (D8 calls them provisional); robust EBCI average coverage was rejected. None of the new approvals are in `RESEARCH_DECISIONS.md` yet. | Record D9+ and build the equation register before release. |
