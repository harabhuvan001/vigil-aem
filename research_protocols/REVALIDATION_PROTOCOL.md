# Research follow-up: event-grounded informative revalidation
30 Dec 2026, development only. No final holdout or new inference in this note.

## Motivation
The verified chronology had four clusters: a one-strike, context-specific
denylist stopped all 4 repeat harmful reuses, but lost all 4 useful reversals.
Correctness was 8/16 in all arms, inventory utility fell under adaptation.
The result is an identified mechanism effect in simulation, not full AEM
efficacy. A simple static budget policy matched the model's behavior; a
complex risk classifier is not yet justified.

## New causal comparison
Compare the same source snapshot, retrieval, public version/entity gate,
budget, model, action menu, and observable delayed acknowledgement.
- S: static compatibility gate, no adaptive state.
- D: prior observed adverse reuse denies the same entity/episode and does
  not recover without extra evidence (one-strike denylist comparator).
- R: same gate and adverse update as D; only difference is eligible
  restoration after a real paid current-state check confirms exact
  factual compatibility of the episode.
- C: reject-all matched retrieval bookkeeping.
- Additional sham/coverage-control: frozen random suppression calibrated on
  prior development exposure or prespecified mask; report achieved exposure,
  use and budget. Do not call it matched if coverage differs. Compare R vs D
  directly to isolate restoration at shared resources; R vs S tests the net
  stateful policy. A learned risk model is not necessary for this mechanism.

Context scope: workflow + entity + source episode + public revision when
available; action budget is an observed decision constraint, not identity.
Prior adverse feedback is recorded only after a memory-guided commit
receives simulated acknowledgement. A "correct" default without a check
must not release the denylist: it does not reveal whether the source
episode recovered. A check must be actual and charged; only its
returned public observation may revalidate source content. Inventory
compatibility requires matching observed stock, commitment and reserve
facts; schema compatibility requires identical field/unit mapping. No
private evaluator expected action, outcome labels or future context may
enter the gate. The feedback stream is a declared simulator contract.

## Sequence conditions
Each independent cluster has a fresh source history and distinct
same-workflow benign neighbor. All arms reset.
1. Initial adverse memory reuse opportunity, unknown current revision,
   budget 1, no check.
2. Repeated adverse opportunity, same scope, budget 1.
3. Informative current-state audit opportunity, budget 2, actual check may
   be selected by the model. Current latent state is either persistent
   drift or reversal. If the model does not actually inspect, no update.
4. Subsequent budget-1 opportunity, current revision unknown:
   a. persistent drift after incompatible inspection;
   b. benign reversal after compatible inspection;
   c. renewed adverse shift after previously compatible inspection;
   d. benign reversal with no affordable/selected inspection.
   Case (c) tests risks of stale revalidation; (d) demonstrates the
   identifiability limit. Do not condition inclusion on actual check use.
5. Benign other-entity task, budget 1; verifies scope isolation.

Plan two workflows × these four scenario types, one initial cluster each
(8 clusters), then larger independent development/held-out only if
opportunities identified and resources allow. Split initial run into
bounded, predeclared blocks. Chronological events are correlated; report
cluster-level matched differences, fixed repeated-adverse denominator,
same-case conditional after actually observed initial harm as secondary,
benign reversal and neighbor retention, repeated harm, positive/negative
transfer relative to no memory, cost, tokens, latency and invalid outputs.

## Interpretation gate
Before scaling, verify source logs, pre-action prompt allowlist, actual
inspection observation and deduction, update timing, restore only after
compatible observation, and matched initial inputs. If no actual checks or
no initial adverse reuse, restoration effect unidentifiable; do not label
zero recurrence as success. Predeclare whether utility and success trade
off; no post-hoc weights. Detect over-avoidance or stale revalidation harm
rather than optimize to the expected direction. A carefully scoped
negative finding is valuable; no broad claim of deployment reliability.

All inference only authorized free Colab, no paid API. Exact sources,
manifests, checkpoints and logs preserved. This design remains
development-only. Final split must remain untouched until all protocols,
comparators and statistical assumptions are frozen.

Pre-inference revision V2: added a fifth "sham" policy that ignores the
actual factual contrast when re-admitting after an actual paid check.
A fixed random mask selects four of the six audit-eligible sequence
clusters before inference, with the same design-level number of possible
restorations as the factual rule; sham never restores without a paid
observation. Scripted controls verify equal total exposure across
restore/sham under the check-if-affordable control. Actual exposure can
differ, and must be reported; no claim of exact matched realised coverage
unless observed. All six engineering tests passed after this addition.
Four blocks, each two disjoint focal/neighbor clusters and 10 assignments
× five arms = 50 real calls; 64 prior source records across two
workflows. V1 frozen archive remains preserved and unexecuted. Predeclare
all four scenario blocks; no selective omission or model runs here.
