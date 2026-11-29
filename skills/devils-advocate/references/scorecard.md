# Scorecard v5

Score **claims**, not prose. No weights, no percentage, no bands.

## Triage

| Check | Question | Action |
| --- | --- | --- |
| Expected loss | cost of being wrong × probability of being wrong | — |
| Trial cost | mode budget in hours | — |
| Worth it? | trial cost < expected loss | 10–100%: state both, owner chooses; above: spar |

A trial on a cheap reversible decision is a ritual, not diligence.

## Pre-registration

Before attacking, write:

- the verdict you expect;
- the observation that would change it.

Record both in the report. Moving either after the evidence is a failed trial,
whatever the conclusion.

## Evidence states

| State | Meaning | Verdict effect |
| --- | --- | --- |
| **Strong** | Measured, adequate `n`, baseline, reproducible, independent source | 3 |
| **Partial** | Measured, but `n`, baseline, or independence is weak | 2 |
| **Absent** | Never measured; affordable test exists | 1 — a task |
| **Negative** | Measured and contradicts the claim | 0 — a block |
| **Unmeasurable** | No affordable test | 0 — re-scope |

A claim's state is the *worst* of its measurements. Do not average.

## Dependence

| Claim A | Claim B | Shared assumption | Joint? |
| --- | --- | --- | --- |
| | | | yes/no |

Two critical claims that share an assumption are **one** claim for the verdict.
Scoring them separately understates the joint risk.

## Independence

Every number names its origin. Three numbers derived from one assumption are one
measurement. Two reports quoting the same source are not corroboration.

## Unit and precision

Write: **"`n` counts ____"** (queries, users, requests, documents). Then pick the
smallest effect that would change the decision:

| Effect to detect (proportion, 95%) | Approx `n` |
| --- | --- |
| ±20 points | 24 |
| ±10 points | 96 |
| ±5 points | 384 |
| ±3 points | 1,068 |

Double `n` to compare two groups. No **fatal** below `n = 30`.

## Gates — tri-state

| Gate | Pass | Conditional | Fail |
| --- | --- | --- | --- |
| Success measure | numeric, with a unit | exists but vague | absent |
| Critical claims | evidenced | testable before deadline | no test fits |
| Price | none, or ≥ 2× measured cost | cost measured, price pending | price below cost |
| First phase | can fail in ≤ 2 weeks | can fail in ≤ 6 weeks | unfalsifiable |
| Public claim | verifiable by a stranger | verifiable with help | unverifiable |

Conditional permits *Revise*, never *Keep*.

## Verdict and the clock

| Worst critical claim | Settle before deadline? | Gates | Verdict |
| --- | --- | --- | --- |
| 0 | — | any | Kill or re-scope |
| 1 | yes | pass/conditional | Revise — run the test |
| 1 | no | pass/conditional | Bet — reversible, review date |
| ≥ 2 | — | pass | Keep |
| ≥ 2 | — | conditional | Revise the gate |
| ≥ 2 | — | fail | Revise — the gate is the finding |

## Error asymmetry

| Cost of false Keep vs false Kill | Bar for Keep |
| --- | --- |
| Keep ≤ Kill | One adequate test |
| Keep 3× Kill | One extra independent confirmation |
| Keep 10× Kill | Gates pass, replication, and an explicit accepted-risk note |

Default for launches, prices, public claims, and deletions: Keep is the expensive
error.

## Reversibility

| Door | Undo cost | Evidence bar |
| --- | --- | --- |
| Two-way | < 1 day or < $100 | One cheap test; decide fast |
| One-way | brand, price, schema, deletion, public claim | Gates + independent replication, or accepted risk |

## Critical and supporting lenses

Mark per decision; never sum or weight.

| Decision | Critical lenses |
| --- | --- |
| Launch a product | L1, L2, L4, L5, L11 |
| Choose an architecture | L2, L7, L9, L12 |
| Publish a claim or document | L2, L10 |
| Change a price | L1, L4, L11 |
| Refactor critical code | L8, L9, L12 |
| Ship a user interface | L1, L8, L10 (accessibility) |

## Severity

| Severity | Definition |
| --- | --- |
| **Fatal** | Falsifies a critical claim or a gate |
| **Major** | Changes the plan, scope, or sequence |
| **Minor** | Fixed in passing |

## Root causes

Findings are grouped by the cause that, if fixed, removes the most of them. Report
≤3 causes. A list of twelve symptoms is not a critique.

## Lens anchors

| Lens | 1 looks like | 3 looks like |
| --- | --- | --- |
| L1 Problem | "People are frustrated" | Interviews, frequency/week, cost in hours or money |
| L2 Claim evidence | "The cache will save money" | Threshold, `n`, interval, independent source |
| L3 Alternatives | "Competitors don't do X" | Side-by-side on one task; gap quantified |
| L4 Economics | "It's affordable" | Cost per unit, break-even, three scenarios |
| L5 Sequencing | UI first, value later | Riskiest assumption tested inside two weeks |
| L6 Scope | A long feature list, no cuts | Cut list with a reason per item |
| L7 Complexity | Many deployables, one maintainer | Few deployables; weekly hours measured |
| L8 Measurement | One demo case | Adequate `n`, baseline, regression gate |
| L9 Operations | "It's just a cache" | Failure modes, runbook per error, restore test |
| L10 Law/ethics | "We link to sources" | Permission table, privacy test, accessibility, verifiable claim |
| L11 Distribution | "Post it online" | Channel, expected reach, 7-day return |
| L12 Reversibility | "We can change it later" | Undo cost in hours; what survives failure |

## Calibration review

Every five trials, compute the hit rate of logged predictions. Below 50%, lower all
confidence labels one step. Above 85%, raise them. A log that is never reviewed is
decoration.

## Checks before finalising

- Is this the right question, or a downstream one?
- Was the trial worth its cost?
- Was the verdict pre-registered, and did the threshold move?
- Every 3: reproducible from the artefact alone, by a hostile reviewer?
- Every 1: is the test affordable, or is "later" hiding a 0?
- Every 0: negative evidence, or merely absent? Absent is a 1.
- Is the unit named? The interval stated? The source independent?
- Are dependent claims scored jointly?
- Is the error asymmetry stated?
- Do the recommendations pass the plan's own ethics and accessibility lens?
- Does the plan beat the base rate for its class?
- Can the critical test finish before the decision is due? If not, say *bet*.
