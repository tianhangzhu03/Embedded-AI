# Wearable KWS Writing Skeleton (ACL-Style Draft Blueprint)

Topic: **Wake-Word and Keyword Spotting for Wearable AI: Personalization, Rejection, and Continual Adaptation Under Ultra-Low-Power Constraints**

## Global Writing Constraints

- Use formal survey prose in the same register as the proposal: concise, declarative, literature-driven, and engineering-aware.
- Avoid meta-writing phrases that describe what the paper “will do” in a prompt-like way. Each paragraph should read like part of a finished survey article.
- Every taxonomy claim should be tied to concrete evidence from the literature. If a section introduces a task split, evaluation dimension, or systems distinction, it should be grounded by citations, reported metrics, or a comparative table.
- Figures and tables are not optional decoration. If a paragraph introduces a systems pipeline, a task taxonomy, or a metric tension, mark the corresponding figure or table explicitly.
- Whenever a section discusses trade-offs, prefer measurable quantities such as false accept rate, false reject rate, streaming latency, memory footprint, MACs, or power rather than purely qualitative language.

---

## 1. Introduction

### Paragraph 1
Wearable AI shifts edge intelligence from occasional inference to continuous interaction, and that shift makes the trigger layer a first-order systems concern rather than a peripheral speech component.  
Citation placement: cite one deployment-oriented mobile KWS paper after the first sentence and one always-on pipeline paper after the second sentence, e.g., Gruenstein et al. (2017); Rybakov et al. (2020).

### Paragraph 2
In this setting, the quality of the wake-word front end determines when larger downstream modules are activated, how often extra computation is incurred, and how reliably the device appears to respond in everyday use.  
Citation placement: place a product-facing or contextual KWS citation after the first clause, e.g., Michaely et al. (2017), and a low-power deployment citation at the end of the paragraph, e.g., Zhang et al. (2017).

### Paragraph 3
Recent progress in on-device and wearable assistants increases rather than reduces the importance of wake-word detection, because stronger downstream models raise the cost of unnecessary activation in energy, latency, and privacy exposure.  
Citation placement: use one or two recent system or model references to support the claim that downstream assistants are becoming heavier, then tie the systems implication back to KWS with Gruenstein et al. (2017) or Rybakov et al. (2020).

### Paragraph 4
The literature is now rich enough to justify a focused synthesis, yet it remains scattered across low-power model design, robustness engineering, user-defined keyword spotting, and post-deployment learning.  
Citation placement: use a cluster citation here rather than a single paper, for example Gruenstein et al. (2017); Rusci and Tuytelaars (2023); Cioflan et al. (2024); Rusci et al. (2024).

Figure/Table anchor:
- Figure 1 should appear near the end of the introduction: a full always-on pipeline from microphone input to downstream assistant invocation.

---

## 2. Tasks and Metrics

### Paragraph 1
Wake-word and keyword spotting papers often share vocabulary while addressing materially different tasks, and that mismatch makes direct comparison misleading unless the task boundary is stated explicitly.  
Citation placement: cite Speech Commands as the standard benchmark context, then cite one user-defined KWS paper to show that the task space has broadened, e.g., Warden (2018); Kim et al. (2019).

### Paragraph 2
At minimum, the task space should distinguish fixed wake-word detection, limited-vocabulary keyword spotting, user-defined keyword spotting, and flexible or open-vocabulary keyword spotting, since these settings differ in supervision, enrollment burden, open-set exposure, and deployment complexity.  
Citation placement: place one citation after each major cluster if possible, or a grouped citation at the end, e.g., Warden (2018); Mazumder et al. (2021); Jung et al. (2023); Nishu et al. (2023).

### Paragraph 3
Evaluation should likewise move beyond aggregate classification accuracy, because an always-on system is judged by its false accept and false reject behavior over time, its streaming latency, its memory and power budget, and the cost of registration or post-deployment update.  
Citation placement: cite one mobile streaming paper, one far-field or robustness paper, and one false-alarm dataset paper, e.g., Rybakov et al. (2020); Wang et al. (2017); Sanchez Deutsch et al. (2023).

### Paragraph 4
This broader metric view is especially important for wearable devices, where a modest change in false trigger frequency or wake-up latency may matter more in practice than a small improvement on a short benchmark test set.  
Citation placement: use Sanchez Deutsch et al. (2023) for the FAR argument and Zhang et al. (2017) or Hardy and Badets (2021) for the low-power deployment constraint.

Engineering/data anchors:
- Add explicit definitions for FAR and FRR.
- If useful, include a small equation block:
  - `FAR = N_false_accepts / T_hours`
  - `FRR = N_false_rejects / N_true_triggers`
- Table 1 should summarize task types, enrollment requirements, and primary evaluation metrics.

---

## 3. Low-Power Pipelines

### Paragraph 1
The core challenge in wearable wake-word detection is not simply to minimize model size, but to design a continuous listening pipeline that preserves responsiveness while avoiding unnecessary compute.  
Citation placement: cite Gruenstein et al. (2017) immediately, then cite one microcontroller-oriented paper such as Zhang et al. (2017) or Hardy and Badets (2021).

### Paragraph 2
Cascaded architectures remain attractive because they separate high-recall prefiltering from more selective downstream verification, allowing the system to spend computation only when acoustic evidence is sufficiently promising.  
Citation placement: cite Gruenstein et al. (2017) as the main reference; if you mention a second-stage verifier, add Michaely et al. (2017).

### Paragraph 3
Streaming inference introduces a different set of constraints from offline command recognition, including frame buffering, state maintenance, decision delay, and the tension between early detection and stable confidence estimation.  
Citation placement: cite He et al. (2017), Alvarez and Park (2019), and Rybakov et al. (2020).

### Paragraph 4
Small-footprint architectures such as TDNNs, residual CNNs, and transformer-style keyword models should therefore be compared not only by recognition performance but also by how effectively they fit into streaming and always-on execution.  
Citation placement: cite Myer and Tomar (2018), Kim et al. (2021), and one efficient architecture paper such as MatchboxNet or Keyword Transformer.

### Paragraph 5
The term on-device also hides substantial hardware diversity, since smartphones, wearable SoCs, MCUs, and ultra-low-power audio sensors impose different constraints on memory hierarchy, compute precision, and duty-cycle management.  
Citation placement: cite Zhang et al. (2017), Hardy and Badets (2021), and Rusci et al. (2024) or Cioflan et al. (2024) to show the progression toward extreme-edge systems.

Engineering/data anchors:
- Table 2 should compare architecture families by parameters, MACs, streaming support, and target hardware class.
- Figure 2 should illustrate a cascaded always-on pipeline with trigger thresholds and escalation stages.

---

## 4. Robustness and Rejection

### Paragraph 1
For wearable assistants, the most costly failure mode is often not a missed command but an unnecessary wake-up, because false activations accumulate over long listening windows and directly affect user trust.  
Citation placement: cite Sanchez Deutsch et al. (2023) after the first sentence and Michaely et al. (2017) after the systems consequence.

### Paragraph 2
This failure mode arises from multiple sources, including background noise, reverberation, interfering speakers, television audio, and acoustically similar out-of-vocabulary phrases, all of which are underrepresented in conventional short-form benchmark settings.  
Citation placement: cite Wang et al. (2017), Huang et al. (2019), and Wu et al. (2020).

### Paragraph 3
Part of the robustness problem must be handled before the classifier itself, since front-end enhancement, far-field feature learning, and multi-channel processing can materially change the operating point at which a wake-word model remains usable.  
Citation placement: cite Wang et al. (2017) for trainable front ends and Huang et al. (2019) or Wu et al. (2020) for multi-microphone robustness.

### Paragraph 4
Other parts of the problem are better treated as rejection rather than recognition, especially when the objective is to suppress false positives from confusable speech without making the trigger system unreasonably conservative.  
Citation placement: cite Michaely et al. (2017) here; if you discuss open-set behavior, connect forward to Rusci and Tuytelaars (2023).

### Paragraph 5
The literature therefore suggests that robustness should be measured at the system level, where the relevant question is not whether a model recognizes a wake word in isolation, but whether an always-on pipeline can sustain an acceptable false-trigger rate under realistic acoustic exposure.  
Citation placement: cite Sanchez Deutsch et al. (2023) and at least one deployment paper such as Rybakov et al. (2020).

Engineering/data anchors:
- Table 3 should compare robustness papers by acoustic condition, microphone setting, FAR reporting, and whether long-form evaluation is included.
- If you discuss decision thresholds, include a small figure or operating-point diagram relating FAR and FRR.

---

## 5. Personalized Triggers

This section should stay tighter than a full personalization survey. The point is not to enumerate every user-defined KWS method, but to explain how assistant-era trigger design moves from fixed invocation toward user-specified invocation, and why that shift increases both flexibility and rejection difficulty.

### 5.1 Enrollment Regimes
Open with three practical regimes rather than a long taxonomy: fixed triggers, audio-enrolled user-defined triggers, and text- or phoneme-specified triggers. The main claim is that trigger creation becomes easier as the deployment prior becomes weaker.  
Citation placement: Kim et al. (2019), Mazumder et al. (2021), Lee and Cho (2023), Nishu et al. (2023).

### 5.2 Low-Shot Trigger Learning
Treat few-shot enrollment, query-by-example scoring, and metric-learning methods as one shared data-efficiency problem: how to form a stable target from only a handful of user examples without heavy retraining or long enrollment sessions.  
Citation placement: Kim et al. (2019), Mazumder et al. (2021), Jung et al. (2023), Wang et al. (2024 QbyE graph attentive pooling).

### 5.3 Text-Specified Triggers
Use this block to explain why personalized triggering changes in the assistant era. Text or phoneme specification lowers registration friction, but it also weakens the acoustic prior and makes confusable pronunciations harder to reject.  
Citation placement: Lee and Cho (2023), Nishu et al. (2023), Kim et al. (2024 ParallelKWS), Navon et al. (2023 AdaKWS), Kesavaraj and Vuppala (2024), Ai et al. (2024 MM-KWS).

### 5.4 Personalization and Rejection
Close by linking personalization back to Section 4. Scarce support examples, user-defined targets, and text-only trigger specification all increase open-set pressure and calibration difficulty, so personalization should be evaluated together with false-trigger control rather than as a pure customization gain.  
Citation placement: Rusci and Tuytelaars (2023), Sanchez Deutsch et al. (2023), and any user-defined paper with EER or FAR-style evaluation under confusable negatives.

Engineering/data anchors:
- Prefer one focused figure over a large comparison table.
- Figure 4 should serve Section 5.3 only and explain why text-specified triggers reduce enrollment friction while increasing rejection difficulty.
- If the literature reports shot-scaling curves, only extract one compact plot rather than building another large catalog table.

---

## 6. Post-Deployment Adaptation

Section goal:
Keep this section narrower than a generic continual-learning survey. The point is not that “models can keep learning.” The point is that stronger downstream assistants make every false wake-up more costly, so a trigger that drifts after deployment becomes more expensive to tolerate and more dangerous to adapt carelessly.

Suggested subsection structure:
- `6.1 Why Static Triggers Drift`
- `6.2 Lightweight On-Device Updates`
- `6.3 Weak Supervision and Self-Learning`
- `6.4 When Adaptation Is Worth It`

### 6.1 Why Static Triggers Drift
Start with the practical observation that a trigger tuned offline can degrade after deployment because of unseen noise, speaker shift, microphone position, or household context.  
Citation placement: use Shah et al. (2020) for data heterogeneity; Cioflan et al. (2022, 2024) for environmental and device-side mismatch.

This opening should connect Section 5 to Section 6: personalization does not end when the trigger is created, because the created trigger still has to survive long-term use.  
Citation placement: connect back briefly to Rusci and Tuytelaars (2023) and then move into adaptation papers.

### 6.2 Lightweight On-Device Updates
The first technical block should focus on update scope rather than algorithm taxonomy. The key comparison is between methods that update a large backbone and methods that adapt only a small component such as projections, embeddings, or domain-specific heads.  
Citation placement: center this discussion on Cioflan et al. (2024) and Cioflan et al. (2022).

The engineering question here is whether the gain justifies the cost on an always-on device. This means memory, update time, and energy must be mentioned together with recognition improvement.  
Citation placement: cite the reported gains and costs from Cioflan et al. (2024) and Cioflan et al. (2022), including the low-memory and low-energy claims.

### 6.3 Weak Supervision and Self-Learning
The second technical block should cover settings where labeled adaptation data are unavailable. This is where self-learning becomes relevant: pseudo-labeling, similarity-based retention, and incremental refinement from deployment audio.  
Citation placement: center this part on Rusci et al. (2024), with contrast to the labeled-update setting of Cioflan et al. (2024).

This subsection should not oversell self-learning. Its real value is that it exposes the assistant-era tension clearly: reducing manual calibration also increases the risk of confirmation bias and error accumulation.  
Citation placement: use Rusci et al. (2024) for both the improvement numbers and the cost / risk framing.

### 6.4 When Adaptation Is Worth It
Close the section by shifting from “how to adapt” to “when adaptation is justified.” A wearable trigger should not update simply because adaptation is available; it should update when the mismatch is persistent, the gain is likely to matter, and the update cost is lower than the long-term cost of leaving the trigger unchanged.  
Citation placement: synthesize Shah et al. (2020), Cioflan et al. (2024), and Rusci et al. (2024).

This is also the right place to connect back to the assistant-era motivation from the introduction. On a richer on-device assistant stack, adaptation is valuable not only because it recovers accuracy, but because it can reduce repeated false escalations into downstream models.  
Citation placement: use a short bridge back to the introduction and Section 4 rather than introducing new papers.

Data/figure anchors:
- `Figure 5` should be a redrawn literature figure, not a mechanism diagram. Best option: adapt a plot from Cioflan et al. (2024) or Cioflan et al. (2022) showing accuracy before and after on-device domain learning under unseen noise, with a compact annotation for memory / energy / update time.
- `Figure 6` can be a redrawn trend plot from Rusci et al. (2024) or Cioflan et al. (2024): performance gain versus number of user samples, pseudo-labeled samples, or update budget. The point is to show that adaptation benefit is not free and does not scale linearly.
- `Table 5` should stay small and quantitative. Recommended columns: `Method`, `Update target`, `Supervision`, `Hardware`, `Reported gain`, `Reported cost`.

Figure selection guidance:
- Prefer redrawing curves or bar charts from papers rather than screenshotting website graphics.
- This section does not need another mechanism diagram. It needs evidence plots that make adaptation gains and costs visible at a glance.

---

## 7. Evaluation Challenges

### Paragraph 1
The evaluation problem in wearable KWS is not that every benchmark is narrow; most are intentionally narrow. The harder issue is that deployment-facing conclusions are often drawn from evaluations whose scope remains much narrower than the operating conditions of wearable triggers.  
Citation placement: cite Warden (2018) for the benchmark baseline and Sanchez Deutsch et al. (2023) for the need for realistic FAR evaluation.

### Paragraph 2
Table 6 should be read as a scope audit rather than a completeness ranking: clip benchmarks, streaming system papers, FAR datasets, personalization studies, and adaptation papers each illuminate different slices of the deployment problem.  
Citation placement: use grouped citations spanning Sections 3–6, such as Rybakov et al. (2020); Rusci and Tuytelaars (2023); Cioflan et al. (2024).

### Paragraph 3
Figure 8 should make the fragmentation visible: the literature already measures many of the right quantities, but rarely in the same paper and rarely under the same operating-point assumptions.  
Citation placement: cite Jung et al. (2023), Rusci and Tuytelaars (2023), Rybakov et al. (2020), and Rusci et al. (2024).

### Paragraph 4
The goal is therefore not a universal benchmark, but regime-specific evaluation bundles whose scope matches the claim being made: fixed wake-word deployment, personalized triggering, and post-deployment adaptation each need different minimum evidence packages.  
Citation placement: end with a cluster citation that mixes benchmark, deployment, personalization, and adaptation papers.

Engineering/data anchors:
- Table 6 should audit which representative papers directly support which kinds of deployment claims.
- Figure 8 should visualize evaluation-coverage fragmentation across streaming, long-form negatives, power, enrollment, open-set rejection, and adaptation cost.

---

## 8. Conclusion

### Paragraph 1
Wake-word and keyword spotting for wearable AI is best understood as a gatekeeping problem in embedded intelligence, where the trigger layer controls when stronger models are activated and how much interaction cost is incurred.  
Citation placement: use a compact closing citation cluster from the most representative system papers, such as Gruenstein et al. (2017); Rybakov et al. (2020); Cioflan et al. (2024).

### Paragraph 2
Seen in this light, the most promising direction is not simply to make wake-word models smaller or more accurate in isolation, but to build trigger systems that are simultaneously energy-efficient, selective, customizable, and stable under post-deployment change.  
Citation placement: close with one personalization citation and one adaptation citation, for example Rusci and Tuytelaars (2023); Rusci et al. (2024).

---

## Recommended Citation Strategy Across the Whole Paper

- Prefer grouped citations when making structural claims about the field.
- Prefer single-paper citations when discussing a concrete mechanism, number, or systems choice.
- Whenever a paragraph introduces a taxonomy split, follow it immediately with at least two representative citations from different sub-lines.
- Whenever a paragraph introduces a trade-off, support it with either a reported metric, a comparative table entry, or a figure reference.

## Minimum Figure/Table Package for a Strong Draft

1. Figure 1: always-on wearable KWS pipeline from microphone to downstream assistant.
2. Table 1: task taxonomy and evaluation dimensions.
3. Table 2: model and pipeline efficiency comparison.
4. Table 3: robustness and false-trigger evaluation coverage.
5. Table 4: personalization and user-defined KWS comparison.
6. Table 5: post-deployment adaptation comparison.
7. Figure 2 or 3: trade-off map across efficiency, rejection, personalization, and adaptation.

## Reading Discipline for Drafting

- Do not draft a section before reading at least the `4–6` core papers assigned to that section.
- For each core paper, record one concrete mechanism, one metric, and one limitation before writing.
- When a section starts to rely on generic claims without reported numbers, pause and return to the literature pool before expanding the prose.
