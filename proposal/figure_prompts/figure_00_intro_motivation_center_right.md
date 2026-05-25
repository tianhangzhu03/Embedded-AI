# Figure 0: Intro Motivation (Center + Right Only)

## Prompt
Create a publication-quality academic figure for an ACM/ACL-style survey paper on wearable keyword spotting.

Topic: Why false wake-ups become more costly when they activate modern on-device AI assistants rather than lightweight command recognizers.

Canvas: 16:9 landscape, research-paper style, white background, vector-like diagram, restrained grayscale and muted blue palette, with muted red used sparingly for costly escalation. The output should contain only the center and right portions of the full motivation figure. Leave no left-side placeholder, border, or title for external reference images.

Main layout:
Create a two-column mechanism figure with clear geometric structure and minimal decoration.

Center column:
Show a compact escalation pipeline:
- `ambient audio`
- `low-power wake-word detector`
- `accepted wake-up`
- `on-device assistant stack`
- `response / action`

Represent the `low-power wake-word detector` as a small always-on stage.
Represent the `on-device assistant stack` as a larger structured block with 3 to 4 internal modules such as:
- `speech / context`
- `foundation model`
- `multimodal reasoning`
- `output generation`

Make the downstream assistant stack visibly heavier than the trigger stage.
Use straight or orthogonal arrows only.
Show that most audio should stop at the trigger, while a false accept escalates into the heavier downstream stack.

Add one short synthesis label:
- `false wake-up now activates a much heavier stack`

Add one short red annotation near the escalation edge:
- `compute + memory + active-audio cost`

Right column:
Show three compact consequence panels stacked vertically:
- `battery and latency`
- `privacy exposure`
- `accidental activation risk`

These should be simple geometric panels or labeled mini-blocks, not icon-driven callouts.
Avoid pictorial symbols unless absolutely necessary for clarity.
Keep each consequence panel brief and schematic.

Bottom strip:
Add a narrow summary strip with one sentence only:
- `Stronger downstream assistants raise the cost of every false wake-up.`

Visual style:
- Formal paper figure, not a presentation slide
- Strong but restrained panel structure
- Minimal text
- Limited color variation
- No decorative icons
- No glossy gradients
- No cloud graphics
- No oversized arrows
- No placeholder region for the left-side official product images
- The left edge of this generated figure should begin cleanly at the center-column content so it can be composited later with external reference panels
