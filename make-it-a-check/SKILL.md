---
name: make-it-a-check
description: Audit repeated agent corrections, a coding session, AGENTS.md or CLAUDE.md rules, or repository guardrails and route each rule to the cheapest durable home. Use when the same mistake keeps recurring, instructions keep growing, a correction might belong in a linter, test, hook, permission, or CI instead of prose, or a guardrail needs verifying.
---

# Make It a Check

Prose guides; it does not enforce. When a correction repeats, the durable fix is often a deterministic check, a clearer interface, or deleting a stale rule — not another paragraph an agent may or may not read. But not everything should become a check. This workflow decides, rule by rule, where each one actually belongs.

## Start from evidence, not vibes

- Work from what the user names: the session, diff, failure, correction, or instruction file in question. Read only that session and scope. Session logs are private by default; never copy secrets, credentials, or personal data out of them into rules, scripts, or reports.

- Inventory what already exists before proposing anything: current AGENTS.md, CLAUDE.md, and skills; scripts and Makefiles; formatter, linter, and type-checker config; tests; CI workflows; pre-commit and agent lifecycle hooks; permission and branch-protection settings you can actually see.

- Check whether a guard already exists but is unwired, broken, too slow to run, scoped to the wrong paths, or easy to bypass. Fixing a dead check usually beats adding a second one. Run the existing check against the failure when you can, and say what it did.

- Count honestly. One anecdote is not a universal law. Weigh frequency against severity: a rare mistake that deletes data earns a hard boundary, a frequent cosmetic one earns a formatter, and a one-off misunderstanding may earn nothing.

## Classify each correction

Name what kind of thing each rule is before choosing a home:

- **Stable fact or navigation pointer** — where things live, how to run the app, which service owns what. Short, verifiable, and wrong the moment the repo changes.
- **Repeatable procedure** — a workflow with decisions and a checkable result. That is a skill, not a paragraph.
- **Judgment standard** — taste, trade-offs, review quality. No script can settle it; it belongs in review guidance with examples.
- **Mechanical rule** — formatting, naming, import boundaries, forbidden patterns, required fields. A machine can decide it the same way every time.
- **Hard boundary** — never touch this path, never run this command, never ship without this gate. It needs enforcement, not encouragement.
- **Behavioral bug** — the agent or the code did the wrong thing in a way a test can reproduce.
- **Missing information or tooling** — the correction happened because the right thing was hard to find, slow to verify, or impossible to observe.
- **No-op or stale instruction** — already handled elsewhere, no longer true, or too vague to change behavior. Deletion is a valid outcome.

## Route to the smallest effective layer

Prefer the layer closest to the mistake that can actually hold it:

- **Architecture, API, or type design** when the wrong thing can be made unrepresentable or the right path made obvious. A type that cannot hold the bad state beats ten warnings about it.
- **Formatter or linter** for mechanical style and pattern rules, ideally auto-fixing so nobody argues with it.
- **Unit, integration, or property test** for behavioral bugs and invariants, written against the failure that actually happened.
- **Filesystem or import check** for boundaries between modules, generated files, or paths that must not drift.
- **Pre-commit hook** for fast local checks on what is about to be committed.
- **Agent lifecycle hook** when the harness supports one and the rule is about agent actions themselves, such as blocking a command or running a check after edits. Hook events, names, and configuration differ between harnesses and change over time; check the current official documentation for the harness in use before configuring one, and never copy a hook config from memory.
- **Permission deny or ask rule** for hard boundaries the harness can enforce before the action happens.
- **CI or branch protection** as the shared backstop. Local hooks and permissions enforce only within one machine and one harness; CI is what every contributor and every agent eventually meets. Anything that truly must not merge needs to be checked there too.
- **Skill** for a repeatable procedure with judgment in it.
- **Short AGENTS.md pointer** for stable facts and navigation — a line that says where to look, not an essay that duplicates the destination.
- **Delete** when the rule is stale, duplicated by a check, or never changed behavior.

State the enforcement honestly. Prose guides. Hooks and permissions enforce only inside their harness and only for the actions they can see. CI catches what reaches the repository, late but for everyone. A rule that matters may need a fast local check and the CI backstop; a rule that does not matter needs neither.

## Fix the environment, not just the agent

- Ask why the mistake was easy. Unclear interfaces, missing examples, misleading names, slow feedback, buried logs, and unverifiable output produce the same correction forever, from agents and humans alike.

- Prefer making the right thing easy: a clear entry point, a worked example beside the API, navigation that matches how people search, a fast targeted test command, accessible logs, and a verification artifact — a screenshot, a report, a diff — where seeing the result settles the question.

- Treat a growing instruction file as a symptom. Every rule added to prose is a small tax on every future session; spend it only where judgment or navigation truly needs words.

## Implement one check at a time

When the user asks for fixes, not just an audit:

- Make one focused check at a time, in the layer chosen above, and preserve unrelated behavior and configuration.

- Write the failure message for the person or agent who will hit it: what rule broke, where, and how to fix it. A check that only says no teaches people to bypass it.

- Test the check itself with a passing case and a failing case. A guard that has never been seen to fail is decoration.

- Measure runtime and noise. A slow or chatty check gets disabled, skipped, or routed around; keep local checks fast and move heavy verification to CI.

- Handle exceptions explicitly — an allowlist with reasons, a scoped suppression comment — instead of weakening the rule until it checks nothing.

- Avoid regex theater that matches the example and misses the class, brittle path bans that break on the next refactor, silent failures, and hooks so annoying that agents routinely bypass them. If the bypass is the normal path, the check is wrong.

- Never weaken security, broaden permissions, or disable an existing guard to make a new check pass. Surface the conflict instead.

## Report clearly

- Lead with findings by severity. For each: the evidence (the correction, failure, file, or config behind it), its classification, the chosen layer and why that layer and not prose, and the exact change made or proposed.

- Include verification: the passing and failing cases run, runtime or noise observed, and what remains untested or outside your view, such as provider-side branch protection you could not inspect.

- Name the prose that can now be deleted because a check, interface, or pointer carries it. Shrinking the instruction file is part of the result, not an afterthought.

- Keep uncertainty visible. Say when frequency is guessed, when a harness capability was not confirmed in current docs, or when a rule stayed prose because judgment cannot be mechanized.

- If the user asked only for an audit, stop at proposals. If they asked for fixes, implement within the authorized scope and verify before calling a guardrail real.
