# Evidence map

This inventory connects each real-data test to its model family, source, code, and committed result.
It includes scripts whose original result files are absent, so gaps are visible rather than hidden.

## Source and model families

| Family | Data source | Licence | Models used |
|---|---|---|---|
| OpenAI GPT / LLMDrift | [LLMDrift](https://github.com/lchen001/LLMDrift) paired item data | Apache-2.0 | GPT-4 (0314→0613), GPT-3.5 Turbo (0301→0613), and GPT-4o series in Studies 3 and 9 |
| Open LLM Leaderboard + Hugging Face lineage | Open LLM Leaderboard v2 scores and Hugging Face Hub `base_model` metadata | Not stated; metadata fetched by script, scores not redistributed | Study 12: 299 fresh Hugging Face models against 175 prior/base models; Studies 1, 4, 6, 8, and 11 use 502–550 Leaderboard pairs |
| HELM | `crfm-helm-public` Lite and MMLU per-instance results | Regenerable public release; raw files are not committed | OpenAI, Meta, Mistral, Writer, 01-ai and Microsoft calibration labs; Research, Google, Qwen, Cohere, AI21 and DeepSeek held-out labs; all named models in `RESULTS_DETECTOR.md` |
| Epoch Benchmarking Hub | Benchmarking Hub model/benchmark scores and metadata | CC BY 4.0 | 131 consecutive release pairs from 13 organisations |
| OSF PFYQ4 | GPT-4o longitudinal output archive | Not stated; raw archive is not redistributed | GPT-4o series for Studies 3 and 9 |

The 299 Study 12 fresh models are not OpenAI updates. Their tested base families are listed in
[the README](../../README.md#what-models-were-tested). The only “GPT” entry is
`Kimargin/GPT-NEO-1.3B-wiki`, descended from `EleutherAI/gpt-neo-1.3B`, not an OpenAI GPT model.

## Committed result inventory

The evidence map covers every committed result file in `experiments/` (excluding generated
`data/` inputs and `__pycache__`):

| Result file | Evidence-map test |
|---|---|
| `experiments/new_maths/sim_results.json` | New verdict maths simulations |
| `experiments/new_maths/llmdrift_results.json` | New verdict maths on LLMDrift |
| `results/route2_pilot/REPORT.md`, `results/route2_pilot/rsr_route2_raw.csv`, `results/route2_pilot/rsr_route2_replicates.csv`, `results/route2_pilot/rsr_route2_summary.csv`, `results/route2_pilot/rsr_route2_manifest.json` | Route-2 pilot |
| `experiments/new_detector/caft_results.json`, `experiments/new_detector/explore.json` | CAFT v1 |
| `experiments/new_detector/caft2_results.json` | CAFT-2 |
| `experiments/real_data/study1/study1_summary.csv` | Study 1 |
| `experiments/real_data/study23/study2_per_task.csv` | Study 2 |
| `experiments/real_data/study23/study3_results.json` | Study 3 |
| `experiments/real_data/study4/study4_results.json` | Study 4 |
| `experiments/real_data/study6/study6_results.json` | Study 6 |
| `experiments/real_data/study8/study8_results.json` | Study 8 |
| `experiments/real_data/study9/study9_results.json` | Study 9 |
| `experiments/real_data/study10/study10_results.json` | Study 10 |
| `experiments/real_data/study11/study11_results.json` | Study 11 |
| `experiments/real_data/study12/study12_results.json`, `experiments/real_data/study12/study12_verdicts.json`, `experiments/real_data/study12/tuning.json`, `experiments/real_data/study12/tuning2.json`, `experiments/real_data/study12/frozen.json` | Study 12 estimation, tuning, freeze, and verdicts |
| `experiments/real_data/upgrade1/levels_epoch.csv` | Epoch levels |

The missing outputs listed in [Reproduction and data gaps](#reproduction-and-data-gaps) are not
committed. Where a surviving narrative or per-task file carries the reported result, the map states
that explicitly; otherwise the test is marked as not re-run or its output is absent.

## Theory, simulation, and detector tests

| Test | Models | Data source | Code | Committed result | Status | Headline outcome |
|---|---|---|---|---|---|---|
| New verdict maths simulations | None (synthetic) | Seeded simulations | `experiments/new_maths/sim_study.py` | `experiments/new_maths/sim_results.json` | Complete | CTS controls the family error and decides more than Bonferroni in the registered simulations |
| New verdict maths on LLMDrift | GPT-4 and GPT-3.5 March→June pairs | LLMDrift | `experiments/new_maths/run_llmdrift.py`, `llmdrift_data.py` | `experiments/new_maths/llmdrift_results.json` | Complete | CTS decides 66.7% with 1.18% family error; plain Holm fails its boundary test |
| Lemma and proof checks | None | Deterministic grids and simulations | `experiments/new_maths/check_holm.py`, `check_lemma2.py`; `experiments/real_data/lemma/check_subcase3.py` | Committed summary in `docs/NEW_MATHS.md` and `docs/PROOF_AUDIT.md`; numerical output not retained | Re-run checked | Checks support the implemented theorem bounds; the proof remains self-reviewed |
| Route-2 pilot | None (synthetic mechanism study) | Seeded synthetic benchmark | `src/krisps/rsr_benchmark.py`; config `configs/rsr_route2.yaml` | `results/route2_pilot/REPORT.md`, `rsr_route2_raw.csv`, `rsr_route2_replicates.csv`, `rsr_route2_summary.csv`, `rsr_route2_manifest.json` | Complete descriptive pilot | Shows the offset mechanism in 18 replicates; not confirmatory evidence |
| CAFT v1 | HELM Lite labs (OpenAI, Meta, Mistral, Writer, 01-ai, Microsoft; held-out groups) | HELM Lite | `experiments/new_detector/run_caft.py`, `helm_dl.py`, `helm_parse.py`, `explore_candidates.py` | `experiments/new_detector/caft_results.json`, `explore.json` | Complete | False alarms were valid, but break, leak and swap power failed the pre-registered tests |
| CAFT-2 | 12 held-out HELM MMLU upgrade pairs from Research, Google, Qwen, Cohere, AI21 and DeepSeek | HELM MMLU | `experiments/new_detector/run_caft2.py`, `helm_mmlu_dl.py` | `experiments/new_detector/caft2_results.json` | Complete | 27%/91% break power at 5%/10%; 0/48 false alarms; leak and swap remain limits |
| Reusable CAFT-2 API | Same binary response abstraction as CAFT-2 | None | `src/krisps/caft2.py` | `tests/test_caft2.py` | Unit-tested wrapper | Calibrates, alarms, and attributes break/leak; not a replacement verdict |

## LLMDrift and GPT-4o tests

| Study | Models | Data source | Code | Committed result | Status | Headline outcome |
|---|---|---|---|---|---|---|
| Study 2 | GPT-4 (0314→0613); GPT-3.5 Turbo (0301→0613) | LLMDrift | `experiments/real_data/study23/run_study2.py` | `study2_per_task.csv`; companion CSVs are not retained | Partial output | Krisps erred 0.4% versus 12.9% for a naive verdict; drift detectors missed about 60% of changes |
| Study 3 | GPT-4o | OSF PFYQ4 | `experiments/real_data/study23/run_study3_PARTIAL_first_80_lines.txt` | `study3_results.json` | Partial script; result retained | Companion test to Study 9; see that study for the practical caveat |
| Study 5 | Same two LLMDrift pairs as Study 2 | LLMDrift | `experiments/real_data/study5/run_study5.py` | No retained output; table copied to `RESULTS_STUDY5.md` | Script not re-run | Four of eight units have significant harness offsets; two verdict categories change |
| Study 7 | Same two LLMDrift pairs as Study 2 | LLMDrift | `experiments/real_data/study7/run_study7.py` | No retained output; table copied to `RESULTS_STUDY7.md` | Script not re-run | Neyman allocation decides more units while preserving the error limit |
| Study 9 | GPT-4o | OSF PFYQ4 | `experiments/real_data/study9/run_study9.py` | `study9_results.json` | Complete | One never-changing endpoint cannot validate a re-baseline horizon |
| Error levels | Same two LLMDrift pairs as Study 2 | LLMDrift | `experiments/real_data/upgrade1/levels_llmdrift.py` | No retained output; table copied to `RESULTS_LEVELS.md` | Not re-run | 1%, 5% and 10% limits are valid; 10% decides most cases |
| Verdict audit | Same two LLMDrift pairs as Study 2 | LLMDrift | `experiments/real_data/upgrade1/verdict_llmdrift.py`; checks `verdict_check.py`, `fab_check.py`, `audit_checks.py` | No retained output; narrative in `docs/PROOF_AUDIT.md` | Not re-run | Exploratory verdict-level checks; no retained numerical artifact |

## Open LLM Leaderboard and Hugging Face lineage tests

| Study | Models | Data source | Code | Committed result | Status | Headline outcome |
|---|---|---|---|---|---|---|
| Study 1 | Open LLM Leaderboard pairs | Open LLM Leaderboard | No retained script (first 100 lines only in `study1/run_study1_PARTIAL_first_100_lines.txt`) | `study1/study1_summary.csv` | Partial script; output complete | Static Route 2 prototype on leaderboard pairs |
| Study 4 | 550 Leaderboard base→fine-tune pairs across 80 bases | Open LLM Leaderboard | `experiments/real_data/study4/run_study4.py` | `study4_results.json` | Complete, checked | Exact preservation is unsupported; the smallest two directions still carry only 1.1% of change energy |
| Study 6 | 550 Leaderboard pairs | Open LLM Leaderboard | `experiments/real_data/study6/run_study6.py` | `study6_results.json` | Complete, checked | Projection has zero covered violations and modest RMSE gain |
| Study 8 | 511 pairs across 76 bases; 37 subtasks | Open LLM Leaderboard per-model subtasks | `experiments/real_data/study8/run_study8.py`, `extract.py`, `fetch.py`, `explore8.py` | `study8_results.json` | Complete, checked | 23 of 37 subtask directions are preserved; insensitive-subtask control fails |
| Study 11 | 502 pairs across 76 bases; 37 subtasks | Open LLM Leaderboard | `experiments/real_data/study11/run_study11.py` | `study11_results.json` | Complete | Hidden-old-score recovery beats simple baselines, but tuned ridge is better |
| Study 12 lineage build | 299 fresh Hugging Face models and 175 prior/base models | Hugging Face Hub lineage + leaderboard labels | `experiments/real_data/study12/fetch_lineage.py`, `build_pairs.py`, `fetch_fresh.py`, `extract_fresh.py` | `data/olb/fresh_pairs.csv`, `data/olb/lineage.json`, `data/olb_sub/fresh_subtask_scores.csv` (gitignored) | Raw data local | `fresh_pairs.csv` records exact old/new model names and relation type; fetch scripts regenerate metadata and scores |
| Study 12 estimation | The 175 prior/base models above | Open LLM Leaderboard + HF lineage | `experiments/real_data/study12/final.py`, `tune.py`, `tune2.py`, `tune3.py`, `common.py` | `study12_results.json`, `tuning*.json`, `frozen.json` | Complete | Posterior recovery RMSE 6.0 versus 6.7 for tuned ridge; W1–W3 pass |
| Study 12 verdicts | The 175 prior/base models above | Open LLM Leaderboard + HF lineage | `experiments/real_data/study12/final_verdicts.py`, `verdicts.py` | `study12_verdicts.json` | Complete | 6–35× more decisions at target error; no accuracy advantage over ridge |

## Epoch tests

| Study | Models | Data source | Code | Committed result | Status | Headline outcome |
|---|---|---|---|---|---|---|
| Epoch levels | 131 consecutive-release pairs from 13 organisations | Epoch Benchmarking Hub | `experiments/real_data/upgrade1/levels_epoch.py` | `levels_epoch.csv`; `epoch_units.csv` not retained | Checked | Decided-share calibration only; no held-out truth or model-pair error rate |
| Study 10 | 131 consecutive-release pairs from 13 organisations | Epoch Benchmarking Hub | `experiments/real_data/study10/run_study10.py` | `study10_results.json` | Complete | Value rule gets useful verdicts sooner, but does not beat the simple error-bar rule on the main pass |

## Reproduction and data gaps

1. The Study 12 exact model list is in the local gitignored `fresh_pairs.csv`; the README table gives
   family counts and representative names. Run `fetch_lineage.py` and `build_pairs.py` to regenerate it.
2. LLMDrift, HELM, and OSF archives are not vendored. Their fetch scripts or the cited source
   repositories regenerate raw inputs. Study 5 and Study 7 also need the LLMDrift files.
3. The missing companion files named above do not erase the published tests, but they prevent
   byte-for-byte verification from this repository alone. The retained result files and checked
   scripts support the headline claims.
