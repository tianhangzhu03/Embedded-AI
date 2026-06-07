# Figure 3: Compact Final Prompt

Use this version directly with ChatGPT when the longer prompt produces infographic-like results.

## Final Prompt
Create a publication-quality academic mechanism figure for an ACM/ACL-style survey paper. Use a pure white background, thin strokes, dark readable text, and a restrained palette: muted blue or teal for the main accepted path, muted red for rejection, and very light tinted panel backgrounds to distinguish the three stages.

The figure must look like a formal research diagram, not a slide or infographic. Use strict geometry: aligned panels, consistent spacing, orthogonal or straight connectors, uniform arrowheads, and controlled line weights. Do not use organic blobs, watercolor textures, freeform ribbons, thick curved arrows, painterly shading, decorative icons, or dashboard styling.

Do not make the figure visually flat. Use subtle panel tinting or header bands so the three stages are easy to distinguish without relying on too much text.

Show false-trigger control in wearable keyword spotting as three control points along one left-to-right pipeline:

1. pre-detector control  
2. in-detector control  
3. post-detector control

The central flow starts from `ambient audio / confusable speech / noise` and progresses left to right as one clean blue accepted path. Most candidates should be rejected before assistant invocation.

In the **pre-detector** region, show acoustic conditioning rather than a generic DSP box. Include one or two of:
- PCEN or trainable normalization
- noise suppression / hotword-aware enhancement
- dual-mic or beamforming conditioning

Use a small rectangular inset such as a spectrogram patch, compression curve, or two-mic motif. Keep text minimal. One short label like `stabilize loudness and interference` is enough.

In the **in-detector** region, show the main scoring stage. Include:
- trigger scores
- posterior smoothing
- thresholding
- optional multi-channel evidence

Represent this as a compact score panel, not a plain classifier block. This is the main decision point. A dominant red reject branch should leave downward from here, and a single blue accepted path should continue to the right.

In the **post-detector** region, show a lightweight verification step applied only to accepted candidates. Use a small panel with a decoded phrase and a compact decision diamond labeled something like `trigger phrase present?`. Split the output into:
- `reject after verification`
- `pass to assistant`

Use three labeled braces or soft region headers:
- `pre-detector`
- `in-detector`
- `post-detector`

Use short labels only. No explanatory sentences inside the figure, except one short synthesis phrase:
`false-trigger control is distributed across the pipeline`

Important layout rules:
- straight or orthogonal connectors only
- no decorative curves
- all branches must start and end at exact decision points or panel boundaries
- use one main blue horizontal path and red vertical reject arrows
- rejection arrows slightly thinner than the main accepted path
- assistant endpoint small and visually downstream
- inset plots rectangular and aligned to their panels
- minimize arrow count; do not draw extra connectors unless necessary
- keep labels close to arrows and panels, not floating in open space

The final result should resemble a clean research mechanism figure, similar in discipline to a conference paper architecture diagram, not a marketing visual.
