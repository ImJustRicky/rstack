# Adding a skill

A skill should capture a workflow that has already proved useful or is clearly about to repeat. Start with the work, not a catchy name.

## Before writing

- Name the trigger, the input the agent will actually have, the decisions that matter, and the result that counts as done.
- Check whether an existing skill should be improved instead. Overlapping skills make selection worse.
- Separate durable method from one project's facts, secrets, and temporary tool quirks.
- Research public claims before turning them into instructions. Write the workflow in your own words and keep uncertainty visible.

## Folder

```text
skill-name/
  SKILL.md
  references/   optional detail loaded when needed
  scripts/      optional deterministic helpers
  assets/       optional output assets
```

Use a lowercase hyphenated folder name. The frontmatter `name` must match it exactly.

```markdown
---
name: skill-name
description: Do a specific useful thing. Use when the trigger, surface, or request makes this workflow relevant.
---

# Skill Name
```

The description is the routing surface. Say what the skill does and when to use it, without stuffing it with every nearby keyword.

## Body

- Start with scope and the evidence to inspect.
- Put the workflow in the order an agent should perform it.
- Include decision rules, failure modes, and verification.
- Keep long catalogs and conditional detail in `references/`.
- Add a script only when deterministic code is safer or faster than repeated manual work.
- Avoid fake personas, guaranteed outcomes, and instructions that depend on tools the skill does not name.

## Check it

```sh
python3 scripts/validate_skills.py
bash setup.sh --dry-run
```

Then use the skill on a real or synthetic task. Revise it where the agent guessed, skipped evidence, or produced ceremony instead of the requested result.

Finally, add it to the README, record the change in the changelog, and bump `VERSION` when the stack's user-visible behavior changes.
