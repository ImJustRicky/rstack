# Specialized attack classes

Use this reference only after inventorying the system. For each class, establish applicability, inspect the owning layer, and prefer a maintained fix plus a safe regression test.

## HTTP/2 Rapid Reset and stream abuse

- Applies when the app or its edge accepts HTTP/2. The fix normally belongs to the CDN, load balancer, reverse proxy, or HTTP server through patched versions and limits on streams, resets, concurrency, and connection work.

- Do not load-test production to prove it. Record the provider or server version and relevant limits, or mark managed infrastructure unverified when those details are unavailable.

## Long identifiers and bcrypt truncation

- Bcrypt inputs have a 72-byte boundary in common implementations. Risk appears when code concatenates a long username or other identifier with a password for an authentication cache key or comparison, because the password portion can be partly or wholly pushed beyond the effective input.

- Do not build authentication cache keys by bcrypt-hashing concatenated credentials. Use the identity provider's patched flow, enforce documented identifier limits, and if a cache key is truly needed, derive it with a suitable keyed hash over unambiguously encoded fields while keeping password verification in the password library.

- Test locally with synthetic long identifiers and different passwords. A normal password hash by itself is not proof of this bug, although password length and pre-hashing choices still need a deliberate policy.

## SAML signature and assertion validation

- Applies only when the app or identity provider accepts SAML. Use a maintained library, keep it patched, and validate the signed assertion rather than trusting unsigned copies or user-selected elements.

- Verify issuer, audience, recipient, destination, conditions and time window, subject confirmation, algorithm policy, and the response correlation value when the flow provides one. Reject duplicate or ambiguous assertions and protect against XML signature wrapping through the library's strict mode.

- Test with synthetic invalid, expired, wrong-audience, and unsigned assertions in a local harness. Do not forge assertions against a live identity provider.

## nOAuth and unverified email linking

- Applies when OAuth or OpenID Connect accounts are matched or linked by email. Some providers or tenants can return an email claim that is not proof the person controls that address.

- Key an external identity by the stable issuer and subject pair, written as `(iss, sub)`. Treat email as profile data unless the provider and claim semantics establish verification, and require an authenticated linking flow or fresh proof of mailbox control before merging accounts.

- Test that the same email from a different issuer or subject does not silently take over an existing account.

## GraphQL aliases, batching, and work limits

- Applies when GraphQL exposes sensitive or expensive operations. Aliases and batched documents can repeat a mutation many times inside one HTTP request.

- Rate-limit by operation and work, cap aliases, batch size, depth, complexity, and response size, and apply account-level limits to authentication and multifactor mutations. Disable or restrict introspection according to the product's exposure, without treating that as authorization.

- Test locally that repeated aliased sensitive mutations count individually and that authorization runs for every field and object.

## Multifactor code replay

- Applies when time-based or delivered codes are accepted. A code can remain mathematically valid for a window even after one successful use.

- Store the accepted time step or a one-way record of the consumed code, reject reuse, limit attempts, expire challenges quickly, and bind the challenge to the account, session, and purpose. Protect recovery codes as single-use secrets.

- Test successful use followed by immediate reuse, expired codes, wrong-purpose codes, and attempt limits with synthetic accounts.

## Regular expression denial of service

- Applies when untrusted text reaches complex regular expressions, especially nested quantifiers or ambiguous alternatives in backtracking engines.

- Prefer parsers and simple linear patterns, cap input length before matching, set execution timeouts where supported, and move unavoidable expensive validation off critical request paths.

- Test boundary lengths and near-miss synthetic strings in a local benchmark without publishing attack strings.

## JWT algorithm and key confusion

- Applies when the app verifies JSON Web Tokens itself or configures a verifier. The token header must not be allowed to choose an unexpected algorithm or key type.

- Allowlist the exact algorithms for each issuer and key, separate symmetric secrets from public keys, validate issuer, audience, expiration, not-before, token type, and key identifier against trusted metadata, and reject unsigned tokens unless a narrow internal format truly requires them.

- Test wrong algorithm, wrong key, wrong issuer or audience, expired token, and unknown key identifier with locally generated tokens.

## HTTP request smuggling

- Applies when a proxy, CDN, load balancer, and origin can disagree about request boundaries, including some HTTP/2 to HTTP/1.1 translation paths.

- The durable fix is patched and consistently configured infrastructure that rejects ambiguous content length and transfer encoding, normalizes headers, and preferably avoids unsafe protocol downgrade. App code should not try to repair malformed framing.

- Do not send smuggling probes to production. Record component versions and provider settings, or mark the managed path unverified.

## Cache poisoning and cache deception

- Applies when shared caches store dynamic responses. Risk grows when the cache key omits a header, cookie, host, language, or other input that changes the response.

- Cache only intentionally public responses, define the key from every response-varying input, validate host and forwarded headers at the edge, and use private or no-store directives for authenticated and personalized content.

- Test in staging that personalized responses are not shared and that untrusted headers cannot select another user's cached page.

## Spoofed client IP and proxy trust

- Applies when rate limits, audit logs, or access rules use forwarded IP headers. A client can supply those headers unless a trusted proxy overwrites or appends them correctly.

- Trust only known proxy hops or networks, configure the framework's proxy setting exactly, strip inbound forwarding headers at the edge when appropriate, and prefer provider-supplied client identity fields with documented semantics.

- Test through a local proxy chain that a direct client cannot choose the address used for security decisions.

## Supabase and Postgres views around row-level security

- Applies when Postgres views expose tables protected by row-level security. A traditional view can run with the view owner's rights and unintentionally bypass the caller's policies.

- On supported Postgres versions, use `security_invoker = true` for views that should honor the caller, then verify grants, underlying policies, functions, and service-role paths separately. For older or special cases, restrict grants and design the view or function boundary explicitly.

- Test with synthetic users from different tenants through the same API role used by the app. Checking only as the database owner proves very little.

## Predictable randomness

- Applies to session identifiers, reset and invitation tokens, API keys, nonces, recovery codes, and unguessable file names. General-purpose random functions such as JavaScript `Math.random()` are not a security source.

- Use the platform cryptographically secure random generator with enough entropy, store only hashes of bearer tokens when practical, expire them, and bind them to purpose and account.

- Test token length, uniqueness behavior, expiration, revocation, and wrong-purpose use without trying to predict live tokens.

## Timing leaks

- Applies when code compares secrets, signatures, recovery codes, or token hashes, or when account lookup paths reveal useful differences.

- Use the platform timing-safe comparison for equal-length byte strings or hashes, and use the password library's verifier for passwords. Keep authentication errors and work reasonably uniform without creating a denial-of-service problem.

- Do not claim a practical timing vulnerability from a single ordinary string comparison without reachability and measurement context. Still replace secret comparisons with the safe primitive.

## Padding oracles and unauthenticated encryption

- Applies when the app decrypts attacker-controlled ciphertext, especially legacy CBC cookies or tokens, and reveals padding or validity differences.

- Prefer authenticated encryption such as a maintained AEAD construction, verify authenticity before using plaintext, use unique nonces, bind context as associated data when useful, and return uniform failures.

- Test modified synthetic ciphertext, wrong context, and old key versions. Do not build an oracle client or include decryption payloads.

## Prototype pollution

- Applies mainly to JavaScript deep merges, path setters, query parsers, and configuration overlays that accept untrusted keys.

- Use maintained safe merge functions, schema-based allowlists, maps or null-prototype objects where appropriate, and reject dangerous path segments at every nesting level. Remember that pollution impact depends on later code and does not automatically mean remote code execution.

- Test nested synthetic objects and confirm that unrelated objects and application defaults remain unchanged.

## Server-side template injection

- Applies when untrusted input becomes template source, an expression, a template name, or code evaluated by a rendering engine.

- Keep templates fixed in code, pass user content only as escaped data, sandbox genuinely user-authored templates with a purpose-built restricted language, and avoid exposing objects, filters, or helpers that can reach the filesystem or process.

- Test that template-looking synthetic text renders as data and that allowed templates cannot access application internals.

## XML external entities

- Applies when XML, SVG, office documents, feeds, or identity messages reach a parser that may process document type definitions.

- Disable document type declarations or external entities and network or file resolution in the parser, cap document size and expansion, and use maintained parser defaults rather than filtering strings by hand.

- Test locally with harmless synthetic documents that attempt external resolution to a controlled test fixture, and confirm the parser rejects or ignores them.

## WebSocket hijacking and message authorization

- Applies when browsers open WebSocket connections with cookies or ambient credentials. WebSocket handshakes are not protected by the same-origin policy in the way many developers assume.

- Validate the exact allowed origin, authenticate the connection, use a short-lived purpose-bound ticket or anti-CSRF measure when cookies are involved, and authorize subscriptions and sensitive messages on the server.

- Test wrong origin, expired ticket, another tenant's channel, revoked session, and oversized or malformed messages in staging.

## Unicode identity collisions

- Applies when usernames, emails, handles, file names, or tenant slugs must be unique. Different byte sequences can represent the same visible or canonical identity, and case rules vary by language and product policy.

- Define one canonicalization policy, apply Unicode normalization and appropriate case folding before uniqueness checks and lookup, store the canonical key beside the display value, and enforce uniqueness in the database. Handle confusable or mixed-script names as a separate impersonation policy.

- Test composed and decomposed forms, case variants, compatibility characters chosen by the policy, and concurrent registration with synthetic identities.
