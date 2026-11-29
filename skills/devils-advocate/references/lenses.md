# The twelve lenses

For each lens: the question, what to inspect, the failure signal, and the evidence
that settles it. Severity: **fatal** (kills the work), **major** (changes the
plan), **minor** (fix in passing).

## L1 — Problem

**Question:** is this real, frequent, and expensive enough that someone acts?

Inspect: who has the problem today, what they do instead, the frequency, the cost
of the current workaround, and whether the problem is a symptom of a different
one.

Failure signals: the user is the author; frequency is assumed; the cost is
"annoying" rather than money or hours; the problem is phrased as a solution ("we
need a hub").

Evidence to demand: three people who described the problem unprompted; one
number for frequency; one number for the current cost.

## L2 — Claim evidence

**Question:** what observation would falsify the central claim — and has it been
made, at what sample size and with what uncertainty?

Rule: no "fatal" from `n < 30`. Report the point estimate with its interval and the
per-item distribution, not just the aggregate. Absent evidence is a task; negative
evidence is a block.

Inspect: the one sentence the work lives or dies by. Write its negation. Ask what
measurement distinguishes them.

Failure signals: the claim is a slogan ("AI search is wasteful"); the evidence is
a demo that cannot fail; metrics are chosen after the result; numbers without a
denominator.

Evidence to demand: a pre-registered threshold, a sample, and a run.

## L3 — Alternatives

**Question:** what existing thing, or doing nothing, achieves 80% of this?

Inspect: the nearest three products, the manual workaround (a bookmark, a
spreadsheet), and "do nothing". For each, name the 20% that is genuinely missing.

Failure signals: the alternative is dismissed with "they don't have X" without
asking whether anyone pays for X; the work is a rewrite of something that already
works.

Evidence to demand: a side-by-side on the user's actual task, not on features.

## L4 — Economics

**Question:** who pays, how much, and what is the unit cost at that price?

Inspect: cost per query at the endpoint prices actually charged, cost per stored
entry, cost of the free tier, and the break-even hit rate for the cache.

Failure signals: a price chosen for psychology ($1) rather than margin; the free
tier is a proxy for paid endpoints; "it will be cheaper at scale" with no curve;
storage and moderation treated as free.

Evidence to demand: a spreadsheet with three scenarios (pessimistic, base,
optimistic) and the assumption that kills each.

## L5 — Sequencing

**Question:** is the riskiest assumption tested first, or last?

Inspect: list the assumptions the plan depends on; mark which one, if false, makes
the rest pointless; find where it is tested.

Failure signals: UI and billing before the core value is measured; the demo
depends on a manual step that will not scale; a phase that cannot fail.

Evidence to demand: a schedule where the first two weeks contain the assumption
most likely to be wrong.

## L6 — Scope

**Question:** what can be deleted without weakening the central claim?

Inspect: the item list sorted by distance from the central claim. Anything that
would survive unchanged if the product were different is suspect.

Failure signals: a feature list longer than the proof; items that exist because
competitors have them; polish before correctness.

Evidence to demand: a cut list with the sentence "removing this does not weaken
claim C1/C2/C3".

## L7 — Complexity

**Question:** which complexity is unavoidable, which is added, which is merely
moved?

Inspect: number of deployable units, number of languages, number of config
surfaces, and the weekly maintenance cost in hours.

Failure signals: microservices for one builder; a schema per endpoint; an
abstraction with one implementation; "it will scale later" as the reason for
today's split.

Evidence to demand: the number of things that must be running for the demo, and
the number of hours per week to keep them green.

## L8 — Quality

**Question:** what is the metric, baseline, sample, and grader?

Inspect: the eval set, its size, who graded it, inter-rater agreement, and the
regression gate.

Failure signals: no eval; an eval written by the same prompt that writes the
feature; a single happy-path demo; "looks good" as the criterion.

Evidence to demand: a committed report with n, baseline, metric, and a failing
case the system now passes.

## L9 — Operations

**Question:** what breaks at 3 a.m., and who is paged?

Inspect: failure modes per dependency, data loss exposure, secret handling,
rate-limit behaviour, and the runbook.

Failure signals: a single process holding state; no retry or budget; logs without
request ids; a cache with no eviction story.

Evidence to demand: the unhappy-path test and the runbook line for each error the
UI can show.

## L10 — Law and ethics

**Question:** terms of service, privacy, attribution, bias, green claims.

Inspect: what each endpoint permits you to store and republish; whether public
pages republish third-party text; personal data in queries; anonymous-mode
guarantees; environmental claims.

Failure signals: storing full snippets with no licence review; "public by default"
without consent; a carbon number with no method; anonymous mode that stores an id.

Evidence to demand: a per-endpoint retention table and one privacy test that
inspects the database.

## L11 — Distribution

**Question:** how does the first hundred users arrive, and why do they return?

Inspect: the wedge, the channel, the demo, and the retention loop.

Failure signals: "post on Hacker News" as a plan; no landing page; no reason to
come back other than novelty; no measurement of return.

Evidence to demand: the first channel named with a number (e.g., 3 posts × 50
visits), and a 7-day return metric.

## L12 — Reversibility

**Question:** what does being wrong cost, and what does this lock in?

Inspect: sunk work, data model commitments, public claims, and the cost of
reversing each.

Failure signals: a public promise before the evidence; a schema that assumes the
social layer; a brand tied to a claim that may move.

Evidence to demand: the rollback plan and the sentence "if this fails, we keep
X".


## Cross-cutting rules

### Lens collisions

Some lenses look alike. Resolve them this way:

- **L2 vs L8**: L2 scores the *claim's* evidence; L8 scores the *instrument* that
  produces it. A claim can be unmeasured (L2=1) while the eval harness is excellent
  (L8=3).
- **L6 vs L7**: L6 scores what was cut; L7 scores what the remainder costs to
  maintain each week.
- **L4 vs L11**: L4 is unit cost vs price; L11 is cost of acquisition and return.
- **L10 vs L1**: L10 is permission to operate; L1 is demand.

### Objection budget

Every finding must carry a test that costs less than the decision is worth and
finishes within two weeks. A finding with no affordable test is either a guess
(label it) or a 0 (unmeasurable).

### Pre-mortem

Before scoring, write: *"Six months later this failed. The three most likely
reasons are…"*. If the lens pass does not find those reasons, one of the two passes
is wrong. Reconcile before scoring.

### Base rate

Compare the plan to the base rate for its class (solo side project, first product,
open-source launch). A plan that ignores the base rate needs a specific reason it
beats it — usually a smaller scope or an existing audience.

### Decision ownership

Advising and deciding are different jobs. When the user delegates:

- make the call in the imperative;
- name the rejected alternative and why;
- state reversibility and the review trigger;
- write it in `references/decision-record.md`, not in prose.

### Verification

Numbers used in a trial must be reproducible from a command or a source. An
unverified number is capped at score 1, whatever it implies.

### Recursion

One self-challenge per version. Produce findings, the next version, and a
changelog. Stop.
