# Motion craft

Concrete starting points for [Motion Director](../SKILL.md). Every number here is a place to start and then judge by eye and ear. Material, distance, screen size, and tone move the right answer; a number obeyed against the footage is just another preset.

## Timing and spacing

- Interface-scale moves in a demo, such as a panel arriving or a highlight landing: start around 200 to 400 milliseconds. Shorter feels snappy and mechanical; longer needs a reason, such as distance or ceremony.
- Title or hero entrances: roughly 400 to 800 milliseconds, with the readable state arriving early and the settle finishing after. Viewers should start reading before the move fully ends.
- Staggers: 30 to 80 milliseconds between related items usually reads as one group arriving in order. Past about 120 milliseconds it becomes a list being presented one by one, which is right only when each item matters.
- Holds: give a short line of type enough time to read twice. As a rough floor, one second plus a quarter second per few words, then test on someone who has not seen the script.
- Cuts on action hide edits; cuts on a hold create emphasis. If every scene is the same length, the edit is following a grid instead of the idea.

Break these when the piece asks: comedy often wants faster and harder, luxury and memorial tones want slower, and a genuine product action should take as long as the product takes unless time is clearly compressed.

## Easing by action

- Arriving and settling: strong ease-out, most distance covered early. This is the default for entrances because it gets information on screen fast.
- Leaving: ease-in, and usually faster than the entrance. Exits rarely deserve the same ceremony as arrivals.
- Moving between two on-screen states: ease-in-out, so neither end snaps.
- Mechanical or data-driven motion: linear or near-linear can be honest. A progress bar that eases theatrically is lying about progress.
- Overshoot and bounce: reserve for playful material and small elements. One restrained overshoot can feel alive; the same bounce on every card feels like a template.
- Match easing to weight. Large, heavy-feeling elements accelerate and stop more gradually than a cursor or a badge.

## Staging, transforms, and secondary motion

- One focal point per beat. If type, product, and background all move, slow or stop two of them.
- Contrast does the directing: fast against still, large against small, one direction against the rest. Motion everywhere at the same speed flattens hierarchy.
- Set anchors deliberately. Scale from the edge or corner the story implies, keep baselines stable for type, and check that nothing drifts a pixel or two during a hold.
- Anticipation is a small move against the action before it happens; a few frames is enough for UI-scale work. Follow-through lets attached parts, shadows, or highlights settle slightly after the main element.
- Arcs suit organic subjects, cursors, and hand-held feeling. Straight lines suit diagrams, data, and machinery. Do not arc a spreadsheet.
- Secondary motion should be quieter than the action that caused it. If the shadow is more interesting than the card, the ratio is wrong.
- Camera moves need a verb: reveal, follow, emphasize, compare. A slow push-in with no verb is filler, and digital zooms into screen capture quickly expose resolution.

## Frame rate and motion blur

- 24 or 25 fps feels filmic and makes fast UI moves strobe sooner. 30 fps is a safe social and screen default. 60 fps suits game footage, fast product interaction, and anything where smoothness is the point, at larger file sizes.
- Capture screens at a steady frame rate and avoid mixing rates without checking for judder. Variable-frame-rate recordings may need conversion before editing.
- Motion blur helps generated graphics feel photographed and hurts text legibility. Use little or none on type and UI capture; consider it for fast graphic moves that strobe.
- Shutter-style blur cannot fix bad spacing. Fix the timing first.

## Clean product capture

- Prepare a demo account with realistic, non-private data. Remove real names, emails, tokens, notifications, bookmarks, and desktop clutter from frame.
- Set display scaling so UI text is legible at final size, then record larger than delivery when crops or zooms are planned.
- Rehearse the cursor or touch path. Move with intent, pause briefly before the click that matters, and avoid hunting around the screen. Hide the cursor only when the action still reads without it.
- Record handles: a second or two of stillness before and after each action gives the edit room.
- Capture each action as its own take when possible, and retake stumbles instead of covering them with zooms.
- Note the app version and date. Product UI changes, and a demo should be easy to re-shoot rather than quietly becoming fiction.

## Sound detail

- Put the transient on the frame the event reads, which is often the frame of contact or arrival, not the start of the move. Nudge by ear after aligning by eye.
- Layer at most a body, a detail, and a tail for most effects. More layers usually mean the chosen sound was wrong.
- Silence or a dip before an important hit makes it larger than raising volume does.
- Duck music under voice by ear, commonly several decibels, and let it recover between lines rather than pumping on every word.
- Aim for consistent loudness across a series and check the export on a phone speaker. If the platform publishes a loudness target, use it; otherwise avoid clipping and keep speech clearly on top.
- Whooshes belong to large, fast movement. A whoosh on every card entrance trains the viewer to ignore sound entirely.
- Keep the licensing record beside the project: source, title, creator if given, license or subscription, download date, and project. Preview access is not usage rights.

## Delivery checks

- Ratios: compose 9:16, 1:1, 4:5, and 16:9 deliberately when each is needed. A center crop of a wide demo usually amputates the product.
- Safe zones: keep type and key UI away from platform captions, buttons, and progress bars. Check current platform overlays rather than trusting an old template.
- Captions: accurate, timed to speech, short lines, strong contrast, and not covering the action they describe. Burn them in when the surface rewards it; provide a caption file when supported.
- Legibility: view at actual phone size, in bright light if possible. If UI text cannot be read, crop tighter or show less of the screen.
- Loops: check first and last frames together, including audio tails and caption state.
- Poster frame: one clear subject, readable at thumbnail size, honest about the content.
- Accessibility: no rapid flashing, especially saturated red; do not rely on motion alone to convey the point; offer a still or reduced-motion version where the surface allows.
- Exports: verify resolution, frame rate, codec, audio sync, and file size in the delivered file. Editors lie less often than export presets do.
