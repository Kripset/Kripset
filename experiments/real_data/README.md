# Real-data studies: code and outputs

Pre-registrations and write-ups are in [`docs/studies/`](../../docs/studies/).
This folder holds the scripts and the small result files. Folder names match
the paths the scripts expect, so keep them as they are.

Most scripts were recovered on 2026-12-12 from work logs, because the original
working folder was temporary and was wiped by a restart. "Checked" means the
recovered script was re-run and gave the published numbers.

| Folder | What it is | State |
|---|---|---|
| `study1/` | Static Route 2 on Open LLM Leaderboard pairs | Output complete. Script **partial** (first 100 of 154 lines); the rest is lost |
| `study23/` | Study 2 (GPT-4 and GPT-3.5 verdicts) and study 3 (GPT-4o false alarms) | Study 2 script complete, not re-run. Study 3 script **partial** (first 80 lines) |
| `study4/` | Preserved capability structure | Complete, checked |
| `study5/` | Harness offset: strict and lenient scoring compared | Script complete, not re-run |
| `study6/` | Projection wrapper | Complete, checked |
| `study7/` | How to split a test budget between old and new versions | Script complete, not re-run |
| `study8/` | Graded preserved structure on 37 subtasks | Complete, checked (re-run on fresh downloads) |
| `study9/` | When to re-baseline (GPT-4o series) | Complete. Passed on paper, no practical gain |
| `study10/` | Which benchmark to run first (Epoch) | Complete |
| `study11/` | Old version hidden, two old scores left (Open LLM Leaderboard) | Complete. Uses `study8/` |
| `upgrade1/` | Verdict test, proof-audit checks, 1/5/10% levels | `verdict_check.py` and `levels_epoch.py` checked; the others not re-run |
| `lemma/` | Numerical check of the proof of Lemma N3, case C(iii) | Complete, checked |

`upgrade1/audit_checks.py` is the version with 2,000 draws per value. The
coverage table in `docs/PROOF_AUDIT.md` used 500 draws.

Scripts marked "not re-run" need the LLMDrift data, which is not on this
machine any more, or are slow.

## Data

Raw data goes in `experiments/real_data/data/`, which git ignores. It is not
included because two sources state no licence.

| Source | Licence | Used by |
|---|---|---|
| Open LLM Leaderboard | none stated | studies 1, 4, 6, 8, 11 |
| LLMDrift | Apache-2.0 | studies 2, 5, 7, levels |
| OSF PFYQ4 (GPT-4o) | none stated | studies 3, 9 |
| Epoch Benchmarking Hub | CC BY 4.0 | levels (Epoch), study 10 |
