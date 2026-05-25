# Table 2: Architecture Comparison Schema for Section 3

## Purpose
Summarize representative low-power KWS architectures using deployment-relevant dimensions rather than benchmark accuracy alone.

## Recommended Caption
**Table 2. Representative low-power KWS architectures compared by model footprint, compute, streaming support, state handling, and target hardware class.**

## Recommended Columns
- `Architecture / system`
- `Core idea`
- `Representative paper`
- `Parameters`
- `MACs / multiplies`
- `Streaming support`
- `State handling`
- `Target hardware class`
- `Reported setting`
- `Notes`

## Column Notes
- `Architecture / system`
  Use a short family name, e.g., `DS-CNN`, `TDNN`, `RNN-T`, `SVDF-based end-to-end`, `BC-ResNet`, `KWT`.
- `Core idea`
  One short phrase such as `depthwise separable CNN`, `two-stage temporal reuse`, `streaming seq2seq`, `self-attention`.
- `Representative paper`
  Cite one paper only in the table body; discuss others in the surrounding text.
- `Parameters`
  Report exact values only when the paper provides a clear deployment-relevant model variant.
- `MACs / multiplies`
  Prefer the metric reported in the source paper. Do not normalize across papers unless a clear conversion is justified.
- `Streaming support`
  Suggested values: `native`, `converted`, `partial`, `not emphasized`.
- `State handling`
  Suggested values: `none`, `internal state`, `external state`, `buffered cascade`, `posterior smoothing`.
- `Target hardware class`
  Suggested values: `mobile AP`, `DSP + AP`, `MCU`, `embedded CPU`, `ULP wake-up sensor`.
- `Reported setting`
  Suggested values: `Speech Commands clip-level`, `mobile streaming`, `continuous embedded stream`, `wake-up sensing`.
- `Notes`
  Use this for one concise qualifier, such as `server-side verifier`, `quantized`, `sub-10k parameters`, or `ultra-low-power front end`.

## Recommended Candidate Rows

| Architecture / system | Core idea | Representative paper | Parameters | MACs / multiplies | Streaming support | State handling | Target hardware class | Reported setting | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cascade KWS | two-stage screening and verification | Gruenstein et al. 2017 | fill from paper | fill from paper if available | native | buffered cascade | DSP + AP | mobile always-on | first-stage low-power detector |
| DS-CNN | depthwise separable CNN | Zhang et al. 2017 | fill | fill | partial / posterior smoothing | none or smoothing buffer | MCU | Speech Commands + MCU constraints | strong small-footprint baseline |
| TDNN | temporal reuse and transfer learning | Myer and Tomar 2018 | fill | fill | native | cached temporal reuse | embedded / wake-word | KWS streaming | reports large compute savings |
| RNN-T KWS | streaming seq2seq | He et al. 2017 | fill | fill if available | native | recurrent state | mobile / embedded | streaming arbitrary keyword spotting | strong FR improvement at fixed FA |
| End-to-end SVDF KWS | memoized end-to-end scoring | Alvarez and Park 2019 | fill | fill | native | memoized state | embedded / mobile | streaming KWS | >5x reduction vs baseline |
| MatchboxNet | 1D separable residual CNN | Majumdar and Ginsburg 2020 | fill | fill | not central | none | low-resource device | Speech Commands | scalable compact model |
| BC-ResNet | broadcasted residual temporal-frequency mix | Kim et al. 2023 | fill | fill | not central | none | edge device | Speech Commands | sub-10k and scaled variants |
| Keyword Transformer | self-attention KWS | Berg et al. 2021 | fill | fill | not central | attention context | edge / embedded | Speech Commands | strong accuracy, different trade-off |
| Quantized DS-CNN embedded system | quantized compact deployment | Sørensen et al. 2020 | fill | fill | demonstrated on continuous stream | implementation-dependent | embedded CPU | embedded continuous detection | quantization + augmentation |
| ULP wake-up sensor | speech-onset wake-up front end | Hardy and Badets 2021 | 0.52 kB memory | fill if available | native | recurrent state | ULP wake-up sensor | speech wake-up sensing | not full KWS, but extreme low-power point |

## Use Guidance
- Keep the table selective. Around 8-10 rows is enough.
- Do not mix clip-level benchmark models and true streaming systems without making the setting explicit.
- If exact MACs are missing for some papers, keep the column but mark entries as `not reported`.
- Avoid averaging or re-estimating numbers unless the paper provides a standard method.
