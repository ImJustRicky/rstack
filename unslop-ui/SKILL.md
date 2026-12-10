---
name: unslop-ui
description: Polish an app or web interface through four passes covering usability, focus, character, and motion. Use when a screen, modal, component, or flow feels generic, flat, awkward, cramped, lifeless, or unfinished, or when asked to unslop, refine, or add product-design character without hurting usability.
---

# Unslop UI

## Read the surface before changing it

- Identify the one job of the screen, the primary action, the audience, and the feeling the moment should create. Let those choices drive the polish instead of adding decoration at random.

- Inspect the real interface at its actual size whenever code, a screenshot, or a running app is available. Check the existing design system, brand assets, typography, spacing, colors, and component patterns before inventing new ones.

- Preserve working behavior, product language, accessibility, and recognizable brand choices unless the user asks for a redesign. Treat this as a focused quality pass, not permission to replace the product with a fashionable template.

- Name the few things that make the screen feel unfinished. Look for cramped groups, weak hierarchy, tiny targets, flat depth, generic imagery, dead motion, and details that do not support the task.

## Pass one: make it easy to use

- Fix structure before style. Group related content, align shared edges, give sections clear separation, and use the product spacing scale consistently. Use a 4 or 8 pixel rhythm only when the product has no established scale.

- Give containers enough internal padding for the content to breathe. Avoid equal spacing everywhere when different relationships need different distances.

- Make the reading order obvious through size, weight, color, and position. Keep the title concise, keep supporting copy readable, and move legal or secondary detail out of the primary path without hiding anything material.

- Left-align long reading text in left-to-right interfaces and reserve centering for short, deliberately composed copy. Keep body text at a regular weight so emphasis still means something.

- Give large headlines tighter line height than body text and usually more space above a heading than below it. The heading should belong visually to the content it introduces.

- Align mixed-size text on a shared baseline when the pieces form one phrase, price, or measurement. Right-align comparable numbers in tables and use tabular figures when the typeface supports them.

- Follow the platform and product writing style for capitalization. Prefer sentence case for interface labels when no stronger convention exists.

- Make the primary action easy to find and operate. Give touch targets at least 44 by 44 CSS pixels when the platform allows it, leave room between neighboring controls, and make inputs and buttons feel intentionally sized rather than squeezed into leftover space.

- Size button text and padding in proportion to the button. Text buttons usually need more horizontal than vertical padding, and a marketing page can support a more generous primary action than dense app chrome.

- Name buttons for the outcome when a generic label could be ambiguous. Include the amount, object, or destination when that detail helps the user act with confidence.

- Keep destructive actions visually and physically separate from common safe actions. Do not place delete beside save merely because both are buttons.

- Use persistent field labels instead of relying on placeholders that disappear during entry. Keep placeholders for examples or format hints when they add something the label does not.

- Treat many options as a choice-architecture problem, not a mandate to delete capability (Hick's law). Put the likely choices first, group related ones, and use sensible defaults, search, or progressive disclosure so beginners are not sorting through everything, while keeping advanced and expert paths reachable.

- Be forgiving about human formatting and strict about meaning (Postel's robustness principle). Accept harmless variation in spacing, punctuation, case, and clear date or phone formats, normalize it for display and storage, and show what was understood when the interpretation matters. Validate strictly at trust boundaries, and never silently "fix" input into a different person, amount, date, destination, or permission.

- Move irreducible complexity into the system where it is safe to do so (Tesler's law). Derive or autofill from data the product already knows instead of asking again, but keep inferred values visible and correctable, never overwrite a user edit, and do not infer sensitive facts or present a guess as settled.

- Show progress honestly. In a multi-step flow, show the steps actually completed and what remains; real completed work can encourage finishing (the goal-gradient effect) without inventing a head start. Never fake a percentage, and when a wait's duration is unknown, say what is happening with an indeterminate state rather than pretending to measure it.

- Acknowledge input immediately, even when the work behind it takes longer. Treat roughly 400 milliseconds (the Doherty threshold) as a guideline for responsive feedback, not a magic number or a reason to hide slow work. Use optimistic updates only when rollback is safe and understandable, skeletons only when they match the eventual layout, and reserve space so fast and slow responses alike avoid spinner flashes and layout shift.

- Check validation, disabled states, loading states, empty states, errors, and success feedback. Give an empty state a useful next action when one exists, and do not let a polished default state excuse a broken state beside it.

- Remove visual noise that competes with the task. Question extra cards, borders, badges, icons, gradients, shadows, and helper text until each remaining element has a clear job.

## Pass two: create focus and depth

- Use background, elevation, border, shadow, and contrast to show what sits above what. Keep the depth system consistent across the surface.

- For a modal or focused moment, consider a darker backdrop with a gradual fade or soft vignette when it improves separation. Keep the transition smooth and avoid a muddy rectangle behind the content.

- Tune surface color and shadow together at actual size. Layer a tight contact shadow with a softer ambient shadow when one large shadow looks artificial, and keep both subtle enough to explain elevation without looking like dirt.

- Keep corner radii related to the size and nesting of each element. Avoid giving every box, button, image, and badge the same exaggerated radius.

- Build neutrals and color scales around the product hue instead of defaulting every interface to blue-gray. Keep shades recognizably related while allowing small perceptual adjustments when a rigid hue looks wrong.

- On a colored surface, consider a related dark or light tint for text instead of automatic pure black or white. Keep the tint only when contrast remains strong.

- Check text and control contrast against every part of a gradient or image behind them. Move the content or simplify the background when readability depends on luck.

- Tune dark mode separately instead of inverting light mode. Reduce excessive saturation or brightness in brand colors, rebuild elevation with surface lightness and borders, and retest contrast.

- Use color to direct attention and express the brand, not to decorate every element. Reserve the strongest color and contrast for the primary action or the intended focal point.

## Pass three: give it meaning and character

- Ask what human moment the interface represents. Inviting, celebrating, learning, waiting, recovering, and completing something should not all feel like filling out the same enterprise form.

- Add a mascot, illustration, photograph, or expressive detail only when it reinforces that moment. A social action can show companionship or a small group. A serious financial, medical, safety, or admin action usually needs restraint instead.

- Prefer the product's real mascot and approved assets. Do not invent an off-brand character, borrow another company's visual identity, or use generic stock imagery when a precise product detail would work better.

- Compose character art as one focal group with a clear silhouette. Vary scale, overlap, gaze, and pose with intent, and keep faces and important details away from text and controls.

- Let the art affect the layout instead of pasting it into an empty corner. Adjust crop, spacing, background, and content width so the whole surface feels designed together.

- When a surface genuinely needs a memorable visual idea, consider one controlled collision: a form or composition from one visual world rendered through a material or process from another. Name the semantic link to the product or moment first; if the only reason is that it looks interesting, skip it. Let one source dominate and the other act as an accent so the result reads as a decision, not aesthetic soup.

- Build that idea from real, approved, or rights-cleared assets, and treat cultural or historical references with care: understand what is being borrowed, and do not use living traditions, sacred imagery, or another community's identity as surface texture. Test it at actual size, and remove it if the link needs explaining or if it costs usability, accessibility, or performance.

- Stop adding personality when the task becomes harder to understand. Character should make the product memorable, not make the user work around it.

## Pass four: make it feel alive

- Add motion only where it explains change, confirms input, guides attention, or gives a character gentle life. Keep the primary task stable and immediately usable.

- Use short, responsive interaction motion. Start most entrances around 180 to 300 milliseconds and most hover, press, or toggle feedback around 120 to 200 milliseconds, then tune by feel and platform convention.

- For mascots, consider a slow float, occasional blink, slight head movement, or staggered entrance when the asset supports it. Offset repeated characters so they do not move like synchronized copies.

- Keep idle motion subtle enough to ignore while reading or typing. Pause or reduce it when it distracts from an error, a form, or a decision.

- Honor reduced motion settings with a still or gently fading version. Never require animation to understand state or find a control.

- Animate transforms and opacity when possible. Avoid layout shift, blurry text, heavy repainting, and effects that make a simple screen feel slow.

## Verify the result

- Render or screenshot the result at the sizes people will actually use. Check at least one narrow layout and one wide layout when the surface is responsive.

- Test long names, long translations, large text, keyboard focus, touch targets, loading, errors, disabled controls, and empty data. Fix overflow and collisions before calling the design finished.

- Exercise the unglamorous paths too: many choices with the expert path still reachable, harmless input variants beside ambiguous and invalid ones, an autofilled value the user corrects, a partly finished flow, and fast, slow, failed, and unknown-duration waits. Confirm no capability disappeared, no meaning changed silently, no edit was overwritten, progress stayed truthful, and feedback arrived immediately without flashes or shift.

- Compare before and after at the same size. Confirm that the primary action is easier to find, the hierarchy is clearer, the focus is stronger, and any character or motion supports the moment.

- Remove the weakest decorative idea if the screen still feels busy. One memorable detail usually beats five competing effects.

- When code is available, implement the polish and run the relevant checks. When only an image or concept is available, provide precise layout, spacing, color, asset, and motion direction that another agent or designer can build without guessing.

- Explain the finished work through the four passes in plain language. Mention any asset, accessibility, or platform limitation that still needs a decision.


## Alternatives for better results

- Make two restrained variants when the right amount of character is genuinely uncertain. Change one major idea between them so the user is choosing a direction, not sorting through random decoration.

- Prototype motion separately when static screenshots cannot show whether it feels alive or distracting. Judge it while reading and interacting, not only while watching the entrance.

- Reuse a strong existing product screen as the quality bar when one exists. Matching the best part of the product usually creates more trust than importing a new visual language.
