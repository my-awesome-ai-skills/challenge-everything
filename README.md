# Challenge Everything

Adversarial review skills for AI agents. Each skill attacks a different layer of a
decision — the question, the plan, the evidence, the price — and returns a verdict
you can act on, not a list of concerns.

The first skill is [`devils-advocate`](skills/devils-advocate/SKILL.md): it steelmans
both sides, splits the work into claims, attacks twelve lenses with stated units and
precision, clusters the findings into root causes, and ends with a gate-based
verdict, kill criteria, and a decision record.

## Skills

| Skill | Version | Its job |
| --- | --- | --- |
| [`devils-advocate`](skills/devils-advocate/SKILL.md) | 5.1 | Challenge a plan, roadmap, architecture, price, document, or code change before it ships |

More sibling skills are planned, not built: see [`catalog.md`](catalog.md).

## Install

The skills are plain Markdown with YAML frontmatter. No scripts, no network calls,
no dependencies.

**OpenHands, Claude Code, or any agent that discovers `.agents/skills/`:**

```bash
git clone https://github.com/my-awesome-ai-skills/challenge-everything.git
cp -r challenge-everything/skills/devils-advocate ~/.agents/skills/    # all projects
# or
mkdir -p .agents/skills && cp -r challenge-everything/skills/devils-advocate .agents/skills/
```

**Any other agent:** paste `SKILL.md` into the system prompt, or point the agent at
the skill folder and let it read `SKILL.md`, `references/`, and `assets/`.

**Cursor / other IDE agents:** place the folder wherever that tool loads instruction
files, or add `SKILL.md` to its rules file.

## Use

Say one of these, then describe the work:

- "challenge this plan"
- "red team this architecture"
- "poke holes in this pricing"
- "is this the best way?"
- "decide for me after challenging it"

The output starts with a one-screen verdict card: **ship it / fix these two things /
stop**, the gate that carries the verdict, the one observation that would flip it,
and the next test.

## What makes it different

- **Steelman both sides.** The idea and its strongest alternative, before the attack.
- **Pre-registration.** The expected verdict and its flip condition are written
  before the evidence is examined.
- **Evidence states, not scores.** Strong, partial, absent, negative, unmeasurable —
  and `n` counts a named unit.
- **No fake precision.** No percentages, no weighted totals.
- **Deadline-aware.** If the test cannot finish before the decision is due, the
  verdict is a reversible bet with a review date, not a conclusion.
- **Root causes.** Findings are clustered into at most three causes, not listed as
  twelve symptoms.
- **Kill criteria.** Every trial names the observation that should stop the work.
- **Decision records.** Reversibility, cost to undo, what will not be done, and when
  to revisit.

## Design rules for every skill in this repo

1. **Portable.** Markdown only; relative references; no project names, paths,
   endpoints, or metrics.
2. **Agent-neutral.** Works in any agent that can read a Markdown file.
3. **Versioned.** Each skill carries `version:` and a `CHANGELOG.md`.
4. **Tested in public.** Predictions are logged before outcomes in
   `references/calibration.md`.
5. **Small.** One job per skill; details in `references/`, templates in `assets/`.

## Verify a skill

```bash
python3 tools/check_skills.py
```

The checker asserts: frontmatter present, name matches the folder, version declared,
changelog present, referenced files exist, no absolute paths, and no project-specific
tokens.

## Maintenance

Maintained with AI assistance (OpenHands) on behalf of the owner. Contributions:
see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

MIT — see [`LICENSE`](LICENSE).
