# Catalog

What exists, and what is planned. A skill is only listed as **built** when it has a
`SKILL.md`, a changelog, templates, and has survived at least one real trial.

| Skill | Status | Layer it attacks | Output |
| --- | --- | --- | --- |
| `devils-advocate` | **built** (v5.1) | The plan, its evidence, its economics, its deadline | Verdict, root causes, kill criteria, decision record |
| `question-check` | planned | The question itself — is this the highest-leverage decision? | Upstream decision, why it dominates, what to drop |
| `steelman` | planned | Your own certainty — build the best case for the option you dislike | Strongest case, its evidence, what would change your mind |
| `pre-mortem` | planned | The future — assume failure, work backwards | Three causes, early signals, kill switches |
| `evidence-audit` | planned | The numbers — trace each one to an independent source | Source table, duplicated evidence, confidence |
| `scope-cut` | planned | The surface — delete until only the central claim remains | Cut list, what survives, what it costs |
| `red-team-decision` | planned | A decision already made | Strongest counterargument, cheapest reversal, review trigger |

## Why these, in this order

`devils-advocate` covers the whole decision but cannot go deep on one layer. The
siblings exist because the most common failures are specific:

- the **question** is downstream of the one that matters (`question-check`);
- the **alternative** was never steelmanned (`steelman`);
- the **failure** was never imagined (`pre-mortem`);
- the **number** came from one assumption repeated three times (`evidence-audit`);
- the **scope** grew until the claim disappeared (`scope-cut`);
- the **decision** was made and never attacked (`red-team-decision`).

## Adding a skill

See `CONTRIBUTING.md`. A planned skill stays planned until it has a real trial
recorded in its changelog — not a demo, a trial on a decision that mattered.
