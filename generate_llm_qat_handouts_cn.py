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
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path("/Users/benjaminzth/Desktop/Courses/Embedded-AI")
OUT_DIR = ROOT / "Quantization"
PREREAD_OUT = OUT_DIR / "LLM-QAT_Pre-reading_CN.pdf"
EXP_OUT = OUT_DIR / "LLM-QAT_Experiments_Guide_CN.pdf"
CN_FONT_NAME = "ArialUnicodeEmbedded"
CN_FONT_PATH = "/Library/Fonts/Arial Unicode.ttf"


def register_fonts() -> None:
    pdfmetrics.registerFont(TTFont(CN_FONT_NAME, CN_FONT_PATH))


def make_doc(path: Path) -> BaseDocTemplate:
    doc = BaseDocTemplate(
        str(path),
        pagesize=A4,
        leftMargin=0.72 * inch,
        rightMargin=0.72 * inch,
        topMargin=0.62 * inch,
        bottomMargin=0.58 * inch,
        title=path.stem,
        author="OpenAI Codex",
    )
    frame = Frame(
        doc.leftMargin,
        doc.bottomMargin,
        doc.width,
        doc.height,
        id="normal",
    )
    doc.addPageTemplates([PageTemplate(id="normal", frames=[frame], onPage=draw_footer)])
    return doc


def draw_footer(canvas, doc) -> None:
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#D8DDE6"))
    canvas.setLineWidth(0.6)
    canvas.line(doc.leftMargin, 0.52 * inch, doc.pagesize[0] - doc.rightMargin, 0.52 * inch)
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(colors.HexColor("#5B6472"))
    canvas.drawRightString(doc.pagesize[0] - doc.rightMargin, 0.34 * inch, f"Page {canvas.getPageNumber()}")
    canvas.restoreState()


def styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "title",
            parent=base["Title"],
            fontName=CN_FONT_NAME,
            fontSize=20.5,
            leading=25,
            alignment=TA_CENTER,
            wordWrap="CJK",
            textColor=colors.HexColor("#0F1B2A"),
            spaceAfter=8,
        ),
        "subtitle": ParagraphStyle(
            "subtitle",
            fontName=CN_FONT_NAME,
            fontSize=10.1,
            leading=13.6,
            alignment=TA_CENTER,
            wordWrap="CJK",
            textColor=colors.HexColor("#51606F"),
            spaceAfter=12,
        ),
        "section": ParagraphStyle(
            "section",
            fontName=CN_FONT_NAME,
            fontSize=13.7,
            leading=18,
            wordWrap="CJK",
            textColor=colors.HexColor("#103B5C"),
            spaceBefore=6,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "body",
            fontName=CN_FONT_NAME,
            fontSize=10.0,
            leading=15.5,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            firstLineIndent=18,
            textColor=colors.HexColor("#1E2A36"),
            spaceAfter=6,
        ),
        "body_noindent": ParagraphStyle(
            "body_noindent",
            fontName=CN_FONT_NAME,
            fontSize=10.0,
            leading=15.5,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.HexColor("#1E2A36"),
            spaceAfter=6,
        ),
        "small": ParagraphStyle(
            "small",
            fontName=CN_FONT_NAME,
            fontSize=9.15,
            leading=13.2,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.HexColor("#37465A"),
        ),
        "formula": ParagraphStyle(
            "formula",
            fontName="Helvetica",
            fontSize=9.8,
            leading=12.4,
            alignment=TA_LEFT,
            textColor=colors.HexColor("#122B45"),
            leftIndent=10,
            spaceBefore=2,
            spaceAfter=3,
        ),
        "table_head": ParagraphStyle(
            "table_head",
            fontName=CN_FONT_NAME,
            fontSize=9.0,
            leading=11.3,
            alignment=TA_LEFT,
            wordWrap="CJK",
            textColor=colors.white,
        ),
        "table_cell": ParagraphStyle(
            "table_cell",
            fontName=CN_FONT_NAME,
            fontSize=8.8,
            leading=11.5,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.HexColor("#22313F"),
        ),
    }


def box(text: str, style, bg: str = "#EDF5FF", border: str = "#9FBCE0"):
    tbl = Table([[Paragraph(text, style)]], colWidths=[None])
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(bg)),
                ("BOX", (0, 0), (-1, -1), 0.7, colors.HexColor(border)),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return tbl


def build_prereading() -> None:
    s = styles()
    story = []
    story.append(Paragraph("LLM-QAT 读前预备讲义", s["title"]))
    story.append(
        Paragraph(
            "关于《LLM-QAT: Data-Free Quantization Aware Training for Large Language Models》<br/>目标：在正式读论文前，先把量化、QAT、LLM 推理瓶颈与 data-free distillation 这几条线接起来",
            s["subtitle"],
        )
    )
    story.append(
        box(
            "这篇论文最容易让初学者困惑的地方，不是模型名字，而是几个语境同时出现：量化、蒸馏、LLM 推理、KV cache、零样本评测。你不必一开始就钻进表格数字。先把“为什么要量化”“为什么 PTQ 到低比特会失效”“QAT 在这里究竟训练什么”“为什么作者强调数据不可得”这四个问题读顺，后面的实验会容易很多。",
            s["small"],
        )
    )
    story.append(Spacer(1, 8))

    story.append(Paragraph("1. 这篇论文试图解决的，不只是压缩模型这么简单", s["section"]))
    story.append(
        Paragraph(
            "从表面看，LLM-QAT 讨论的是量化，也就是把模型里的高精度实数表示压缩到更少 bit 数的表示方式。但对大语言模型来说，量化从来不只是“文件变小了”这么简单。首先，模型参数本身就巨大，7B、13B、30B 这类模型仅仅权重就会占用大量显存；其次，生成式推理不是一次性把整段文本算完，而是一个 token 一个 token 迭代生成，因此注意力层里的 `KV cache` 会随着上下文不断增长，长序列下甚至会成为更主要的内存和吞吐瓶颈。也正因为如此，这篇论文一开始就把问题定义成：<b>怎样在保留 LLM 原有能力的前提下，把权重、激活乃至 KV cache 一起量化到更低 bit 数。</b>",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这里你需要先区分两个层次。第一个层次是“模型会不会坏掉”，也就是量化之后困惑度、零样本能力、few-shot 能力是否明显下降；第二个层次是“系统收益是否真正发生”，也就是显存是不是降了、KV cache 是不是变轻了、长序列生成是不是更能跑得动。LLM-QAT 的价值在于，它试图同时回答这两个层次的问题。",
            s["body"],
        )
    )

    story.append(Paragraph("2. 先把几个量化术语讲清楚", s["section"]))
    story.append(
        Paragraph(
            "第一，<b>bit 数</b>。如果一个值用 16 bit 表示，它能表达的数值级别和精细程度，通常会比 8 bit 或 4 bit 更高。bit 数越低，存储越省、带宽越低、理论上算得越快，但误差也更容易变大。第二，<b>权重量化</b>。这表示把模型训练好的参数从高精度浮点数压缩成低 bit 表示。第三，<b>激活量化</b>。这表示把推理过程中间层临时产生的数值也压缩。第四，<b>KV cache 量化</b>。这是大语言模型特有的重点，因为生成时每个 token 的 key 和 value 都要被缓存起来供后续注意力访问，序列越长，这部分越占内存。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "论文里会反复出现 `W-A-KV` 这种记法，例如 `4-8-4`。它的意思是：权重 4 bit，激活 8 bit，KV cache 4 bit。你可以把它看成三条独立但耦合的压缩旋钮。压得越狠，系统收益越大；但压得太狠，模型能力也越容易崩。LLM-QAT 的很多实验，其实就是在观察这三个旋钮分别拧到不同位置时，PTQ 和 QAT 谁更稳。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "为了直观理解量化，可以先记一个非常简化的公式：",
            s["body"],
        )
    )
    story.append(Paragraph("x_q = scale * round((x - zero_point) / scale) + zero_point", s["formula"]))
    story.append(
        Paragraph(
            "它表达的是：先把连续实数缩放到一个离散网格上，再做四舍五入，再映射回近似值。真正的难点不在公式本身，而在于怎样选 `scale`、是否做截断、按什么粒度量化。粒度也很重要，论文里会提到 `per-channel` 和 `per-token`。你可以粗略理解成：前者对不同通道分别设置量化尺度，后者对不同 token 分别设置量化尺度。它们的目的都是减少“一把尺子量所有值”带来的失真。",
            s["body"],
        )
    )
    story.append(
        box(
            "术语速记：PTQ 是 post-training quantization，表示训练完成后直接量化；QAT 是 quantization aware training，表示训练或微调时就把量化误差纳入过程；KD 是 knowledge distillation，表示让一个学生模型去拟合教师模型的输出分布；perplexity 是困惑度，越低通常表示语言建模分布保留得越好。",
            s["small"],
            bg="#F7F3E8",
            border="#CDBA84",
        )
    )
    story.append(Spacer(1, 6))

    story.append(Paragraph("3. PTQ 和 QAT 的区别，为什么 LLM 更难", s["section"]))
    story.append(
        Paragraph(
            "PTQ 的优势是便宜、方便、通常不需要重新训练模型，所以工业界对它很有兴趣。问题在于，PTQ 更像是“训练完后再压缩”，它没有机会在训练中适应量化误差。当 bit 数还比较高，比如 8 bit，许多最近工作已经证明 PTQ 能做得很好；但一旦继续往 4 bit 甚至更低压，误差会开始严重破坏模型内部的数值分布。LLM-QAT 的出发点正是：<b>在 LLM 上，低比特区间里 PTQ 开始失效，而 QAT 也许能把模型重新拉回来。</b>",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "可是在 LLM 上做 QAT 又特别麻烦。普通视觉模型做 QAT 时，训练数据通常明确可得；而今天的 LLM 预训练数据往往规模巨大、来源复杂、版权和许可情况也不统一，更不用说很多模型还经历过后续的指令微调和 RLHF。于是这篇论文真正的难题变成了：如果原始训练数据拿不到，还能不能做 QAT？作者的答案是肯定的，他们提出了一个非常朴素但有效的办法：让教师模型自己生成数据，再用这些数据做蒸馏。",
            s["body"],
        )
    )

    story.append(Paragraph("4. data-free distillation 到底在做什么", s["section"]))
    story.append(
        Paragraph(
            "Figure 1 是整篇论文的第一张关键图。它展示了作者的基本流程：先用原始全精度预训练模型做 next-token generation，生成一批句子；再把这些句子喂给量化后的学生模型，同时让全精度教师模型输出 logits，学生去拟合教师的输出分布。这里最重要的不是“生成数据”本身，而是“<b>不依赖原始训练语料，也能构造出足够像教师分布的数据来做 QAT</b>”。这就是论文标题里 data-free 的真正含义。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "为什么作者不用简单的 top-1 生成，而要讨论采样策略？因为如果每一步都只取最可能的 token，句子会越来越单调，甚至循环重复，蒸馏数据的分布会很窄。相反，适当从分布中采样，能让生成文本更有多样性，更接近教师模型真正的输出空间。论文进一步发现，开头几个 token 对后续生成走势影响很大，所以他们用一个折中策略：前面几个 token 更确定，后面再随机采样。你后面看到的数据消融表，本质上就是在验证这件事。",
            s["body"],
        )
    )

    story.append(PageBreak())

    story.append(Paragraph("5. 这篇论文里的 QAT，不只是量化权重", s["section"]))
    story.append(
        Paragraph(
            "Figure 2 和 Figure 3 合在一起看，能帮助你理解这篇论文的方法边界。Figure 2 告诉你量化覆盖到了哪里：线性层的权重、输入激活，以及可选的 KV cache 都被量化。Figure 3 则说明量化的粒度选择，例如权重更适合 per-channel，激活和 KV cache 更适合 per-token。你不必在第一次阅读时记住每条公式，但要抓住一个核心判断：作者并不是只想把参数压小，而是在系统地考虑 LLM 推理链路里最昂贵的几部分。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "论文还特别讨论了 outlier，也就是权重和激活中的大幅度异常值。许多 Transformer 量化工作喜欢用 clipping，把这些极端值截掉，以便把有限 bit 更多分给中间区域。但作者在 LLM 上发现，这么做反而会让模型在训练初期直接出现极高 perplexity，信息损失很难恢复。因此他们更偏向保留 outlier，使用无裁剪的 MinMax 量化。这一点很值得学习，因为它提醒你：BERT 上有效的方法，不一定能直接平移到更大的自回归 LLM 上。",
            s["body"],
        )
    )

    story.append(Paragraph("6. 读实验前，你需要知道作者如何评估“没坏掉”", s["section"]))
    story.append(
        Paragraph(
            "量化论文最常见的误区，是只看一类指标。LLM-QAT 用了三类评估。第一类是 `perplexity`，在 WikiText2 和 C4 上看模型是不是还保留了原始语言分布；第二类是 `zero-shot commonsense reasoning`，例如 BoolQ、PIQA、HellaSwag 等，用来测模型基础能力是否还在；第三类是 `few-shot`，例如 MMLU 和 TriviaQA，用来测在更接近提示式使用场景下，量化模型是否还能维持表现。你可以把这三类指标分别理解成：分布保真、能力保真、使用场景保真。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "另外，附录里的 KV cache 内存表也很重要。它告诉你为什么作者执着于同时量化 KV cache。对长上下文生成而言，KV cache 的内存会快速增长，甚至可以超过模型权重本身。因此这篇论文的系统意义不只是“做出 4-bit LLM”，而是“让长序列生成的瓶颈也一起被压下来”。",
            s["body"],
        )
    )

    story.append(Paragraph("7. 带着这些问题再去读论文", s["section"]))
    story.append(
        Paragraph(
            "正式阅读时，你可以持续追问四个问题。第一，为什么 PTQ 在 8-bit 还能撑住，但到 4-bit 容易崩？第二，data-free 生成的数据为什么能比真实小语料微调更稳？第三，权重、激活、KV cache 这三部分中，哪一部分被压低 bit 后最脆弱？第四，作者证明提升来自 QAT 本身，还是来自特定的数据生成、量化器选择与蒸馏目标设计？如果你能带着这四个问题看完方法和实验，这篇论文就不会只剩下“他们赢了几分”这种表层印象。",
            s["body"],
        )
    )
    story.append(
        box(
            "如果只记住一句话，请记住：LLM-QAT 的关键不只是“把 LLM 量化到 4 bit”，而是“在原始训练数据拿不到的前提下，仍然能通过自生成数据和蒸馏，把低比特量化重新训练到可用”。",
            s["small"],
            bg="#EAF7EE",
            border="#8EBB9A",
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        Paragraph(
            "建议阅读顺序：Abstract -> Figure 1 -> Section 2.1 data-free distillation -> Figure 2 / Figure 3 -> Section 3.2 主结果 -> Section 3.3 消融 -> Appendix 中的 Table 7 / Table 8。",
            s["body_noindent"],
        )
    )
    story.append(
        Paragraph(
            "配套论文：Zechun Liu 等，LLM-QAT: Data-Free Quantization Aware Training for Large Language Models，arXiv:2305.17888。",
            s["small"],
        )
    )

    make_doc(PREREAD_OUT).build(story)


def figure_guide_table(s):
    rows = [
        [
            Paragraph("图表", s["table_head"]),
            Paragraph("它在论文里回答什么问题", s["table_head"]),
            Paragraph("你读它时应抓住的结论", s["table_head"]),
        ],
        [
            Paragraph("Figure 1", s["table_cell"]),
            Paragraph("data-free QAT 的基本流程是什么，教师和学生如何互动。", s["table_cell"]),
            Paragraph("它给出整篇方法主线：先让教师自生成数据，再用 logits 蒸馏去训练量化学生。", s["table_cell"]),
        ],
        [
            Paragraph("Figure 2", s["table_cell"]),
            Paragraph("量化到底覆盖到 Transformer 的哪些部分。", s["table_cell"]),
            Paragraph("它强调作者不是只量化权重，而是同时考虑激活与 KV cache。", s["table_cell"]),
        ],
        [
            Paragraph("Figure 3", s["table_cell"]),
            Paragraph("为什么要分别对权重、激活、KV cache 选不同粒度的量化。", s["table_cell"]),
            Paragraph("它说明量化粒度是 LLM 上的关键设计，不是无关紧要的工程细节。", s["table_cell"]),
        ],
        [
            Paragraph("Table 1", s["table_cell"]),
            Paragraph("在零样本常识推理任务上，QAT 相比 PTQ 是否更稳。", s["table_cell"]),
            Paragraph("主结论是：8-bit 下大家都还行，但低于 8-bit 后 QAT 明显比 PTQ 稳得多。", s["table_cell"]),
        ],
        [
            Paragraph("Table 2", s["table_cell"]),
            Paragraph("量化后语言分布是否仍被保留。", s["table_cell"]),
            Paragraph("perplexity 结果说明 QAT 能更好保住原始模型分布，尤其在低比特设置下。", s["table_cell"]),
        ],
        [
            Paragraph("Table 3", s["table_cell"]),
            Paragraph("data-free 生成数据是否真有价值。", s["table_cell"]),
            Paragraph("它说明小规模真实语料未必更好，合适的生成数据反而更能保住泛化能力。", s["table_cell"]),
        ],
        [
            Paragraph("Table 4", s["table_cell"]),
            Paragraph("应该选什么量化函数和量化器。", s["table_cell"]),
            Paragraph("它支持作者的判断：保留 outlier 的 MinMax 量化在 LLM 上更合适。", s["table_cell"]),
        ],
        [
            Paragraph("Table 5", s["table_cell"]),
            Paragraph("蒸馏目标应该用标签、logits，还是更复杂的隐藏层/注意力蒸馏。", s["table_cell"]),
            Paragraph("它说明 logits distillation 最有效，复杂蒸馏项未必帮忙，甚至会伤害表现。", s["table_cell"]),
        ],
        [
            Paragraph("Table 6", s["table_cell"]),
            Paragraph("LLM-QAT 和 SmoothQuant 是否互补。", s["table_cell"]),
            Paragraph("它说明在更极端的低 bit 设置下，两者结合有时能进一步改善结果。", s["table_cell"]),
        ],
        [
            Paragraph("Table 7", s["table_cell"]),
            Paragraph("few-shot 场景下量化模型是否还能工作。", s["table_cell"]),
            Paragraph("它把结论从零样本扩展到更接近真实提示式使用的场景。", s["table_cell"]),
        ],
        [
            Paragraph("Table 8", s["table_cell"]),
            Paragraph("量化 KV cache 的系统收益究竟有多大。", s["table_cell"]),
            Paragraph("它说明长序列下 KV cache 会迅速变成大头，量化它具有非常直接的工程意义。", s["table_cell"]),
        ],
    ]
    tbl = Table(rows, colWidths=[0.82 * inch, 2.30 * inch, 3.04 * inch])
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E537C")),
                ("BOX", (0, 0), (-1, -1), 0.7, colors.HexColor("#8BA7BF")),
                ("INNERGRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#B7C8D6")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F8FBFD"), colors.HexColor("#EEF4F8")]),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    return tbl


def build_experiment_guide() -> None:
    s = styles()
    story = []
    story.append(Paragraph("LLM-QAT 实验讲义", s["title"]))
    story.append(
        Paragraph(
            "不是逐表抄数字，而是把实验部分看成一条完整论证链<br/>目标：弄清作者在怎样证明“data-free 的 LLM-QAT 在低比特量化上优于 PTQ，而且这种收益具有方法学与系统意义”",
            s["subtitle"],
        )
    )
    story.append(
        box(
            "这篇论文的实验部分很像层层举证。主结果先证明 QAT 在低 bit 条件下比 PTQ 更稳；接着用数据、量化器和蒸馏方式的消融解释“为什么稳”；最后再用 few-shot 与 KV cache 内存表把结论延伸到真实使用场景。读它时，关键不是记住哪一列数字，而是看每一组实验在排除哪一种怀疑。",
            s["small"],
        )
    )
    story.append(Spacer(1, 8))

    story.append(Paragraph("1. 整体结构：这组实验在证明一个什么命题", s["section"]))
    story.append(
        Paragraph(
            "LLM-QAT 的实验不是在证明“量化有用”，因为这件事在 8-bit 上已经被前人证明过。它真正想证明的是一个更窄、更难但也更有价值的命题：<b>当量化位宽继续往下压，尤其把权重、激活和 KV cache 一起压到 4-bit 或接近 4-bit 时，训练后量化会明显失效，而 data-free 的 QAT 能把性能拉回来。</b> 为了撑住这个命题，作者把实验组织成三层。第一层是主结果，回答“QAT 是否优于 PTQ”；第二层是机制解释，回答“为什么作者的 data-free QAT 有效”；第三层是系统与使用场景延伸，回答“这种方法是不是对真实 LLM 服务场景有意义”。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这也意味着，整篇实验部分不能孤立地看 Table 1 或 Table 2。Table 1 负责能力结果，Table 2 负责分布结果；Table 3、4、5 负责把 data choice、quantizer choice、distillation choice 这三件关键事情拆开；Table 6 负责说明方法与现有 PTQ 技术是否可兼容；附录中的 Table 7 和 Table 8 再把结果延伸到 few-shot 与长序列内存压力这两个更接近实际使用的问题上。它们共同构成了完整论证。",
            s["body"],
        )
    )

    story.append(Paragraph("2. 实验搭建：作者怎样把问题搭得足够公平", s["section"]))
    story.append(
        Paragraph(
            "实验对象是 `LLaMA-7B/13B/30B` 三个模型，这个选择本身就有意义。它让作者能够比较：随着模型规模增加，低 bit QAT 的收益是否仍然成立。评估也分成了几类。零样本常识推理任务用来测模型基本能力是否保住；WikiText2 和 C4 上的 perplexity 用来测模型输出分布是否还像原模型；few-shot 的 MMLU 与 TriviaQA 则更接近提示式实际应用。这样的搭建避免了只看一种指标导致的单面结论。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "训练设置方面，作者并没有去复刻原始海量预训练，而是把 QAT 视作一个以教师模型为中心的再校准过程：初始化于预训练模型，用 AdamW 微调，用教师 logits 做蒸馏。最重要的实验搭建在于数据来源。作者不是重新拿到预训练数据，而是用 `LLaMA-7B` 自己生成长度上限为 `1024` 的句子作为蒸馏数据。这一选择让“data-free”不只是标题噱头，而是整个实验范式的基座。",
            s["body"],
        )
    )

    story.append(Paragraph("3. 读图导航：每个图表在论证链中的角色", s["section"]))
    story.append(figure_guide_table(s))
    story.append(Spacer(1, 8))

    story.append(Paragraph("4. 主结果：Table 1 与 Table 2 在共同证明什么", s["section"]))
    story.append(
        Paragraph(
            "Table 1 和 Table 2 必须一起读。Table 1 给的是零样本下游任务结果，告诉你“能力还在不在”；Table 2 给的是 perplexity，告诉你“语言分布还像不像原模型”。这两个维度缺一不可。因为一个量化模型可能在某个 benchmark 上还没掉太多，但内部输出分布已经扭曲得很严重；反过来，一个模型 perplexity 还行，也不代表下游推理能力自动保住。作者把这两张表并排设置，实际上是在用两种互补视角确认 QAT 的有效性。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这两张表最重要的趋势是：`8-bit` 量化下，PTQ 和 QAT 的差距不大，大家都还能工作；但一旦进入更低 bit，特别是 `4-bit weight` 搭配更低 bit 激活或 KV cache 时，PTQ 性能会明显崩，而 LLM-QAT 更稳。这一点在零样本任务与 perplexity 上都能看到。换句话说，作者不是在宣称“QAT 总是优于 PTQ”，而是在指出：<b>真正需要 QAT 的，是低比特极限区间。</b> 这也是这篇论文的定位为什么成立。",
            s["body"],
        )
    )

    story.append(Paragraph("5. 数据为什么重要：Table 3 的学习价值", s["section"]))
    story.append(
        Paragraph(
            "Table 3 是很多人会低估的一张表。它回答的问题不是“生成数据有没有用”，而是“在 QAT 这种场景下，什么样的数据最能保住原模型的泛化能力”。作者比较了 WikiText、C4 以及三种不同生成策略的数据。这个实验非常有学习价值，因为它打破了一个直觉：拿到一点真实语料，未必就一定比生成数据更好。尤其当真实语料域很窄时，模型可能在该数据上看起来更贴合，但会失去更广泛的泛化能力。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "从实验结构上看，Table 3 的作用是给 data-free 方法“正名”。如果生成数据只是勉强替代，那它只是一个权宜之计；但如果生成数据不仅可用，甚至比小规模现实语料更稳，那么 data-free 就成为方法上的正当选择，而不是退而求其次。作者最后推崇的混合采样策略，也是在这张表中被支撑起来的。",
            s["body"],
        )
    )

    story.append(Paragraph("6. 量化器与蒸馏目标：Table 4 和 Table 5 怎样解释方法有效性", s["section"]))
    story.append(
        Paragraph(
            "Table 4 讨论量化函数选择。它实际上在回答一个很基本但常被忽略的问题：视觉模型中常见的 clipping-based quantization，为什么在 LLM 上不一定好用。作者通过比较表明，保留 outlier 的 MinMax 量化在这里更合适。这张表的意义在于，它提醒你不要把“Transformer 量化经验”当成统一规律。LLM 的数值分布、极值行为和误差承受方式，与许多较小语言模型或视觉模型并不完全相同。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Table 5 则在研究蒸馏目标本身。作者比较只用 label、label 加注意力、label 加 hidden、只用 logits、以及更复杂的多项蒸馏组合。结论非常值得记住：最有效的不是越复杂越好，而是 `logits distillation` 这种最直接拟合教师输出分布的方法。隐藏层蒸馏和注意力蒸馏在这里甚至可能伤害性能。这张表的价值在于，它帮助我们理解作者的方法不是靠“多加损失项”堆出来的，而是靠选对了最关键的目标。",
            s["body"],
        )
    )

    story.append(PageBreak())

    story.append(Paragraph("7. 主结果之外的延伸：Table 6、Table 7 与 Table 8", s["section"]))
    story.append(
        Paragraph(
            "Table 6 研究的是兼容性问题。既然 SmoothQuant 在 PTQ 世界里已经很强，那么 QAT 能不能和它叠加？作者的回答比较克制：在某些更极端的低 bit 设置下，两者结合确实还能进一步提升；但并不是所有设置都需要这么做。这张表的价值在于，它把论文从“提出一个替代方法”推进到“能否与现有生态结合”的层面，说明作者并不把自己的方法当成完全封闭的路线。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Table 7 放在附录里，但课堂上其实可以把它看成主结果的一部分。原因很简单：few-shot 场景比单纯 zero-shot 更接近日常使用大模型的方式。作者在 MMLU 和 TriviaQA 上继续比较，说明低 bit 下 QAT 的收益并没有只停留在某一种评测形式里。这个实验的论证作用是扩展结论的适用范围：QAT 的收益不只在“裸 zero-shot 选择题”里成立。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Table 8 的角色则完全不同，它在讲系统意义。它没有再看准确率，而是直接计算不同模型、不同序列长度下的 KV cache 内存占用。这张表像是在提醒读者：如果你只盯着权重量化，可能会错过长序列推理里真正的大瓶颈。随着文本长度变长，KV cache 可以迅速膨胀，因此把 KV cache 一起量化，是这篇论文区别于许多只谈权重或激活量化工作的关键系统贡献。",
            s["body"],
        )
    )

    story.append(Paragraph("8. 把整套实验压成一句话，你应该学到什么", s["section"]))
    story.append(
        Paragraph(
            "LLM-QAT 的实验部分真正教你的，不只是“QAT 比 PTQ 强”。更重要的是，它展示了一种面向大模型部署问题的研究方法。首先，主结果要覆盖能力指标与分布指标，避免单一 benchmark 幻觉；其次，当训练数据不可得时，要把数据来源本身当成研究对象来消融；再次，方法成功之后，必须进一步问清楚是量化器、蒸馏目标还是数据策略在起作用；最后，还要用 few-shot 与 KV cache 内存这样的实验，把论文结果和真实使用场景接起来。正因为如此，这篇论文的实验部分非常适合学习如何做“有系统意识的模型压缩研究”。",
            s["body"],
        )
    )
    story.append(
        box(
            "如果你要用一句话总结实验部分，可以这样说：作者先证明 data-free 的 QAT 在低 bit LLM 量化上比 PTQ 更稳，再通过数据、量化器和蒸馏目标的消融解释这种稳定性从何而来，最后用 few-shot 与 KV cache 内存结果说明它对真实 LLM 服务场景确实有意义。",
            s["small"],
            bg="#EAF7EE",
            border="#8EBB9A",
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        Paragraph(
            "配套论文：Zechun Liu 等，LLM-QAT: Data-Free Quantization Aware Training for Large Language Models，arXiv:2305.17888。",
            s["small"],
        )
    )

    make_doc(EXP_OUT).build(story)


if __name__ == "__main__":
    register_fonts()
    build_prereading()
    build_experiment_guide()
    print(f"Wrote {PREREAD_OUT}")
    print(f"Wrote {EXP_OUT}")
