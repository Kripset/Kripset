# Krisps target structure

Goal: a standard research package others can adopt. Order of delivery:
Python library first, then CLI, then CI plugins, with an HTTP API later.

Three rules shape the layout:

1. **Maths is the authority.** Every public function cites an equation ID in
   `docs/theory/EQUATION_REGISTER.md`, and only approved equations ship in the
   stable API. Provisional ones live under `krisps.experimental`.
2. **Library and studies are separate.** `src/krisps` is small, typed, and
   depends on numpy only. Each study is a locked folder that pins its config,
   data provenance, environment and results.
3. **Nothing in the paper exists only on one laptop.** Every number in the
   paper traces to a study folder, a commit and a Zenodo DOI.

## Repository tree

```text
Krisps/
├── src/krisps/                    # the library (pip install krisps)
│   ├── __init__.py                # public API re-exports; version from metadata
│   ├── py.typed                   # ships type hints
│   ├── _numerics.py               # named, documented tolerances (was inline 1e-10 / 1e-12)
│   ├── errors.py                  # RSRModelError and friends
│   ├── sets.py                    # Ellipsoid, OffsetBoundedSet, ConstrainedReferenceSet
│   ├── routes/
│   │   ├── route1.py              # route1_extrapolate
│   │   ├── route2.py              # centred and offset-aware estimates and sets
│   │   └── route3.py              # evidence channels
│   ├── calibration.py             # finite_sample_upper_quantile, alteration_scores
│   ├── monitoring/                # reference validity, update ledger, continuity
│   │   ├── validity.py
│   │   ├── evolution.py           # ReferenceEvolutionLedger
│   │   └── continuity.py
│   ├── verdicts.py                # three-way verdict test (once approved and recorded)
│   ├── experimental/              # provisional equations, clearly flagged, no stability promise
│   ├── io.py                      # load score tables / telemetry into arrays (later)
│   └── cli/                       # stage 2: `krisps` command (optional extra)
│       └── main.py
├── tests/
│   ├── unit/                      # one file per module, known-truth identities
│   ├── property/                  # hypothesis tests: set membership, coverage, monotonicity
│   ├── regression/                # frozen numbers from studies (small fixtures)
│   └── conftest.py
├── studies/                       # one locked folder per experiment in the paper
│   ├── README.md                  # index: study ID → paper table/figure → DOI
│   ├── S0-generic-simulator/      # archived exploratory scaffold (old cli/experiment code)
│   ├── S1-route2-pilot/           # synthetic Route-2 mechanism pilot
│   ├── S2-openllm-pairs/          # Open LLM Leaderboard base→fine-tune pairs
│   ├── S3-llmdrift/               # GPT-3.5/4 March vs June 2023
│   ├── S4-gpt4o-timeseries/       # OSF PFYQ4 repeated GPT-4o runs
│   └── _template/                 # copy to start a new study
│       ├── README.md              # question, hypotheses, how to run, expected outputs
│       ├── HYPOTHESES.md          # pre-registered before results exist
│       ├── config.yaml            # every constant, frozen; hash recorded in manifest
│       ├── DATA.md                # source, URL, revision, licence, checksum, redistribution
│       ├── fetch.py               # downloads raw data, verifies SHA-256
│       ├── run.py                 # deterministic: config + data → results/
│       ├── results/               # small outputs committed; large ones go to Zenodo
│       └── manifest.json          # written by run.py: git SHA, config hash, data hashes, env
├── docs/                          # MkDocs site (GitHub Pages)
│   ├── index.md
│   ├── getting-started.md
│   ├── api/                       # mkdocstrings from docstrings
│   ├── theory/
│   │   ├── EQUATION_REGISTER.md   # ID, statement, assumptions, status, decision, code, tests
│   │   ├── source-audit.md        # was docs/RSR_SOURCE_AUDIT.md
│   │   ├── formalization.md       # was docs/CANDIDATE_FORMALIZATION.md
│   │   ├── monitoring.md          # was docs/RSR_GROUNDED_MONITORING.md
│   │   └── novelty.md             # RSR_NOVELTY.md once approved
│   ├── decisions/                 # ADR-style, one file per decision (D1… from RESEARCH_DECISIONS.md)
│   ├── reproducibility.md
│   ├── roadmap/                   # experiment plan, gap register
│   └── source/                    # PROTOCOL.md and the original .docx (or DOI links)
├── paper/                         # LaTeX manuscript; figures built from studies/*/results
│   ├── main.tex
│   ├── figures/                   # generated, with a Makefile target per figure
│   └── Makefile
├── examples/
│   ├── 01_reference_set.py        # build a Route-2 set from a cohort
│   ├── 02_capability_verdict.py   # compare two model versions
│   └── 03_update_ledger.py        # gated reference evolution
├── .github/
│   ├── workflows/
│   │   ├── ci.yml                 # lint, type-check, tests on 3.11–3.13 × Linux/macOS
│   │   ├── docs.yml               # build MkDocs, deploy to Pages
│   │   └── release.yml            # build, PyPI trusted publishing, GitHub release
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.yml
│   │   ├── math_issue.yml         # "an equation, proof or assumption is wrong"
│   │   └── config.yml
│   ├── PULL_REQUEST_TEMPLATE.md   # asks for equation ID and test evidence
│   ├── CODEOWNERS
│   └── dependabot.yml
├── pyproject.toml                 # hatchling; extras: studies, cli, docs, dev
├── uv.lock                        # exact environment for studies and CI
├── .pre-commit-config.yaml        # ruff, ruff-format, basic hygiene
├── .gitignore                     # short, project-specific
├── .zenodo.json                   # Zenodo metadata for release DOIs
├── CITATION.cff                   # how to cite the software (and the paper, once out)
├── LICENSE                        # code licence (recommend Apache-2.0 or MIT)
├── CONTRIBUTING.md                # maths-first workflow, how to run tests, how to add a study
├── CODE_OF_CONDUCT.md             # Contributor Covenant 2.1
├── SECURITY.md                    # how to report a vulnerability privately
├── CHANGELOG.md                   # Keep a Changelog + SemVer
├── AGENTS.md                      # real rules for coding agents (ASSISTANT.md symlinks here)
└── README.md
```

## Public API (stage 1, library)

The stable surface is small on purpose. Anything not listed stays private
(`_`-prefixed) or under `krisps.experimental`.

| Import | Equation family | Status needed for stable |
|---|---|---|
| `krisps.Ellipsoid`, `krisps.OffsetBoundedSet` | Set representations | Approved (source paper) |
| `krisps.norm_bounded_reference_set` | Norm-bounded alteration set | Approved (source paper, D6) |
| `krisps.route1_extrapolate` | Route 1, known basis | Approved (source paper) |
| `krisps.route2_centered_set`, `krisps.route2_offset_aware_set` | Route 2 | Approved (source paper, D3) |
| `krisps.finite_sample_upper_quantile` | Split-conformal quantile | Standard result |
| `krisps.monitoring.assess_reference_validity` | Definition B validity | **Provisional (D8)** → `experimental` until recorded |
| `krisps.monitoring.ReferenceEvolutionLedger` | Gated evolution, movement and miscoverage budget | **Provisional (D8)** |
| `krisps.monitoring.assess_linear_capability_continuity` | Capability continuity | **Provisional (D8)** |
| `krisps.verdicts.three_way_verdict` | One-sided UMP + TOST, paired items | Approved in chat 2026-12-11; record as a decision first |

## Packaging choices

| Choice | Recommendation | Reason |
|---|---|---|
| Build backend | hatchling | Simple `src/` layout, dynamic version, no `setup.py`. |
| Environment tool | uv (already used for `.venv`) | Fast, writes `uv.lock`, same tool on CI. |
| Python | 3.11 to 3.13 | Matches `requires-python >=3.11`; 3.12 is the dev default. |
| Lint and format | ruff (lint + format) | Already in use. |
| Types | mypy `--strict` on `src/krisps` | The maths API benefits from typed arrays (`numpy.typing`). |
| Tests | pytest, hypothesis, pytest-cov | Property tests suit set-membership and coverage claims. |
| Docs | MkDocs Material + mkdocstrings | Markdown docs you already write; API from docstrings. |
| Version | SemVer, `0.x` until the API and equations are approved | Signals that the maths may still change. |
| Licence | Apache-2.0 (patent grant) or MIT (matches the sibling repo) | Owner's choice; data keeps its own licences. |

## Later stages

| Stage | What ships | Depends on |
|---|---|---|
| 2. CLI | `krisps verdict --before a.csv --after b.csv --tau 2 --alpha 0.05` returns JSON and an exit code (0 continuous, 1 degraded, 2 undecided). `krisps study run S3`. | Stable library API, `io.py` input schema |
| 3. CI plugins | A GitHub Action (`medtechnelson/krisps-action`) and a pytest plugin that fail a build when a new model version is a decided regression against its reference. | CLI exit codes and JSON schema frozen |
| 4. API | Small FastAPI service wrapping the same functions; OpenAPI schema; no state. | Real users asking for it |
