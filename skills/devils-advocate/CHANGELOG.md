# Changelog — devils-advocate

## v5.1 — corrections to v5.0 (not a new round)

A fifth self-challenge was declined under the v5 cap: introspection stops at four
rounds, and a fifth requires calibration data from five real trials. An audit
instead found three defects that v5 itself had introduced.

| Defect | Fix |
| --- | --- |
| **A magic 20% ratio** in triage — exactly the kind of arbitrary number v3 removed from scoring. | Triage compares trial cost with the expected loss directly. Between 10% and 100%, both numbers go to the owner; no ratio is applied. |
| **"Challenge everything" could be overridden by triage**, so an explicit demand produced a lecture about cost instead of a trial. | An explicit demand overrides triage once; the cost is recorded in the report. |
| **Error asymmetry sat beside the verdict matrix.** A plan could still be "Keep" without the extra confirmation the asymmetry rule demanded. | The Keep row now returns *Revise* when the asymmetry bar is unmet. |

## v5.0 — fourth self-review (terminal)

The fourth round found seven gaps. It is also the last introspective round: further
changes must come from calibration data, not self-examination.

| # | Finding against v4.0 | Change in v5.0 |
| --- | --- | --- |
| 1 | **It answered the question asked.** A flawless critique of a downstream question ("what price?") can leave the upstream one ("should we sell to consumers?") untouched. | **Question check** before the protocol: name the upstream decision; challenge that if it dominates. |
| 2 | **No triage.** A 60-minute trial on a $20 reversible decision is ritual, not diligence. | **Triage**: expected loss vs trial cost; above 20%, use spar or decide. |
| 3 | **Motivated reasoning was unguarded.** The critic saw the evidence before fixing the verdict threshold, and could move it. | **Pre-registration** of the expected verdict and its flip condition, recorded before the attack. |
| 4 | **Claims were scored as independent.** Two critical claims resting on one assumption produced two findings and one shared risk, understating it. | **Dependence**: shared-assumption claims are scored jointly for the verdict. |
| 5 | **Errors were symmetric.** A false Keep (months lost) and a false Kill (a lesson) were treated alike. | **Error asymmetry** input; a 3× expensive Keep requires an extra independent confirmation. |
| 6 | **Critic and decider were the same agent.** In Decide mode the attack and the decision came from one voice, with no check on softening or over-hardening. | **Decision red team**: after deciding, attack the decision once; record the strongest counterargument and why it survives — or change it. |
| 7 | **Recursion was bounded by a soft rule**, inviting a fifth round of introspection with shrinking returns. | **Hard cap: four self-challenges per major version.** A fifth requires calibration data from five real trials. |

Nothing was removed: v4's clock, tri-state gates, root-cause clustering, independence
rule, and calibration review all stay.

## v4.0 — third self-review

| # | Finding against v3.0 | Change in v4.0 |
| --- | --- | --- |
| 1 | **The clock was missing.** The matrix used "test ≤ 1 day" and ignored when the decision is due. | **Decision latency** is a protocol step and a verdict: *Revise* if the test fits, **Bet** with a review date if it does not. |
| 2 | **Reversibility was a lens, not a rule.** | Evidence bar scales with the door: one cheap test for two-way; gates plus replication for one-way. |
| 3 | **It produced symptom lists.** | **Root-cause clustering**: ≤3 causes, each owning its findings. |
| 4 | **Evidence could be double-counted.** | Independence rule: name the source; duplicate origins collapse. |
| 5 | **Gates were binary.** | Gates are **tri-state**: pass / conditional / fail. Conditional permits Revise, never Keep. |
| 6 | **"Smallest shippable" had no method.** | Names the **binding constraint**, the reason for the estimate, and a **stop-doing** list. |
| 7 | **Calibration was decorative.** | Every five trials, compute the hit rate; below 50%, lower confidence one step. |
| 8 | **Decide mode had no rebuttal.** | One **rebuttal round**; unanswered findings lower confidence. |
| 9 | **Severity was undefined.** | Written definitions tied to claims, plan changes, and polish. |
| 10 | **Accessibility was absent from ethics.** | L10 includes WCAG and manipulative design. |
| 11 | **No worked example.** | `assets/example-trial.md`. |
| 12 | **The time budget was decorative.** | At budget, stop and report the top three plus what was not examined. |

## v3.0 — second self-review

| # | Finding against v2.1 | Change in v3.0 |
| --- | --- | --- |
| 1 | **False precision.** A weighted percentage rested on arbitrary weights. | **Percentages removed.** Gate vector plus per-claim evidence states. |
| 2 | **Weights were unjustified.** | Lenses are **critical** or **supporting** per decision; no summing. |
| 3 | **`n < 30` was a folk rule.** | **Precision table**: state the effect, then the `n` it needs. |
| 4 | **Unit of analysis was unstated.** | Name the unit; `n` counts units, not observations inside them. |
| 5 | **Goals were treated as one.** | **Goals and conflicts** step with a priority order. |
| 6 | **No base rate, no shipping probability.** | **Smallest shippable version** with a stated chance of shipping. |
| 7 | **Board mode could become theatre.** | Incentive personas, independent scores, median reconciliation. |
| 8 | **The critic's advice was exempt from ethics.** | Advice passes the same ethics lens. |
| 9 | **No epistemic status.** | Expert / informed / outsider; outsider means research or low confidence. |
| 10 | **No time budget.** | Mode budgets. |
| 11 | **Recursion was absolute.** | One self-challenge per minor version. |
| 12 | **Output was too heavy.** | **Verdict card first**; report optional; user's language. |

## v2.1 — portability pass

| Leak | Fix |
| --- | --- |
| `references/calibration.md` held one project's predictions | Blank template plus a fictional example; project rows live in the project's docs |
| Examples named a specific repo count, feature count, and file path | Genericised |

Added a **Portability** section; verified no absolute paths, project names, scripts,
or tool-specific commands.

## v2.0 — first self-review

| # | Finding against v1 | Change in v2 |
| --- | --- | --- |
| 1 | **It broke its own evidence rule.** A trial called a ~5% effect "fatal" from ten samples. | `n < 30` can never produce "fatal"; `n` and uncertainty required. |
| 2 | **One total hid must-pass gates.** | Gates override bands. |
| 3 | **Absent and negative evidence were conflated.** | Five evidence states. |
| 4 | **Lenses overlapped and double-penalised.** | Collision rules (L2 vs L8, L6 vs L7). |
| 5 | **Equal weights misled.** | Stake profiles with weights (later removed in v3). |
| 6 | **No decision ownership.** | **Decide** mode and decision records. |
| 7 | **Objections had no budget.** | Test, cost, deadline ≤ 2 weeks. |
| 8 | **Only the idea was steelmanned.** | Both sides steelmanned. |
| 9 | **No pre-mortem.** | Pre-mortem step. |
| 10 | **No base rate.** | Base-rate comparison. |
| 11 | **No external verification.** | Numbers must be reproducible; unverified caps at 1. |
| 12 | **Recursion was undefined.** | One self-challenge, one changelog, stop. |

## v1.0 — initial install

Twelve lenses, three modes, 0–3 scoring out of 36, five auto-fails, template.
