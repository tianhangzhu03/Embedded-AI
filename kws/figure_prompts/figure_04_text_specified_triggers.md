# Figure 4: Text-Specified Triggers

Create a polished scientific illustration for an ACM/ACL-style survey paper on wearable keyword spotting.

Topic: Why text-specified triggers are attractive for wearable assistants, and why they are harder to reject reliably than spoken enrollment.

Canvas: 16:9 landscape, research-paper style, high-resolution vector-like diagram, white background, elegant blue/amber/red palette. Use muted blue for acoustic evidence, muted amber for text or phoneme specification, and muted red for ambiguity or rejection risk.

Main layout:
Create a three-region left-to-right mechanism figure with a strong visual center.

Left region: Target specification.
Show that the trigger is defined by text or phoneme input rather than spoken enrollment.
Include:

- a subtle faded hint of what is not used: a pale crossed-out spoken enrollment waveform or microphone snippet
Add one short label:
- `no spoken enrollment`

Center region: Cross-modal matching.
This should be the largest and richest part of the figure.
Show a structured matching module with three aligned components:
- `text / phoneme encoder`
- `shared matching space`
- `streaming audio evidence`
Inside the center, use one compact technical inset such as:
- a shared embedding diagram,
- or a score-matching panel,
- or aligned latent blocks for text and audio.
Add one short synthesis label near the center:
- `weaker acoustic grounding`

Right region: Deployment outcome.
Show the consequence of moving from spoken enrollment to text specification.
Split this region into two compact outcomes:
- `quick setup`
- `harder rejection`
Also include a small threshold or decision inset suggesting that acoustically similar phrases become harder to separate.
Use a short label such as:
- `confusable trigger boundary`

Bottom strip:
Add a compact bottom summary strip with exactly two trade-off indicators:
- `registration friction`
- `rejection burden`
Show:
- registration friction decreases from left to right
- rejection burden increases from left to right
Use short arrows, stepped bars, or aligned markers.

Important callouts:
- `lower friction, weaker prior`
- text-defined triggers reduce setup cost
- text-defined triggers increase open-set ambiguity

Visual style:
Not a simple flowchart. Make it a dense research figure with strong panel headers, aligned subpanels, disciplined arrows, and one clear visual center. Avoid decorative icons, infographic styling, freeform arrows, business-slide aesthetics, or excessive gradients.

Source grounding:
- PhonMatchNet (2023)
- Flexible Keyword Spotting based on Homogeneous Audio-Text Embedding (2023)
- Parallel-attention for User-defined Keyword Spotting (2024)
- AdaKWS (2023)
- MM-KWS (2024)
