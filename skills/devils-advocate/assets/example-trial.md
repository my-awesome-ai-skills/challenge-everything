# Worked example (fictional)

A short trial, to show the shape. Nothing here is real.

## Verdict card

**In one sentence:** fix distribution and the pricing gate before building the sync
engine.

- **Decision:** launch "Atlas Notes" ($4/month, local-first notes with optional
  sync) in six weeks.
- **Verdict:** revise. Confidence: medium.
- **Flips if:** 20 interviews show ≥ 30% of users asking for sync unprompted.
- **Next test:** 20 interviews + a landing page, 5 days, $0.

## Triage

- Expected loss: 120 hours × 50% chance of the sync engine slipping = 60 hours.
- Trial cost: 5 days of interviews, ~4 hours of work.
- Worth it: yes — 4 h is far under 20% of 60 h.

## Question check

- Asked: "should we launch at $4/month with sync in six weeks?"
- Upstream: "do buyers want sync at all?" — if not, price and schedule are moot.
- Highest-leverage question: the upstream one. Challenge that.

## Pre-registration

- Expected verdict: revise.
- Would change if: ≥ 30% of 20 interviewees name sync unprompted.

## Framing

- Deadline: 6 weeks (a conference demo).
- Cost of being wrong: ~120 hours and ~$300 of hosting.
- Cost to undo: low — no public price yet, no data migration.
- Reversibility: two-way.
- **Decision latency:** interviews need 5 days; deadline allows 42 → fits.

## Goals and conflicts

| Goal | Wants | Conflicts with | Priority |
| --- | --- | --- | --- |
| Learning | Ship the sync engine | Revenue (needs a buyer), showcase (needs polish) | 1 |
| Revenue | Paying users in 6 weeks | Learning (sync is the hard part) | 2 |
| Showcase | A polished demo | Both (time) | 3 |

The plan tries to serve all three; the six-week budget serves none well.

## Claim ledger

`n` counts: people interviewed (not answers).

| Claim | Critical? | Evidence | Source | n | Test |
| --- | --- | --- | --- | --- | --- |
| People will pay $4 for sync | yes | absent | — | 0 | 20 interviews |
| Sync is the differentiator | yes | absent | — | 0 | Same interviews |
| Local-first matters to buyers | no | partial | 3 forum threads, one author | 3 | Survey |

## Steelman

**For the idea:** notes apps lose trust when sync corrupts data; a local-first
engine with a verifiable conflict log is a credible wedge for technical users.

**For the alternative:** ship without sync, sell a one-time $19 licence, and use the
six weeks for distribution — the same demo, a tenth of the engineering.

## Pre-mortem

1. Sync takes ten weeks, not six, and the demo is a prototype.
2. Users like local-first but do not pay for sync.
3. The launch reaches 50 people because nobody wrote the launch.

## Root causes

| Cause | Findings it explains | Fix |
| --- | --- | --- |
| No evidence of demand | pay, differentiation, pricing | 20 interviews |
| Scope chosen by ambition, not by the clock | sync estimate, demo risk, no distribution time | cut sync from v1 |

## Findings

1. **Pricing is published before cost and demand are known.** $4/month × 0 users is
   $0; hosting per user is unmeasured. *Fatal to the price, not the product.*
2. **Sync is the riskiest item and it is scheduled last.** If it slips, the demo has
   nothing new. *Major.*
3. **Distribution is absent.** No channel, no list, no launch plan. *Major.*

## The smallest revision

1. Cut sync from v1; ship import/export and a conflict-log mock. Cost: 2 days.
2. Run 20 interviews + a landing page before any engine work. Cost: 5 days.
3. Price after the cost model: ≥ 2× measured hosting per user. Cost: 1 day.
4. Write the launch: one channel, one video, one list. Cost: 3 days.

## Kill criteria

| Observation | By | Then |
| --- | --- | --- |
| < 20% of interviewees ask for sync | day 5 | Ship without sync |
| Landing page < 5% email capture | day 7 | Distribution is the problem |
| Sync estimate > 3 weeks | week 2 | Drop sync from v1 permanently |

## Smallest shippable version

**Scope:** import/export, search, one-time $19 licence, launch page.
**Cut:** sync, accounts, teams.
**Stop doing:** the sync spike.
**Binding constraint:** 120 hours of builder time.
**Chance of shipping in 6 weeks:** ~70%, because the remaining work is known and
the demo no longer depends on an unproven engine.

## Error asymmetry

A false Keep costs ~120 hours; a false Kill costs ~2 weeks and a lesson. Keep is the
expensive error, so Keep requires the interviews to pass, not merely the plan to be
plausible.

## Decision record

- **Decision:** ship v1 without sync; validate demand first.
- **Rejected:** sync-first (riskiest item on the critical path).
- **Reversible:** yes — sync can be added without changing the data model.
- **Review:** day 7, after interviews and the landing page.
- **We will not do:** accounts, teams, or a subscription in v1.
