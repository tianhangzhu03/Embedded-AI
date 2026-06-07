# Figure 3: Three-Zone Mechanism Version

Use this version when the previous prompts produce rigid box diagrams that look technically correct but visually flat.

## Design Intention
This figure should not simply enumerate three stages. It should tell one visual story:

- **Left:** why false-trigger risk appears in the first place
- **Middle:** where the main local screening and score separation happens
- **Right:** how a surviving candidate is either rejected late or passed forward

The figure should feel closer to a strong conference-paper mechanism diagram than to a taxonomy chart.

## Final Prompt
Create a publication-quality academic mechanism figure for an ACM/ACL-style survey paper. The figure should be visually richer and more coherent than a plain flowchart, while still looking formal and research-grade.

Use a **left-middle-right composition** with three vertically aligned regions:

1. **Left region: pre-detector acoustic control**
2. **Middle region: in-detector score formation and rejection**
3. **Right region: post-detector verification and final gating**

Use a pure white background, medium-weight strokes, semibold titles, and dark readable text. Use a restrained but elegant palette with clear semantic hierarchy:

- muted blue for the accepted / preserved path
- muted red for rejection paths and false-trigger risk
- very light tinted backgrounds for the three regions, each with a distinct but subtle hue
  - left: pale blue-gray
  - middle: pale teal or sage
  - right: pale lavender-gray or warm gray

The figure must look like a clean research mechanism diagram, not a slide, dashboard, or infographic. Avoid visual emptiness, but also avoid clutter.

Make the figure feel structurally substantial, similar to a strong technical presentation figure:

- thicker outer region borders than in the previous versions
- colored header bands at the top of each region
- nested inner panels with clear hierarchy
- balanced whitespace but no empty, weak-looking zones
- stronger typographic hierarchy than a standard flowchart

## Core visual story

The figure should explain that **false-trigger control is distributed across the pipeline**, but it should do so through transformation rather than by simply listing three labels.

Add a short, bold top title inside the figure canvas, centered across the page:

`False-Trigger Control as a Three-Stage Filtering Process`

This title should be visually strong but still publication-like.

### Left region: pre-detector acoustic control

Show why non-target audio is difficult:

- ambient audio
- confusable speech
- noise or interference

Do **not** show this as a plain input text box. Instead, use a compact but visually rich input panel with 2-3 small acoustic cues, such as:

- a noisy waveform or spectrogram patch
- a confusable phrase snippet
- a small dual-mic geometry motif

Inside the left region, show one integrated conditioning block that combines:

- PCEN / normalization
- suppression or beamforming

This region should visually communicate:
"make the signal more stable before scoring"

Use one short annotation only, such as:
`stabilize loudness and interference`

Add a **small downward red reject/attenuate branch** under this region, but keep it secondary.

### Middle region: in-detector score separation

This is the most important region and should be visually richest.

Show wake-word detection not as one box, but as a compact internal pipeline:

- trigger scores
- posterior smoothing
- threshold decision

These should be stacked or tightly grouped inside the middle region, with aligned mini-panels. The score panels should look like small scientific plots, not decorative sketches.

The key visual idea here is **score separation**:

- non-target activity should remain below threshold or be suppressed after smoothing
- target-like activity should survive and become an accepted candidate

This region should contain:

- a dominant **blue accepted path** leaving horizontally to the right
- a clear **red reject path** leaving downward from the threshold stage

If possible, make the middle region visually show that smoothing and thresholding turn messy activity into a clean decision boundary.

This middle region should be the visual center of gravity of the entire figure.

### Right region: post-detector verification

Show that accepted candidates are still not final.

Use a compact verification scene with:

- a short decoded phrase panel
- a centered decision diamond such as `trigger phrase present?`
- a blue `pass to assistant` branch
- a red `reject after verification` branch

This region should look lighter and more selective than the middle region, because it processes only a small subset of events.

The assistant endpoint should be small and visually downstream.

## Arrow discipline

Arrow quality is critical. The figure should look like a research paper diagram with disciplined flow, not an AI-generated infographic.

- Use one clean **horizontal blue backbone** running left to right.
- Use **vertical red rejection arrows** only where rejection happens.
- Avoid extra arrows unless they carry real mechanism.
- Use straight or orthogonal connectors only.
- Use one arrowhead style everywhere.
- Keep arrow thickness semantically consistent:
  - blue main path: medium
  - red rejection path: slightly thinner
- Do not use curved ribbon arrows, tapered streams, floating arrows, or decorative connectors.

Make the arrow grammar feel deliberate and publication-like:

- the blue path should read as one continuous route
- red arrows should feel like controlled exits, not competing flows
- no arrow should appear decorative or ambiguous

## Text density

Use fewer words than the previous versions.

- Region titles: short
- Internal labels: short
- One short bottom or top synthesis phrase only:
  `false-trigger control is distributed across the pipeline`

Do not place long explanatory sentences inside the figure.

## Bottom synthesis strip

Add a compact bottom strip spanning the width of the figure, similar in spirit to a summary band in a strong presentation diagram. This strip should not be oversized. It should visually summarize the three-stage filtering idea with short labels or icons, for example:

- `condition`
- `screen`
- `verify`

You may include a tiny before/after abstraction or a short summary line, but keep it compact and integrated with the overall design.

## What should make this figure better

The final figure should feel better than the current version in four ways:

1. **more narrative**: left creates ambiguity, middle resolves it, right verifies survivors
2. **more hierarchical**: the middle region is clearly the core mechanism
3. **more visually balanced**: regions are differentiated by color, header bands, and internal richness
4. **more substantial**: boxes, headers, and panels do not look thin or weak
5. **more paper-like**: strict arrows, aligned mini-panels, no floating decorative geometry

## Hard constraints

- No giant empty margins
- No flat monochrome box layout
- No oversized banner at the bottom
- No repeated identical white rectangles unless their internal content differs meaningfully
- No artistic blobs, gradients, watercolor noise, or presentation-slide styling
- No cloud/server iconography

The result should resemble a strong conference-paper mechanism figure with clear left-middle-right logic, rich internal structure, restrained but pleasant color, disciplined arrows, and stronger visual weight than a standard flowchart.
