---
name: launch-check
description: Run an evidence-based pre-launch audit of a public website or app, checking legal pages against actual data practices, trackers and consent, reviews and claims, asset rights, accessibility, and business details. Use when preparing a site or app for public launch, reviewing an AI-built business site, or checking privacy, terms, cookie, or refund pages before real users arrive.
---

# Launch Check

A public site makes promises whether or not anyone wrote them down: what it collects, what it sells, who endorsed it, and who can use it. This workflow compares those promises with what the product actually does, before real users — or a regulator, platform, or lawyer — do the comparison for you.

It is not legal advice, and it never declares a product "compliant" or "lawsuit-proof." Security of the code itself belongs to a security review; how the interface feels belongs to interface polish. This skill owns the gap between public claims, published policies, and reality.

## Inventory what the product actually does

- Start from evidence, not the marketing copy: code, configuration, forms, database schema, analytics and tag-manager setup, payment provider, email and CRM tools, embedded widgets, fonts, maps, videos, chat, A/B tests, error tracking, and every third-party script that loads.

- List what is collected, field by field: account data, form submissions, uploads, location, device and usage data, cookies and local storage, and anything sent to a third party. Note where each item goes, who processes it, how long it is kept, and how a person can see, correct, export, or delete it.

- List what is sold and on what terms: prices, subscriptions and renewals, trials, shipping, refunds, cancellations, warranties, and who the seller legally is.

- List what is claimed and published: reviews, testimonials, ratings, customer logos, statistics, before-and-after results, certifications, health or earnings claims, images, fonts, icons, music, and copied text.

- Record the audience and jurisdictions the owner actually targets, including children, health, finance, employment, or other regulated contexts. Applicability comes first: a brochure site with a contact form and a subscription app with user accounts do not owe the same pages.

## Check the legal pages against reality

- Privacy policy: every collection point, purpose, third-party processor, cookie or tracker, retention period, and user right in the inventory should be accounted for — and nothing in the policy should describe data the product does not collect or protections it does not have. A policy that contradicts the code is worse than a short honest one.

- Terms: who the business is, what is being sold or provided, payment and renewal terms, acceptable use, account termination, liability language the owner understands, and how changes are announced. Flag terms copied from a different kind of business.

- Refunds, cancellations, and shipping: the published policy must match what the checkout, provider settings, and support process actually do, including how a subscription is cancelled and whether cancelling is as easy as subscribing.

- Cookie and consent handling: know which trackers are essential and which are not, whether non-essential trackers wait for consent where that is required, whether declining is as easy as accepting, and whether the choice is honored on later visits. A banner that loads everything anyway is decoration.

- Forms: each form should ask only for what it needs, say why, and get clear consent for marketing separately from the transaction itself. Pre-checked marketing boxes and consent buried in terms are findings, not growth tactics.

- Business details: legal name, contact route that a human actually monitors, and any registration, license, or address the jurisdiction or platform expects. Check the footer, receipts, emails, and app-store listings agree with each other.

- AI-drafted policies are drafts. Never publish one without the owner reviewing every claim against the inventory, and mark the questions only the owner or a lawyer can answer instead of filling gaps with plausible boilerplate.

## Verify reviews, claims, and rights

- Every review, testimonial, and rating must come from a real customer who said that thing, with a record of where it came from. Never write, generate, buy, or "illustrate" reviews, and never keep placeholder testimonials on a public page. Incentivized or insider reviews need honest disclosure; negative reviews must not be quietly suppressed.

- Every statistic, result, certification, and superlative needs a source the owner can produce. "Trusted by," customer logos, press mentions, and partner badges require actual permission, not a past purchase or a hope.

- Check rights for images, fonts, icons, music, video, and text: license or ownership on file, license terms that cover commercial web use, and attribution where required. AI-generated assets still need a check for lookalike people, brands, and copyrighted characters. An asset with unknown provenance is a finding, not a free asset.

- Check names and marks for obvious collisions with existing businesses in the same market, and flag trademark questions for a lawyer rather than settling them by search engine.

## Test accessibility like a person, not a score

- Automated checkers catch only part of the problem space; a perfect score proves little. Use automation as a first sweep, then do the passes it cannot do.

- Keyboard pass: complete the core journeys — navigate, sign up, buy, contact — with keyboard alone. Focus must be visible, order logical, nothing trapped, and every control reachable and operable.

- Assistive-technology pass: walk the core journeys with a screen reader. Headings, landmarks, labels, alt text, error messages, and status updates must make sense read aloud, not just look right.

- Check contrast, text resizing and reflow, target sizes, motion and autoplay, captions and transcripts for media, and forms whose errors are described in words rather than color alone.

- Never install an accessibility overlay as a substitute for fixing the site, and never claim a conformance level the testing did not actually cover. An accessibility statement, if published, should say what was tested, what is known to fall short, and how to report a barrier.

## Ask jurisdiction questions without playing lawyer

- Identify where the business is, where its users are, and which platforms distribute it. Privacy, consumer, accessibility, email-marketing, tax, and app-store rules differ across those lines, and they change; check current primary sources for the jurisdictions that apply instead of reciting rules from memory.

- Separate what evidence settles from what it cannot. "The analytics script loads before consent" is a finding. Whether a specific law applies to this business at this size, or whether a clause is enforceable, is a lawyer-or-provider question — write it down precisely so the owner can ask it cheaply.

- Do not copy another company's policies, and do not treat a generator, template, or this skill as a substitute for advice when the stakes are real: children, health or financial data, large-scale tracking, or regulated claims.

## Prove and rank findings

- Give every finding a status: confirmed blocker, likely issue, not applicable, or lawyer-or-provider question. Confirmed requires direct evidence — a file and line, a loaded script, a form field, a published claim, a failed keyboard journey.

- Cite the evidence and the gap: what the product does, what the page says or fails to say, and who is affected. Rank by realistic harm and exposure: fake reviews, silent tracking, an unusable checkout, and a refund policy the business will not honor outrank a missing footer detail.

- Name what was ruled not applicable and why, so the owner can see the audit considered it. Keep personal data and secret values out of the report.

## Fix within the authorized scope

- If the user asked only for an audit, stop at findings and questions. If they asked for fixes, implement confirmed fixes within scope and preserve unrelated behavior.

- Prefer removing the problem to papering over it: drop the tracker nobody reads, delete the placeholder testimonials, collect fewer fields, fix the focus order. Shorter true policies beat longer fictional ones.

- Draft policy language only from the verified inventory, mark every owner decision inside the draft, and leave publication to the owner after review.

- Re-run the checks that found the problem: reload and list what actually loads before and after consent, redo the keyboard and screen-reader journeys, and re-read the published pages against the inventory. State what passed and what remains unverified.

## Report clearly

- Lead with the scope, what the product actually does, and the confirmed blockers. Then likely issues, lawyer-or-provider questions, and what was ruled not applicable.

- For each actionable item: status, evidence, who is affected, the fix made or proposed, and how it was or can be verified.

- End with a short launch judgment that separates blockers from follow-up work. Never claim a site is compliant, accessible, or safe from complaints merely because this checklist produced no findings — say what was checked, what was not, and what still needs a human with the right license.
