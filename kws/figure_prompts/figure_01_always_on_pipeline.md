# Figure 1: Always-On Wearable KWS Pipeline

## Goal
Explain why wake-word and keyword spotting is a deployment bottleneck in wearable AI rather than a minor front-end component. The figure should make the asymmetry of cost visible: most audio should be rejected locally by a low-power trigger, while a small number of accepted events escalate to more expensive downstream processing.

## Target Section
Section 1. Introduction

## Visual Type
System diagram with a deployment-oriented pipeline view.

## Prompt
Create a clean academic system diagram for an ACM/ACL-style survey paper. Use a white background, thin lines, readable black or dark gray text, and a restrained grayscale palette with at most one muted accent color. The figure should look like a polished publication figure, not like a marketing slide. Avoid decorative icons, 3D effects, glossy shapes, heavy gradients, or cartoon styling. Use a horizontal layout suitable for a paper figure. Keep the composition compact and tightly cropped, with minimal empty white margins around the actual figure content.

The figure should show the always-on speech pipeline for wearable AI as a deployment bottleneck. Arrange the main flow from left to right:

1. "Microphone / continuous ambient audio"
2. "Front-end DSP / feature extraction"
3. "Always-on low-power trigger model"
4. "Trigger decision / threshold"
5. "Higher-cost downstream stage"
6. "Assistant invocation / response"

The "Always-on low-power trigger model" block should visually indicate that it runs on a constrained platform, with a small annotation such as "MCU / DSP / low-power core". Near this block, add a compact annotation with the constraints "strict power, memory, latency budget".

From the "Trigger decision / threshold" block, draw two outgoing paths:
- a dominant downward or lower path labeled "reject locally" or "most audio stops here"
- a thinner forward escalation path toward the downstream stage labeled "accepted trigger"

Make the reject path visually prominent as the common case during continuous listening, but do not let it stretch too far or create excessive empty canvas. Place the "reject locally" box directly below or slightly below-right of the "Trigger decision / threshold" block so that the downward arrow is short and visually economical. Make this downward arrow slightly thinner and shorter than in a presentation-style flowchart, while still clearly readable. Make the escalation path visually narrower or otherwise indicate that it is the minority path.

The "Higher-cost downstream stage" block should include short internal text such as "verification / contextual decoding / command processing". Add a nearby annotation such as "higher compute, larger memory, longer latency".

Visually emphasize that a false accept at the trigger stage causes unnecessary downstream cost. Add a short note near the escalation path such as "false accept causes unnecessary escalation". This should be one of the key messages of the figure.

Add two optional dashed side connections without overwhelming the main flow:
- a dashed arrow from a small "user enrollment samples" box into the trigger model, labeled "personalization"
- a dashed feedback arrow from a small "deployment audio / user feedback" box back to the trigger model, labeled "adaptation"

Do not turn the figure into a full cloud architecture. Do not draw large language models, agents, or detailed server orchestration. The point is to show where wake-word detection sits, what costs it gates, and why it is a meaningful systems bottleneck.

The final figure should be readable in a conference paper at moderate scale. Text labels must be short and crisp. Keep the layout uncluttered, with balanced spacing and consistent arrow styles.

## Required Content
- Main pipeline blocks:
  - Microphone / continuous ambient audio
  - Front-end DSP / feature extraction
  - Always-on low-power trigger model
  - Trigger decision / threshold
  - Higher-cost downstream stage
  - Assistant invocation / response
- Constraint annotation near the trigger model:
  - strict power, memory, latency budget
- Dominant reject path:
  - reject locally
  - most audio stops here
  - short downward connection from trigger decision
- Escalation path:
  - accepted trigger
  - false accept causes unnecessary escalation
- Downstream annotation:
  - higher compute, larger memory, longer latency
- Optional dashed side inputs:
  - user enrollment samples -> personalization
  - deployment audio / user feedback -> adaptation

## Style Constraints
- ACM/ACL paper figure style
- White background
- Clean vector-like layout
- Thin strokes and consistent arrowheads
- Black or dark gray text
- At most one muted accent color
- Tight crop with controlled white space; avoid oversized blank margins
- No decorative icons unless they improve clarity
- No screenshots, no device mockups, no infographic style
- Suitable for a survey paper figure captioned in a formal academic paper

## Source Support
- Gruenstein et al. 2017, *A Cascade Architecture for Keyword Spotting on Mobile Devices*
- Zhang et al. 2017, *Hello Edge: Keyword Spotting on Microcontrollers*
- Rybakov et al. 2020, *Streaming Keyword Spotting on Mobile Devices*
- Michaely et al. 2017, *Keyword Spotting for Google Assistant Using Contextual Speech Recognition*
- Rusci and Tuytelaars 2023, *Few-Shot Open-Set Learning for On-Device Customization of Keyword Spotting Systems*
- Cioflan et al. 2024, *Boosting Keyword Spotting Through On-Device Learnable User Speech Characteristics*

## Notes
- This figure should support the introduction, especially the argument that stronger downstream assistants increase the cost of false accepts.
- The figure should not imply a single proprietary product architecture. It is a literature-grounded abstraction of common deployment patterns.
- If the image model struggles with text density, prefer fewer words inside boxes and move short explanations to nearby annotations.
- The reject branch should be spatially compact rather than drawn as a long heavy arrow; avoid layout choices that enlarge the canvas unnecessarily.
