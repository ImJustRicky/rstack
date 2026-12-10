# rstack agent instructions

- Keep the stack lean. Add a skill only for a reusable workflow with a clear trigger and a checkable result.
- Put each portable skill in a root folder whose name matches the `name` in `SKILL.md` frontmatter.
- Keep `SKILL.md` focused on decisions and workflow. Put long conditional detail in `references/` and link it directly.
- Write original instructions. Public examples can prompt research, but do not copy another person's skill text, branding, gated guide, or unsupported claims.
- Prefer evidence over theater. Skills should say what to inspect, how to verify, and what remains uncertain.
- Do not put secrets, personal data, private repository details, or machine-specific credentials in a skill.
- Preserve unrelated work and avoid broad rewrites when a focused edit will do.
- Run `python3 scripts/validate_skills.py` after changing a skill or its local links.
- Test setup changes with `--dry-run` and a temporary `HOME` before touching a real skills directory.
- Update `README.md`, `CHANGELOG.md`, and `VERSION` when a user-visible skill or setup behavior changes.
- Do not choose or imply a license until Ricky decides one.
