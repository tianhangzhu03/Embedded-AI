Create a polished scientific illustration for a graduate-level research presentation on wearable keyword spotting and embedded AI.

Topic: Why the memory wall, not MAC count alone, drives the next hardware frontier for wearable KWS.

Canvas: 16:9 landscape, research-presentation style with paper-like discipline, white background, vector-like diagram, restrained blue/teal/gray palette. Use muted red only sparingly to mark the most expensive data-movement path.

Main layout:
Create a three-part left-to-right summary figure.

Left panel: Memory wall.
Show a compact comparison between arithmetic and memory access cost.
Represent:
- `32-bit add`
- `32-bit multiply`
- `SRAM access`
- `DRAM access`

Do not use a full table. Use short aligned bars or stacked markers so that DRAM access is visually much more expensive than arithmetic.

Add one short label:
- `data movement dominates arithmetic`

Center panel: Quantization as bandwidth control.
Show a compact precision ladder:
- `FP32`
- `INT8`
- `INT4`
- `INT2 / binary`

The panel should make clear that lower precision is not only model compression, but also lower memory traffic and cheaper resident state access.

Add one short label:
- `precision controls bandwidth`

Right panel: Hardware-algorithm co-design frontier.
Split this into two compact subpanels:

Upper:
- `Compute-in-Memory (CIM)`
- show weights staying inside SRAM with local low-precision MACs
- one short label: `near-zero weight movement`

Lower:
- `Event-driven SNN sensing`
- show sparse acoustic events feeding spikes only when activity changes
- one short label: `idle power approaches zero`

Global synthesis:
Place one concise title-like statement across the top or center:
- `From memory wall to co-designed inference`

Optional bottom strip:
Use three short transitions:
- `streaming state`
- `memory residency`
- `event-driven activation`

Visual rules:
- No decorative hardware icons
- No glossy chip art
- No large paragraphs inside the figure
- Use clean bars, blocks, arrows, and minimal labels
- The figure should look like a systems summary diagram, not a textbook illustration

Style:
- Clean research geometry
- High signal density
- Suitable for a presentation slide in embedded AI
- The right panel should feel like a forward-looking frontier, but still grounded and technical
