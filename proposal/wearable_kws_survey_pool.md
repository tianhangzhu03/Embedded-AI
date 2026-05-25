# Wearable KWS Survey Pool

面向题目：**面向可穿戴 AI 的唤醒词与关键词检测：极低功耗条件下的个性化、拒识与持续自适应**

## 1. 题目边界先锁死

这份综述池只收以下几类文献：

- 端侧 / on-device / embedded / low-power / always-on 的 wake-word 或 keyword spotting
- 个性化、user-defined keyword、few-shot customization、open-set rejection
- 部署后适应：federated / on-device adaptation / self-learning / domain adaptation
- 与真实部署强相关的系统问题：功耗、流式推理、false accept / false reject、真实噪声、MCU 约束

这份综述池暂时不主动扩展到：

- 泛化的 ASR 大模型
- 纯云端语音触发
- 泛化的 audio event detection
- 不面向端侧部署的纯算法 paper

## 2. 质量分层规则

- `Tier A`：直接命中你的题目，且是高价值核心文献。优先是 peer-reviewed，或已经成为这个方向的事实标准文献。
- `Tier B`：高质量支撑文献。可能更偏某个子问题、系统背景或相邻任务，但能直接服务你的综述框架。
- `Tier C`：前沿观察 / 预印本 / 工业研究页面。适合用来补最近两年的趋势和未来方向，但不适合撑起综述主干。

## 3. 三周阅读顺序建议

### Week 1: 先立“问题骨架”

先读这些，建立对部署问题的基本认识：

1. Speech Commands
2. Hello Edge
3. A Cascade Architecture for Keyword Spotting on Mobile Devices
4. End-to-End Streaming Keyword Spotting
5. Streaming Keyword Spotting on Mobile Devices
6. Trainable Frontend for Robust and Far-Field Keyword Spotting
7. Keyword Spotting for Google Assistant Using Contextual Speech Recognition
8. Query-by-Example On-Device Keyword Spotting

### Week 2: 聚焦你题目最关键的三条线

- 个性化 / user-defined：Few-Shot, Metric Learning, Open-Set
- 拒识 / false alarm：open-set, contextual rejection, realistic FAR benchmark
- 部署后适应：domain adaptation, self-learning, on-device learning

### Week 3: 开始写综述结构，而不是继续无上限加 paper

- 确定 `4` 个一级章节
- 每个章节保留 `4-6` 篇核心 paper
- 其余 paper 只作为 supporting citation，不再平均用力

## 4. 综述池主体

下面这版是一个**高质量初始池**，总量控制在 `35` 篇左右，足够支撑你第一轮综述搭架子。

---

## A. Foundations, Streaming, and Low-Power Pipelines

### A1. 必读核心

1. `Tier A` Pete Warden. *Speech Commands: A Dataset for Limited-Vocabulary Speech Recognition*. arXiv 2018.  
   Link: https://arxiv.org/abs/1804.03209  
   用途：这是端侧 KWS 最常见的标准数据集与评测起点。即便你最后会批评它不真实，也必须先知道大家是怎么开始比较模型的。

2. `Tier A` Yundong Zhang, Naveen Suda, Liangzhen Lai, Vikas Chandra. *Hello Edge: Keyword Spotting on Microcontrollers*. arXiv 2017.  
   Link: https://arxiv.org/abs/1711.07128  
   用途：MCU 场景下的经典起点，帮你把“极低功耗”从一句口号落到具体模型和资源约束上。

3. `Tier A` Alexander Gruenstein, Raziel Alvarez, Chris Thornton, Mohammadali Ghodrat. *A Cascade Architecture for Keyword Spotting on Mobile Devices*. NeurIPS 2017.  
   Link: https://research.google/pubs/a-cascade-architecture-for-keyword-spotting-on-mobile-devices/  
   用途：理解“always-on 前端 + 后续更重模型”这条经典部署路线，非常贴你的综述题目。

4. `Tier A` Yanzhang He, Rohit Prabhavalkar, Kanishka Rao, Wei Li, Anton Bakhtin, Ian McGraw. *Streaming Small-Footprint Keyword Spotting Using Sequence-to-Sequence Models*. ASRU 2017.  
   Link: https://research.google/pubs/streaming-small-footprint-keyword-spotting-using-sequence-to-sequence-models/  
   用途：看 streaming、小模型、开放词组检测三者如何结合。

5. `Tier A` Raziel Alvarez, Hyun Jin Park. *End-to-End Streaming Keyword Spotting*. ICASSP 2019.  
   Link: https://research.google/pubs/end-to-end-streaming-keyword-spotting/  
   用途：串起从传统 pipeline 到 end-to-end streaming KWS 的演进。

6. `Tier A` Oleg Rybakov, Natasha Kononenko, Niranjan Subrahmanya, Mirko Visontai, Stella Marie Laurenzo. *Streaming Keyword Spotting on Mobile Devices*. Interspeech 2020.  
   Link: https://research.google/pubs/streaming-keyword-spotting-on-mobile-devices/  
   用途：直接讨论 mobile deployment 上 latency 与 accuracy trade-off，属于你综述的主干 paper。

7. `Tier A` Byeonggeun Kim, Simyung Chang, Jinkyu Lee, Dooyong Sung. *Broadcasted Residual Learning for Efficient Keyword Spotting*. Interspeech 2021.  
   Link: https://www.qualcomm.com/research/artificial-intelligence/papers-with-code/paper-10  
   用途：高效模型设计的重要代表，后面你写“效率不是只有 DS-CNN”时会用到。

### A2. 强支撑

8. `Tier B` Samuel Myer, Vikrant Singh Tomar. *Efficient Keyword Spotting Using Time Delay Neural Networks*. arXiv 2018.  
   Link: https://arxiv.org/abs/1807.04353  
   用途：帮助你补足另一条经典小模型路线。

9. `Tier B` Emmanuel Hardy, Franck Badets. *An Ultra-low Power RNN Classifier for Always-On Voice Wake-Up Detection Robust to Real-World Scenarios*. tinyML 2021 Poster.  
   Link: https://openreview.net/forum?id=_Qtnx5BY6ZT  
   用途：如果你想把“极低功耗”写得更硬，这篇很有价值，尤其适合和 MCU / wake-up sensor 叙事相连。

---

## B. Robustness, Rejection, and Realistic False-Alarm Evaluation

### B1. 必读核心

10. `Tier A` Yuxuan Wang, Pascal Getreuer, Thad Hughes, Richard F. Lyon, Rif A. Saurous. *Trainable Frontend for Robust and Far-Field Keyword Spotting*. ICASSP 2017.  
    Link: https://research.google/pubs/trainable-frontend-for-robust-and-far-field-keyword-spotting/  
    用途：帮助你把“前端声学处理”写进综述，而不是只盯着 classifier。

11. `Tier A` Assaf Michaely, Carolina Parada, Frank Zhang, Gabor Simko, Petar Aleksic. *Keyword Spotting for Google Assistant Using Contextual Speech Recognition*. ASRU 2017.  
    Link: https://research.google/pubs/keyword-spotting-for-google-assistant-using-contextual-speech-recognition/  
    用途：这是“如何减少误触发”最贴近真实产品链路的一类工作，强烈建议保留。

12. `Tier A` Ivan Lopez-Espejo, Zheng-Hua Tan, Jesper Jensen. *A Novel Loss Function and Training Strategy for Noise-Robust Keyword Spotting*. IEEE/ACM TASLP 2021.  
    Link: https://doi.org/10.1109/TASLP.2021.3092567  
    用途：写 noise robustness 时，能避免你的综述只停留在工程 tricks。

### B2. 强支撑

13. `Tier B` Yiteng Huang, Turaj Zakizadeh Shabestary, Alex Gruenstein. *Hotword Cleaner: Dual-Microphone Adaptive Noise Cancellation With Deferred Filter Coefficients for Robust Keyword Spotting*. ICASSP 2019.  
    Link: https://research.google/pubs/hotword-cleaner-dual-microphone-adaptive-noise-cancellation-with-deferred-filter-coefficients-for-robust-keyword-spotting/  
    用途：适合写双麦克风、前端降噪与 wake-word 的结合。

14. `Tier B` Jilong Wu, Yiteng Huang, Hyun-Jin Park, Niranjan Subrahmanya, Patrick Violette. *Small Footprint Multi-channel Keyword Spotting*. Odyssey 2020.  
    Link: https://www.isca-archive.org/odyssey_2020/wu20_odyssey.html  
    用途：对应可穿戴设备可能出现的多麦场景，属于很实用的 robustness 支撑文献。

15. `Tier B` Sergi Sanchez Deutsch, Ivan Huerta Casado, Josep Escrig Escrig. *A Real-World Dataset for Benchmarking False Alarm Rate in Keyword Spotting*. CCIA 2023.  
    Link: https://doi.org/10.3233/FAIA230695  
    用途：这是你写“Google Speech Commands 不足以代表真实 FAR 问题”时很重要的一篇。

### B3. 选择性补充

16. `Tier C` Yiteng Huang, Turaj Shabestary, Alexander Gruenstein, Li Wan. *Multi-Microphone Adaptive Noise Cancellation for Robust Hotword Detection*. Interspeech 2019.  
    Link: https://doi.org/10.21437/Interspeech.2019-3006  
    用途：和 Hotword Cleaner 方向接近，二选一深读即可。

---

## C. Personalization and User-Defined / Flexible Keyword Spotting

### C1. 必读核心

17. `Tier A` Byeonggeun Kim, Mingu Lee, Jinkyu Lee, Yeonseok Kim, Kyuwoong Hwang. *Query-by-Example On-Device Keyword Spotting*. ASRU 2019.  
    Link: https://doi.org/10.1109/ASRU46091.2019.9004014  
    用途：这是 user-defined / personalized wake word 检测非常关键的一篇，必须读。

18. `Tier A` Mark Mazumder, Colby Banbury, Josh Meyer, Pete Warden, Vijay Janapa Reddi. *Few-Shot Keyword Spotting in Any Language*. Interspeech 2021.  
    Link: https://arxiv.org/abs/2104.01454  
    用途：如果你要写“少量注册样本”的路线，这篇是最直接的起点之一。

19. `Tier A` Jaemin Jung, Youkyum Kim, Jihwan Park, Youshin Lim, Byeong-Yeol Kim, Youngjoon Jang, Joon Son Chung. *Metric Learning for User-Defined Keyword Spotting*. ICASSP 2023.  
    Link: https://doi.org/10.1109/ICASSP49357.2023.10096596  
    用途：user-defined KWS 这条线的重要代表，尤其适合用来写“为什么 closed-set KWS 不够”。

20. `Tier A` Manuele Rusci, Tinne Tuytelaars. *Few-Shot Open-Set Learning for On-Device Customization of KeyWord Spotting Systems*. Interspeech 2023 / arXiv 2023.  
    Link: https://arxiv.org/abs/2306.02161  
    用途：这篇几乎直接踩中你的题目交叉点：on-device customization + open-set rejection。

21. `Tier A` Yong-Hyeok Lee, Namhyun Cho. *PhonMatchNet: Phoneme-Guided Zero-Shot Keyword Spotting for User-Defined Keywords*. Interspeech 2023.  
    Link: https://doi.org/10.21437/Interspeech.2023-597  
    用途：帮助你把 few-shot 之外的 zero-shot / text-guided 路线也纳入进来。

### C2. 强支撑

22. `Tier B` Theodore Bluche, Mael Primet, Thibault Gisselbrecht. *Small-Footprint Open-Vocabulary Keyword Spotting with Quantized LSTM Networks*. arXiv 2020.  
    Link: https://arxiv.org/abs/2002.10851  
    用途：这是 open-vocabulary KWS 非常有代表性的轻量模型思路，虽然是 preprint，但很值得保留。

23. `Tier B` Kumari Nishu, Minsik Cho, Paul Dixon, Devang Naik. *Flexible Keyword Spotting based on Homogeneous Audio-Text Embedding*. arXiv 2023 / Apple ML Research 2024.  
    Link: https://arxiv.org/abs/2308.06472  
    用途：如果你想把“文本注册”而不是“语音注册”的路线讲清楚，这篇很关键。

24. `Tier B` Youkyum Kim, Jaemin Jung, Jihwan Park, Byeong-Yeol Kim, Joon Son Chung. *Bridging the Gap between Audio and Text using Parallel-attention for User-defined Keyword Spotting*. arXiv 2024.  
    Link: https://arxiv.org/abs/2408.03593  
    用途：这是 audio-to-text enrollment 方向更直接的一篇，适合放在“降低注册摩擦”的小节中，与 homogeneous audio-text embedding 形成对照。

25. `Tier B` Aviv Navon, Aviv Shamsian, Neta Glazer, Gill Hetz, Joseph Keshet. *Open-vocabulary Keyword-spotting with Adaptive Instance Normalization*. arXiv 2023.  
    Link: https://arxiv.org/abs/2309.08561  
    用途：open-vocabulary KWS 的代表性方法之一，适合支撑“文本指定 trigger 不是简单的 few-shot 替代”这一论点。

26. `Tier B` Kesavaraj V, Anil Kumar Vuppala. *Open vocabulary keyword spotting through transfer learning from speech synthesis*. arXiv 2024.  
    Link: https://arxiv.org/abs/2404.03914  
    用途：这篇很适合补充 audio-text mismatch 这一技术难点，也能让 flexible trigger creation 的叙事更完整。

27. `Tier B` Zhenyu Wang, Shuyu Kong, Li Wan, Biqiao Zhang, Yiteng Huang, Mumin Jin, Ming Sun, Xin Lei, Zhaojun Yang. *Query-by-Example Keyword Spotting Using Spectral-Temporal Graph Attentive Pooling and Multi-Task Learning*. arXiv 2024.  
    Link: https://arxiv.org/abs/2409.00099  
    用途：这是 query-by-example 路线较新的系统化工作，适合补强 personalized trigger 不是 2019 年后就停住了这一点。

28. `Tier B` Kumari Nishu, Minsik Cho, Devang Naik. *SLiCK: Exploiting Subsequences for Length-Constrained Keyword Spotting*. arXiv 2024.  
    Link: https://arxiv.org/abs/2409.09067  
    用途：近两年 user-defined KWS 中较新的一条思路，适合放在“最新趋势”部分。

### C3. 选择性补充

29. `Tier C` Zhiqi Ai, Zhiyong Chen, Shugong Xu. *MM-KWS: Multi-modal Prompts for Multilingual User-defined Keyword Spotting*. arXiv 2024.  
    Link: https://arxiv.org/abs/2406.07310  
    用途：这是 multimodal enrollment 方向最值得保留的一篇，适合放在 personalized trigger 的结尾，作为 assistant-era flexible trigger 的前沿信号。

30. `Tier C` Zhiming Wang, Xiaolong Li, Jun Zhou. *Small-Footprint Keyword Spotting Using Deep Neural Network and Connectionist Temporal Classifier*. arXiv 2017.  
    Link: https://arxiv.org/abs/1709.03665  
    用途：这篇较早，但它很适合补“customized trigger words”并非近年才出现，而是在小模型语音触发里一直存在的隐线。

31. `Tier C` Raphael Tang, Jaejun Lee, Afsaneh Razi, Julia Cambre, Ian Bicking, Jofish Kaye, Jimmy Lin. *Howl: A Deployed, Open-Source Wake Word Detection System*. arXiv 2020.  
    Link: https://arxiv.org/abs/2008.09606  
    用途：如果你想补一个 open-source deployment 视角，这篇有实际意义，但不必作为主干。

---

## D. Post-Deployment Adaptation and On-Device Learning

### D1. 必读核心

26. `Tier A` Aishanee Shah, Andrew Hard, Cameron Nguyen, Ignacio Lopez Moreno, Kurt Partridge, Niranjan Subrahmanya, Pai Zhu, Rajiv Mathews. *Training Keyword Spotting Models on Non-IID Data with Federated Learning*. Interspeech 2020.  
    Link: https://research.google/pubs/training-keyword-spotting-models-on-non-iid-data-with-federated-learning/  
    用途：虽然更偏训练范式，但它是“部署后仍然学习”的重要起点。

27. `Tier A` Cristian Cioflan, Lukas Cavigelli, Manuele Rusci, Miguel de Prado, Luca Benini. *On-Device Domain Learning for Keyword Spotting on Low-Power Extreme Edge Embedded Systems*. AICAS 2024.  
    Link: https://openreview.net/forum?id=KvdcKgp8LS  
    用途：这篇和你的题目最贴，属于 adaptation 章节的中心 paper。

### D2. 强支撑

28. `Tier B` Cristian Cioflan, Lukas Cavigelli, Manuele Rusci, Miguel de Prado, Luca Benini. *Towards On-device Domain Adaptation for Noise-Robust Keyword Spotting*. AICAS 2022.  
    Link: https://doi.org/10.1109/AICAS54282.2022.9869990  
    用途：读它可以帮助你看到 2022 到 2024 之间 adaptation 路线是如何收敛的。

29. `Tier B` Cristian Cioflan, Lukas Cavigelli, Luca Benini. *Boosting Keyword Spotting Through On-Device Learnable User Speech Characteristics*. tinyML Research Symposium 2024 / arXiv 2024.  
    Link: https://arxiv.org/abs/2403.07802  
    用途：这篇正好落在“个性化 + 极低资源更新”的交叉点上，适合与你的综述主线相连。

30. `Tier B` Manuele Rusci, Francesco Paci, Marco Fariselli, Eric Flamand, Tinne Tuytelaars. *Self-Learning for Personalized Keyword Spotting on Ultra-Low-Power Audio Sensors*. arXiv 2024.  
    Link: https://arxiv.org/abs/2408.12481  
    用途：非常值得保留，尤其适合写“部署后无标签或弱标签自适应”的部分。

### D3. 相邻背景

31. `Tier B` Ian McGraw, Rohit Prabhavalkar, Raziel Alvarez, Montse Gonzalez Arenas, Kanishka Rao, David Rybach, Ouais Alsharif, Hasim Sak, Alexander Gruenstein, Francoise Beaufays, Carolina Parada. *Personalized Speech Recognition on Mobile Devices*. ICASSP 2016.  
    Link: https://research.google/pubs/personalized-speech-recognition-on-mobile-devices/  
    用途：不是 KWS paper，但能帮你写“端侧个性化语音”这个更大背景。

32. `Tier B` Francoise Beaufays, Khe Chai Sim, Petr Zadrazil. *An Investigation Into On-device Personalization of End-to-end Automatic Speech Recognition Models*. Interspeech 2019.  
    Link: https://research.google/pubs/an-investigation-into-on-device-personalization-of-end-to-end-automatic-speech-recognition-models/  
    用途：同样属于背景支撑，可帮助你讨论为什么 personalization 在语音端侧部署中不是一个局部问题。

---

## E. Frontier Watchlist

这些 paper 不建议现在就深读，但适合你在第三周写 related work 和 future directions 时引用。

33. `Tier C` Theodore Bluche, Mael Primet, Thibault Gisselbrecht, et al. *Open-vocabulary Keyword Spotting with Hyper-Matched Filters for Small Footprint Devices*. Computer Speech and Language 2026.  
    Link: https://doi.org/10.1016/j.csl.2026.101986  
    用途：如果你想把 2026 的 open-vocabulary 进展补进去，这篇值得跟踪。

34. `Tier C` Zhiqi Ai, Han Cheng, Yuxin Wang, Shiyi Mu, Shugong Xu, Yongjin Zhou. *Dual Data Scaling for Robust Two-Stage User-Defined Keyword Spotting*. arXiv 2025.  
    Link: https://arxiv.org/abs/2510.10740  
    用途：更偏新的 SOTA 路线，适合 later-stage 更新综述池时决定是否纳入。

---

## 5. 如果你现在只想保留 12 篇真正要精读的 paper

优先保留这 12 篇：

1. Speech Commands
2. Hello Edge
3. A Cascade Architecture for Keyword Spotting on Mobile Devices
4. Streaming Keyword Spotting on Mobile Devices
5. Trainable Frontend for Robust and Far-Field Keyword Spotting
6. Keyword Spotting for Google Assistant Using Contextual Speech Recognition
7. Query-by-Example On-Device Keyword Spotting
8. Few-Shot Keyword Spotting in Any Language
9. Metric Learning for User-Defined Keyword Spotting
10. Few-Shot Open-Set Learning for On-Device Customization of KeyWord Spotting Systems
11. On-Device Domain Learning for Keyword Spotting on Low-Power Extreme Edge Embedded Systems
12. Self-Learning for Personalized Keyword Spotting on Ultra-Low-Power Audio Sensors

## 6. 当前建议的综述章节映射

你现在的综述最适合收成下面四章：

1. `Always-on low-power wake-word pipelines`
2. `Robustness and false-trigger control under real-world noise`
3. `Personalized and user-defined keyword spotting`
4. `Post-deployment adaptation on wearable and extreme-edge devices`

如果后面继续扩池，原则不是“继续加 paper”，而是：

- 每一章只保留 `4-6` 篇真正能定义该章节的 paper
- 其余文献只做 supporting reference
- 任何新 paper 只有在它能改变你的 taxonomy 时，才值得深读

## 7. 下一步最务实的动作

接下来最值得做的不是继续找 paper，而是把这份池子进一步标成三种阅读状态：

- `Read now`
- `Read if needed`
- `Only cite`

如果你愿意，我下一步可以直接继续帮你做两件事里的一个：

1. 把这份池子进一步压成一个 `15 篇核心精读清单`，每篇告诉你“为什么先读它、读完要回答什么问题”。
2. 直接基于这份池子，替你搭出综述的 `section-by-section outline + 每节对应文献`。
