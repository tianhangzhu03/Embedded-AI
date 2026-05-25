# Figure 3: False-Trigger Control Across the Wearable KWS Pipeline

## Goal
Show that false-trigger control in wearable KWS is distributed across three control points rather than determined by a single classifier threshold:

1. pre-detector control,
2. in-detector control,
3. post-detector control.

## Target Section
Section 4. Robustness and Rejection

## Visual Type
Mechanism figure with a literature-synthesis layout, using strict research-diagram geometry rather than infographic-style freeform shapes.

## Prompt
Create a polished academic mechanism figure for an ACM/ACL-style survey paper. Use a pure white background, thin strokes, readable dark text, and a restrained research palette: muted blue or teal for the main accepted path, muted red for rejection paths, and pale tinted panel backgrounds in blue-gray, sand, or teal-gray to distinguish regions. The figure should look like a publication-quality vector figure, not a slide, infographic, poster, or product architecture diagram.

The visual language should match a formal research figure, closer to a model-mechanism diagram than to an artistic illustration. Use a clean grid-based composition with aligned panels, consistent spacing, and controlled geometry. The figure should not look visually flat. Use subtle region tinting and panel hierarchy so the three control stages are easy to scan at a glance.

Do not draw a single row of plain boxes. Use a compact mechanism-oriented layout with one central audio path and three attached control points:

1. **Pre-detector control**
2. **In-detector control**
3. **Post-detector control**

The central path should begin with something like `ambient audio / confusable speech / noise` and narrow as it moves right, indicating that most candidates are rejected before full assistant invocation.

Important: do not use watercolor-like blobs, tapered ribbons, soft textured clouds, or freehand curves as the main carrier of meaning. Represent flow using narrow, clean connectors or a restrained band with crisp edges.

### Pre-detector control

Show an acoustic-conditioning mechanism rather than a generic DSP box. Represent one or two of the following:

- PCEN or trainable normalization,
- noise suppression / hotword-aware enhancement,
- optional dual-mic or beamforming conditioning.

Use a small inset such as a spectrogram patch, adaptive compression curve, or two-mic fusion motif. Keep text short. One annotation such as `stabilize loudness and interference` is enough.

### In-detector control

Show the wake-word detector as the main scoring stage. Include:

- trigger scores,
- posterior smoothing,
- thresholding,
- optional multi-channel evidence.

Represent this with a compact score plot or threshold panel, not a plain classifier box. A dominant reject path should leave this stage, while a narrower escalate path continues forward. This should be the visually dominant control point.

### Post-detector control

Show a lightweight verification mechanism applied only to accepted candidates. This can represent contextual decoding, transcript-based confirmation, or a verification-style post-check. Keep it abstract. A small panel with a short decoded phrase and a binary condition such as `trigger phrase present?` is sufficient.

Split the output into:

- `reject after verification`
- `pass to assistant`

### Visual semantics

- Use three softly separated regions or braces labeled `pre-detector`, `in-detector`, and `post-detector`.
- Give each region a very light tinted background or header band so the figure is not visually monochrome.
- Use one clear blue horizontal accepted path from left to right.
- Use red vertical reject arrows only, aligned under the relevant stage.
- Keep the assistant endpoint visually small and downstream.
- Include only one short synthesis phrase in the figure: `false-trigger control is distributed across the pipeline`.
- Use short labels only. Do not add explanatory sentences inside the figure.

### Arrow and layout rules

- Use straight or orthogonal connectors only. Gentle bends are acceptable, but avoid decorative curves.
- Use the same arrowhead shape and stroke style everywhere.
- Keep arrow thickness controlled and semantically consistent:
  - main accepted path: medium stroke,
  - rejection paths: slightly thinner and vertical whenever possible,
  - optional side hints: dashed thin stroke.
- Do not use large ribbon arrows or wide gradient streams.
- Anchor all branches to clear decision points. Arrows should originate and terminate at exact panel boundaries or decision nodes.
- The verification decision should be drawn as a compact, centered decision diamond with clean vertical and horizontal branches.
- Align the three main control regions on a stable horizontal axis so the flow reads left to right without visual drift.
- If a region contains an inset plot, keep the inset rectangular and aligned to the local panel, as in a paper figure rather than a slide.
- Minimize arrow count. Prefer one main horizontal accepted path plus one reject branch per stage rather than multiple competing connectors.
- Avoid labels floating in open space. Place labels close to their arrow or inside local panels.

## Required Content
- Ambient audio / confusable speech / noise as the source
- Pre-detector control with conditioning or suppression
- In-detector control with scores, smoothing, and thresholding
- Post-detector control with verification-style rejection
- Multiple rejection points
- A final minority path to assistant invocation

## Style Constraints
- ACM/ACL paper figure style
- Pure white background
- Clean vector-like drawing
- Thin strokes and consistent typography
- Black or dark gray text
- Muted blue/teal and muted amber/red accents allowed
- No texture, no glossy effects, no decorative icons
- No large cloud/server graphics
- No slide-deck feel
- Suitable for a formal survey or research report
- No organic blobs, no painterly shading, no freeform ribbon arrows
- Prefer geometric panels, braces, orthogonal arrows, and plot-like insets

## Source Support
- Wang et al. 2017, *Trainable Frontend for Robust and Far-Field Keyword Spotting*
- Huang et al. 2019, *Hotword Cleaner: Dual-Microphone Adaptive Noise Cancellation for Robust Hotword Detection*
- Wu et al. 2020, *Multi-Channel Keyword Spotting for Far-Field Devices Using 3D Neural Networks*
- Michaely et al. 2017, *Keyword Spotting for Google Assistant Using Contextual Speech Recognition*
- Sánchez Deutsch et al. 2023, *False Alarm Rate Benchmarking for KWS*

## Notes
- This figure should appear in Section 4 after the discussion of frontends and multi-channel suppression, and before the paragraph on contextual post-trigger rejection.
- The figure must not drift into generic acoustic robustness. It should remain centered on false triggers and rejection points.
- If the image model struggles with complexity, reduce text further and preserve the three control points.
