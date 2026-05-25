# Table 5: Post-Deployment Adaptation

## Recommended Caption
**Table 5. Cost-centered snapshot of post-deployment adaptation methods for wearable KWS. Boldface highlights the most deployment-relevant resource figures explicitly reported in each paper.**

## Compact Table

| Method | Update target | Supervision | Hardware | Memory | Time | Energy / power |
| --- | --- | --- | --- | --- | --- | --- |
| On-device domain adaptation (Cioflan et al., 2022) | classifier adaptation | labeled target-domain data | ULP embedded platform | **1.47 MB** | not reported | **5.81 J**; few-10 mW |
| On-device domain learning (Cioflan et al., 2024) | classifier-only on frozen DS-CNN | 100 labeled utterances | GAP9 MCU | **10 kB** RW | **14 s** | **806 mJ**; 55 mW HPM |
| User speech characteristics (Cioflan et al., 2024) | embedding-only update | few labeled inputs per class | Vega SoC | **4 kB** intermediates | per-epoch update | **13.22 uJ/epoch** |
| Self-learning (Rusci et al., 2024) | full-model fine-tuning | pseudo-labels | GAP9 audio sensor | **0.08-1.83 MB** weights+grad; 9.62-58.64 MB activations | **20.6-172.8 s** (DS-CNN); 1339.3 s (ResNet15) | **1.5-11.7 J** (DS-CNN); 86.8 J (ResNet15); **6.1-8.2 mW** labeling |

## Use Notes
- Keep the body quantitative. Do not add mechanism descriptions in the table.
- If the final LaTeX version feels too wide, abbreviate the method names and move the citations into the surrounding text.
- Keep performance gains in the surrounding prose and figures, not in the table, because the source papers report different benefit metrics.
