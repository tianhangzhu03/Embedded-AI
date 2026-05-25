# Figure 2: Cascaded Always-On Pipeline for Wearable KWS

## Goal
Show how a cascaded always-on wearable KWS pipeline allocates computation across stages under strict energy constraints. The figure should make three design choices visible: a low-power first-stage trigger runs continuously, thresholding governs escalation, and only a small fraction of buffered audio is passed to a more expensive downstream verifier or decoder.

## Target Section
Section 3. Always-On Low-Power Pipelines

## Visual Type
Technical research figure with explicit cascade stages, thresholding, buffering, and escalation logic.

## Prompt
Create a polished academic research figure for an ACM/ACL-style survey paper. Use a pure white background, thin strokes, readable dark text, and a restrained but slightly richer palette than Figure 1: muted blue or teal for the always-on path, muted orange or red for escalation/high-cost stages, and light gray for neutral structure. The result should look like a publication-quality vector figure, not a slide, dashboard, or marketing infographic.

Do not make this figure a single row of plain boxes. Use a two-region composition that feels more like a research mechanism figure:

- **Upper region:** the main cascaded always-on pipeline
- **Lower region:** the control logic and cost asymmetry of thresholding, buffering, rejection, and escalation

The figure should depict a cascaded always-on keyword spotting pipeline for wearable AI and should be more technical than Figure 1. It should focus on computation staging, thresholding, buffering, state reuse, and selective escalation.

In the **upper region**, include these main stages in left-to-right order, but do not force them into identical rectangular blocks:

1. "Streaming audio input"
2. "Front-end DSP / feature extraction"
3. "Stage 1: low-power trigger"
4. "Stage 2: higher-accuracy verifier"
5. "Optional Stage 3: contextual decoding / assistant processing"

Use different visual emphasis for each stage:
- Stage 1 should look lightweight and persistent
- Stage 2 should look more selective and expensive
- Stage 3 should appear optional and further downstream

Represent Stage 1 as continuously active. Add compact annotations near it such as:
"runs continuously on DSP / MCU"
"strict power and memory budget"

Between the front end and Stage 1, or beneath Stage 1, visually indicate a short rolling context or buffered keyword window. This can be shown with a small temporal buffer strip, a sliding-window motif, or a compact state block labeled:
"buffered keyword window"
"streaming state"

In the **lower region**, show the decision and escalation mechanism more explicitly. This region should not look like a separate flowchart, but like a supporting control layer attached to the upper pipeline. Include:

- "Posterior smoothing"
- "trigger threshold"
- a dominant "reject locally" path
- an "escalate" path feeding Stage 2

Use arrows or connectors to show that Stage 1 produces scores that are smoothed and thresholded before escalation. The reject path should be visually dominant as the common case. The escalation path should be narrower or highlighted in a different color to indicate that it is infrequent but costly.

Show the thresholding logic as a mechanism, not just a box. For example, use:
- a small score curve crossing a threshold line
- or a compact threshold panel with two outcomes:
  - "below threshold -> reject"
  - "above threshold -> escalate"

Add one annotation near the escalation transition:
"false accept here causes unnecessary escalation"

Near Stage 2, add a compact note such as:
"larger model"
"stricter verification"
"higher latency / compute"

Near Stage 3, add a lighter optional note such as:
"context-aware processing"
"downstream assistant"

Add one short sentence-like annotation placed cleanly in the figure:
"cheap high-recall screening followed by selective verification"

If space allows, use subtle visual layering or brackets to distinguish:
- always-on low-cost processing
- threshold-based control
- high-cost downstream processing

Avoid repetitive identical boxes. Vary shape, grouping, and layout while keeping the figure formal and readable. The composition may use aligned panels, soft region grouping, brackets, or labeled bands, but it must remain suitable for a conference paper. Do not draw clouds, product logos, realistic devices, or decorative microphone icons. Avoid excessive text.

## Required Content
- Streaming audio input
- Front-end DSP / feature extraction
- Stage 1 low-power trigger
- Posterior smoothing
- Trigger threshold mechanism
- Stage 2 higher-accuracy verifier
- Optional Stage 3 contextual decoding / assistant processing
- Buffered keyword window or cached context
- Reject branch for below-threshold events
- Escalation branch for above-threshold events
- Annotation showing false-accept cost
- Annotation showing stage-specific resource asymmetry

## Style Constraints
- ACM/ACL paper figure style
- Pure white background
- Vector-like clean layout
- Thin lines, no texture, no heavy gradients
- Black or dark gray text
- Muted multi-color palette is allowed, but keep it restrained and publication-like
- No decorative icons unless essential for clarity
- No slide-deck style, no marketing visuals
- Suitable for a formal survey or research report

## Source Support
- Gruenstein et al. 2017, *A Cascade Architecture for Keyword Spotting on Mobile Devices*
- Michaely et al. 2017, *Keyword Spotting for Google Assistant Using Contextual Speech Recognition*
- Rybakov et al. 2020, *Streaming Keyword Spotting on Mobile Devices*
- Zhang et al. 2017, *Hello Edge: Keyword Spotting on Microcontrollers*
- Sørensen et al. 2020, *A depthwise separable convolutional neural network for keyword spotting on an embedded system*

## Notes
- This figure should support Section 3 by clarifying why low-power KWS is a pipeline allocation problem rather than only a model-size problem.
- It should visually separate continuous screening, threshold-based escalation, and high-cost verification.
- The optional third stage should be shown as optional, because not all systems include contextual or assistant-level processing.
- The figure should feel more like a mechanism diagram than a plain flowchart.
