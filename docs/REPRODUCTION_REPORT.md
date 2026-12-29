# VIGIL-AEM: deterministic reproduction and scientific audit

## Scope and reproducibility

On 29 December 2026 UTC, Google Colab CPU executed the unchanged public prototype at
`9a57acfc37fdf6173adc0855520fd536b6ed250f`. Both original remote research refs identified that
same source. The run `colab-20261229-124546Z-23ffab` completed and the repository artifact
validator returned successfully. The independent audit then recomputed outcomes using the
execution ledger, paired similarity records, held-out probabilities and ablation/control
records. It did not use the historical metric summary as input. Raw original artifacts
remain separate from the corrected checkout; the raw archive has not yet been verified outside
the Colab runtime.

Commands (set `OUT` to a new dedicated output directory):

```sh
git checkout --detach 9a57acfc37fdf6173adc0855520fd536b6ed250f
uv python install 3.11
uv sync --locked
make check
uv run --locked python scripts/skillshift_benchmark.py
uv run --locked python experiments/fast_prototype.py --output "$OUT"
uv run --locked python scripts/validate_prototype_results.py --root "$OUT"
```

The pinned CPU configuration uses Python 3.11.18, PyTorch 2.14.1+cu130 and Transformers
5.18.0 in the verified matching locked environment. The Torch CUDA build was 13.0; CUDA was
not available, and no GPU or TPU was used. The `uv.lock` SHA-256 is
`be689279f5ab2792487a36ad443405aeaa104f8bf8f540e850870c0dc1a9563d`.
The original test session passed 774 tests in 60.07 seconds, plus lint, format, typing and
structural/corpus checksum checks. The experiment uses seed 42, transfer epsilon 0.1,
inclusive candidate cosine threshold 0.80, one action per trial, and MiniLM
`sentence-transformers/all-MiniLM-L6-v2` at revision
`1110a243fdf4706b3f48f1d95db1a4f5529b4d41`. This is a fixed deterministic policy with an
embedding model, not a generative LLM evaluation.

## Recomputed results

| Quantity | Observed result | Basis |
| --- | ---: | --- |
| Paired targets | 200 | Unique task IDs in paired, equal initial-state and equal public-view ledger records |
| No-memory success | 200/200 (100%) | S0 raw successful executions |
| Similarity memory success | 151/200 (75.5%) | S1 raw successful executions |
| Negative transfer | 49/200 (24.5%) | S1 reward minus S0 reward < −0.1 |
| High-similarity harm | 49/105 (46.67%) | Same harm rule among candidates with cosine ≥0.80 |
| Harm predictor AUROC / average precision | 1.0 / 1.0 | Calibrated predictions over 40 held-out targets, 14 harmful, eight source families |
| S5 negative transfer | 0/200 overall, 0/40 held-out | S5 reward compared to matched S0 reward |
| S5 candidate use | 56/200 overall, 13/40 held-out | Recorded candidate-selection flag; not necessarily a change in action |
| S8 full-AEM recurrence | 0/16 | Failures among exact/related recurrence controls with measured adverse opportunity |
| S5 no-AEM recurrence | 0/16 | Same scoped control denominator |
| Measured HELP / positive-transfer retention | 0/200 opportunities; retention undefined | No pair had S1 minus S0 reward >0.1 |

The historical numbers agreed, including rounding 46.67% to 46.7%. The recomputation used
pivoted S0/S1 ledger rewards and successes; regenerated held-out harm labels from the reward
difference; used standard rank-based AUROC and average precision; and derived recurrence
eligibility from control type and measured harm before counting failures. A cutoff of 0.5
in this run yielded 14 true positives, 26 true negatives and no false positives/negatives.
The calibrated Brier score was 0.00030864. These are sample-specific results, not estimates of
real-world reliability. Zero observed recurrence is not a proof of zero risk.

## Scientific checks and interpretation

- **Why S0 is perfect.** On this corpus, goal templates explicitly describe the needed scope or
  completed state. The policy directly maps them to complete evaluator-aligned macros:
  40 `apply_primary`, 120 `apply_secondary`, and 40 `noop`. The sandbox actually executes an
  allowed action and the scorer compares against the frozen specification; the success count is
  not a hard-coded returned aggregate. But this is a closed routing task with domain operations
  already built into each fixture, not open-ended planning. S0 has no remaining success headroom.
- **Perfect harm prediction is explainable without the fitted model.** The selected random forest
  with isotonic calibration achieved perfect ranking on the test sample. More importantly,
  the diagnostic binary rule `cosine >= .80 AND failed_preconditions > 0` also achieved AUROC 1.0
  on the same held-out sample. The label is derived from actual paired reward, not supplied as an
  input feature, but the templates expose most conditions that determine success. The rule is a
  post hoc audit result, not a prospectively validated replacement model or evidence of
  generalisation.
- **Leakage boundary, and a real concern.** Public views exclude target reward, accepted actions,
  expected final state, outcome labels and fixture ID. The learner uses an explicit feature
  allowlist; fitting, calibration, validation and test were grouped by source skill with zero
  cross-partition source families. However, the source-history code runs the exact target task
  once as a source demonstration for each of the 40 skills, including held-out families. This is
  source/target overlap, not direct target-label feeding into the feature matrix. It compromises
  a claim of independent source-history evidence. Do not retain this design for a generalisation
  study. Build separate source-only demonstrations and qualify the new feature ablation before
  evaluation. The evaluator's private state/acceptance rules also participate in clone-based
  verification, so its score is privileged and should not be equated to an ordinary deployed
  verifier.
- **Duplicates and shared structure.** The audit found 200 distinct task IDs, reset fixture IDs,
  normalized goals and input proxies (domain, goal, allowed actions, initial state). It found
  119 distinct initial states; 50 repeated-state groups included 20 spanning partitions.
  The source split therefore prevents exact family crossing, not template or state reuse.
  No duplicate execution IDs were found.
- **Not reject-all, but no demonstrated helpful retention.** S5 selected candidates for 56 all
  targets and 13 held-out targets. Candidate use includes acts that can match the fallback;
  those counts do not establish benefit. There are no measured HELP opportunities in the core
  or S5/S8 controls. AEM without the module (S5) and full AEM (S8) both achieved 0/16 observed
  recurrence. The run provides no incremental recurrence benefit estimate above this floor.
- **Comparisons and denominators.** All-population S5 values are descriptive; discrimination is
  held-out only. High-similarity harm conditions on 105 candidates, not 200. AEM recurrence
  conditions on 16 measured adverse controls and is not pooled with core pairs. Thresholds
  and calibration came from the fixed non-test partitions. The test families share templates
  and the control policy includes forced candidates; do not compare broader populations as if
  exchangeable. Average precision is not asserted to be trapezoidal area under the PR curve.

## Corrective work and remaining evidence

Two out-of-corpus defects were found by inspection: vague or contradictory goals could route
to a write macro despite the intended fail-closed behavior; an AEM event with empty factual
contexts could divide by zero. A separate corrected checkout applies minimal fixes and tests
these edge cases without modifying frozen fixtures or historical outcomes. The corrected test
and run results are recorded separately after validation. The overlap and shortcut findings
are study-design limitations; correcting them requires a separate protocol and dataset version,
not silently modifying historical ground truth.

### Regression evidence

In Colab, adding the three new regression cases to the unmodified source produced exactly
three failures (both ambiguous/unknown routing cases and the empty-context division).
Applying the fixes made all three pass. The corrected `make check` passed lint, formatting,
typing and **777 tests in 50.82 seconds**. The clean Colab test commit for the source fixes was
`8ce65fb642ff9014f3b7a54cbf46d48de2be1cc6`; this is distinct from the original measured revision.

The separate corrected run `vigil-corrected-results-7342d6d` completed and passed the artifact
validator. Recomputing from its raw ledger, predictions and controls yielded the same values
as every row above, including the 56 overall/13 held-out S5 candidate uses and 0/16 recurrence
in both S5 and S8. The 777 tests include three new regression cases; the earlier 774 count
belongs to the original source. Neither correction improves the metrics on the frozen benchmark.
The local publication-branch fix commit containing the same patch is
`0f76d2e630dbe93e0b3d1607432f5a541f3a9be0`. Both runs remain distinct, with separate
persisted metric summaries; durable copies of both full raw bundles have not yet been verified.
