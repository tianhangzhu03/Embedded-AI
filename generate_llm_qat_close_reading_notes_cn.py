from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path("/Users/benjaminzth/Desktop/Courses/Embedded-AI")
OUT_DIR = ROOT / "Quantization"
OUT_PATH = OUT_DIR / "LLM-QAT_Close_Reading_Notes_CN.pdf"
CN_FONT_NAME = "ArialUnicodeEmbedded"
CN_FONT_PATH = "/Library/Fonts/Arial Unicode.ttf"


def register_fonts() -> None:
    pdfmetrics.registerFont(TTFont(CN_FONT_NAME, CN_FONT_PATH))


def draw_footer(canvas, doc) -> None:
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#D8DDE6"))
    canvas.setLineWidth(0.6)
    canvas.line(doc.leftMargin, 0.48 * inch, doc.pagesize[0] - doc.rightMargin, 0.48 * inch)
    canvas.setFont("Helvetica", 8.2)
    canvas.setFillColor(colors.HexColor("#5B6472"))
    canvas.drawRightString(doc.pagesize[0] - doc.rightMargin, 0.31 * inch, f"Page {canvas.getPageNumber()}")
    canvas.restoreState()


def make_doc(path: Path) -> BaseDocTemplate:
    doc = BaseDocTemplate(
        str(path),
        pagesize=A4,
        leftMargin=0.62 * inch,
        rightMargin=0.62 * inch,
        topMargin=0.56 * inch,
        bottomMargin=0.54 * inch,
        title=path.stem,
        author="OpenAI Codex",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="normal", frames=[frame], onPage=draw_footer)])
    return doc


def styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "title",
            parent=base["Title"],
            fontName=CN_FONT_NAME,
            fontSize=18.8,
            leading=22.4,
            alignment=TA_CENTER,
            wordWrap="CJK",
            textColor=colors.HexColor("#102033"),
            spaceAfter=5,
        ),
        "subtitle": ParagraphStyle(
            "subtitle",
            fontName=CN_FONT_NAME,
            fontSize=9.5,
            leading=12.1,
            alignment=TA_CENTER,
            wordWrap="CJK",
            textColor=colors.HexColor("#51606F"),
            spaceAfter=10,
        ),
        "section": ParagraphStyle(
            "section",
            fontName=CN_FONT_NAME,
            fontSize=12.5,
            leading=15.4,
            wordWrap="CJK",
            textColor=colors.HexColor("#103B5C"),
            spaceBefore=5,
            spaceAfter=3,
        ),
        "body": ParagraphStyle(
            "body",
            fontName=CN_FONT_NAME,
            fontSize=9.2,
            leading=13.1,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            firstLineIndent=18,
            textColor=colors.HexColor("#1E2A36"),
            spaceAfter=4,
        ),
        "body_noindent": ParagraphStyle(
            "body_noindent",
            fontName=CN_FONT_NAME,
            fontSize=9.2,
            leading=13.1,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.HexColor("#1E2A36"),
            spaceAfter=4,
        ),
        "small": ParagraphStyle(
            "small",
            fontName=CN_FONT_NAME,
            fontSize=8.5,
            leading=11.3,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.HexColor("#334354"),
        ),
        "formula": ParagraphStyle(
            "formula",
            fontName="Helvetica",
            fontSize=9.2,
            leading=11.5,
            alignment=TA_LEFT,
            textColor=colors.HexColor("#122B45"),
            leftIndent=8,
            spaceBefore=1,
            spaceAfter=2,
        ),
        "table_head": ParagraphStyle(
            "table_head",
            fontName=CN_FONT_NAME,
            fontSize=8.2,
            leading=10.0,
            alignment=TA_LEFT,
            wordWrap="CJK",
            textColor=colors.white,
        ),
        "table_cell": ParagraphStyle(
            "table_cell",
            fontName=CN_FONT_NAME,
            fontSize=7.9,
            leading=10.0,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.HexColor("#21303F"),
        ),
    }


def box(text: str, style, bg: str = "#EDF5FF", border: str = "#9FBCE0"):
    tbl = Table([[Paragraph(text, style)]], colWidths=[None])
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(bg)),
                ("BOX", (0, 0), (-1, -1), 0.7, colors.HexColor(border)),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return tbl


def compact_table(rows, widths):
    s = styles()
    data = []
    for ridx, row in enumerate(rows):
        style = s["table_head"] if ridx == 0 else s["table_cell"]
        data.append([Paragraph(cell, style) for cell in row])
    tbl = Table(data, colWidths=widths, repeatRows=1)
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#214E79")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#AEB9C6")),
                ("INNERGRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#C9D1DB")),
                ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F8FAFC")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F8FAFC"), colors.HexColor("#EEF3F8")]),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    return tbl


def build_story():
    s = styles()
    story = [
        Paragraph("LLM-QAT 精读问答整理笔记", s["title"]),
        Paragraph(
            "基于《LLM-QAT: Data-Free Quantization Aware Training for Large Language Models》精读阶段的连续提问整理而成。<br/>目标不是复述问答顺序，而是把零散疑问重排成一条可复习、可汇报、可回看原文的理解链。",
            s["subtitle"],
        ),
        box(
            "这篇论文的理解主线其实只有三条。第一条是系统问题：为什么 LLM 必须量化，为什么 4-bit 比 8-bit 难得多。第二条是训练问题：既然拿不到原始大规模语料，QAT 还怎么做。第三条是评测问题：怎样证明量化后保住的不只是 perplexity，而是更广义的下游能力。后面各节都围绕这三条线展开。",
            s["small"],
            bg="#F3F7FB",
            border="#A9BCD1",
        ),
        Spacer(1, 6),
    ]

    story.append(Paragraph("1. 论文在解决什么问题：不是单纯压缩，而是让 LLM 在低比特下仍然可用", s["section"]))
    story.append(
        Paragraph(
            "量化的直接目的，是把模型里原本用高精度浮点表示的数换成更低 bit 的表示，从而减少内存占用、带宽压力和部署成本。对普通小模型来说，这常常只是优化项；对大语言模型来说，它更接近必要条件。原因在于，LLM 的权重大，生成推理又需要不断维护 `KV cache`，上下文越长，缓存越大。没有量化，很多模型根本装不进目标设备，或者长序列成本过高。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "`PTQ` 和 `QAT` 的根本区别，不只是时间顺序，而是模型有没有机会适应量化误差。`PTQ` 是先训练、后压缩，优点是便宜、简单、无需完整再训练；在 8-bit 或仅量化权重时常常足够有效。`QAT` 则是在训练或微调阶段就把量化误差放进前向计算里，让模型主动学习怎样在低 bit 条件下重新组织参数。它的成本更高，但在 4-bit、激活量化和 KV cache 量化这类更激进的设置下通常更稳。这篇论文的判断是：LLM 上 PTQ 在高 bit 还行，但一旦往 4-bit 压，尤其同时压权重、激活和缓存时，QAT 的价值就会变得非常明显。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "作者还特别强调零样本泛化能力。LLM 的优势不只是把训练集背下来，而是经过海量、宽分布语料预训练后形成一种通用语言能力。量化之后，如果只在很窄的数据上再训练，模型可能会为了适应量化误差而“学偏”，最后局部任务看似还行，广泛的 zero-shot 能力反而被损伤。因此，这篇论文要解决的不只是“训出一个低比特模型”，而是“在尽量保留原始语言分布和泛化能力的前提下完成低比特适配”。",
            s["body"],
        )
    )

    story.append(Paragraph("2. 数据从哪里来：data-free 不是没有数据，而是不用原始训练集", s["section"]))
    story.append(
        Paragraph(
            "QAT 最大的现实障碍有两个。第一，LLM 微调本身很贵；第二，即使有算力，也很难复刻原始预训练数据和训练流程。原始数据量极大、来源复杂、清洗流程难以完整恢复。如果随便拿一小份窄领域语料做 QAT，又可能破坏模型原本的广泛泛化能力。论文提出的折中方法是：不用原始训练集，而是让全精度教师模型自己生成训练数据，再用这些数据做量化感知训练。因此这里的 `data-free` 更准确地说是 `training-data-agnostic`，即不依赖原始训练语料。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "`Figure 1(a)` 展示了数据生成流程。作者先从词表里随机挑一个 token 作为起点，再让教师模型按自回归方式逐 token 往后生成：给出起始 token 后预测下一个 token，把它接回输入序列，再继续预测下一个。这里“从词表挑一个 token”并不意味着一定从完整单词开始，token 可能是词、子词、标点或特殊符号。这个起点的作用只是给模型一个启动点，让它从自己的分布里长出一段文本。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "作者发现，如果每一步都贪心地取 top-1，生成结果会越来越单一，甚至陷入局部循环，反复重复几个高概率 token。原因是语言模型在每一步都会给整个词表分配概率，top-1 会不断强化最保守、最常见的路径，使文本失去多样性。为了解决这个问题，作者改用分布采样，并采用混合策略：前 3 到 5 个 token 用较确定的选择把句子方向稳住，之后再按分布随机采样。这样做的目的，不是追求语言华丽，而是尽量让生成数据更像教师模型真实的输出分布，而不是一条僵硬重复的贪心轨迹。",
            s["body"],
        )
    )

    story.append(Paragraph("3. 量化基础：公式里的符号究竟在表达什么，以及作者为什么这样选", s["section"]))
    story.append(
        Paragraph(
            "论文在 `2.2.1 Preliminaries` 中先把量化写成统一的数学形式。可以把量化理解为：把连续实数压到一组离散网格点上，再映射回近似值。记号里，`X_R` 是原始实数值，`X̂_Q` 是离散整数码，`X_Q` 是反量化后的近似实数；`alpha` 是 scale，决定量化格子的间距；`beta` 是 zero-point，决定网格对齐位置；`N` 是 bit 数，决定一共有多少个离散等级。bit 越低，存储越省，但每个格子越粗，误差也越大。",
            s["body"],
        )
    )
    story.append(Paragraph("x_q = scale * round((x - zero_point) / scale) + zero_point", s["formula"]))
    story.append(
        Paragraph(
            "这条公式的逻辑很简单：先把原始值平移和缩放到量化网格坐标系里，再四舍五入到最近的格子，最后映射回实数域。对称量化和非对称量化的区别，在于网格是否围绕 0 对称展开；MinMax 和 clipping 的区别，在于是否为了提升中间区间精度而故意裁掉极端值。作者后面的实验表明，对这篇论文所用的 LLaMA 模型而言，保留 outlier 很重要，所以 non-clipping 的 MinMax 方法优于 clipping-based 方法；同时，权重和激活分布大体对称，因此对称量化器更合适。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "把这一点和系统目标连起来看就更清楚了。量化不是抽象数学游戏，而是在做一个现实权衡：范围、精度和硬件效率之间不能同时最优。剪掉 outlier 会让绝大多数中间值用更细的格子表示，但如果那些 outlier 恰好承载了 LLM 的关键表征能力，性能就会明显下降。这也是作者最终选择保留 outlier、使用对称 MinMax 的原因。",
            s["body"],
        )
    )

    story.append(Paragraph("4. 蒸馏与式(4)：学生模型学的不是一个答案，而是一整套概率判断", s["section"]))
    story.append(
        Paragraph(
            "知识蒸馏部分的关键是分清 `hard label` 和 `soft label`。如果只把采样出来的下一个 token 当标签，那么学生只知道“这次抽中的是什么”，却不知道教师对其他候选 token 的相对判断。由于训练数据本身是通过 sampling 生成的，这个采样结果还带有噪声，未必就是教师最想表达的唯一正确答案。于是作者使用基于交叉熵的 logits distillation，让量化学生模型去拟合全精度教师在整个词表上的输出分布，而不是只记一个硬标签。",
            s["body"],
        )
    )
    story.append(Paragraph("L_CE = - (1 / n) * sum_i sum_c p^T_c(X_i) log p^S_c(X_i)", s["formula"]))
    story.append(
        Paragraph(
            "这个式子本质上是在说：对 batch 中每个样本、词表中的每个 token，都看教师给了多大概率，再要求学生给出相近的概率。这里的 `c` 不是传统分类任务里的几个类别，而是整个 vocabulary。它比只用 next-token label 更丰富，因为它保留了教师对“次优答案也有一点可能”“某些词几乎不该出现”的细粒度判断结构。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "`3.3.3` 和 `Table 5` 正是在比较不同监督信号的效果。`Label` 表示只用采样得到的硬标签；`Label + Attention` 表示在硬标签基础上再逼学生匹配教师的注意力图；`Label + Hidden` 表示再匹配中间隐藏层表示；`Label + Logits` 是同时用硬标签和教师输出分布；`Logits` 则只用教师分布；后面的 `Logits + Attention`、`Logits + Hidden`、`Logits + Hidden + Attention` 则是在 soft target 外再附加内部结构约束。结果非常清楚：`Label` 不如 `Logits`，说明 sampled label 的信息量和稳定性都不够；而加上 `Attention` 或尤其 `Hidden` 往往会显著变差，说明对于带量化噪声的学生模型，强迫它在内部表示上也与教师高度一致，会过度约束优化过程。论文因此最终统一采用 `logits distillation`，不再附加 attention 或 hidden matching。",
            s["body"],
        )
    )
    story.append(
        box(
            "Table 5 可以压缩成一句话：硬标签只告诉学生“这次抽中了谁”，logits 告诉学生“整套候选里谁更像、谁次之、谁几乎不可能”；对量化学生来说，保住最终输出分布比强迫内部注意力和隐藏层逐项对齐更重要。",
            s["small"],
            bg="#F7F3E8",
            border="#CDBA84",
        )
    )
    story.append(Spacer(1, 4))

    story.append(Paragraph("5. 评测怎么看：perplexity 在看分布保真，下游任务在看能力保真", s["section"]))
    story.append(
        Paragraph(
            "论文的实验评测分成两层。第一层是 `perplexity`，作者在 WikiText2 和 C4 上报告困惑度，用来判断量化后模型的输出分布有没有被破坏。所谓输出分布，就是模型面对一段上下文时，对“下一个 token 可能是谁”给出的整组概率分布。例如在 `The capital of France is` 后面，教师不会只输出 `Paris`，而是会给整个词表上的概率分配。perplexity 越低，说明模型给真实下一个 token 的概率越高，整体语言建模分布保留得越好。论文没有把 perplexity 的实现细节完全展开，但默认采用的是标准自回归语言模型评测方式。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "第二层是下游任务，主要是一组常识推理 benchmark，用来判断模型的真实能力有没有保住。这里的 `commonsense reasoning` 不是考模型会不会背定义，而是考它能不能在语言里调用基本世界常识做推断。也因此，这组任务比单独看 perplexity 更接近“量化后模型还能不能像原来那样用”。",
            s["body"],
        )
    )
    story.append(
        compact_table(
            [
                ["数据集", "大致在测什么"],
                ["BoolQ", "给定问题和段落，做 yes/no 判断，偏阅读理解和基本事实判断。"],
                ["PIQA", "物理常识，两种做法里哪一种更符合日常物理世界。"],
                ["SIQA", "社会常识，对人物动机、情绪、互动关系的推断。"],
                ["HellaSwag", "给定情境前文，选择最合理的后续发展。"],
                ["WinoGrande", "代词指代消解，需要语言线索加常识才能判对。"],
                ["ARC-e / ARC-c", "基础科学考试题，后者更难，推理要求更高。"],
                ["OBQA", "开放书本式科学问答，需要把题面和外部常识结合起来。"],
            ],
            [1.15 * inch, 5.7 * inch],
        )
    )
    story.append(Spacer(1, 4))
    story.append(
        Paragraph(
            "把这两层评测放在一起看，就能理解作者为什么一直强调“preserve the output distribution”和“retain downstream capabilities”是两件相关但不同的事。perplexity 更像在看模型内部的语言分布是否还像原模型；commonsense tasks 则在看这些分布能力能否稳定转化成外显推理表现。两者一起看，论文的论证才完整。",
            s["body"],
        )
    )

    story.append(Paragraph("6. 回到全篇：读完之后应该留下的总判断", s["section"]))
    story.append(
        Paragraph(
            "如果把整篇论文压缩成一个判断，它其实是在说：`低比特 LLM 量化的难点，不只是数值压缩，而是如何在没有原始训练集的情况下，让学生模型继续保住教师模型的语言分布和下游能力。` 作者给出的解决方案是，用教师模型自生成数据、用量化感知训练显式暴露低 bit 误差、再用 logits distillation 保住最终输出分布。围绕这条主线，数据生成、量化器选择、蒸馏目标和下游评测都串成了一个闭环。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "从方法特点上看，`PTQ` 的优势是成本低、实现快、在 8-bit 等温和设置下常常够用；`QAT` 的优势是模型真的会学习适应量化误差，因此在 4-bit、激活量化、KV cache 量化等更困难场景下更稳。LLM-QAT 的贡献，不是证明 PTQ 一无是处，而是证明在更激进的低比特区间里，数据无关的 QAT 是可行的，而且效果明显优于仅靠后处理压缩。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "最终速记：量化解决部署可行性，QAT 解决低比特适应性，data-free generation 解决训练数据不可得，logits distillation 解决 sampled label 的噪声与信息不足，perplexity 与常识推理评测一起回答模型究竟保住了什么。",
            s["body"],
        )
    )
    return story


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    register_fonts()
    doc = make_doc(OUT_PATH)
    doc.build(build_story())
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
