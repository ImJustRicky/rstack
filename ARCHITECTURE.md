# Architecture

rstack is a plain-file repository. Skills are the product, and the surrounding files exist only to install, validate, and maintain them.

## Shape

- Root folders containing `SKILL.md` are portable skills.
- A skill may contain `references/` for detail that should load only when needed, `scripts/` for deterministic helpers, and `assets/` for files used in output.
- `setup.sh` discovers root skills and links or copies them into supported agent skill directories.
- `scripts/validate_skills.py` checks frontmatter, naming, descriptions, and local Markdown links.
- `AGENTS.md` is the shared repository contract. `CLAUDE.md` points to it instead of duplicating rules.
- `VERSION` and `CHANGELOG.md` describe the stack as a whole. Individual skills do not need version theater until compatibility becomes a real concern.

## Choices

- No daemon, database, package manager, or build step. Markdown and small standard-library scripts are enough.
- No router while skill descriptions can do the selection clearly.
- Symlink installation by default so the repository remains the source of truth.
- Refuse collisions instead of overwriting another skill with the same name.
- Keep provider-specific adaptations outside portable skill folders when they would make the workflow less reusable.

## Growth rule

Add structure only after a repeated problem proves it is needed. A new skill does not automatically justify a framework, and a long reference does not automatically justify a new specialist.
