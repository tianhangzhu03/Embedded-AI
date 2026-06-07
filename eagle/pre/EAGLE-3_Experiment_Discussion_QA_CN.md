# EAGLE-3 实验部分 Discussion Q&A

用途：这份不是正式答辩稿，而是同学提问时的讨论型回答准备。回答时可以先用一句短答接住问题，再补一两句解释，不需要把整段背出来。

## 0. 回答语气原则

可以多用这种开头：

- “我理解这里作者想控制的是……”
- “这个问题我觉得可以从 baseline / lossless / tau 三个角度看。”
- “如果按我的理解，这个实验不是在证明单个数字，而是在证明一个趋势。”
- “这里我没有在主线里展开，但它其实和实验公平性有关。”

尽量避免这种口吻：

- “这个问题很简单。”
- “论文已经说明了。”
- “因为作者就是这么做的。”

## 1. Temperature=0 和 temperature=1 分别是什么意思？

**同学可能问：**  
Table 1 里面为什么要分 temperature=0 和 temperature=1？你前面主线好像没讲 temperature。

**可以这样答：**  
我主线里没有展开 temperature，是因为它更像实验设置而不是方法核心。temperature 可以理解成控制采样随机性的参数。temperature=0 更接近 greedy decoding，也就是每一步基本选概率最高的 token；temperature=1 更接近正常 sampling，输出会更随机一些。

**展开一点：**  
这两个设置的意义是测试方法在不同解码风格下是否都能加速。如果只在 temperature=0 下快，说明它可能只适合比较确定的生成；但 EAGLE-3 在 temperature=1 下也比 EAGLE-2 快，说明它在非贪心采样场景下也有收益。

**English response:**  
I did not emphasize temperature in the main story because it is more of an experimental setting than the core mechanism. Temperature controls how random the decoding is. Temperature 0 is close to greedy decoding, while temperature 1 is closer to normal sampling. The point of Table 1 is to show that EAGLE-3 still improves speedup and accept length under both settings.

## 2. 为什么 temperature=1 下没有和 Medusa / Hydra 等方法比较？

**同学可能问：**  
Table 1 在 temperature=1 下为什么少了一些 baseline？是不是作者选择性比较？

**可以这样答：**  
我觉得这里作者主要是在控制公平性。EAGLE-3 使用严格 speculative sampling 接受规则，所以它保持 lossless，也就是最终采样分布仍然和 target model 一致。但一些方法在 non-greedy sampling 下会放松接受条件来换速度，这样就不再严格保证 lossless。

**展开一点：**  
如果一个方法严格保持目标分布，另一个方法允许改变分布来加速，它们的 speedup 数字就不完全可比。所以作者在 temperature=1 下没有把这些方法放进同一组比较。我会把这理解成实验边界，而不是单纯避开 baseline。

**English response:**  
My understanding is that this is mainly about fairness. EAGLE-3 keeps the strict speculative sampling acceptance rule, so it preserves the target model's sampling distribution. Some other methods relax the acceptance condition under non-greedy sampling, which may improve speed but no longer guarantees lossless acceleration. So comparing those numbers directly would not be fully fair.

## 3. Temperature 会不会影响 speedup？

**同学可能问：**  
temperature 变高以后，为什么 speedup 通常会变低？

**可以这样答：**  
会影响。temperature 越高，采样越随机，target model 可能接受的 token 空间更分散，draft model 更难连续猜中 target 会接受的 token。所以 accept length 往往会下降，speedup 也会下降。

**展开一点：**  
但这也正是 Table 1 下半部分的意义：即使在更随机的 temperature=1 设置下，EAGLE-3 的平均 speedup 和 tau 仍然高于 EAGLE-2。这说明它不是只在 greedy 场景里有效。

**English response:**  
Yes, temperature can affect speedup. A higher temperature makes sampling more random, so the draft model has a harder time proposing tokens that the target model will accept for several steps. That usually lowers accept length, and then speedup also decreases. The important point is that EAGLE-3 still improves over EAGLE-2 even at temperature 1.

## 4. 4.43x / 4.44x 应该怎么说？baseline 是什么？

**同学可能问：**  
你说 4.44x speedup，这个 x 是什么意思？和谁比？

**可以这样答：**  
这里的 x 读作 times。比如 4.44x 可以说成 “four point four four times speedup”，或者 “about 4.44 times faster”。baseline 是同一个 target model 的标准自回归解码，也就是不使用 speculative decoding 的普通 one-token-at-a-time generation。

**展开一点：**  
所以它不是说模型质量提高了 4.44 倍，而是说在相同 target model 和相同解码任务设置下，生成速度大约是 vanilla autoregressive decoding 的 4.44 倍。

**English response:**  
Here, x means times. I would say “four point four four times speedup” or “about 4.44 times faster.” The baseline is standard autoregressive decoding with the same target model, without speculative decoding. So it is a speed ratio, not a quality improvement ratio.

## 5. speedup 和 accept length tau 的关系是什么？

**同学可能问：**  
为什么表里同时报告 speedup 和 tau？看 speedup 不就够了吗？

**可以这样答：**  
speedup 是最终效果，tau 更像原因解释。tau 表示每轮 draft-and-verify 平均有多少 token 被 target 接受。tau 越长，一次昂贵的 target verification 换回的有效 token 越多，所以通常 speedup 会更高。

**展开一点：**  
但 tau 和 speedup 不是完全一一对应，因为 speedup 还受 draft model 开销、GPU 实现、batch size、memory traffic 等影响。所以实验里同时报告两个指标：speedup 说明实际快多少，tau 说明为什么会快。

**English response:**  
Speedup is the final performance metric, while tau explains where the speedup comes from. Tau is the average number of accepted tokens in each draft-and-verify cycle. A larger tau means one target verification produces more useful tokens. But speedup also depends on draft cost, hardware, and implementation overhead, so both metrics are useful.

## 6. Table 1 里面为什么有些任务加速更高，比如 HumanEval？

**同学可能问：**  
为什么代码任务 HumanEval 的 speedup 看起来特别高？

**可以这样答：**  
我觉得这和任务分布有关。代码生成里有很多比较固定的模板、缩进、括号、关键词和常见结构，draft model 更容易连续猜对。所以 accept length 可能更高，speedup 也更明显。

**展开一点：**  
这也说明 speculative decoding 的收益和任务类型有关。越是局部模式稳定、下一个 token 较容易预测的任务，draft model 越容易提出会被接受的 token。

**English response:**  
I think this is related to the task distribution. Code generation often contains repeated patterns, templates, indentation, brackets, and common keywords. That makes future tokens easier for the draft model to predict, so accept length can be higher and speedup becomes larger.

## 7. EAGLE-3 的实验是不是只证明它比 EAGLE-2 调参更好？

**同学可能问：**  
这些提升会不会只是调参或者训练更多数据带来的？

**可以这样答：**  
这个问题很合理，所以作者用了 scaling curve 和 ablation 来分开说明。Figure 1 说明 EAGLE-2 加数据后曲线变平，而 EAGLE-3 继续上升；Table 2 说明去掉 feature constraint 和加入 fused features 都有独立贡献。

**展开一点：**  
如果只是数据更多，EAGLE-2 应该也持续变好。但它没有明显继续涨，所以作者认为瓶颈在结构和训练目标。Table 2 里的 3.16 -> 3.82 -> 4.40 这条线，就是把结构改动拆开看。

**English response:**  
That is a fair question. The paper uses both scaling curves and ablation to separate these factors. Figure 1 shows that EAGLE-2 becomes flat when data increases, while EAGLE-3 keeps improving. Table 2 then shows that removing the feature constraint and adding fused features each contribute to the gain.

## 8. SGLang 实验为什么重要？

**同学可能问：**  
前面已经有 speedup 了，为什么还要做 SGLang？

**可以这样答：**  
前面的 speedup 更像离线解码测试，SGLang 更接近真实 serving 框架。很多 speculative decoding 方法在大 batch 下收益会下降，因为 GPU 已经比较满了，draft 的额外开销可能抵消收益。

**展开一点：**  
SGLang 结果说明 EAGLE-3 不只是离线 benchmark 好看。在 batch size 64 时，EAGLE 接近 baseline，只有 0.99x，但 EAGLE-3 仍有 1.38x。这个结果更接近工程部署中的问题。

**English response:**  
The earlier speedup results are closer to offline decoding tests. SGLang is closer to a real serving framework. This matters because speculative decoding often becomes less effective at large batch sizes, where the GPU is already well utilized. The result shows that EAGLE-3 still gives throughput gain in a more realistic serving setting.

## 9. 为什么 batch size 变大以后 speculative decoding 更难加速？

**同学可能问：**  
为什么 batch size 越大，throughput improvement 越容易下降？

**可以这样答：**  
小 batch 时，GPU 可能没有被完全利用，减少 target forward 的串行调用会明显降低延迟。大 batch 时，GPU 本身已经更忙，矩阵乘法利用率更高，这时候 speculative decoding 额外带来的 draft 计算、调度和验证开销就更容易抵消收益。

**展开一点：**  
所以大 batch 下还能有 1.38x，是比较有意义的。它说明 EAGLE-3 的更高 accept length 足够抵消一部分系统开销。

**English response:**  
At small batch sizes, the GPU may not be fully utilized, so reducing serial target-model calls can clearly reduce latency. At large batch sizes, the GPU is already busy, and the extra draft computation and scheduling overhead can cancel the benefit. That is why maintaining 1.38x at batch size 64 is meaningful.

## 10. 系统实验里为什么没有用 tree structure？这会不会影响结论？

**同学可能问：**  
SGLang / vLLM 实验没有用 tree structure，那是不是低估或者改变了 EAGLE-3？

**可以这样答：**  
会影响绝对数值，所以我会把系统实验理解成一个工程可用性测试，而不是完整复现离线最优设置。论文里说明 SGLang 没用 tree structure，chain length 设为 3；vLLM 也没有用 tree，maximum chain length 是 2。

**展开一点：**  
这意味着系统实验和主表不是完全同一个配置。但它的价值在于说明：即使在简化集成条件下，EAGLE-3 仍然能在 serving 框架里带来吞吐收益。

**English response:**  
Yes, it can affect the absolute numbers. I would interpret the system experiments as deployment-oriented tests rather than the full offline optimal setup. The SGLang experiment disables the tree structure and uses chain length 3. Even under this simplified integration, EAGLE-3 still improves throughput, which supports its practical value.

## 11. EAGLE-3 是否改变 target model 的输出质量？

**同学可能问：**  
如果它生成更快，会不会牺牲输出质量？

**可以这样答：**  
理论上，严格 speculative sampling 的目标就是不改变 target model 的采样分布。也就是说，EAGLE-3 不是让 draft model 直接决定最终输出，而是让 target model 验证和接受。只要接受规则保持严格，输出分布应该和普通 target decoding 一致。

**展开一点：**  
所以这类方法讨论的重点不是 accuracy 或 benchmark score 提高，而是同一个 target model 的推理速度提高。当然真实系统里还要看实现是否严格遵守 acceptance rule。

**English response:**  
In principle, strict speculative sampling is designed to preserve the target model's sampling distribution. The draft model proposes candidates, but the target model verifies them. So the goal is not to improve model quality; the goal is to make the same target model generate faster without changing its output distribution.

## 12. 如果有人追问 temperature=1 的 lossless，怎么接？

**同学可能问：**  
temperature=1 是随机采样，怎么还能 lossless？

**可以这样答：**  
lossless 不是说每一次输出文本都逐字相同，而是说整体采样分布不变。temperature=1 下普通 target model 本来就是按概率分布采样；speculative sampling 的接受和修正规则保证最后采出来的 token 仍然服从 target model 的分布。

**展开一点：**  
所以它不是把随机性去掉，而是在保留随机采样分布的前提下减少 target model 调用次数。这也是为什么作者在 temperature=1 下特别强调严格接受条件和公平比较。

**English response:**  
Lossless does not mean every generated text is identical token by token. It means the overall sampling distribution is preserved. At temperature 1, the target model already samples from a probability distribution. The speculative acceptance and correction rule ensures that the final sampled token still follows the target model's distribution.

## 13. 如果被问“实验部分你觉得最关键的证据是哪一个？”

**同学可能问：**  
这么多实验里，你觉得最关键的是哪一个？

**可以这样答：**  
如果只能选一个主结果，我会选 Table 1，因为它覆盖多个 target models、任务和 temperature，说明 EAGLE-3 的加速不是单点现象。  
如果选一个机制证据，我会选 Table 2 或 Figure 7。Table 2 说明两个结构改动确实有效；Figure 7 说明 training-time test 缓解了多步自反馈中的接受率下降。

**English response:**  
For the main result, I would choose Table 1 because it covers multiple target models, tasks, and temperatures. For mechanism evidence, I would choose Table 2 or Figure 7. Table 2 validates the two design changes, while Figure 7 shows that training-time test helps maintain acceptance across multiple draft steps.

## 14. 一个比较自然的实验部分 discussion 收束

如果有同学问完实验后，你可以这样收束：

**中文：**  
所以我理解实验部分其实在回答三个问题。第一，Table 1 说明 EAGLE-3 在不同模型、任务和 temperature 下整体更快。第二，Table 2 和 Figure 7 说明它为什么更快，主要来自解除 feature regression 约束、多层 feature fusion，以及训练时模拟测试状态。第三，SGLang/vLLM 说明这种更高接受率不只是离线指标，也能转化成 serving 框架里的吞吐收益。

**English:**  
So my reading of the experiments is that they answer three questions. First, Table 1 shows that EAGLE-3 is faster across models, tasks, and temperatures. Second, Table 2 and Figure 7 explain why it is faster: removing the feature constraint, fusing multi-layer features, and training under test-time self-feedback all matter. Third, SGLang and vLLM show that the higher acceptance length can translate into throughput gains in serving frameworks.

