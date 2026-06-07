# EAGLE-3 机制页讲解 Notes

用途：排练时对照当前 `eagle-pre.pptx` 初稿页码使用。原则是：文字页先给结论，机制页只选图里的关键区域讲，不逐格读完整张图。

注意：这里的页码按你当前 PPT 初稿写；如果之后按大纲删除或移动页面，建议只改页码，不改每页讲法。

## Slide 4 - Scaling Curve Evidence

核心任务：用 Figure 1 引出“旧方法卡住，新方法有必要”。

重点看哪里：

- 先看红线 EAGLE-2：数据从 1x 到 8x，speedup 和 accept length 基本变平。
- 再看蓝线 EAGLE-3：数据增加时仍然上升。
- 上图是 speedup，下图是 accept length，两者一起说明不是单纯计时噪声。

建议讲法：

> This is the motivation of the paper. If more data cannot improve EAGLE-2 much, the bottleneck is probably not just data size. EAGLE-3 changes the architecture so that more training data can still turn into longer accepted drafts and higher speedup.

不要展开：

- 不要在这里细讲 EAGLE-3 的两个改动，后面会讲。
- 不要把 scaling law 说成严格数学定律，说成 observed scaling trend 更稳。

过渡句：

> To understand why this matters, we first need to see where the inference cost comes from.

## Slide 6 - Where GPU Time Is Spent

核心任务：解释为什么普通 LLM 解码慢，以及为什么“减少 target forward 次数”有价值。

重点看哪里：

- Panel A：一次 target forward 的大结构，embedding -> decoder layers -> LM head。
- Panel B：HBM memory、model weights、KV cache，强调 memory traffic。
- Panel C：普通自回归生成 4 个 token，要做 4 次 target forward。

建议讲法：

> The key point is not that one forward pass becomes free. The target model is still expensive. The issue is that vanilla decoding repeats this expensive path once per token, including weight reads, KV-cache access, and kernel launches.

可以补一句：

> In small-batch decoding, the GPU is often waiting on memory traffic, so repeated target forwards become a latency bottleneck.

不要展开：

- 不要解释每个 Transformer block 的数学细节。
- 不要把 FLOPs 和 bandwidth 讲太深，听众只需要知道“重复调用很贵”。

过渡句：

> Speculative sampling tries to reduce how many serial target forwards are needed per output token.

## Slide 8 - Speculative Sampling Mechanism

核心任务：讲清楚 speculative sampling 的基本交易：便宜草稿 + 昂贵验证。

重点看哪里：

- Top row：ordinary decoding，4 个 token 需要 4 次 target forward。
- Bottom left：cheap draft model 先猜 A/B/C/D。
- Bottom middle：target model 一次 forward 并行验证多个位置。
- Bottom right：从左到右接受，D 被拒绝时后面丢掉。
- 最下面公式：`1 target forward + draft cost -> tau accepted tokens`。

建议讲法：

> The draft model is allowed to guess. The target model is still the judge. If A, B, C are accepted, one expensive verification gives us three useful tokens. If the draft is rejected early, the draft computation is wasted.

强调 trade-off：

- Draft model 必须便宜。
- Accept length `tau` 必须足够大。
- 严格接受规则保证 target distribution 不被改写。

不要展开：

- 不要现场推 acceptance probability 公式。
- 不要细讲 residual distribution，除非被问。

过渡句：

> EAGLE starts from this framework, but changes where the draft information comes from.

## Slide 10 - EAGLE vs Standard Speculative Sampling

核心任务：说明 EAGLE 相比普通 speculative sampling 的关键变化：从 token-space draft 转到 feature-space draft。

重点看哪里：

- 如果整张图都在：优先讲 Panel C，其他部分一句带过。
- 左侧 Standard speculative sampling：small draft model independently predicts tokens。
- 右侧 EAGLE：target model top-layer features -> EAGLE draft model -> predicted feature -> LM head -> token distribution。
- 底部结论：EAGLE uses target-model features, but feature prediction creates a constraint。

建议讲法：

> Standard speculative sampling asks a small model to imitate the target model from outside. EAGLE gives the draft model a stronger starting point: the target model's own top-layer features. This improves draft quality, but it also forces the draft model to predict future target features.

如果时间紧：

只讲右侧 EAGLE pipeline：

> The draft model does not directly output tokens. It predicts the next feature, and the target LM head maps that feature to token probabilities.

不要展开：

- Temperature / greedy / non-greedy 如果前面没讲过，只用一句：strict acceptance keeps the distribution lossless。
- 不要同时讲 Panel A/B/C 三块，否则这页会超时。

过渡句：

> This feature-level design is useful at first, but it becomes the key bottleneck when we scale training data.

## Slide 12 - Hidden Features: Useful Signal, Then a Bottleneck

核心任务：解释 hidden feature 为什么一开始有用，为什么后来卡住。

重点看哪里：

- Panel A：hidden feature 是 LM head 前的内部向量，包含 target model 已经算出的信息。
- Panel B：EAGLE 的 feature regression objective，`L_fea` 强制 predicted feature 接近真实 future feature。
- Panel C：最终目标其实是 high accept length，但 feature matching 是额外约束。
- 底部对比表：EAGLE input/output/loss/risk vs EAGLE-3。

建议讲法：

> Hidden features are a good signal because they already contain the target model's internal understanding. But EAGLE asks the draft model to do two jobs: produce acceptable tokens and reconstruct the target model's future hidden feature. The second job is stricter than what we actually need.

可以用类比：

> It is like asking a student not only to reach the right room, but also to copy the teacher's exact route.

不要展开：

- 不要解释 hidden feature 的每个维度含义。
- 不要细讲 full-rank LM head，听众会被带偏。

过渡句：

> EAGLE-3's design is basically: remove the unnecessary route-copying requirement, and give the draft model better maps.

## Slide 14 - EAGLE-3 Two Changes

核心任务：把 EAGLE-3 的两个核心改动讲成“一松一补”。

重点看哪里：

- 左上 Before EAGLE：feature regression loss `L_fea` 被强制使用。
- 左下 EAGLE-3：输出变成 token-oriented vector `a`，loss 只保留 token loss。
- 右侧 multi-layer feature fusion：low/mid/high features concat + FC -> `g_t`。
- 底部教学楼类比：EAGLE copy exact route，EAGLE-3 use maps from multiple floors。

建议讲法：

> There are two changes. First, EAGLE-3 removes feature regression, so the draft output no longer needs to imitate the exact target hidden feature. Second, it fuses low-, middle-, and high-level target features, so the draft model receives richer information than just the final top-layer feature.

一句话总结：

> Output becomes freer, input becomes richer.

解释 “unconstrained”：

> Unconstrained does not mean random. The vector still goes through the target LM head, so it must be useful for predicting accepted tokens.

不要展开：

- 不要把底部教学楼图讲太久，20 秒足够。
- 不要在这页讲 Figure 5 的 `g/a/e` step-by-step，否则会变冗余。

过渡句：

> Once the draft model starts using its own generated vectors in later steps, training also has to simulate that situation.

## Slide 15 - Training-Time Test

核心任务：说明为什么训练时要模拟测试时的自反馈输入。

重点看哪里：

- 左侧 bullet：later draft steps consume earlier draft outputs `a`。
- 右侧 Figure 3：上方 EAGLE training/test 不一致；下方 EAGLE-3 training/test 都包含自反馈。
- 关键视觉：红色 training-time test 箭头，把 Step 1 的 output 喂到 Step 2。

建议讲法：

> At test time, after the first draft step, the true target feature for a newly drafted token does not exist yet. The model has to use its own generated vector as input. If training never exposes the model to that situation, Step 2 will see out-of-distribution inputs.

一句话总结：

> Training-time test makes training look like inference.

不要展开：

- 不要讲 Figure 6 的 mask，除非有人问。
- 不要重新讲 Figure 5 的完整 pipeline，只说 Step 2 uses previous draft output。

过渡句：

> With the method established, the experiments ask three questions: is it faster, which change matters, and does it work in a serving framework?

## Slide 16 - Experiment 1: Main Results

核心任务：证明 EAGLE-3 在主要 target models 上整体更快。

重点看哪里：

- 只看右侧 Table 1 的 mean speedup / tau，不要读五个任务。
- LLaMA-Instruct 3.1 8B：3.23x / 4.11 -> 4.44x / 6.23。
- LLaMA-Instruct 3.3 70B：2.85x / 3.78 -> 4.12x / 5.88。
- DeepSeek-R1-Distill-LLaMA 8B：3.26x / 3.92 -> 4.16x / 5.84。

建议讲法：

> The main result is consistent: EAGLE-3 has both higher speedup and higher accept length. The accept length is especially important because it tells us each target verification returns more useful tokens.

不要展开：

- 不要逐任务读 MT-bench/HumanEval/GSM8K。
- 不要讲 temperature=1，除非后面被问。

过渡句：

> The next question is whether this comes from the two proposed design changes.

## Slide 17 - Experiment 2: Ablation

核心任务：证明两个设计改动都有贡献。

重点看哪里：

- EAGLE-2 baseline：3.16x / 4.05。
- Remove feature constraint：3.82x / 5.37。
- Add fused features：4.40x / 6.13。

建议讲法：

> This table turns the method into a step-by-step argument. Removing feature constraint already gives a large gain, so feature regression was indeed restrictive. Fused features add another gain, showing that richer input information also matters.

一句话总结：

> The improvement is not a single trick; both output freedom and input richness contribute.

不要展开：

- 不要同时讲 GSM8K 全部数字，除非要补一句趋势一致。

过渡句：

> Finally, the paper checks whether the speedup survives in a real serving framework.

## Slide 18 - Experiment 3: SGLang Throughput

核心任务：证明 EAGLE-3 不是只在离线 benchmark 上好看。

重点看哪里：

- Table 3：batch size 64，EAGLE = 0.99x，EAGLE-3 = 1.38x。
- Table 3：batch size 24，EAGLE 已经低于 baseline，EAGLE-3 还有 1.39x。
- Table 4：bs=1 absolute throughput，158.34 -> 244.10 -> 373.25 tokens/s。

建议讲法：

> Large batch is harder for speculative decoding because the GPU is already more fully utilized. EAGLE becomes close to baseline, but EAGLE-3 still keeps a clear throughput gain. At batch size 1, the absolute throughput also improves strongly.

注意边界：

- 系统实验没有使用 tree structure。
- Chain length 是固定的，所以不是完整 offline setting。

过渡句：

> These numbers are strong, but they also define the paper's limitations.

## Slide 19 - Limitations and Future Work

核心任务：成熟地收住，不让听众觉得你只是在复述作者结论。

重点讲三点：

- 没有测 405B/671B 级别模型。
- 系统实验关闭 tree structure，和完整 EAGLE-3 设置不同。
- 训练成本、显存、能耗、prompt length 分布没有充分展开。

建议讲法：

> These limitations do not invalidate the method. They mainly show where more deployment evidence is still needed.

## Slide 20 - Takeaway

核心任务：把全篇回到一条主线。

建议讲法：

> EAGLE-3 keeps the target model fixed and speeds up generation by making the draft model more effective. The key insight is that feature prediction was useful in EAGLE, but it became a scaling bottleneck. EAGLE-3 removes that constraint, uses richer multi-layer features, and trains the draft model under self-feedback, which leads to higher accept length and speedup.

最后一句可用类比：

> Instead of copying the teacher's exact internal route, the draft model learns to use richer maps and reach the same accepted token faster.
