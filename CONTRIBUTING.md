# Contributing

This repository hosts skills that challenge work. Contributions follow the same
standard they demand of others.

## Adding a skill

1. **One job.** A skill that does two things is two skills. State the job in one
   sentence in the description.
2. **Structure:**

   ```
   skills/<name>/
     SKILL.md              # frontmatter + protocol
     CHANGELOG.md          # what changed and why
     references/           # lenses, scorecard, templates
     assets/               # output templates and a worked example
   ```

3. **Frontmatter:** `name`, `version`, `description`, optional `triggers`.
   `name` must match the folder.
4. **Portability:** no project names, absolute paths, endpoints, prices, or metrics;
   no scripts or network calls; references relative to the skill folder.
5. **Evidence:** every rule that changes a verdict must say what it changes and why.
   Rules that only change wording are noise.
6. **A worked example:** one fictional trial, end to end, in `assets/`.
7. **A changelog entry:** what was wrong before, what changed, what it costs.

## Before opening a pull request

```bash
python3 tools/check_skills.py
```

Then use the skill on a real decision and record the prediction in
`references/calibration.md` before the outcome is known. A skill that has never been
used is a draft.

## Review standard

A reviewer asks:

- Does the skill change a decision, or only decorate one?
- Could a hostile reviewer reproduce its evidence rules from the file alone?
- Does it fail closed — does it say "I cannot decide" when the evidence is missing?
- Does it avoid false precision?
- Would it work unchanged in an unrelated project?

## Style

- Plain English, active voice, short sentences.
- No marketing adjectives. "Best" is a claim; name the measure.
- Tables for structure, prose for reasoning.
- Two pages maximum for the main protocol; details in `references/`.

## License

By contributing you agree that your contribution is licensed under the MIT license
in `LICENSE`.
