# Table 6: Benchmark Scope Audit

## Recommended Caption
**Table 6. Scope audit of representative KWS benchmarks and deployment-facing system papers. The point is not that every source should report every dimension; most are intentionally scoped. `Y` means the dimension is reported directly, `P` means it is only partially covered or inferred through a proxy, and `-` means it is not reported in a deployment-usable way. Boldface in the anchor column highlights the most useful hard fact carried by each source.**

## Compact Table

| Work | Task | Audio | Long-neg | FAR/FRR | Lat. | Mem/comp | Energy | Enroll. | Open-set | Adapt. | Anchor |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Warden'18 | closed cmd | clip | P | P | - | - | - | - | - | - | **1 s** clips + 10 min stream |
| Zhang'17 | closed cmd | P | - | - | P | Y | P | - | - | - | **KB + ops** on MCU |
| Gruenstein'17 | fixed ww | Y | Y | Y | Y | Y | P | P | P | - | **3** utt.; DSP **128 kB** |
| Rybakov'20 | fixed ww | Y | - | - | Y | Y | - | - | - | - | streaming latency study |
| Sanchez'23 | FAR audit | P | Y | Y | - | - | - | - | - | - | up to **902 FA/h** |
| Kim'19 | audio UDKWS | Y | Y | Y | - | - | - | Y | P | - | **24 h** neg.; **3** utt. |
| RusciT'23 | open-set UDKWS | P | - | - | - | P | - | Y | Y | - | few-shot + open-set |
| Lee'23 | text UDKWS | P | - | - | - | - | - | Y | Y | - | **zero-shot** target |
| Cioflan'24 | OD adaptation | P | - | - | Y | Y | Y | - | - | Y | **100** utt.; **10 kB**; **806 mJ** |
| Rusci'24 | self-learning | Y | P | - | Y | Y | Y | Y | Y | Y | **8.2 mW**; **10x** < labeling |

## Use Notes

- This table is intentionally an audit table, not a methods table.
- Use it to distinguish benchmark scope from deployment claim, not to rank papers by completeness.
- Keep the cells short. The goal is to show coverage fragmentation, not to restate each paper.
- Use the heatmap figure alongside this table so the missing dimensions can be seen at a glance.
