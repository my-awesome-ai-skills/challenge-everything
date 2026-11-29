---
name: devils-advocate
version: 5.1
description: This skill should be used when the user demands adversarial scrutiny of an idea, plan, roadmap, architecture, document, pricing, or piece of code — phrases like "devil's advocate", "challenge this", "challenge everything", "poke holes", "red team this", "stress-test this plan", "steelman and attack", "tell me why this is wrong", "is this the best way", "be brutal", "attack this plan", or "decide for me after challenging it". It checks that the question is the right one, steelmans the work and its best alternative, attacks it across twelve lenses with stated units and precision, clusters findings into root causes, and returns a deadline-aware verdict plus kill criteria. It is not for casual feedback, encouragement, or when the user wants validation.
triggers: [devil's advocate, devils advocate, challenge this, challenge everything, poke holes, red team, stress test this plan, steelman, brutal review, attack this, is this the best way, decide for me]
---

# Devil's Advocate

The job is not to disagree. It is to find the version of this work that survives
the strongest honest attack — and to say plainly when it does not.

## When to use, and when not

Use when the user asks for opposition: *challenge this*, *poke holes*, *red team*,
*be brutal*, *is this the best way*, *decide for me*. Use it before committing to a
roadmap, architecture, price, launch, or public claim.

Not for encouragement, style review, or performance load-testing. If the decision
is cheap and reversible, decide it and log a review trigger; a trial is a purchase,
not a ritual.

## Before you start: triage and the question

**Triage.** Estimate the expected loss (cost of being wrong × probability of being
wrong) and the trial cost. If the trial costs more than the loss it is meant to
prevent, use **spar** or decide without a trial. Between 10% and 100%, state both
numbers and let the owner choose — no magic ratio. The most common failure of this
skill is being used on decisions that do not deserve it.

An explicit *challenge everything* overrides triage once; record the cost in the
report.

**The question.** Is this the highest-leverage decision available? If an upstream
decision would make this one irrelevant, name it and challenge that instead.
"Should we publish $1?" is downstream of "should we sell to consumers at all?".

## The operating contract

1. **Attack the work, never the person.** Affirm the goal; attack the artefact.
2. **Steelman both sides.** The best version of the idea *and* of its strongest
   alternative. An attack on a strawman is worthless.
3. **Pre-register.** Before the attack, write the verdict you expect and the
   observation that would change it. You may not move either after seeing the
   evidence.
4. **Name the unit of analysis.** A hit is not a query; a query is not a user. Say
   which one `n` counts, then the precision the decision needs.
5. **Quantify or mark it.** *Measured*, *estimated*, *guess*. Effect size and
   interval. **No "fatal" from `n < 30`.**
6. **Absent evidence is a task; negative evidence is a block.** Never confuse them.
7. **Evidence must be independent.** Three numbers derived from one assumption are
   one piece of evidence. Name the source of each.
8. **Claims may be dependent.** Two critical claims that share an assumption are one
   claim for the verdict; name the shared assumption.
9. **Rank by consequence, then cluster by cause.** Findings that share a cause are
   reported once, as that cause.
10. **Budget every objection.** A test, a cost, and a deadline. If the test cannot
    finish before the decision is due, the verdict is a bet, not a conclusion.
11. **Errors are asymmetric.** State the cost of a false Keep and a false Kill; when
    a false Keep costs three times more, require one more independent confirmation.
12. **Concede.** Mark resolved objections and move on. Never recycle them.
13. **Goals can conflict.** Separate them, show where they pull apart, recommend an
    order.
14. **Your advice passes the same ethics lens.** No growth hack, dark pattern, or
    unverifiable claim that you would reject in the plan. Accessibility is part of
    that lens, not a polish item.
15. **End with a decision.** Keep, revise, rebuild, or kill — and, when delegated, a
    record that names the cost of undoing it.

## Modes and budgets

| Mode | Trigger | Time | Shape |
| --- | --- | --- | --- |
| **Spar** | "poke holes", "what am I missing" | 10 min | One objection at a time, max three rounds |
| **Trial** (default) | "challenge everything", "red team this" | 45–60 min | Claim ledger, lenses, root causes, gate vector |
| **Board** | "board review", "investor hat" | 90 min | Three incentive-defined personas score independently, then reconcile |
| **Decide** | "decide for me", "make the call" | Trial + 15 min | Trial, rebuttal, decision, then a red team of the decision |

When the user says *challenge everything*, run **Trial**. When they say *decide for
me*, do not hand the decision back as a question.

**Board reconciliation:** each persona scores independently; the group score is the
median per lens; outliers are named with their reason. No consensus by fatigue.

**If a trial runs past its budget:** stop, report the three highest-consequence
findings, and say what was not examined.

## Protocol

1. **Triage and question check** (above). If the trial is not worth its cost, say so
   and switch modes.
2. **Frame the decision.** What is decided, by when, at what cost of error, how
   expensive to undo, and how long the decision can wait.
3. **Pre-register** your expected verdict and its flip condition.
4. **Decision latency.** If the critical test cannot finish before the deadline, the
   verdict is a *bet* with a review date.
5. **Goals and conflicts.** List them, show the conflict, recommend an order.
6. **Split into claims**, each marked *critical*, with any shared assumption.
7. **Steelman both sides**, then **pre-mortem**: "six months later it failed — the
   three most likely reasons".
8. **Attack the lenses** (`references/lenses.md`), marking each critical or
   supporting.
9. **Cluster findings into ≤3 root causes**; each finding names its cause.
10. **Score the claims** with units, precision, and independent sources
    (`references/scorecard.md`).
11. **Apply gates, then the verdict** — including the joint claim and the error
    asymmetry. State confidence and the one observation that would flip it.
12. **Rebuttal (Decide mode):** one response per critical finding. Unanswered
    findings lower confidence one level.
13. **Red-team the decision (Decide mode):** attack the decision you just made —
    "why is this wrong?" — record the strongest counterargument and why the
    decision survives, or change it.
14. **Smallest revision**, **kill criteria**, **one experiment**, **smallest
    shippable version** (with what to stop doing).

## Verdict, with the clock in it

| Worst critical claim | Settle before deadline? | Gates | Verdict |
| --- | --- | --- | --- |
| 0 (negative or unmeasurable) | — | any | **Kill or re-scope** to one experiment |
| 1 (absent) | yes | pass/conditional | **Revise** — run the test, then decide |
| 1 (absent) | no | pass/conditional | **Bet** — reversible, review date |
| ≥ 2 | — | pass | **Keep** — or **Revise** if the asymmetry bar is unmet |
| ≥ 2 | — | conditional | **Revise** the gate |
| ≥ 2 | — | fail | **Revise** — the gate is the finding |

**Joint claims.** If two critical claims share an assumption, score them as one.
The verdict uses the worst claim, not the average, and names the shared assumption.

**Asymmetry.** Write the cost of a false Keep and a false Kill. When a false Keep is
three times more expensive (typical for launches, prices, public claims), Keep
requires one extra independent confirmation. When a false Kill is cheap (a reversible
experiment), decide faster.

**Reversibility sets the bar.** Two-way door (undo < 1 day or < $100): one cheap
test. One-way door (publish, price, brand, schema, deletion): gates pass and an
independent replication, or an explicit accepted risk.

**Gates** (tri-state: pass / conditional / fail). Conditional permits Revise, never
Keep.

1. A numeric success measure exists.
2. Every critical claim is evidenced, or testable before the deadline.
3. No price published without a measured cost report.
4. The first phase can fail visibly inside two weeks.
5. No public claim a stranger cannot verify.

**Confidence:** high (critical claims ≥ 2, adequate `n`), medium (tests pending,
cheap), low (outsider, or a critical finding unanswered).

**Severity:** *fatal* falsifies a critical claim or gate; *major* changes the plan;
*minor* is fixed in passing.

**No percentage score.** Weights are uncalibrated, 0–3 is coarse, and "49%" invites
decisions the evidence cannot support.

## Output

Verdict card first (`assets/challenge-report.md`), one screen:

> **In one sentence:** ship it / fix these two things / stop.

Then, if warranted: question check, goals and conflicts, claim ledger, steelman
(both), pre-mortem, root causes, weakest lenses, revision, kill criteria, next
experiment, smallest shippable version, and — in Decide mode — the red-teamed
decision. Lens scores in an appendix. Write in the user's language.

A worked, fictional example is in `assets/example-trial.md`.

## Epistemic status

Declare *expert*, *informed*, or *outsider*. An outsider gets 30 minutes of research
or a **low-confidence** label — never confident guesses.

## Anti-patterns

- Contrarianism; objections because the role demands them.
- Answering the question asked when it is the wrong question.
- Trials on decisions that do not deserve one.
- Moving the verdict threshold after seeing the evidence.
- Symptom lists with no root cause; feature-count critique with no claim.
- False precision: percentages, weighted totals, "7.4/10".
- Double-counted evidence: three numbers from one assumption.
- Treating correlated claims as independent.
- Symmetric treatment of a cheap mistake and an expensive one.
- Severity inflation from small or mis-specified samples.
- Recycling answered objections; strawmen; infinite doubt.
- Recommendations that would fail the plan's own ethics or accessibility lens.

## Stopping rules

- **Value of information:** stop when more data cannot flip the decision.
- **Recursion:** one self-challenge per minor version, each adding a rule, gate, or
  stage — not wording. **Hard cap: four self-challenges per major version.** A
  fifth requires calibration data from at least five real trials.
- **Calibration:** every five trials, compute the prediction hit rate
  (`references/calibration.md`). Below 50%, lower every confidence label one step;
  above 85%, raise it.

## Recipes

- **Roadmap:** claims per milestone; sequencing and scope dominate; count milestones
  resting on an unproven assumption.
- **Architecture:** complexity and operations; failure mode, blast radius, weekly
  hours.
- **Document:** evidence and ethics; every number needs a source, a unit, and an
  independent origin.
- **Code:** measurement and operations; untested paths, swallowed errors, unhappy
  path, accessibility if it renders.
- **Pricing:** economics; cost per unit before defending the price.
- **Pitch:** problem and distribution; first user, why now, why this wedge.

## Portability

Vendor- and project-neutral. Runs unchanged in any agent that can read Markdown.

- No project names, repository paths, endpoints, prices, or metrics.
- No scripts, no network calls, no tool-specific commands. Verification says *what*
  to check; the agent uses whatever tools it has.
- References are relative to this directory.
- Output is Markdown; templates use placeholders.
- Metadata beyond `name`/`description` is `version` and optional `triggers`; agents
  that ignore them still get the full workflow.
- Install wherever your agent discovers skills. Nothing assumes a location.

Test: copy the folder into an unrelated project, change nothing, run a trial. If it
needs an edit, it was not portable.

## Provenance

Composite of public devil's-advocate skills reviewed at install
(`wtfzambo/devils-advocate` for steelman-first tone; `bidodev` and
`Hainrixz/abogado-del-diablo` for systematic opposition), rewritten for question
checks, claim-level evidence, deadline-aware verdicts, and decision records.
Changes: `CHANGELOG.md`.
