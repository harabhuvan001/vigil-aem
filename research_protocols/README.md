# Frozen development research protocols

These byte-exact source archives preserve the controlled, development-only
experiments against the original baseline commit
`9a57acfc37fdf6173adc0855520fd536b6ed250f`. The existing benchmark and original
branches are unchanged. Archives are used so the original frozen script and
manifest hashes remain reconstructible; no raw model outputs, private links,
model weights, credentials, or final test partition are included.

| Source | Evidence scope | Development hypothesis / contrast |
|---|---|---|
| Tool policy | candidate assignment | A prior observed stock record can improve or harm the same model under changing stock. |
| Schema opportunity | candidate assignment | An independent field/unit transformation can preserve or corrupt a record as schemas change. |
| Whole bank | B0–B4 and reject-all integration | Retrieve from source-only, time-indexed records rather than authored target-source pointers. |
| Matched recurrence | static, adaptive, reject-all integration | Past observable adverse reuse can prevent repeat harm; also quantify over-avoidance on a benign reversal. |

The reference source includes exact predeclared development manifests, source
acquisition provenance, deterministic sandbox controls, model prompts and
seeds. The controls are engineering tests, not empirical evidence. The whole
bank uses sparse public-field cosine, not a trained embedding baseline;
threshold is an untuned integration value. The recurrence feedback contract is
simulated delayed reconciliation, not a real-world feedback validation.

## Reproduce

Verify the archive SHA-256 using SHA256SUMS. Extract each archive into its
own fresh directory, maintaining `source/` when present, and run the local
unit tests from that source directory with Python 3.11:

```bash
python -m unittest discover -v
```

Model inference is intended only in authorized Google Colab CPU, FP32, greedy,
seed 42. Use the pinned baseline checkout and `uv sync --locked`, copy the
archive's exact `adapter.py` into `src/vigil/inference/local.py`, and execute
the applicable archived runner with its manifest digest and fresh output
directory. Do not rerun existing output paths or use the final holdout.
Verification scripts can independently replay logged responses and validate
source and target bookkeeping without model inference.

These are not a finished VIGIL-AEM implementation. B6, calibrated B4, full
non-oracle B7, larger independent pilot, held-out evaluations, and publication
readiness remain open. No claim of established novelty or efficacy.

## Extended development protocols (30 December)
- Stage B frozen: 50 constructed independent development families across two workflow types, 120 prior source records, six arms, ten immutable tranches. Each first tranche gate assesses legality and exact reject-all/no-memory parity; actual output replay and no final holdout. See the frozen manifest and source. Sparse cosine threshold is deliberately uncalibrated at this stage.
- Revalidation v2: adversarial chronology with static, denylist, factual paid-check restoration, sham restoration and reject-all. Four temporal blocks with two workflow clusters per block, matched resources; restoration not yet empirically validated. Read REVALIDATION_PROTOCOL.md.
- ExpeL-inspired training adaptation: source-only observations, genuine failed-then-successful eligibility, counted rule operators and semantic retrieval tooling. See B6_SOURCE_PROTOCOL.md for differences from upstream and current unverified limitations. Training, semantic inference, and target comparison are each separate prerequisites.
- Stage B independent descriptive analysis: extract `stage_b_descriptive_analysis.zip` adjacent to the extracted Stage B source directory (`source/`), preserving names. Replay each actual ZIP via `python verify_pilot.py ARCHIVE TRANCHE_INDEX`; aggregate a contiguous set using `python aggregate_pilot.py --verifier verify_pilot.py ARCHIVE...`. The family is the paired unit; no tests of efficacy are licensed by incomplete exploratory subsets. Run `python -m unittest -v test_aggregate_pilot` for isolated analysis tests.

Development source and analysis unit checks: Stage B 7/7; revalidation v2
6/6; B6 adaptation 8/8; aggregation 5/5. Each suite is distinct engineering
verification, not experimental evidence. Full inherited `make check` on
the clean local offline environment is blocked before lint by absence of
Python 3.11. The original locked Colab recreation separately passed
774 tests. No assertion here that the latest full branch clean build passed.
