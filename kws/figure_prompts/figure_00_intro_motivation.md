# Figure 0: Intro Motivation

## Recommended official references
- `aicore-architecture.png`
- `Apple-Foundation-Models-framework-hero_big.jpg.large_2x.jpg`

## Why these two
- `aicore-architecture.png` is the stronger Google reference because it shows a real on-device stack: API surface, runtime, weights, safety signals, and client-app integration.
- `Apple-Foundation-Models-framework-hero_big.jpg.large_2x.jpg` is the better Apple counterpart because it makes the assistant-era setting concrete and product-facing rather than repeating another abstract Android block diagram.
- Together they communicate the transition from lightweight wake-word products to richer on-device assistant stacks more clearly than pairing both Gemini diagrams.

## Prompt
Create a polished scientific illustration for an ACM/ACL-style survey paper on wearable keyword spotting.

Topic: Why wake-word and keyword spotting becomes a more critical gatekeeping problem once it activates modern on-device AI assistants rather than a small standalone command recognizer.

Canvas: 16:9 landscape, research-paper style, high-resolution vector-like figure, white background, clean geometry, restrained blue/gray palette with muted amber for platform references and muted red for activation cost or deployment risk.

Main layout:
Create a three-column motivation figure with a clear left-to-right narrative.

### Left column: Today’s on-device assistant stack
Use the following two official references as inspiration and redraw their core visual ideas in one unified academic style rather than pasting screenshots:
- `aicore-architecture.png`
- `Apple-Foundation-Models-framework-hero_big.jpg.large_2x.jpg`

Arrange them as two compact stacked or side-by-side mini-panels:
- upper or left mini-panel: Android / Gemini Nano / AI Core style system architecture
- lower or right mini-panel: Apple Foundation Models / Apple Intelligence style product-facing on-device experience

Add one short header:
- `Modern on-device assistants`

The point of this column is to show that the downstream system is now richer and heavier than classic wake-word products.

### Center column: Trigger escalation path
Make this the visual center.

Show a compact mechanism pipeline:
- `ambient audio`
- `low-power wake-word detector`
- `accepted wake-up`
- `on-device assistant stack`
- `response / action`

Represent the assistant stack as clearly heavier than the trigger stage. Use a structured block with 2 to 4 internal modules such as:
- `speech / context`
- `foundation model`
- `multimodal reasoning`
- `output generation`

Visually emphasize that most audio should stop at the trigger, while a false accept escalates into a much more expensive path.

Add one short synthesis label near the center:
- `false wake-up now activates a much heavier stack`

Add one compact red callout near the escalation path:
- `compute + memory + active-audio cost`

### Right column: Why this matters in deployment
Show three compact consequence panels or vertically aligned callouts:
- `battery and latency`
- `privacy exposure`
- `accidental activation risk`

Each should be brief and diagrammatic, not text-heavy. For example:
- a small battery drain motif
- a small microphone/audio window motif
- a small false-trigger or over-activation motif

Do not turn this into a news collage. Keep it as a research motivation summary.

### Bottom strip
Add a compact bottom strip with one sentence only:
- `Stronger downstream assistants raise the cost of every false wake-up.`

## Visual style
- Not a simple flowchart
- Not a slide or poster
- Strong panel structure and disciplined spacing
- Slightly denser than a generic survey figure
- Minimal text inside the figure
- No decorative icons unless they are very small and schematic
- No giant arrows, no cloud graphics, no glossy gradients
- The left official references should be visually harmonized with the center and right panels, not pasted as mismatched screenshots

