# Figure 2: End-to-End Cascaded Lifecycle Diagram

## Goal
Replace the separate global-pipeline figure and cascaded-pipeline figure with one integrated research figure. The figure should explain both:

1. how streaming audio is filtered through a cascaded always-on KWS pipeline, and
2. how personalization and post-deployment adaptation attach to that same trigger stage over the device lifecycle.

This figure should support both Section 3 and the transition into Sections 4--6.

## Target Section
Primary placement: Section 3, immediately after the opening framing paragraph of `Low-Power Pipelines`.

Secondary role:
- Section 4 can refer back to the rejection and escalation path
- Section 5 can refer back to the personalization branch
- Section 6 can refer back to the adaptation branch

## Visual Type
Dense academic lifecycle diagram in a conference-paper style. This is not a plain flowchart. It should read like a high-information systems figure with one main lifecycle axis and one attached control/evolution layer.

## Prompt
Create a publication-quality scientific illustration for an ACM/ACL-style survey paper on wearable keyword spotting.

Topic: The end-to-end cascaded lifecycle of wearable KWS, combining always-on streaming inference, local rejection, staged escalation, personalization, and post-deployment adaptation in one unified diagram.

Canvas: 16:9 landscape, research-paper style, white background, vector-like drawing, disciplined geometry, restrained blue/teal/gray palette with muted red used only for rejection or escalation risk. Avoid decorative icons, marketing graphics, slide aesthetics, or excessive gradients.

Main layout:
Create a two-layer figure.

### Upper layer: Main streaming dataflow
This is the main left-to-right axis and should occupy the top half to top two-thirds of the figure.

Show the full cascaded streaming path:
- `streaming audio input`
- `front-end DSP / feature extraction`
- optional `lightweight spatial anti-spoof prior`
- `Stage 1: ULP trigger model`
- `posterior smoothing`
- `dynamic threshold`
- branch to either `reject locally` or `escalate`
- optional downstream block: `higher-cost verifier / assistant stack`

Important structure:
- `Stage 1` should be explicitly tied to constrained hardware, with a compact annotation such as `DSP / MCU / low-power core`.
- `posterior smoothing` and `dynamic threshold` should be shown as actual mechanisms, not just boxes.
  - Use a compact score curve or rolling score inset.
  - Show a threshold line and one above-threshold event that escalates.
- The front-end DSP may include a very cheap anti-spoofing prior before Stage 1, such as coarse directional consistency, TDOA-like spatial filtering, or a replay-suppression cue derived from microphone geometry. This should remain lightweight and clearly subordinate to the main trigger model.
- The dominant path should be local rejection.
- The accepted path should be narrower and proceed to a clearly more expensive downstream stage.
- The downstream stage can be a compact grouped block, not a long chain, with labels such as:
  - `verification`
  - `context`
  - `assistant invocation`

Add one short synthesis label near the upper layer:
- `cheap continuous screening, selective escalation`

### Lower layer: Control and evolution
Attach this layer beneath `Stage 1`, not as a separate disconnected figure.

Show two dashed or softly linked lifecycle branches:

1. `user enrollment samples -> personalization -> Stage 1`
2. `deployment audio / feedback -> adaptation -> Stage 1`

These branches should visually indicate that the same trigger model is updated through two different processes:
- personalization at setup time
- adaptation during deployment

Do not make these branches as visually heavy as the main dataflow. They should read as a lower control/evolution plane that modifies the Stage 1 trigger rather than a second pipeline.

### Visual organization
Use subtle horizontal grouping:
- upper region: `streaming inference`
- lower region: `lifecycle updates`

Use braces, header bands, or aligned region titles if helpful, but keep them compact.

The figure should make three relationships obvious:
- most audio is rejected before escalation
- the trigger runs on the strictest hardware budget
- the same trigger is later customized and updated through enrollment and feedback

### Required content
- Streaming input
- Front-end DSP / feature extraction
- Optional lightweight spatial anti-spoof prior before Stage 1
- Stage 1 low-power trigger with hardware annotation
- Posterior smoothing
- Dynamic threshold
- Local rejection path
- Escalation path to a higher-cost downstream stage
- User enrollment samples branch
- Personalization branch into Stage 1
- Deployment audio / feedback branch
- Adaptation branch into Stage 1

### Style constraints
- Formal paper figure, not a slide
- Strong geometry and panel discipline
- Clean vector-like rendering
- Moderate information density
- Minimal free text
- Straight or orthogonal connectors preferred
- No decorative icons unless absolutely essential
- No oversized arrows
- No duplicated explanation blocks

## Notes
- This figure should replace the separate “global pipeline” and “cascade mechanism” figures.
- It should be richer than a plain pipeline, but still readable in a two-column conference paper.
- The lower lifecycle layer is important: it is what lets the same figure support Section 5 and Section 6 instead of only Section 3.
