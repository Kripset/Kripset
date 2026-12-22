# CAFT detector experiments (NEW, 2026-12-12)

See docs/NEW_DETECTOR.md (maths), docs/PREREG_DETECTOR.md and docs/PREREG_DETECTOR_v2.md (pre-registrations),
docs/RESULTS_DETECTOR.md (results).

Reproduce (needs network access to storage.googleapis.com; ~3.3 GB transient download for HELM Lite):
    python helm_dl.py && python helm_parse.py        # -> helm_items.csv.gz
    python run_caft.py helm_items.csv.gz caft_results.json            # v1, pre-registered
    python explore_candidates.py helm_items.csv.gz explore.json        # search, training labs only
    python helm_mmlu_dl.py                                             # -> helm_mmlu_items.csv.gz
    python run_caft2.py helm_mmlu_items.csv.gz caft2_results.json     # v2, pre-registered, fresh data
Paths inside helm_dl.py / helm_parse.py / helm_mmlu_dl.py point at /tmp/work; edit before running.
Full raw outputs (caft_results.json, caft2_results.json, explore_features.csv) are in the project files folder new_detector/.
