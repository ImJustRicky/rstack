---
name: motion-director
description: Direct agent-made motion graphics, product videos, social edits, animated explainers, and UI demos so they feel intentionally made rather than generically AI-generated. Use when planning, animating, editing, or reviewing time-based work, a storyboard or animatic, product capture, motion typography, sound design, or a video export. For interactive interface polish, use unslop-ui instead.
---

# Motion Director

This skill directs work that unfolds over time. `unslop-ui` owns the interactive screen itself; use it first when the interface being filmed is not ready, then come back here for the cut.

Read [Motion craft](references/motion-craft.md) for timing ranges, easing choices, capture, sound, and delivery detail before animating or doing a final review.

## 1. Get human direction before generating anything

- Write down the audience, where they will watch, the length, and the one idea they should remember. If the brief has three ideas, rank them and let one win.
- Collect taste references and say what is being borrowed from each: pacing, framing, type, sound, or restraint. A reference without a reason becomes imitation.
- Draft the script or voiceover, then a storyboard or shot list with one job per shot. Mark what the viewer should look at, what changes, and why the cut happens there.
- List what must be real: product behavior, data, names, prices, logos, results, and claims. List separately what the agent must not invent. Ask about missing facts, assets, or rights instead of filling gaps with plausible fiction.
- Agree on the decisions a human owns, usually the idea, claims, final copy, and anything brand- or money-related. The agent can propose options; it should not quietly settle them.

Do not start polishing animation before this page exists. Motion cannot rescue a video that does not know what it is saying.

## 2. Use real source material

- Prefer actual product recordings, screenshots, data, logos, and footage over redrawn or generated imitations. Fake dashboards, invented charts, and almost-right UI are the fastest tell that nobody was in charge.
- If the real thing cannot be shown yet, say so and use an honest placeholder, diagram, or cropped detail. Do not present a mockup as shipped product.
- Plan capture like a shoot: clean account and data, notifications off, private information removed, cursor or touch path rehearsed, display scaling and resolution chosen for the final crop, and extra handles before and after each action.
- Record at or above delivery resolution when practical, keep important UI inside the safe areas for every planned aspect ratio, and expect retakes. A clean retake is cheaper than masking a messy take.
- OBS is one good capture tool. The community `royshil/obs-mcp` server is optional and only worth using when it is already configured and the user has authorized agent control. OBS WebSocket access is remote control of a recorder: keep its password out of prompts, files, and commands, bind it locally where possible, and never assume it is installed.

## 3. Build an animatic before the real animation

- Assemble stills, rough capture, temporary type, and scratch voice or music at final length. Judge whether the idea lands before spending effort on easing.
- Check the first two seconds, the turn in the middle, and the ending. Cut shots that repeat a point the viewer already got.
- Lock timing to speech, action, and reading time, not to a template's scene length. Leave holds where something needs to be read or felt.
- Get the rough cut approved, or at least reviewed against the brief, before detailed animation and sound.

## 4. Animate with intent

- Stage one focal point per moment. Size, contrast, position, and movement should agree on where the eye goes; everything moving at once means nothing is important.
- Choose timing and spacing for the action. Fast in, settle, hold is different from a slow drift, and both are different from a hard cut. Uniform easing on every element reads as a preset.
- Use contrast in speed, scale, and direction, and keep transforms disciplined: know each element's anchor, avoid accidental drift, and do not stretch type or UI to fit a move.
- Add anticipation, follow-through, overlap, arcs, secondary motion, and stagger only where the material justifies them. A card can settle; a spreadsheet probably should not bounce.
- Treat cuts and camera moves as punctuation. A zoom must reveal, emphasize, or reorient. Random push-ins and constant floating are decoration pretending to be direction.
- Keep typography readable at delivery size: few words per beat, enough hold time to read twice, strong contrast, and no important text under platform controls.
- Pick frame rate and motion blur for the medium and keep them consistent. Check that fast moves do not strobe and that screen capture is not smeared into illegibility.

Starting ranges and when to break them are in [Motion craft](references/motion-craft.md). They are places to begin listening, not rules to obey.

## 5. Design the sound

- Prefer properly licensed real sound effects and music over synthesized imitations when a library is available. Real recordings carry detail that a generated whoosh usually does not.
- Align transients to the visual event they belong to, layer sparingly, and use silence before an important beat. Not every movement earns a sound.
- Duck music under voice, keep effects below speech, and check loudness on a phone speaker as well as headphones. Captions are part of the design, not an afterthought, because much social video plays muted.
- Keep a licensing record: source, track or effect, license or subscription, date, and where it was used. Epidemic Sound's MCP is optional; searching and previewing may be free, but downloading and using material requires an appropriate paid subscription. Never assume rights, and do not push a purchase to finish a cut.

## 6. Review like a director

Watch the whole piece three ways before calling it done:

1. Full speed with sound, at delivery size. Does the one idea land, and where does attention drop?
2. Muted, with captions. Does it still make sense, and is the type readable?
3. Frame by frame around cuts and fast moves. Look for pops, misaligned anchors, blurry capture, caption collisions, and audio hits landing a frame late.

Then run the anti-slop pass. Remove or justify constant floating, uniform easing, everything moving at once, fake dashboards, random zooms, excessive whooshes, template scene lengths, and any motion without a narrative purpose. If a shot cannot say what it is for, cut it.

## 7. Deliver deliberately

- Export each planned aspect ratio as its own composition or checked crop, with safe zones, captions, and legibility verified on a phone-sized view.
- Check audio sync and loudness in the exported file, not only in the editor. For loops, verify the seam frame and audio tail.
- Choose a poster frame or thumbnail that reads small and does not promise something the video does not show.
- Avoid rapid flashing, and provide a reduced-motion or still alternative where the surface supports one and the content matters without animation.
- Name files by project, ratio, length, and version, and hand over the licensing record with the exports.

Report what was real, what was placeholder, which rights were verified, and what still needs a human decision. A finished render with invented product behavior is not finished.
