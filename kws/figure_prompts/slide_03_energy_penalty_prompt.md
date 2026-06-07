Create a polished scientific comparison figure for a graduate-level research presentation on wearable keyword spotting and edge AI.

Topic: The energy penalty of a false wake-up in assistant-era devices.

Canvas: 16:9 landscape, research-presentation style but still paper-like, white background, vector-like chart, restrained blue/teal palette with one muted red accent for the expensive assistant-side regime.

Main layout:
Create a left-to-right comparative energy chart with two clearly separated regimes.

Left regime: always-on trigger cost.
Show three compact bars or blocks for representative low-power operating points:
- `45 nW` for a wake-up recurrent core
- `0.25 mW` average for a compact KWS inference loop
- `8.2 mW` for an always-on labeling loop on an ultra-low-power audio sensor

Label this side:
- `always-on trigger regime`
- `nW to mW`

Right regime: assistant activation cost.
Show two much larger bars or energy blocks:
- `8.5–13.8 W` sustained mobile LLM power
- `0.58–0.76 J/token` generation cost

Optionally include one compact structural hint above or beside the right regime:
- `flash / DRAM -> on-device model -> token generation`

Label this side:
- `assistant activation regime`
- `W to J/token`

Center comparison:
Place a strong but minimal bridging annotation between the two regimes:
- `false wake-up crosses an energy cliff`

Visual rules:
- Use a log-scaled vertical axis if needed, but keep it visually clean and easy to read.
- The left regime should use muted blue and teal bars.
- The right regime should use one darker blue and one muted red accent to signal the expensive activation regime.
- Keep labels short.
- Do not use decorative icons, cartoon batteries, or glossy gradients.
- Do not turn the figure into an infographic.

Bottom synthesis strip:
Add one short sentence only:
- `A wake-word mistake no longer wakes a tiny model; it wakes a system.`

Style:
- Strong geometry
- Minimal text
- Clear numerical emphasis
- Suitable for a technical presentation on embedded AI
- More like a research comparison chart than a poster
