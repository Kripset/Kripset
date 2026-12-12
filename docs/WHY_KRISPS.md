# Why Krisps? What It Does Differently

**Krisps in one sentence:** It gives you a **certified "no change" verdict** for LLM upgrades—something no other public benchmark can do.

---

## Comparison

| What others do | What Krisps does |
|---|---|
| Test if accuracy dropped (one-sided) | Tests **both directions**: drop *or* suspicious gain (leaks, scorer breaks, silent reroutes) |
| Report "nominal / no change" based on point estimates | **Certifies** no change within a strict family-wise error budget (α=0.10) |
| Aggregate across tasks/benchmarks | **Per-capability family-wise guarantee**—each skill family controlled separately |
| Need API credits / hosted models | **Free local path**: open-weight models on Ollama/vLLM; zero API cost |
| Treat harness/prompt/quant as fixed | **Detects verdict flips** when you change harness, prompt, or quantisation |
| Can't catch silent reroutes (e.g., DeepSeek V4-Pro → V4.1-Flash) | **Self-hosted open weights = ground truth** for the old model |

---

## The Three Detectors Krisps Uniquely Combines

1. **Certified "no change"** for current flagships (Opus, GPT-6.x, Gemini 4) on a known harness change.
2. **Setup-sensitivity verdicts**—the verdict *flips* if you swap harness, prompt, or quant; the open-weights path costs $0.
3. **Silent reroute detection**—compare API traffic to a self-hosted copy of the open weights.

---

## Bottom Line

Public "nerf trackers" can only say "accuracy didn't drop more than ~±3.9 pts."

**Krisps gives you a mathematically certified "no change" with per-capability guarantees.**
