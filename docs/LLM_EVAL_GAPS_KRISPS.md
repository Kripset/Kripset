# Where LLM evaluation breaks at version changes, and where Krisps fits

- **Version 2, 2026-12-12.** Refocused on current models, after Nelson's feedback that retiring GPT-4o/4.1 snapshots don't sell.
- **Scope:** current versions of the main LLM families plus open weights run locally (Ollama, llama.cpp, vLLM). The question for each: what went wrong at a recent version change, and could Krisps have caught it?
- **Krisps baseline:** REPORT_v6.md, SUMMARY_STUDIES_4_7.md, RESULTS_STUDY8 to 11, new_maths/RESULTS_NEWMATHS.md, RSR_TO_KRISPS_FINDINGS.md.
- **Status:** desk research, with one exception: Detector 4 (section 4) was run on 2026-12-12 (results in RESULTS_DETECTOR.md). Every other "test" is a proposal to pre-register before data are touched.

**Labels.**
- **[Read]** means I read it on the cited page (some pages via the fetch tool's stored copy, dated where it said so).
- **[Inferred]** means it is my reading.
- **[Krisps evidence]** means it is from our project files.
- **[My arithmetic]** means I computed it from published counts.

## What changed from version 1

1. **New headline gap.** The public "nerf trackers" now watch Assistant Opus 5.5 daily and say "no change" or "nominal". None of them can certify no change: they test for a drop, and failing to find one is not the same as showing nothing changed. This is exactly the verdict Krisps is built to give. It is now the lead detector.
2. **Every detector now targets current models:** Opus 5.5 and Fable/Mythos 5.2, GPT-6.2/6.3, Gemini 4, DeepSeek V4.1, Muse Spark 1.2, Qwen4, Kimi K3, Mistral Large 4, Grok 4.7, and open weights through local backends.
3. **The retired-reference idea is now a generic "silent reroute" detector.** Section 5 checks it vendor by vendor. The GPT-4o/4.1 shutdown is no longer the pitch.
4. **New per-family table (section 3).** For each family it names the concrete recent event and the Krisps test.
5. **Head-to-head with Xu & Wu** is now a supporting test, not a top-three detector.

---

## 1. Ranked gap table

Ranking weighs four things: how well documented the gap is on *current* models, how directly a Krisps component answers it, how much prior art already covers that answer, and whether we can run a test.

Krisps components:
- **V**: four-way per-capability verdict (worse / better / no change / can't tell) at a pre-set family-wise error, with CTS as default.
- **P**: pipeline-sensitive flag (Study 5).
- **B**: budget rules (Neyman split, Study 7; "no change" needs n > (z·sd/τ)², Prop. N5a; ceiling, Thm N5b).
- **U**: unseen-reference verdicts (Thm N6, Study 11).
- **S**: preserved-structure map (Study 8).

| Rank | Gap | Current example (source) | Krisps fit | Novel? | Test |
|---|---|---|---|---|---|
| 1 | **"No change" declared without any evidence of no change** | Users reported that Opus 5.5 regressed. Four public trackers answered "no change", "no sustained decline", "Nominal" and "No nerfs detected" ([enjoy.dev roundup, Dec 3](https://enjoy.dev/blog/assistant-opus-5-5-nerfed/)). Marginlab's own page says its smallest detectable monthly change is about ±2 points ([Marginlab](https://marginlab.ai/trackers/assistant-code/)). Users report GPT-6 and 6.2 got worse from about Nov 23, with no measurement either way ([OpenAI forum](https://community.openai.com/t/significant-chatgpt-quality-regression-across-gpt-6-and-gpt-6-2-since-november-23/1422193)). | **V + B, direct.** The certified "no change" with a stated tolerance is Krisps' distinctive verdict. | **Yes, in this setting.** Equivalence testing exists in statistics. I found no model tracker that uses it. | Detector 1 |
| 2 | **Version verdicts that depend on the harness, backend, quantisation or scorer** | Research's April 2026 postmortem: three Assistant Code changes (default effort cut to medium, a caching bug, a system-prompt edit costing 3%) and no weight change. "internal evals and dogfooding failed to catch any of the three" ([InfoQ](https://infoq.com/news/2026/05/research-assistant-code-postmortem)). Backend alone shifts scores up to 16.6 points; Ollama's default repetition penalty cost DeepSeek-R1-distill up to 11.67 points ([Pape et al.](https://huggingface.co/papers/2605.19537.md)). IFBench strict vs loose gap widens to 9.0 on GPT-5.6 Sol ([Xu & Wu](https://arxiv.org/pdf/2608.17719)). | **P + V, direct.** Study 5 confirmed the offset on real GPT data. | **Yes.** Others report spread across backends. Nobody flags a *version verdict* as pipeline-dependent. | Detector 2 |
| 3 | **Silent reroutes and short-lived versions** | DeepSeek sent every V4-Pro request to V4.1-Flash from 14 Sep 2026, four days after announcing it ([TNW](https://thenextweb.com/news/deepseek-v4-1-flash-launch-v4-pro-retired-price-cut)). GPT-6.3 Astra replaced 6.2 Astra 24 days after launch ([top5apps](https://top5apps.ai/news/is-gpt-6-2-astra-sol-bad-early-reviews-vs-benchmarks-what-to-use/)). xAI retires endpoints by rerouting them ([xAI notes](https://docs.grok.com/developers/release-notes)). `gemini-flash-latest` can't be resolved to a version on Vertex ([Google forum](https://discuss.ai.google.dev/t/gemini-flash-latest-on-vertex-ai-cannot-determine-actual-model-version-gemini-3-flash-preview-quality-regression/139641)). | **U + V.** A change gate first, then per-capability verdicts against an archived record. | **Partly.** Detecting *that* a change happened exists ([Gao et al.](https://arxiv.org/abs/2410.20247v2)). Saying *which capability moved and which way*, with a guarantee, against a model you can no longer call, does not. | Detector 3 |
| 4 | **Capability regressions inside a version that "wins" overall** | GPT-6.2 Astra was second on the AA index at 62, while 6.2 Sol fell from 52 to 49 on the AA Coding Agent Index. OpenAI's card shows Astra failing to report a blocker in 22.28% of trials vs 11.09% for GPT-6 Astra ([top5apps summary](https://top5apps.ai/news/is-gpt-6-2-astra-sol-bad-early-reviews-vs-benchmarks-what-to-use/)). Every GPT-5.4/5.5/5.6 Sol migration cell had reliable item-level gains *and* losses ([Xu & Wu](https://arxiv.org/pdf/2608.17719)). | **V, core.** | **Partly.** Xu & Wu already do item-level four-class verdicts under FDR. Krisps adds per-capability, family-wise control and certified no change. | Supporting test (section 4) |
| 5 | **Headline numbers with no error statement** | AA gives no ± on index scores, and four evals run once ([AA](https://artificialanalysis.ai/methodology/intelligence-benchmarking)). Muse Spark 1.2 has no error bars ([Meta](https://research.meta.ai/static/muse-spark-1-2-multimodal-evaluation-methodology)). Removing 0.003% of Arena votes topples the leader ([The Decoder](https://the-decoder.com/popular-llm-ranking-platforms-are-statistically-fragile-new-study-warns/)). | **V.** | **Weakly.** Error bars are established ([Miller 2024](https://arxiv.org/abs/2411.00640v1)). New: declared "can't tell", and a ceiling that says when more items won't help. | Re-score one launch table |
| 6 | **Same open weights, different provider, different capability** | Kimi publishes a vendor verifier because third-party APIs differed from the official one ([Kimi](https://kimi.com/blog/kimi-vendor-verifier.html)). Braintrust compared Kimi K3 on Moonshot vs Fireworks; no quality difference was resolved after Holm, and the model ID "does not prove the same weight revision or numerical precision" ([Braintrust](https://www.braintrust.dev/evals/kimi-k3-serving-stacks)). | **V**, provider vs reference treated as a version pair. | **Partly.** AA's Endpoint Accuracy Index gives within/outside per endpoint ([AA](https://artificialanalysis.ai/methodology/endpoint-accuracy-index)). Braintrust's "not resolved" is a can't-tell, not a no-change. | Part of Detector 2 |
| 7 | **Saturated or insensitive benchmarks used to judge new versions** | 29 of 60 benchmarks show high or very high saturation ([Akhtar et al.](https://arxiv.org/html/2602.16763)). At least 59.4% of audited SWE-bench Verified problems had flawed tests ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)). | **B + S** (Study 8 flagged GPQA, MUSR) | **Partly.** It can say a benchmark can't certify a version pair. It can't fix bad items. | Ceiling predictions per benchmark |
| 8 | **Preview-to-release changes under one name** | Mistral Large 4's release added three weeks of RL over the preview (Terminal-Bench +13) and changed cyber guardrails after live traffic ([Mistral](https://mistral.ai/news/mistral-large-4-oss/)). | **V**, ordinary version pair | No new detector needed | None special |
| 9 | **Rankings from point-estimate gaps** | Google claimed Gemini 4 Carbon was #1 at 59. AA later put it fourth at 60, behind Fable 5.2 at 62 to 65 ([LDS](https://letsdatascience.com/blog/gemini-4-carbon-called-no-1-opened-to-developers-in-fourth)). | V, but between models | No | Not worth a study |
| 10 | **Behaviour and safety shifts no capability benchmark measures** | Fable and Mythos 5.2 "voice suspicion that they are being evaluated more often" ([TechCrunch](https://techcrunch.com/2026/11/09/research-releases-new-mythos-and-fable-models-amid-rsi-concerns/)). GPT-6.2 Astra's blocker-reporting failure doubled (row 4). | **S, exploratory.** Krisps also doesn't choose what to measure. | Unproven (Study 8 PR2b failed) | Needs a behaviour item set first |

**Gaps Krisps cannot fix:**

| Gap | Example | Why not |
|---|---|---|
| Contamination | Frontier models reproduced SWE-bench Verified gold patches ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)) | A valid verdict on a leaked test is a valid verdict about leakage |
| Terms of service limiting benchmarking | 6 of 9 first-party providers restrict it ([Abraham & Bucknall](https://arxiv.org/html/2608.11803v1)) | Legal |
| Unpublished or private vendor scores | Google's unpublished CursorBench 4.0, WANDR and AutomationBench claims for Carbon; Alibaba's Work360; Cognition's FrontierCode 2.0 ([LDS](https://letsdatascience.com/blog/gemini-4-carbon-called-no-1-opened-to-developers-in-fourth), [LDS](https://letsdatascience.com/news/alibaba-launches-qwen4-max-flagship-model-claims-near-top-co-2630d924), [Mistral](https://mistral.ai/news/mistral-large-4-oss/)) | No item-level data |
| Arena-style preference fragility and private pre-release testing | 27 private Meta variants before Llama 4 ([Singh et al.](https://arxiv.org/abs/2504.20879v2)) | Preference votes are not per-item correctness. Selection is a disclosure problem. |
| Hidden routing, system prompts, classifiers | Outside external reach (Abraham & Bucknall) | Krisps can detect the effect, never attribute the cause |
| Provider model substitution | Text tests "struggle with subtle swaps" ([Cai et al.](https://arxiv.org/abs/2504.04715v2)) | Same black-box limit; Cai et al. propose hardware attestation |

---

## 2. Closest prior art

| Work | What it does [Read] | What it lacks that Krisps has [Inferred] |
|---|---|---|
| **Nerf trackers** ([roundup](https://enjoy.dev/blog/assistant-opus-5-5-nerfed/)): LiveNerf, AI Stupid Level, Marginlab, BridgeBench | Daily runs on current flagships. Marginlab is the most rigorous: 50 SWE-Bench-Pro tasks a day, Bernoulli tests vs baseline, BH across trackers, CUSUM, 95% CIs ([Marginlab](https://marginlab.ai/trackers/assistant-code/)). LiveNerf: 78 fixed questions, pre-registered "≥3 points in two consecutive windows" rule. | They test for a drop only. "Nominal" means "no significant drop", not "no change". No per-capability split, no tolerance-based equivalence, no "can't tell" state. Marginlab tracks Assistant Code end to end, so a harness change and a model change look the same. |
| Xu & Wu ([arXiv 2608.17719](https://arxiv.org/pdf/2608.17719)) | GPT-5.4/5.5/5.6 Sol, 900 items × 50 trials, per-item Fisher test, BH-FDR 5%, four classes | Per item, not per capability. FDR, not family-wise. Benchmark-level change untested. No harness analysis, though their IFBench strict/loose result is one. |
| Balachandran ([arXiv 2609.17560](https://arxiv.org/html/2609.17560)) | Anytime-valid Safe or Regression verdicts per slice | Two outcomes. Classification losses only; open-ended and judged generation excluded. |
| Zhang, Wu & Qian ([arXiv 2609.13714](https://arxiv.org/pdf/2609.13714)) | Slice-wise non-regression release gate | Mainly synthetic. No harness handling. |
| `verdict` ([GitHub](https://github.com/Madhuuu7/verdict)) | Non-inferiority, Inconclusive with a resolvable margin, BH or Holm | Regression-only. Never run on a paid endpoint, per its README. |
| Model Equality Testing ([Gao et al.](https://arxiv.org/abs/2410.20247v2)); Kimi Vendor Verifier; AA Endpoint Accuracy Index | Did the served distribution or accuracy change? | Yes/no per endpoint. No per-capability direction, no no-change certificate. |

**What remains novel [Inferred].** I found nobody doing these three things together:
- a family-wise, per-capability four-way verdict with a **certified "no change"**, applied to monitoring current flagships;
- a flag when a version verdict **flips with harness, backend, quantisation or scorer**;
- guaranteed verdicts against a model that has been **rerouted or retired**, from an archived record.

The search was web-based, not a systematic review.

---

## 3. Current families: the event Krisps could have caught, and the test

| Family | Latest [Read] | Concrete recent event | Kind | What Krisps would have said, and the test [Inferred] |
|---|---|---|---|---|
| **Research Assistant** | Fable 5.2 and Mythos 5.2 (9 Nov 2026), Opus 5.5 and Sonnet 5.5 (Sep), Haiku 5.5 (Oct) ([system cards](https://www.research.com/system-cards)) | (a) Opus 5.5 "regressed" complaints, Nov to Dec 2026. A GitHub issue reports degradation from 10 Dec ([#116477](https://github.com/researchs/assistant-code/issues/116477)). Trackers say "no change" ([roundup](https://enjoy.dev/blog/assistant-opus-5-5-nerfed/)). Research says "Every Assistant model ID is a pinned snapshot" (quoted there). (b) Mar to Apr 2026: three Assistant Code changes cut quality with no weight change ([InfoQ](https://infoq.com/news/2026/05/research-assistant-code-postmortem)). | Harness change; disputed silent change | Two verdicts side by side. Pinned API ID vs itself over time: should be "no change" or "can't tell", never "worse". Assistant Code version N vs N+1 on the same pinned ID: if "worse", the cause is the harness. This separates "the model changed" from "the product around it changed", which no tracker does. Detectors 1 and 2. |
| **OpenAI GPT** | GPT-6.x; 6.2 Astra and Sol on 17 Nov 2026; 6.3 Astra replaced 6.2 Astra 24 days later ([top5apps](https://top5apps.ai/news/is-gpt-6-2-astra-sol-bad-early-reviews-vs-benchmarks-what-to-use/)); `gpt-6.2-sol` named on the [deprecations page](https://developers.openai.com/api/docs/deprecations) | (a) 6.2 Sol: AA Coding Agent Index 52 → 49 while the family led on overall indices. (b) The system card shows blocker-reporting failures 11.09% → 22.28%; OpenAI says a Codex-only prompt reduces it but isn't applied to the API. (c) ChatGPT users report regressions from about 23 Nov, unmeasured ([forum](https://community.openai.com/t/significant-chatgpt-quality-regression-across-gpt-6-and-gpt-6-2-since-november-23/1422193)). | Capability regression inside a "win"; prompt-dependent behaviour; short-lived version | (a) Per-capability V on 6.1 Sol → 6.2 Sol: predicted "worse" on agentic coding and "better" or "no change" elsewhere, instead of one index number. (b) The Codex prompt vs no prompt is a pipeline pair, so P should flag the blocker-reporting verdict as prompt-sensitive. (c) 6.2 Astra → 6.3 Astra after 24 days: archive now so later audits have a reference (Detector 3). |
| **Google Gemini** | Gemini 4 Argon (13 Oct), Carbon (10 Nov), Hydrogen (12 Nov), Neon (18 Nov 2026) ([model cards](https://deepmind.google/models/model-cards/)) | Carbon's "#1" claim at 59 turned into fourth at 60 within two weeks. Its cyber results came from a vetted program, so "the public model may not match". The unpinnable `-latest` alias ([LDS](https://letsdatascience.com/blog/gemini-4-carbon-called-no-1-opened-to-developers-in-fourth), [forum](https://discuss.ai.google.dev/t/gemini-flash-latest-on-vertex-ai-cannot-determine-actual-model-version-gemini-3-flash-preview-quality-regression/139641)) | Alias drift; access-tier difference | Alias vs dated ID, per capability, daily: does the alias move and on which capability (Detector 3's change gate plus V)? Vetted vs public access is another pipeline pair for P, if both can be reached. |
| **DeepSeek** | V4.1-Flash (10 Sep 2026); V4-Pro retired 14 Sep, requests sent to V4.1-Flash ([TNW](https://thenextweb.com/news/deepseek-v4-1-flash-launch-v4-pro-retired-price-cut)) | Anyone calling V4-Pro got a different, cheaper model from 14 Sep. DeepSeek's scores are "none independently verified". | Silent reroute | The best test case for Detector 3, because V4-Pro's weights are open: a self-hosted V4-Pro is a true re-run to check archived-record verdicts against. Predicted: V4-Pro name before vs after 14 Sep gives "worse" on hard-reasoning capabilities, given DeepSeek's own HLE gap (36.8 for V4.1-Flash vs 56.3 for Opus 5). That is an inference from vendor numbers. |
| **Meta (Muse; Llama ended)** | Muse Spark 1.2 (5 Aug 2026), closed weights; Muse Glimmer 30B open (10 Aug) ([Codersera](https://codersera.com/blog/muse-spark-1-2-benchmarks-vs-assistant-opus-5-2026/amp/), [Phoronix](https://www.phoronix.com/news/Meta-Muse-Glimmer)) | Muse Spark 1.1 has three Terminal-Bench 2.1 scores (76.2, 78, 80.0) depending on who ran it. Meta's comparison is "not harness-identical". LiveBench agentic coding moved 58.5 → 57.6 from 1.1 to 1.2 with no error given. | Harness-dependent version gain | The cleanest real Detector 2 case: 1.1 → 1.2 under Meta's harness and under a common harness (Vals, Terminal-Bench reference). P should flag the verdict if the harness offset is significant. |
| **Alibaba Qwen** | Qwen4-Max (16 Nov 2026), closed; smaller open Qwen4 models promised ([LDS](https://letsdatascience.com/news/alibaba-launches-qwen4-max-flagship-model-claims-near-top-co-2630d924)) | Launch claims rest on proprietary Work360 and on named benchmarks without scores. No independent evaluation cited. | Unverifiable claim | Qwen4-Max itself is mostly "cannot fix". Open Qwen sizes are the most-run local models, so a Qwen 3.x → 4 open pair across Ollama and vLLM is a practical Detector 2 target once released. |
| **Moonshot Kimi** | Kimi K3 (launch week July 2026, per [HackerNoon](https://hackernoon.com/why-kimi-k3s-launch-week-scores-need-a-portability-audit)) | Launch leads came from different harnesses (Assistant Code vs Codex, max effort). On SpreadsheetBench 2 it scored 34.8 vs 34.7 for Fable. Provider comparison: nothing resolved ([Braintrust](https://www.braintrust.dev/evals/kimi-k3-serving-stacks)). | Harness mismatch; provider variance | Moonshot API vs Fireworks vs self-hosted, per capability. Braintrust's "not resolved" should become "no change within τ" or "can't tell, need n items" (B). |
| **Mistral** | Mistral Large 4, open weights after a public preview ([Mistral](https://mistral.ai/news/mistral-large-4-oss/)) | Preview → release: +3 weeks of RL, Terminal-Bench +13. Cyber guardrails changed after live traffic. | Preview-to-release change | Ordinary V on preview vs release, if the preview weights or outputs were kept (not checked). A guardrail change is a behaviour shift worth a refusal-capability column. |
| **xAI Grok** | `grok-4.7` (21 Sep 2026) ([xAI notes](https://docs.grok.com/developers/release-notes)) | Aliases auto-upgrade (`grok-voice-latest`). Retired endpoints are rerouted. The Grok 4.6 launch table used rivals' "best self-reported" scores ([VentureBeat](https://venturebeat.com/ai/spacexai-debuts-grok-4-6-overtaking-kimi-k3s-performance-and-matching-gpt-5-6-sol-for-worlds-third-best-on-artificial-analysis/)). | Alias drift; reroute; mixed self-reports | Detector 3 change gate on aliases. Mixed self-reports are "cannot fix". |
| **Open weights run locally (Ollama, llama.cpp, vLLM)** | Gemma 4, Qwen, DeepSeek distills, Muse Glimmer, Kimi | Ollama's default repetition penalty: up to 11.67 points lost; backend spread up to 16.6 ([Pape et al.](https://huggingface.co/papers/2605.19537.md)). The Ollama registry served a 159-byte generic template for a Gemma 4 GGUF in place of the model's own chat template ([HF forum, May 2026](https://discuss.huggingface.co/t/ollama-model-registry-provides-wrong-chat-template/176139)). The effect wasn't measured there. | Backend, template and quantisation change under one model tag | The most accessible Detector 2 study: one model, one version pair (for example Qwen 3.x → 4 or Gemma 3 → 4), across backends and quantisations. The output is a map of which version verdicts survive a change of local stack. No API costs, and everything is re-runnable. |

**Footnote.** Cohere (Command A+, May 2026) and Microsoft (Phi-4-reasoning-vision, March 2026, per Wikipedia) had no notable version-change events in this pass. Command A+ shipping in BF16, FP8 and W4A4 is a ready-made quantisation pair for Detector 2.

---

## 4. Top three detectors, each with a falsifiable test

### Detector 1: certified "no change" for current flagships (auditing the nerf trackers)

**Claim.** For a pinned model over time, or a model behind a product harness, Krisps issues per-capability verdicts. "No change" means the change is within ±τ at the pre-set family-wise error. A missing significant drop is reported as "can't tell", together with the item count needed to decide.

**Why it sells.**
- It answers today's live argument ("was Opus 5.5 nerfed?", "did GPT-6.2 get worse?") with the one verdict nobody can currently give.
- Example [My arithmetic, from Marginlab's published counts: baseline 784/1,006; 30-day 79% of 1,300, rounded]:
  - The observed difference is about +1.1 points, with a standard error of about 1.7 points.
  - A one-sided 5% equivalence test can certify "no change" only for a tolerance of about ±3.9 points or wider.
  - At ±2 points the honest verdict is "can't tell", not "Nominal".
  - This is a sketch: it treats trials as independent and ignores repeated tasks.

**Data.** Marginlab and LiveNerf per-run results, if downloadable (not checked; GitHub access to LiveNerf was blocked from this session). Otherwise a self-run on a pinned API ID (`assistant-opus-5-5`) and on Assistant Code over the same items.

**Pre-registered predictions:**
1. **A/A control:** the pinned API ID tested against itself across days gives wrong "worse" or "better" verdicts at a rate ≤ α (Wilson upper bound).
2. At tracker sample sizes (50 tasks a day; 78 questions per window), Krisps returns "can't tell" for most daily windows at τ = 2 points. Prop. N5a gives the item count at which "no change" becomes possible, and that count is reached only in monthly windows, if at all.
3. On a known harness change, Krisps returns "worse" on the affected capability. The known change is the Assistant Code effort default moving from high to medium (4 Mar to 7 Apr 2026), reproducible by setting effort explicitly.

**Falsified if:**
- the A/A control breaks α;
- Krisps certifies "no change" at τ = 2 at daily sample sizes (that would contradict Prop. N5a);
- the high-vs-medium effort pair is not detected as "worse" on any capability.

### Detector 2: pipeline-sensitive version verdicts, for APIs and local stacks

**Claim.** For each (version pair, capability), report the verdict under two pipelines: harness version, reasoning-effort default, system prompt, backend (Ollama, llama.cpp, vLLM), quantisation, or scorer. Flag it pipeline-sensitive when the offset is significant at α. Don't issue a flagged verdict as a model change.

**Targets on current models:**
- Muse Spark 1.1 → 1.2 under Meta's harness vs a common one.
- GPT-6.2 Astra with and without the Codex prompt.
- An open version pair (Qwen 3.x → Qwen4 small, or Gemma 3 → Gemma 4) on Ollama with defaults vs vLLM, in Q4 and in BF16.
- Command A+ BF16 vs W4A4.

**Why it's strong.** Study 5 already confirmed the offset on real GPT data (significant in 4 of 8 units, flipping 2 of 8 verdicts) [Krisps evidence]. Pape et al. show offsets of up to 16.6 points on current open models. The local-stack study costs nothing in API fees.

**Pre-registered predictions:**
1. **A/A null:** the same pipeline twice gives a flag rate ≤ α.
2. Ollama with its default repetition penalty vs vLLM: at least one capability's version verdict is flagged, on a version pair that includes the model where Pape et al. found the penalty effect (for example Qwen2.5-7B-Instruct → DeepSeek-R1-distill-Qwen-7B, with GSM8K as the maths capability).
3. BF16 vs W4A4 on Command A+: no flag on most capabilities. This is a prediction of *no* pipeline effect, so it can fail in an informative way.

**Falsified if:** (1) breaks α, or (2) shows no flag despite the reported 11.67-point default effect.

### Detector 3: silent reroute and retirement detector (generic)

**Claim.** It works in two steps.
1. A change gate detects that a model name now serves a different distribution, using a two-sample test in the style of Gao et al.
2. Krisps issues per-capability verdicts for the endpoint today against an archived item-level record of that name, with the guarantee of Thm N6.

It works whenever a vendor reroutes, retires or moves an alias, without re-running the old model.

**Evidence and its limit.**
- Thm N6 on LLMDrift: 0.5% family error, deciding 36.8% vs 68.8% with a re-run [Krisps evidence].
- With only aggregate scores left (Study 11), it decided 1.2%. So it requires archived item-level outputs, and the claim must say so.

**Test design.**
1. **Retrospective, with a true re-run available.** Self-host DeepSeek V4-Pro and V4.1-Flash (open weights). Blind-serve one of them behind a single name for a set of days, switching once at a hidden time, which simulates the 14 Sep reroute. Archive items from before the switch, then issue verdicts after it.
2. **Prospective.** Start archiving fixed item sets now for named endpoints that are likely to move:
   - `gemini-flash-latest` and the Gemini 4 IDs;
   - `grok-4.7` and Grok aliases;
   - GPT-6.2 Sol, already superseded once in its family;
   - `deepseek-chat`.
   Each future reroute then becomes a test.

**Pre-registered predictions for the retrospective study:**
1. The change gate fires within a stated number of days after the hidden switch, and its false alarm rate before the switch is ≤ α.
2. Archived-record verdicts against the self-hosted truth keep family error ≤ α.
3. The decided share is at least half the paired share (LLMDrift gave 0.53).

**Falsified if:** error exceeds α + 3 MC SE, or the decided share is below about a quarter of the paired share (valid but useless, as in Study 11).

### Detector 4 (new, run 2026-12-12): CAFT-2 artefact guard, before the verdict

This one is not a proposal: it was built, pre-registered and run on fresh data. Full write-up in
[RESULTS_DETECTOR.md](RESULTS_DETECTOR.md); maths and limits in [NEW_DETECTOR.md](NEW_DETECTOR.md);
code in `experiments/new_detector/`.

**Claim.** Before Krisps issues "worse / better / no change" on a capability, CAFT-2 asks whether the
item flips look like a capability change at all. It anchors the upgrade against a *cohort* of other
labs' models (Rasch item difficulties b_i estimated from models outside the pair), so a scoring-pipeline
artefact — an answer-parsing break, a template swap — leaves a directional signature in *which* items
flip that a real capability change does not. When it fires, the output for that capability is
**"pipeline-suspect"** instead of a verdict. Krisps' core claim remains the family-wise verdict on
the capability itself; CAFT-2 is an orthogonal guard that handles pipeline noise, not a qualifier
on Krisps' own capability-change claims.

**Run and result [Krisps evidence].** Fresh HELM MMLU data, 52 subjects never used in development,
60 calibration units and 48 held-out test units drawn from 12 real upgrade pairs (Research, Google,
Qwen, AI21, DeepSeek), 20 seeds per injection, false-alarm rate calibrated at 5%:

- A random answer-parsing break hidden inside a real upgrade was caught **27% of the time when it hit
  5% of items and 91% at 10%**, with **0 of 48 false alarms** on the real (unmodified) upgrades.
- Held to the same false-alarm rate, accuracy change, McNemar, Page-Hinkley, CUSUM and change-point
  tests caught **0%** at both break sizes — the flips a scoring break causes are invisible to
  aggregate score comparisons.
- In all 266 alarms across the run, the detector named the artefact type correctly (266/266).
- **It does not reliably detect leaks or swaps.** Contamination-style gains were caught on the HELM
  Lite training labs but not on MMLU (0.3% at 5%, 3.4% at 10%); same-accuracy swaps were missed by
  everything that uses only right/wrong bits. Krisps should state this rather than imply full artefact
  coverage.
- The false-alarm promise is conformal (Thm D4) and rests on test upgrades resembling calibration
  upgrades; it held on held-out labs but has not been tested on 2026 models.

**How it fits the gaps above.** It is the missing first half of Detector 2: Detector 2 flags verdicts
that flip *between* pipelines; CAFT-2 flags a verdict that is already contaminated *within* one
pipeline. Marginlab tracks Assistant Code end to end, so a harness change and a model change look the
same there — CAFT-2 is the test that separates them before a verdict is issued. It also strengthens
the Detector 3 archive: a reroute detected against an archived record is only trustworthy if the
archived items themselves are clean, and the local open-weights study (section 3, last row) is the
cheapest place to run the guard, since the stack is fully observable and costs no API fees.

**Novelty caveat.** DISCERN ([arXiv 2609.17560](https://arxiv.org/html/2609.17560), updated 2026-12-11)
already gives anytime-valid safe-or-regression verdicts on 109 real LLM updates, likely from the same
HELM records, and Xu & Wu do item-level four-class verdicts. "Verdict on an upgrade" is crowded. A
guard that says *when not to trust* such verdicts — with a named artefact type and a calibrated
false-alarm rate — is the cleaner point of difference, alongside the certified "no change" and the
per-capability family-wise guarantee.

**How it would be falsified further.** The v2 run's own pre-registered tests: leak power ≥ 30%
(**failed**, 0.3%) and validity ≤ 5% false alarms (**passed**, 0/48). Next falsification targets:
inject a break into a 2026 flagship's serving stack (Ollama template swap is the cheapest) and check
the guard fires; run it on an A/A stream of a pinned ID and check the false-alarm promise holds at
daily sample sizes.

### Supporting test: head-to-head with Xu & Wu

Re-analyse their GPT-5.4/5.5/5.6 Sol archive at capability level, if it is public (not checked). Predictions:
1. Krisps' family error on permuted labels is ≤ α.
2. Krisps certifies "no change" in at least one of the nine cells at τ = 0.02. SuperGPQA, with 500 items × 50 trials, should allow it; Omni-MATH-hard, with 100 items, should not.
3. Krisps' benchmark-level verdicts agree in sign with their item-level majorities.

---

## 5. Does the retired-reference idea hold for current vendors?

| Vendor | How old versions disappear [Read] | Can the old version be re-run? | Does Detector 3 apply? [Inferred] |
|---|---|---|---|
| OpenAI | Dated deprecations with notice, often months ([deprecations](https://developers.openai.com/api/docs/deprecations)). Versions are short-lived (6.2 Astra → 6.3 Astra in 24 days, secondary source). | No, after shutdown | Yes, if outputs are archived before shutdown. Notice periods give time to archive. |
| Research | Model IDs are pinned snapshots (quoted in the [roundup](https://enjoy.dev/blog/assistant-opus-5-5-nerfed/)). The documented degradations were in the harness, not the IDs. | Yes, while the ID lives | Less needed for the API. The harness (Assistant Code) is the moving part, so Detector 2 matters more. |
| Google | Previews and `-latest` aliases. One developer couldn't resolve the alias to a version. | Dated IDs: yes until retired. Alias history: no. | Yes for aliases. The archive is the only record of what the alias used to serve. |
| DeepSeek | Retired V4-Pro on four days' notice and rerouted its name ([TNW](https://thenextweb.com/news/deepseek-v4-1-flash-launch-v4-pro-retired-price-cut)) | Via the API: no. Via open weights: yes. | Yes, and it's the only case where the prediction can be checked against a true re-run. |
| xAI | Retirements route to successors; aliases auto-upgrade ([notes](https://docs.grok.com/developers/release-notes)) | No | Yes |
| Meta, Mistral, Qwen, Kimi (open weights) | Weights stay downloadable | Yes, but the serving stack changes | Rarely needed. The risk moves to backend and template drift, which is Detector 2. |

**Verdict [Inferred].** The mechanism holds across closed vendors: OpenAI, Google, DeepSeek's API and xAI. For open weights, and for Research's pinned IDs, re-running is possible, so the reference problem becomes a *pipeline* problem. That is why Detectors 2 and 3 belong together in the pitch: one handles models that can't be re-run, the other handles models that can, but under a different stack.

---

## 6. What I did not do

- I didn't check whether the Marginlab, LiveNerf or Xu & Wu raw data are downloadable. Detectors 1 and the supporting test depend on that. GitHub access to LiveNerf was blocked from this session.
- Several current-model facts come from secondary sources, linked as such:
  - GPT-6.2 details (top5apps);
  - the Opus 5.5 tracker readings (enjoy.dev roundup);
  - Kimi K3's launch date.
- I didn't read the GPT-6.2, Gemini 4 or Assistant 5.x system cards themselves.
- User complaints (Assistant GitHub issue #116477, the OpenAI forum) are unmeasured reports, not evidence of change. That is the point of Detector 1.
- No numbers here are mine except the Marginlab equivalence sketch, which is labelled.
