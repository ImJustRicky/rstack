---
name: patch-check
description: Run an applicability-first defensive security review of an app, API, or repository. Use when preparing for launch, reviewing AI-assisted building, auditing authentication or data access, or checking whether known attack classes actually apply and what evidence-backed fixes and regression tests are needed.
---

# Patch Check

## Set the boundary

- Review only systems the user owns or is authorized to assess. Prefer code, configuration, dependency manifests, migrations, tests, and a local or staging environment.

- Use non-destructive verification. Do not attack production, brute force accounts, exhaust rate limits, poison caches, smuggle requests, read other people's data, or provide exploit payloads.

- Treat a list of famous attacks as questions, not findings. A technology or pattern must be present and reachable before its attack class can matter.

## Map what is actually there

- Inventory the app code, frameworks, dependencies, identity provider, database, storage, proxy or CDN, hosting platform, background jobs, webhooks, uploads, realtime connections, and third-party integrations.

- Trace trust boundaries and sensitive flows. Include sign-up, sign-in, account linking, password reset, multifactor authentication, sessions, authorization, payments, admin actions, file handling, and outbound requests.

- Assign each control to its real owner. Separate app code from a library, identity provider, database, proxy or CDN, and hosting platform so the report does not tell the user to patch a layer they do not control.

- Record versions and configuration when they decide applicability. A patched platform component is different from an unpatched self-hosted one, and a safe library can still be configured unsafely.

## Check the high-impact basics first

- Verify authentication and authorization on every sensitive server path. Look especially for broken object-level authorization, often called IDOR, tenant crossover, mass assignment, and client-only permission checks.

- Check injection boundaries for SQL, commands, paths, templates, headers, and queries built from untrusted input. Prefer parameterized APIs, fixed commands, canonical path checks, and narrow allowlists.

- Check output encoding and browser boundaries for cross-site scripting, unsafe HTML, dangerous URLs, cross-site request forgery, permissive CORS, and cookie flags.

- Check server-side requests for SSRF. Validate scheme, host, port, redirects, DNS resolution, and private or metadata destinations at the point of connection.

- Search for committed secrets and secrets exposed to clients, logs, errors, analytics, or source maps. Report locations without repeating secret values, and recommend rotation when exposure is real.

- Review uploads for type and size limits, generated storage names, malware and archive risks, private delivery, content disposition, and authorization on download.

- Review dependencies and build inputs for known vulnerable versions, abandoned security libraries, unpinned actions, install scripts, and lockfile drift. Confirm reachability before ranking a dependency alert as an app vulnerability.

- Review sessions and recovery for secure cookie settings, rotation after sign-in and privilege change, expiration, revocation, password reset lifetime, and account enumeration.

- Review abuse controls for authentication, recovery, invitations, expensive endpoints, exports, and background work. Count batched or aliased operations by work performed, not merely by HTTP requests.

- Check data protection in the database and storage layer. Include row-level security, grants, service-role use, backups, encryption, retention, and logs that may contain tokens or personal data.

## Check specialized attack classes only when applicable

- Read [the attack-class reference](references/attack-classes.md) after the inventory. Use it for HTTP/2 abuse, long-identifier authentication truncation, SAML, nOAuth, GraphQL aliases, multifactor replay, ReDoS, JWT confusion, request smuggling, cache poisoning, proxy identity, database views, randomness, timing, padding oracles, prototype pollution, template injection, XXE, WebSocket hijacking, and Unicode identity collisions.

- Mark a class not applicable when the required technology or pattern is absent. Name the evidence for that conclusion instead of silently skipping it.

- Mark a class unverified when the deciding configuration lives outside the repository or the available evidence cannot settle it. Say exactly which setting, version, log, or provider answer would settle it.

- Do not inflate infrastructure possibilities into code findings. For managed hosting or CDN controls, verify the provider version or setting when possible and otherwise keep the item unverified.

## Prove and rank findings

- Give every finding a status of confirmed, likely, not applicable, or unverified. Confirmed requires direct code, configuration, test, or safe runtime evidence.

- Cite the file and line, migration, manifest entry, or configuration key behind each finding. Explain the reachable path, required attacker position, affected data or action, and why existing controls do or do not stop it.

- Rank by realistic impact and exploitability in this system. A reachable authorization flaw usually outranks an exotic attack whose preconditions are absent.

- Separate vulnerabilities from hardening opportunities and defense-in-depth suggestions. Do not use severity language that the evidence cannot support.

- Avoid exploit payloads in the report. Describe the unsafe condition and a safe regression test with synthetic local data.

## Fix and lock it in

- Propose the smallest durable fix at the owning layer. Prefer maintained libraries, platform controls, parameterized APIs, explicit allowlists, and removal of dangerous features over custom security code.

- When the user asks for changes, implement confirmed fixes within the authorized scope and preserve unrelated behavior. Rotate exposed secrets through the proper provider flow rather than merely deleting them from the current file.

- Add or specify regression tests for authorization boundaries, rejected malformed input, expired or replayed credentials, safe redirects, upload rules, rate-limit accounting, and the specific confirmed findings.

- Test negative cases with synthetic accounts and local or staging data. Keep tests deterministic and non-destructive, and do not turn the test suite into an attack tool.

- Re-run relevant tests, dependency checks, and configuration validation after changes. State what passed, what remains unverified, and which provider-side settings still need confirmation.

## Report clearly

- Lead with the scope, architecture, and highest-risk confirmed findings. Then list likely issues, unverified provider questions, and attack classes ruled not applicable.

- For each actionable item, include status, evidence, impact, owning layer, fix, and regression test. Keep secret values and personal data out of the report.

- End with a short launch judgment that distinguishes blockers from follow-up hardening. Never claim an app is secure merely because a checklist produced no findings.
