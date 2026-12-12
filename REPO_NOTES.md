# Repository maintenance notes

This is not part of the project's public interface. It records the cleanup
changes that need owner decisions before the repository is presented more
widely.

## Completed

- Reduced the README's opening section and pointed it to the source audit and
  document index.
- Added `docs/INDEX.md` so theory, study outputs, working notes, and superseded
  material are distinguishable.
- Changed the sibling RSR link from a local relative path to its GitHub URL.
- Removed "software-system transfer studies" from the package description.
- Added the reusable CAFT-2 artefact-guard API: `src/krisps/caft2.py`
  (`extract_features`, `CAFT2Calibrator`, `CAFT2Guard`), unit tests
  (`tests/test_caft2.py`, `tests/test_caft2_api.py`), usage doc
  (`docs/CAFT2_API.md`), and package exports in `src/krisps/__init__.py`.
  No new dependencies (numpy/scipy were already required). Bumped the package
  version to 0.2.0 for the new public API.

## Owner decisions needed

1. **Licence.** The package has no licence. A short MIT or Apache-2.0 file is
   needed before the repository is shared beyond private review.
2. **GitHub metadata.** Public description and topics should avoid "AI" while
   saying what the software does. Suggested topics: `statistics`,
   `benchmarking`, `hypothesis-testing`, `model-evaluation`,
   `uncertainty-quantification`.
3. **Repository layout.** The existing migration plan recommends moving generic
   monitor code out of `src/krisps`, moving each locked study under `studies/`,
   and replacing `requirements.txt` with a lock file. That is a larger change
   and should be done in its own branch.
4. **Study provenance.** Several real-data scripts are recovered from work logs
   and are marked partial or not re-run. Keep those status labels; a generic
   rewrite would weaken the audit trail.
5. **Data.** Two source datasets state no licence. Do not redistribute them.
   Fetch scripts should remain separate from committed result files.
