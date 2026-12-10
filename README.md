<p align="center">
  <img src="assets/hero.svg" alt="rstack — personal agent skills. Evidence over theater. Five stacked skill modules: unslop-ui for interfaces, patch-check for security, launch-check for public launch, motion-director for video, and make-it-a-check for guardrails." width="100%">
</p>

<p align="center">
  <strong>v0.4.0</strong> &nbsp;·&nbsp; 5 skills &nbsp;·&nbsp; Claude Code + Codex &nbsp;·&nbsp; plain files, no daemon, no build step
</p>

<p align="center">
  <a href="#skills">Skills</a> · <a href="#install">Install</a> · <a href="#how-it-works">How it works</a> · <a href="#principles">Principles</a> · <a href="#develop">Develop</a>
</p>

---

**rstack** is Ricky's personal stack of agent skills: small, reusable workflows for building better software with coding agents — without handing every agent a giant prompt, and without pretending a checklist is judgment.

A skill earns a folder here only when the workflow is useful more than once, has clear triggers, and can be checked against real work. Each one says what to inspect, how to verify, and what remains uncertain.

## Skills

| Skill | Use it when | What you get |
|---|---|---|
| [`unslop-ui`](unslop-ui/SKILL.md) | A screen feels generic, flat, cramped, or unfinished | Four passes — usability, focus, character, motion — with choice architecture, forgiving input, honest progress, accessibility, and restraint. At most one semantically grounded visual idea, and only when the moment earns it |
| [`patch-check`](patch-check/SKILL.md) | You're preparing for launch, or an agent built a lot of your app | An applicability-first defensive security review: what is actually there, which layer owns each control, evidence-backed findings, fixes, and regression tests |
| [`launch-check`](launch-check/SKILL.md) | A site or app is about to meet real users | Legal pages checked against actual data practices, trackers and consent, reviews, claims and asset rights, and accessibility tested by keyboard and screen reader — never a compliance guarantee |
| [`motion-director`](motion-director/SKILL.md) | You're making a product video, social edit, or UI demo | Human creative direction first, real capture over fake UI, an animatic before polish, licensed sound, and delivery QA |
| [`make-it-a-check`](make-it-a-check/SKILL.md) | The same agent mistake keeps recurring, or your instruction files keep growing | Each rule routed to its cheapest durable home — interface design, linter, test, hook, permission, CI, skill, short pointer, or deletion |

There is no router skill. With five well-described skills, normal skill selection is simpler and more honest. Routing gets added only when the stack is large enough that choosing becomes a real problem.

## Install

Preview what setup would do, then install:

```sh
bash setup.sh --dry-run
bash setup.sh
```

That symlinks every skill into both `~/.claude/skills` (Claude Code) and `~/.agents/skills` (Codex and other agents that read that directory), so this repository stays the source of truth and edits are available immediately.

| Option | What it does |
|---|---|
| `bash setup.sh --claude` | Install for Claude Code only |
| `bash setup.sh --agents` | Install to `~/.agents/skills` only |
| `bash setup.sh --copy` | Copy instead of symlink (copies won't update automatically) |
| `bash setup.sh --help` | Show usage |

Setup refuses to overwrite an unrelated existing skill folder or file. If something with the same name is already there, it stops and tells you instead of clobbering it.

## How it works

Ask naturally, or name the skill when you want that exact workflow:

```text
Use unslop-ui on this invite modal.
Use patch-check before launch and separate confirmed findings from provider questions.
Use launch-check before this site goes public; separate blockers from lawyer questions.
Use motion-director for this launch video; start with the brief and an animatic.
Use make-it-a-check on this session; I keep correcting the same import mistake.
```

Agents load a skill only when its description matches the task. Long conditional detail lives in that skill's `references/` folder, so the main instructions stay readable and the context cost stays low.

### How a skill earns its folder

<p align="center">
  <img src="assets/lifecycle.svg" alt="Four steps: notice a workflow repeating in real work, write the smallest skill with clear checks, test it on a real or synthetic task, then keep or cut it based on whether it improves the result." width="100%">
</p>

No fake specialist army, and no claim that a skill guarantees good design, secure software, legal compliance, or a good video. The stack grows from use, and shrinks the same way.

## Principles

- **Evidence over theater.** Inspect the real screen, code, session, or footage first. A famous checklist is a list of questions, not findings.
- **The smallest durable layer wins.** Prose guides; types, linters, tests, hooks, permissions, and CI enforce. Don't write another paragraph where a check belongs — and don't build a brittle check where judgment belongs.
- **Restraint is a feature.** One memorable detail beats five competing effects. A growing instruction file is a symptom.
- **Honest uncertainty.** Confirmed, likely, not applicable, and unverified are different words. Skills here use them on purpose.
- **Original writing.** Public examples can prompt research. They don't get copied.

## Repository shape

```text
rstack/
├── unslop-ui/          # interface polish
├── patch-check/        # defensive security review  (+ references/)
├── launch-check/       # pre-launch audit: policies, claims, accessibility
├── motion-director/    # directed time: video & motion  (+ references/)
├── make-it-a-check/    # rules → deterministic guardrails
├── assets/             # README visuals (hand-made SVG, no external assets)
├── docs/               # how to add a skill
├── scripts/            # validate_skills.py
├── setup.sh            # safe symlink/copy installer
├── AGENTS.md           # shared working rules (CLAUDE.md points here)
├── ARCHITECTURE.md     # why the repo looks like this
└── VERSION · CHANGELOG.md
```

## Develop

Validate every skill — frontmatter, naming, descriptions, and local links:

```sh
python3 scripts/validate_skills.py
```

Read [Adding skills](docs/adding-skills.md) before creating another folder. [ARCHITECTURE.md](ARCHITECTURE.md) explains the repository shape, [AGENTS.md](AGENTS.md) holds the working rules, and [CHANGELOG.md](CHANGELOG.md) records what changed and why.

## Provenance

The repository shape was structurally inspired by public personal skill stacks, including garrytan/gstack: skills at the root, shared agent instructions, setup, validation, architecture, version, and changelog. The writing, workflows, branding, and scope here are original to rstack.

`unslop-ui` was generalized from public UI-polish and creative-direction examples and established UX principles, with the popular shortcuts corrected where they overclaim and no creator examples used as templates. `patch-check` was prompted by a public list of attack classes, then rebuilt as an evidence-based defensive review. `motion-director` was prompted by a public discussion of human direction, motion principles, and real source material, then written as an original workflow. `make-it-a-check` was prompted by public discussion of agent hooks and instruction files, then rebuilt as an evidence-based routing workflow without relying on any creator's numbers or tool. `launch-check` was prompted by public discussion of what AI-built business sites skip before launch, then rebuilt as an evidence-based audit that separates findings from lawyer questions. No skill reproduces a creator's gated, bio-linked, or DM-distributed skill or guide, and none was accessed for this repository.

## License

No license has been chosen yet.
