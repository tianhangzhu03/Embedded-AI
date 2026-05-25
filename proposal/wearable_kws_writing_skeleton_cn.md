# Wearable KWS Writing Skeleton（中文版对照骨架）

题目：**Wake-Word and Keyword Spotting for Wearable AI: Personalization, Rejection, and Continual Adaptation Under Ultra-Low-Power Constraints**

这份文档是英文写作骨架的中文对照版本，作用不是替代英文正文，而是帮助你在动笔前先把论点、证据位置和图表任务固定下来。真正成稿时，正文仍应保持 proposal 一致的 ACL 风格：句子克制、论断清晰、以文献和数据为支撑、尽量少用空泛的框架性表述。

## 全文写作约束

- 正文是纯英文，但写作逻辑应先在这里被固定。
- 不使用提示语式表达，不写“本文将……”这类元话语去提醒读者作者在做什么，而是直接写成已经成形的 survey prose。
- 任何任务空间拆分、评测维度设计、系统分层判断，都必须能回到文献池中的具体论文、实验设置或工程约束。
- 只要一段话提出 trade-off，就应尽可能对应至少一个可测量量，例如 FAR、FRR、streaming latency、memory footprint、MACs、power、enrollment cost 或 adaptation overhead。
- 该放图表的地方不能省略。系统图、taxonomy 表、指标对比表和 adaptation 对比表都属于核心内容，而不是排版装饰。

---

## 1. Introduction

### 段落 1
可穿戴 AI 正在把端侧智能从偶发推理推进到持续交互，这一变化使触发层从边缘语音组件变成了系统级关键环节。  
引文位置提示：第一句后放一个面向部署的 mobile KWS 引文，第二句后放一个 always-on pipeline 引文，例如 Gruenstein et al. (2017) 和 Rybakov et al. (2020)。

### 段落 2
在这一场景下，wake-word front end 的质量直接决定更重的下游模块何时被调用、额外算力会被消耗多少，以及设备在日常使用中是否显得可靠而不过度打扰。  
引文位置提示：前半句后可放 contextual KWS 或产品链路相关文献，例如 Michaely et al. (2017)；段尾再补一个低功耗部署文献，例如 Zhang et al. (2017)。

### 段落 3
近年的 on-device assistant 进展并没有削弱触发层的重要性，反而因为下游模型在能耗、时延和隐私成本上的上升，使得错误激活的代价更加明显。  
引文位置提示：先用一两篇系统或模型文献支撑“下游模型更重”这一判断，再用 Gruenstein et al. (2017) 或 Rybakov et al. (2020) 把问题落回 KWS。

### 段落 4
现有研究已经足够丰富，值得形成一篇聚焦综述，但相关工作仍散落在低功耗模型设计、鲁棒性工程、user-defined keyword spotting 和部署后学习等不同语境之中。  
引文位置提示：这里更适合用 cluster citation，而不是单篇引用，例如 Gruenstein et al. (2017); Rusci and Tuytelaars (2023); Cioflan et al. (2024); Rusci et al. (2024)。

图表锚点：
- Figure 1 放在引言末尾，画出从 microphone 输入到 downstream assistant invocation 的完整 always-on pipeline。

---

## 2. Tasks and Metrics

### 段落 1
唤醒词与关键词检测文献经常共享相似术语，但它们实际对应的任务边界并不相同，因此若不先澄清任务定义，后续比较就很容易失真。  
引文位置提示：先用 Speech Commands 作为标准 benchmark 背景，再用一篇 user-defined KWS 文献说明任务已经外扩，例如 Warden (2018); Kim et al. (2019)。

### 段落 2
至少应当区分 fixed wake-word detection、limited-vocabulary keyword spotting、user-defined keyword spotting 和 flexible/open-vocabulary keyword spotting，因为这些设置在监督形式、注册负担、开放集暴露和部署复杂度上都明显不同。  
引文位置提示：如果篇幅允许，可在每一类后各放一篇代表文献；若不方便分散引用，则在段末用 grouped citation，例如 Warden (2018); Mazumder et al. (2021); Jung et al. (2023); Nishu et al. (2023)。

### 段落 3
评测维度同样不能只停留在 aggregate accuracy，因为 always-on 系统真正要承担的是长时间监听下的 false accept 和 false reject 行为、streaming latency、内存与功耗预算，以及注册和更新本身的成本。  
引文位置提示：这里最好同时放三类引文：一个 mobile streaming paper、一个 far-field/robustness paper、一个 false-alarm dataset paper，例如 Rybakov et al. (2020); Wang et al. (2017); Sanchez Deutsch et al. (2023)。

### 段落 4
对于可穿戴设备而言，一个 modest 的 false trigger rate 变化或者 wake-up latency 差异，往往比短语音基准上的小幅 accuracy 提升更接近真实使用体验。  
引文位置提示：用 Sanchez Deutsch et al. (2023) 支撑 FAR 的现实意义，再用 Zhang et al. (2017) 或 Hardy and Badets (2021) 说明低功耗部署的额外约束。

工程与数据锚点：
- 明确定义 FAR 和 FRR。
- 如有需要，直接放一个小公式块：
  - `FAR = N_false_accepts / T_hours`
  - `FRR = N_false_rejects / N_true_triggers`
- Table 1 负责总结任务类型、注册方式与主要评测指标。

---

## 3. Low-Power Pipelines

### 段落 1
可穿戴 wake-word detection 的核心问题并不只是压缩模型大小，而是在持续监听条件下设计一个既能保持响应速度、又能避免不必要计算的触发流水线。  
引文位置提示：句首后立即放 Gruenstein et al. (2017)，再补一个 MCU 或 ultra-low-power 方向文献，如 Zhang et al. (2017) 或 Hardy and Badets (2021)。

### 段落 2
Cascaded architectures 之所以反复出现，是因为它们把高召回率预筛选与更强的后续验证拆开，从而让系统只在声学证据足够强时才花费更多计算。  
引文位置提示：以 Gruenstein et al. (2017) 为主，如提到 second-stage verifier，可补 Michaely et al. (2017)。

### 段落 3
Streaming inference 带来的约束与离线命令分类并不相同，其中包括 frame buffering、state maintenance、decision delay，以及 early detection 和 stable confidence estimation 之间的张力。  
引文位置提示：这一段最好同时放 He et al. (2017), Alvarez and Park (2019), Rybakov et al. (2020)。

### 段落 4
因此，小模型结构如 TDNN、residual CNN 和 transformer-style keyword models 的比较，不应只围绕 recognition performance 展开，还应明确它们在 streaming 和 always-on 执行中的适配能力。  
引文位置提示：用 Myer and Tomar (2018), Kim et al. (2021) 以及 MatchboxNet 或 Keyword Transformer 对应支撑。

### 段落 5
“On-device” 这一表述本身也掩盖了显著的硬件异质性，因为 smartphone、wearable SoC、MCU 和 ultra-low-power audio sensor 面临的是不同级别的 memory hierarchy、compute precision 和 duty-cycle 管理问题。  
引文位置提示：用 Zhang et al. (2017), Hardy and Badets (2021), Rusci et al. (2024) 或 Cioflan et al. (2024) 支撑这一点。

工程与数据锚点：
- Table 2 比较各类架构的参数量、MACs、是否支持 streaming、目标硬件类别。
- Figure 2 画 cascaded always-on pipeline，包括 trigger threshold 和 escalation stage。

---

## 4. Robustness and Rejection

### 段落 1
对于可穿戴助手而言，代价最高的失败模式往往不是漏掉一条指令，而是在长时间监听中不断产生不必要的唤醒，因为 false activation 会直接侵蚀用户信任。  
引文位置提示：首句后放 Sanchez Deutsch et al. (2023)，结尾可补 Michaely et al. (2017) 说明系统后果。

### 段落 2
这一失败模式来自多个来源，包括背景噪声、混响、干扰说话人、电视音频以及与目标短语在声学上相近的词表外输入，而这些因素在传统短语音 benchmark 中通常被明显低估。  
引文位置提示：引用 Wang et al. (2017), Huang et al. (2019), Wu et al. (2020)。

### 段落 3
鲁棒性问题并不完全发生在分类器内部，因为前端增强、远场特征学习和多通道处理本身就会改变 wake-word model 的可用 operating point。  
引文位置提示：Wang et al. (2017) 支撑 trainable front end；Huang et al. (2019) 或 Wu et al. (2020) 支撑 multi-microphone robustness。

### 段落 4
在很多情况下，更恰当的 framing 不是“提高识别率”，而是“更好地拒绝不该通过的输入”，尤其当目标是在不过度保守的情况下抑制 confusable speech 引起的 false positives。  
引文位置提示：主引 Michaely et al. (2017)，若涉及 open-set 行为可向后连接 Rusci and Tuytelaars (2023)。

### 段落 5
现有文献总体上表明，鲁棒性应当以系统层面进行评估，因为真正有意义的问题不是模型能否在隔离条件下识别 wake word，而是一个 always-on pipeline 能否在真实声学暴露下维持可接受的 false-trigger rate。  
引文位置提示：Sanchez Deutsch et al. (2023) 加至少一篇 deployment paper，例如 Rybakov et al. (2020)。

工程与数据锚点：
- Table 3 比较 robustness papers 的 acoustic condition、microphone setting、是否报告 FAR、是否使用长音频评测。
- 若讨论 decision threshold，可配一个 FAR-FRR operating-point 图。

---

## 5. Personalized Triggers

这一节不应写成一篇完整的个性化 KWS 综述。更合适的目标是说明：在更强的端侧助手语境下，trigger design 如何从固定调用入口转向用户指定入口，以及这种转向为什么会同时放大灵活性收益和拒识压力。

### 5.1 Enrollment Regimes
先用三个实际 deployment regime 开场，而不是再做一层很重的 taxonomy：固定 trigger、语音注册的 user-defined trigger、文本或音素指定的 trigger。这里最重要的判断是，trigger 创建越灵活，部署时可用的声学先验通常越弱。  
引文位置提示：Kim et al. (2019), Mazumder et al. (2021), Lee and Cho (2023), Nishu et al. (2023)。

### 5.2 Low-Shot Trigger Learning
Few-shot enrollment、query-by-example 和 metric-learning 可以放在同一个主体小节里讲，核心不是方法名，而是同一个 data-efficiency problem：如何在只有少量用户样本的情况下形成稳定 target，而不引入重训练和高注册负担。  
引文位置提示：Kim et al. (2019), Mazumder et al. (2021), Jung et al. (2023), Wang et al. (2024 的 QbyE graph attentive pooling)。

### 5.3 Text-Specified Triggers
这一节是现代性最强的部分。文本或音素指定降低了 spoken enrollment 的摩擦，更像 assistant-era 的交互方式，但也会削弱 detector 可利用的声学先验，并加重 confusable pronunciation 的问题。  
引文位置提示：Lee and Cho (2023), Nishu et al. (2023), Kim et al. (2024 ParallelKWS), Navon et al. (2023 AdaKWS), Kesavaraj and Vuppala (2024), Ai et al. (2024 MM-KWS)。

### 5.4 Personalization and Rejection
收尾时要明确连回 Section 4。稀缺 enrollment、用户自定义 trigger、以及 text-only trigger specification 都会加重 open-set pressure 和 calibration 难度，因此 personalization 不应只被当作 customization gain，而应和 false-trigger control 一起评估。  
引文位置提示：Rusci and Tuytelaars (2023), Sanchez Deutsch et al. (2023)，以及任何在 confusable negatives 下报告 EER/FAR 的 user-defined paper。

工程与数据锚点：
- 优先用一张聚焦图，而不是再做一张大比较表。
- Figure 4 只服务 5.3，专门解释 text-specified triggers 如何降低 enrollment friction，同时提高 rejection difficulty。
- 如果文献给了 shot-scaling 曲线，只提取一张紧凑小图，不再做目录式表格。

---

## 6. Post-Deployment Adaptation

本节目标：
不要把它写成泛泛的 continual learning 小综述。本节真正要回答的是：当下游 assistant 变得更重、更贵之后，一个部署后逐渐漂移的 trigger 为什么更难容忍，以及在极低功耗设备上“谨慎地适应”是否值得。

建议的小标题：
- `6.1 Why Static Triggers Drift`
- `6.2 Lightweight On-Device Updates`
- `6.3 Weak Supervision and Self-Learning`
- `6.4 When Adaptation Is Worth It`

### 6.1 Why Static Triggers Drift
先从最实际的问题起笔：一个离线训练好的 trigger 在部署后仍可能因为噪声变化、说话人变化、佩戴位置变化或家庭环境变化而退化。  
引文位置提示：Shah et al. (2020) 用于数据异质性，Cioflan et al. (2022, 2024) 用于环境与设备侧漂移。

这一小节还要把 Section 5 和 Section 6 接起来：个性化 trigger 并不会因为注册完成就结束，真正困难的是它在长期使用中还能不能维持稳定。  
引文位置提示：轻轻回扣 Rusci and Tuytelaars (2023)，然后进入 adaptation 文献。

### 6.2 Lightweight On-Device Updates
第一块技术主体不要按算法大全来写，而要按“更新范围”来写。重点比较更新大 backbone 的方法，和只更新小组件（如 projections、embeddings、domain-specific heads）的方法。  
引文位置提示：以 Cioflan et al. (2024) 和 Cioflan et al. (2022) 为核心。

这里真正的工程问题不是“能不能涨点数”，而是：在 always-on 设备上，这样的提升是否值得它带来的 memory、update time 和 energy 成本。  
引文位置提示：明确写进 Cioflan et al. (2024) 和 Cioflan et al. (2022) 里报告的低内存、低能耗、更新时间和增益。

### 6.3 Weak Supervision and Self-Learning
第二块技术主体写没有标签或标签极弱的部署后适应，也就是 pseudo-labeling、similarity-based retention 和 deployment audio 驱动的 incremental refinement。  
引文位置提示：以 Rusci et al. (2024) 为中心，并与 Cioflan et al. (2024) 这种有标注更新形成对照。

这一小节不要把 self-learning 写得太乐观。它的价值恰恰在于揭示了 assistant-era 的矛盾：降低人工校准成本的同时，也更容易引入 confirmation bias 和错误累积。  
引文位置提示：Rusci et al. (2024) 同时承担“提升数据”和“风险来源”这两个角色。

### 6.4 When Adaptation Is Worth It
结尾不要只停在“怎么适应”，而要提升成“什么时候适应值得”。一个 wearable trigger 不应该因为 adaptation 可用就默认更新，而应该在漂移是持续的、收益足够大、且更新代价低于长期维持错误 trigger 的代价时才更新。  
引文位置提示：综合 Shah et al. (2020), Cioflan et al. (2024), Rusci et al. (2024)。

这里也是把 assistant-era 动机重新扣回来的最佳位置。部署后适应之所以值得关注，不只是因为它能恢复 accuracy，还因为它可能减少把错误唤醒一路传递到更重 downstream models 的次数。  
引文位置提示：与引言和 Section 4 做简短回扣，不必再引入新的论文。

工程与图表锚点：
- `Figure 5` 建议用重绘后的文献数据图，而不是机制图。最佳选择是 Cioflan et al. (2024) 或 Cioflan et al. (2022) 里的 before/after adaptation 曲线或柱状图，旁边只加一个很小的 memory / energy / update time 注释。
- `Figure 6` 可以用 Rusci et al. (2024) 或 Cioflan et al. (2024) 的趋势图重绘：例如 performance gain 随 user samples、pseudo-labeled samples 或 update budget 的变化。它的作用是说明 adaptation 不是“免费收益”，且收益不会线性增长。
- `Table 5` 保持小而硬，尽量定量。推荐列：`Method`, `Update target`, `Supervision`, `Hardware`, `Reported gain`, `Reported cost`。

图表选择建议：
- 这一节优先使用“重绘后的曲线图/柱状图/对比表”，不要再放机制图。
- 比起网站截图，更适合直接用论文里的结果图重绘，因为这节核心是“收益与代价”。

---

## 7. Evaluation Challenges

### 段落 1
wearable KWS 的评测问题，并不在于每个 benchmark 都太窄；大多数 benchmark 本来就是为特定问题设计的。真正的问题是，很多 deployment-facing 结论来自评测范围明显窄于真实 wearable operating condition 的实验设置。  
引文位置提示：Warden (2018) 用于 benchmark 基线背景，Sanchez Deutsch et al. (2023) 用于 realistic FAR evaluation 的必要性。

### 段落 2
Table 6 应被看作 scope audit，而不是完整性排名：clip benchmark、streaming system paper、FAR dataset、personalization 和 adaptation paper 各自照亮的是 deployment problem 的不同切片。  
引文位置提示：这里适合用 grouped citation，跨越前面几章的代表工作，例如 Rybakov et al. (2020); Rusci and Tuytelaars (2023); Cioflan et al. (2024)。

### 段落 3
Figure 8 需要把这种 fragmentation 直接可视化：问题不是“没人测”，而是很多关键量分散在不同 paper 里，而且 operating-point 假设彼此不同。  
引文位置提示：Jung et al. (2023), Rusci and Tuytelaars (2023), Rybakov et al. (2020), Rusci et al. (2024)。

### 段落 4
因此，目标不应是一个 universal benchmark，而应是 regime-specific evaluation bundles：fixed wake-word deployment、personalized trigger、post-deployment adaptation 各自需要不同但最小充分的证据包。  
引文位置提示：段末用 benchmark、deployment、personalization 和 adaptation 混合的 cluster citation。

工程与数据锚点：
- Table 6 用来审计不同 paper 到底直接支持哪些 deployment claim。
- Figure 8 用来展示 streaming、long-form negatives、power、enrollment、open-set rejection、adaptation cost 等维度的覆盖碎片化。

---

## 8. Conclusion

### 段落 1
对 wearable AI 而言，wake-word and keyword spotting 最适合被理解为 embedded intelligence 中的 gatekeeping problem，因为触发层决定了更强模型何时被调用，以及整条交互链路需要承担多少额外成本。  
引文位置提示：结尾可用最具代表性的系统论文做 compact cluster citation，例如 Gruenstein et al. (2017); Rybakov et al. (2020); Cioflan et al. (2024)。

### 段落 2
在这一视角下，最值得期待的方向并不是把 wake-word model 单独做得更小或更准，而是把触发系统做成一个同时具备低能耗、低误触、可定制且能在部署后稳定变化的整体机制。  
引文位置提示：结尾可放一篇 personalization 文献加一篇 adaptation 文献，例如 Rusci and Tuytelaars (2023); Rusci et al. (2024)。

---

## 全文引文策略建议

- 结构性判断尽量使用 grouped citations。
- 机制、数字和系统选择尽量使用单篇引用。
- 只要一段引入 taxonomy split，后面立刻补至少两篇代表论文。
- 只要一段谈 trade-off，就至少落到一个 reported metric、一项表格条目或一个图表引用上。

## 最小图表包

1. Figure 1：从 microphone 到 downstream assistant 的 always-on pipeline。
2. Table 1：任务 taxonomy 与评测维度。
3. Table 2：模型与 pipeline 的效率对比。
4. Table 3：鲁棒性与 false-trigger 评测覆盖。
5. Table 4：个性化与 user-defined KWS 对比。
6. Table 5：部署后 adaptation 方法对比。
7. Figure 2 或 Figure 3：efficiency、rejection、personalization、adaptation 四维 trade-off map。

## 阅读纪律

- 每一节开写前，先把该节对应的 `4–6` 篇核心论文读完。
- 每读完一篇核心论文，至少记下一个具体机制、一个关键指标和一个明显局限。
- 如果某一节开始依赖泛泛判断而缺少具体数字，应当先回到文献池，再继续扩写正文。
