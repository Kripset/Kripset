# Why Krisps? What It Does Differently

**Krisps in one sentence:** It gives you a **certified "no change" verdict** for LLM upgrades—something no other public benchmark can do.

**Works on closed and open-weight models alike.** The verdicts and the CAFT-2 guard only need paired item-level right/wrong answers on the same questions before and after an update — never model weights — so they apply unchanged to API-only models (GPT, Gemini, Assistant) and to open-weight models (DeepSeek, Qwen, Llama, Mistral). What differs is the ground truth. Closed snapshots cannot be re-run once retired or rerouted, so Krisps compares against item records archived before the change. Open weights can be re-downloaded and re-run locally at any time (Ollama/vLLM), giving a true re-runnable reference that validates the archived-record method — and a free local path for harness/quantisation sensitivity tests.

---

## Comparison

| What others do | What Krisps does |
|---|---|
| Test if accuracy dropped (one-sided) | Tests **both directions**: drop *or* suspicious gain (leaks, scorer breaks, silent reroutes) |
| Report "nominal / no change" based on point estimates | **Certifies** no change within a strict family-wise error budget (α=0.10) |
| Aggregate across tasks/benchmarks | **Per-capability family-wise guarantee**—each skill family controlled separately |
| Work only on models they can re-run, or only on API traffic they can sample | **Works on both closed and open-weight models**: closed via archived item records, open additionally via a re-runnable local reference. The open-weight path on Ollama/vLLM also costs $0 in API fees |
| Treat harness/prompt/quant as fixed | **Detects verdict flips** when you change harness, prompt, or quantisation |
| Can't catch silent reroutes (e.g., DeepSeek V4-Pro → V4.1-Flash) | **Self-hosted open weights = ground truth** for the old model |

---

## The Three Detectors Krisps Uniquely Combines

1. **Certified "no change"** for current flagships (Opus, GPT-6.x, Gemini 4) — closed models included, via archived item records. A known harness change (your own scorer/parser/prompt/backend change, or one logged by the vendor) can be tested directly; an unknown one is caught by the CAFT-2 guard below, which withholds the verdict as pipeline-suspect instead of issuing a wrong one.
2. **Setup-sensitivity verdicts**—the verdict *flips* if you swap harness, prompt, or quant; the open-weights path costs $0.
3. **Silent reroute detection**—compare API traffic to a self-hosted copy of the open weights.

---

## Bottom Line

Public "nerf trackers" can only say "accuracy didn't drop more than ~±3.9 pts."

**Krisps gives you a mathematically certified "no change" with per-capability guarantees.**

## Tested vs targeted, and limits

- **Tested on closed models:** GPT-4 (0314→0613) and GPT-3.5 Turbo (0301→0613) in LLMDrift Studies 2, 3, 5, 7, 9 and the levels study; Research Assistant 3.x, Google Gemini 1.5, and OpenAI GPT-4/4o pairs among the HELM CAFT-2 calibration and held-out pairs (see `docs/RESULTS_DETECTOR.md`).
- **Tested on open-weight models:** 299 Hugging Face lineage models (Study 12) and the Meta, Mistral, Qwen, AI21, Microsoft, Writer, and DeepSeek pairs in the HELM CAFT-2 study, including re-runnable references.
- **Targeted, not yet tested:** the 2026 flagships (Opus 5.5/Fable/Mythos 5.2, GPT-6.2/6.3, Gemini 4) named in `docs/LLM_EVAL_GAPS_KRISPS.md`. The CAFT-2 false-alarm guarantee held on held-out labs but has not been tested on 2026 models (`docs/RESULTS_DETECTOR.md`).
- **Limit for closed models:** once a snapshot is retired or rerouted it cannot be re-run, so archive item records before the change; nothing archived means no reference. **Limit for open weights:** the local serving stack becomes part of the reference, so backend/template/quantisation drift must itself be controlled or flagged.
