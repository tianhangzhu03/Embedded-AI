from pathlib import Path

import matplotlib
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
    Image,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path("/Users/benjaminzth/Desktop/Courses/Embedded-AI")
OUT_DIR = ROOT / "Distillation"
PREREAD_OUT = OUT_DIR / "DistilBERT_Pre-reading_CN.pdf"
EXP_OUT = OUT_DIR / "DistilBERT_Experiments_Guide_CN.pdf"
CN_FONT_NAME = "ArialUnicodeEmbedded"
CN_FONT_PATH = "/Library/Fonts/Arial Unicode.ttf"
FORMULA_DIR = ROOT / "tmp" / "distilbert_formulas"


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
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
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
        "table_head": ParagraphStyle(
            "table_head",
            fontName=CN_FONT_NAME,
            fontSize=8.9,
            leading=11.2,
            alignment=TA_LEFT,
            wordWrap="CJK",
            textColor=colors.white,
        ),
        "table_cell": ParagraphStyle(
            "table_cell",
            fontName=CN_FONT_NAME,
            fontSize=8.7,
            leading=11.3,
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
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E537C")),
                ("BOX", (0, 0), (-1, -1), 0.7, colors.HexColor("#8BA7BF")),
                ("INNERGRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#B7C8D6")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F8FBFD"), colors.HexColor("#EEF4F8")]),
                ("LEFTPADDING", (0, 0), (-1, -1), 6.5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6.5),
                ("TOPPADDING", (0, 0), (-1, -1), 5.5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5.5),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    return tbl


_formula_counter = 0


def formula_block(
    tex: str,
    max_width: float = 5.55 * inch,
    max_height: float = 0.38 * inch,
    *,
    font_size: int = 15,
    fig_width: float = 7.0,
    fig_height: float = 0.5,
):
    global _formula_counter
    _formula_counter += 1
    FORMULA_DIR.mkdir(parents=True, exist_ok=True)
    path = FORMULA_DIR / f"formula_{_formula_counter:02d}.png"

    fig = plt.figure(figsize=(fig_width, fig_height), dpi=300)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    ax.text(0.5, 0.52, tex, ha="center", va="center", fontsize=font_size, family="serif", color="black")
    fig.savefig(path, dpi=300, facecolor="white", transparent=False, bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)

    img = Image(str(path))
    scale = min(max_width / img.imageWidth, max_height / img.imageHeight)
    img.drawWidth = img.imageWidth * scale
    img.drawHeight = img.imageHeight * scale
    img.hAlign = "CENTER"
    return img


def formula_card(label: str, tex: str, style, *, max_height: float = 0.54 * inch, font_size: int = 18):
    img = formula_block(
        tex,
        max_width=5.25 * inch,
        max_height=max_height,
        font_size=font_size,
        fig_width=7.2,
        fig_height=0.74,
    )
    tbl = Table([[Paragraph(label, style)], [img]], colWidths=[None])
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F6F8FB")),
                ("BOX", (0, 0), (-1, -1), 0.65, colors.HexColor("#B8C6D6")),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ]
        )
    )
    return tbl


def build_prereading() -> list:
    s = styles()
    story = [
        Paragraph("DistilBERT 读前预备讲义", s["title"]),
        Paragraph(
            "关于《DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter》<br/>目标：在正式精读前，先把 BERT、知识蒸馏、三重损失与论文真正想证明的工程价值接起来",
            s["subtitle"],
        ),
        box(
            "这篇论文的重要性，不只是“把 BERT 做小了一点”。它是早期最有代表性的工作之一，证明了<b>蒸馏可以发生在预训练阶段，而不只是某个单独下游任务上</b>。也就是说，作者不是先把 BERT 用在一个分类任务上再压缩，而是试图直接得到一个更小但仍然通用的语言表示模型。这也是 DistilBERT 后来能被广泛使用的原因。",
            s["small"],
        ),
        Spacer(1, 8),
        Paragraph("1. 先理解这篇论文试图解决的到底是什么问题", s["section"]),
        Paragraph(
            "2018 到 2020 年这段时间，NLP 领域进入了预训练模型迅速变大的阶段。模型越大，通常下游任务效果越好，但随之而来的现实问题也非常直接：训练成本高，推理慢，占用内存大，移动端和边缘设备几乎无法部署。论文第一页的 Figure 1 不是一个方法图，而是一个问题图。它在提醒读者：<b>参数规模正在快速膨胀，研究已经不能只讨论“性能最好是谁”，还必须讨论“有没有可能把能力保住，同时让模型更轻、更快、更便宜”。</b>",
            s["body"],
        ),
        Paragraph(
            "DistilBERT 的目标因此不是重新设计一个全新的语言模型结构，而是在尽量保持 BERT 语言理解能力的前提下，训练出一个更小的 student 模型，让它可以沿用 BERT 那种“先预训练、后微调”的通用范式。换句话说，这篇论文真正回答的是：<b>通用型预训练 Transformer 能不能被蒸馏，而不是只能在具体任务上做蒸馏？</b>",
            s["body"],
        ),
        Paragraph("2. 读论文前要先补上的 BERT 背景", s["section"]),
        Paragraph(
            "BERT 本质上是一个 `encoder-only Transformer`。这句话如果太抽象，可以先把它翻译成更直白的话：<b>BERT 的工作，是把一句话里每个位置都变成一个“理解了上下文”的向量。</b> 模型不能直接处理文字，所以第一步会把文本切成 token，再把每个 token 查表映射成一串数字，也就是 embedding。然后模型还会给这些 token 加上位置信息，因为 Transformer 本身并不天然知道顺序。如果没有位置信息，`dog bites man` 和 `man bites dog` 在数值上就很难区分。",
            s["body"],
        ),
        Paragraph(
            "接下来，这些 token 表示会进入多层 Transformer 编码器。每一层里最重要的两个部件，是 `self-attention` 和前馈网络 `FFN`。你可以把 self-attention 想成“当前这个词去看整句话里哪些词最值得参考”；把 FFN 想成“把刚刚吸收来的上下文再加工一遍”。还是用一个常见例子：`I went to the bank to deposit money.` 对人来说，`bank` 在这里显然是“银行”，不是“河岸”，因为右边出现了 `deposit money`。BERT 做的就是把这种上下文线索编码进 `bank` 这个位置的向量里。于是同一个词在不同句子里，得到的向量会不一样，这就叫 `上下文化表示`。",
            s["body"],
        ),
        Paragraph(
            "BERT 的预训练里最核心的任务是 `Masked Language Modeling`。做法很简单：随机把一部分 token 遮掉，再让模型猜回来。比如 `I went to the [MASK] to deposit money.`，模型需要根据左右两边一起判断 `[MASK]` 是什么。为了做好这个任务，模型就必须学会词义、语法、搭配、句子整体语境。也正因为它是在做“补空”而不是“续写”，BERT 训练出来的能力更偏向理解，而不是生成。",
            s["body"],
        ),
        box(
            "名词先记住：`token` 是模型处理文本的基本单位，不一定等于完整单词；`embedding` 是 token 对应的数字向量；`self-attention` 是“一个词根据整句话动态找线索”；`FFN` 是每个位置各自做一次非线性变换；`上下文化表示` 是同一个词在不同语境下会得到不同向量。",
            s["small"],
            bg="#F7F3E8",
            border="#CDBA84",
        ),
        Spacer(1, 6),
        Paragraph("3. 为什么 BERT 是双向的，而 GPT 更像单向生成", s["section"]),
        Paragraph(
            "这个问题只要抓住 `训练目标不同` 就清楚了。BERT 的任务是把中间某个词遮住再猜回来，因此它在预测 `[MASK]` 时，理应同时看左边和右边。还是刚才那个例子，`bank` 这个位置既要看左边的 `went to the`，也要看右边的 `deposit money`。所以 BERT 在编码某个位置时，会允许这个位置和句子里左右两侧的 token 建立联系，这就是 `双向`。更准确地说，是 `bidirectional context`。",
            s["body"],
        ),
        Paragraph(
            "GPT 则不同。GPT 的训练目标是 `next-token prediction`，也就是“给你前面的词，预测下一个词”。这意味着模型在预测当前位置时，只能看前面已经出现的内容，不能偷看未来，否则训练和真实生成时就不一致了。因此 GPT 的 attention 里会加 `causal mask`，禁止当前位置看到右边尚未生成的 token。于是 GPT 更像一个从左到右推进的生成器，而 BERT 更像一个把整句话同时读完再做理解的编码器。也因此，BERT 更适合理解类任务，GPT 更适合生成类任务。",
            s["body"],
        ),
        Paragraph("4. 知识蒸馏到底在学什么", s["section"]),
        Paragraph(
            "知识蒸馏可以先理解成一种“老师教学生”的训练方式。这里有两个模型：能力强但代价高的 `teacher`，以及更小、更便宜、更适合部署的 `student`。蒸馏的目标不是让 student 结构上变成 teacher，而是让它在更小的结构下，尽量学到 teacher 的判断方式。普通监督学习里，标签常常是 one-hot，例如情感分类里只告诉模型 `positive = 1`，其余类别都是 0。这种信号当然没错，但它只告诉 student 正确答案是什么，没有告诉它错误选项之间“谁更接近正确答案”。",
            s["body"],
        ),
        Paragraph(
            "teacher 的输出则不同，它给的是一个完整概率分布。比如一句话也许被 teacher 判断为：`positive = 0.92, neutral = 0.07, negative = 0.01`。这组数字比 `1/0/0` 更复杂，但复杂的不是模型结构，而是训练信息更丰富。它告诉 student：这句话最像 positive，但 neutral 比 negative 更接近正确答案。对小模型来说，这种“判断层次”非常有价值，因为小模型容量有限，更需要平滑、细致的监督信号，而不是只知道“选对就行”。",
            s["body"],
        ),
        Paragraph(
            "温度 softmax 的作用，是把 teacher 的输出分布稍微“拉平”，让这些次优选项的信息更容易被 student 学到：",
            s["body_noindent"],
        ),
        formula_block(
            r"$p_i(T)=\frac{\exp(z_i/T)}{\sum_j \exp(z_j/T)}$",
            max_width=2.55 * inch,
            max_height=0.3 * inch,
            font_size=19,
            fig_width=3.5,
            fig_height=0.46,
        ),
        Spacer(1, 3),
        Paragraph(
            "这里的 `z_i` 是模型对第 `i` 个类别给出的原始分数，`T` 是温度。`T` 越大，分布越平滑；`T = 1` 时就回到普通 softmax。直观地说，如果不用温度，teacher 可能会过于自信，输出几乎退化成 one-hot，student 看到的仍然只是“答案就是这个”；而用了温度以后，teacher 会把“这个最对、那个也有一点像”的结构摊开一些，student 才能真正学到 teacher 的判断方式。这就是很多蒸馏论文提到的 `dark knowledge`，名字听起来玄，实际就是“正确答案之外，那些小概率但有意义的信息”。",
            s["body"],
        ),
        Paragraph(
            "蒸馏的核心不是只看正确标签，而是让 student 去逼近 teacher 的软分布：",
            s["body_noindent"],
        ),
        formula_block(
            r"$L_{\mathrm{ce}}=-\sum_i t_i \log s_i$",
            max_width=2.3 * inch,
            max_height=0.26 * inch,
            font_size=18,
            fig_width=3.2,
            fig_height=0.42,
        ),
        Spacer(1, 3),
        Paragraph(
            "这里的 `t_i` 是 teacher 的概率，`s_i` 是 student 的概率。这个损失和常见交叉熵形式相似，但监督来源不再是 one-hot 标签，而是 teacher 的软目标。它提供的训练信号更丰富，因为 student 不只是学会“选对”，还学会“错的时候应该往哪些合理方向错”。所以蒸馏并不是让部署更复杂，而是让小模型在训练阶段得到更细的指导。",
            s["body"],
        ),
        Paragraph("5. 为什么蒸馏并不会妨碍部署更快，反而让“小模型方案”可行", s["section"]),
        Paragraph(
            "这里最容易混淆的一点，是把 `训练时学什么` 和 `部署时跑什么` 混在一起。teacher 的软分布、温度、蒸馏损失，这些都只发生在 `离线训练阶段`。训练时，同一批输入会同时送进 teacher 和 student，teacher 给出输出分布和部分中间表示，student 用这些信息更新参数。训练结束后，teacher 的任务就完成了，真正上线时只保留 student。也就是说，部署端不会再去算 teacher，更不会在线上再算蒸馏损失。",
            s["body"],
        ),
        Paragraph(
            "因此，蒸馏并不是让推理过程本身更简单，而是让一个本来会掉很多性能的小模型，学得更像大模型。真正让 DistilBERT 更快的原因，是最终部署时跑的是一个更小的 student：层数更少，参数更少，attention 和 FFN 次数更少，内存占用更低。蒸馏的价值，是在不增加 student 推理结构复杂度的前提下，尽量保住 BERT 的能力。",
            s["body"],
        ),
        box(
            "部署流程可以概括成两句话：训练时 `teacher + student` 一起出现，用 teacher 教 student；上线时 `teacher` 被丢掉，只保留训练好的 `student checkpoint` 和 tokenizer。线上推理的流程，和普通小模型完全一样：文本输入 -> tokenizer -> DistilBERT -> 任务头输出结果。",
            s["small"],
        ),
        Spacer(1, 6),
        Paragraph("6. DistilBERT 的关键设计：不是简单缩小，而是有针对性的蒸馏", s["section"]),
        Paragraph(
            "这篇论文里最值得提前记住的，是作者并没有只做一种损失，而是用了三个互补的信号。第一部分是 `L_ce`，也就是对齐 teacher 的软输出分布；第二部分是 `L_mlm`，即保留 BERT 原本的 masked language modeling 目标，避免 student 只会模仿 teacher 而丢掉语言建模本身；第三部分是 `L_cos`，用来对齐 student 和 teacher 的隐藏状态方向，让中间表征空间也保持相似。这三部分合起来，才是论文反复提到的 `triple loss`。",
            s["body"],
        ),
        Paragraph(
            "论文的训练目标可以概括为三项损失的线性组合：",
            s["body_noindent"],
        ),
        formula_block(
            r"$L = \lambda_{\mathrm{ce}}L_{\mathrm{ce}}+\lambda_{\mathrm{mlm}}L_{\mathrm{mlm}}+\lambda_{\mathrm{cos}}L_{\mathrm{cos}}$",
            max_width=5.4 * inch,
            max_height=0.28 * inch,
            font_size=17,
            fig_width=7.6,
            fig_height=0.46,
        ),
        Spacer(1, 3),
        Paragraph(
            "如果把三项损失放到不同层次上理解，会更清楚：`L_ce` 约束输出分布，`L_mlm` 约束语言建模任务本身，`L_cos` 约束内部表示空间。也就是说，作者不只关心最后答案像不像 teacher，还关心中间的表征结构能不能跟 teacher 保持一致。这正是 DistilBERT 相比很多早期“只在任务上蒸馏 logits”的方法更完整的地方。",
            s["body"],
        ),
        Paragraph(
            "另一个非常关键的设计是初始化。由于 student 和 teacher 的维度兼容，作者直接把 teacher 的“每隔一层”拷贝给 student，作为初始权重。你可以把它理解成：student 不是从零开始瞎学，而是先站在 teacher 已经学好的表示空间附近，再继续压缩和拟合。这会显著降低训练难度。论文后面的消融实验会告诉你，这一步其实非常重要，甚至比保留某些单独损失项还更关键。",
            s["body"],
        ),
        Paragraph(
            "这也回答了一个自然疑问：为什么 student 可以把 12 层减到 6 层，蒸馏损失却不会大到没法训练？原因不在于“6 层完全等于 12 层”，而在于 BERT 本身存在冗余。深模型通常不是每一层都提供完全不可替代的新功能，很多相邻层会有重叠和重复强化。DistilBERT 也不是把所有维度都一起大砍，而是主要减深度，保留 hidden size 和 attention heads，让每一层仍然足够有表达力。于是 student 学的不是逐层复刻 teacher，而是在更短的计算路径里实现一个足够接近的函数近似。",
            s["body"],
        ),
        box(
            "结构变化速记：BERT-base 常见配置是 12 层 encoder；DistilBERT 保留同样的 hidden size 与 attention heads，但把层数减半到 6 层，并去掉 token-type embeddings 和 pooler。训练时继续使用和 BERT 相同的语料，即 English Wikipedia + BookCorpus。",
            s["small"],
            bg="#F7F3E8",
            border="#CDBA84",
        ),
        Spacer(1, 6),
        Paragraph("7. 哪些任务更适合蒸馏，哪些任务就没那么理想", s["section"]),
        Paragraph(
            "蒸馏最有效的，并不是所有“看起来很高级”的任务，而是那些 teacher 的行为可以被小模型稳定近似的任务。一般来说，`判别任务` 比开放生成任务更容易蒸馏，`短链任务` 比长链推理更容易蒸馏，`静态输出任务` 比需要大量试错和外部工具反馈的任务更容易蒸馏。因此，图像识别、文本分类、意图识别、检索排序这类任务通常是蒸馏最成功的区域，因为输出空间比较稳定，teacher 给出的软分布也很有结构，小模型比较容易学会。",
            s["body"],
        ),
        Paragraph(
            "日常问答、FAQ、客服式问答、简单代码补全、图生文这类任务往往也比较适合蒸馏，但会更依赖 student 的容量。它们不像分类那样只有固定类别，因此 student 更容易学到一种“保守但稳定”的回答方式。复杂长链推理、高阶数学证明、大型工程项目式 coding agent 就要困难得多，因为这些任务不仅要求输出像 teacher，还要求长期规划、多步中间状态、工具调用和环境交互。蒸馏可以帮 student 学到其中一部分能力，但往往很难把完整 agent 行为无损压进去。",
            s["body"],
        ),
        compact_table(
            [
                ["任务类型", "蒸馏通常效果", "为什么"],
                ["文本分类、图像识别", "高", "输出稳定，teacher 的软标签信息密度高，小模型最容易逼近"],
                ["日常问答、图生文、基础代码", "中高", "能学 teacher 的表达与局部模式，但多样性更受 student 容量限制"],
                ["短链推理、基础数学", "中", "能学到部分答案分布，但长链中间过程不容易完整保留"],
                ["复杂工程、强工具 agent", "中低到低", "难点在长期规划与外部反馈，不只是静态输出映射"],
            ],
            widths=[1.75 * inch, 0.95 * inch, 3.0 * inch],
        ),
        Spacer(1, 6),
        Paragraph("8. 带着什么问题去看实验，阅读效率最高", s["section"]),
        Paragraph(
            "如果你直接翻到实验部分，建议不要只盯着“97% of BERT performance”这句结论，而是带着四个更具体的问题去看。第一，蒸馏后的模型是不是还保留了通用语言理解能力，而不是只在少数任务上偶然表现不错；第二，它在真正的下游任务上还能不能延续 BERT 的微调范式；第三，参数减少之后，速度和部署成本有没有真实改善，而不只是纸面参数量变小；第四，这个方法之所以有效，到底是因为 triple loss，还是因为 teacher 初始化，还是两者都缺一不可。只要这四个问题读清楚，这篇论文的骨架就抓住了。",
            s["body"],
        ),
        Paragraph(
            "如果你想让后面的精读更顺，可以先试着不用看论文，自己口头回答下面几个问题：第一，BERT 为什么是双向的，而 GPT 更像单向生成；第二，蒸馏时 teacher 和 student 各自扮演什么角色；第三，温度为什么会让 teacher 的知识更容易被 student 学到；第四，为什么 student 可以把层数减半，却还能保住大部分能力；第五，这种方法更适合文本分类、图像识别这类任务，还是更适合复杂工程项目式 agent。只要这五个问题能说顺，后面的实验表格就不再只是数字，而会变成对这些判断的验证。",
            s["body"],
        ),
        box(
            "读前自检的目标，不是把论文内容提前背下来，而是先把逻辑链搭起来：`BERT 做什么 -> 为什么双向 -> 蒸馏学什么 -> 为什么部署更快 -> 为什么减层仍可行 -> 哪些任务更适合蒸馏`。这条链一旦顺了，DistilBERT 这篇文章就会从“很多术语堆在一起”，变成一篇结构非常清楚的系统论文。",
            s["small"],
            bg="#F7F3E8",
            border="#CDBA84",
        ),
    ]
    return story


def build_experiments() -> list:
    s = styles()
    story = [
        Paragraph("DistilBERT 实验讲义", s["title"]),
        Paragraph(
            "围绕论文实验部分的整体结构、搭建逻辑与结果解释<br/>目标：看清作者到底用哪些实验来证明“更小、更快，同时基本保住能力”",
            s["subtitle"],
        ),
        box(
            "这篇论文的实验并不复杂，但论证结构很完整。作者不是只给一张总分表，而是依次回答四个问题：<b>通用能力还在不在、下游任务能不能迁移、系统层面的收益是不是真的发生了、方法中哪些成分是关键。</b> 所以读实验部分时，最好按这四层来理解，而不要把所有表格看成一堆并列数字。",
            s["small"],
        ),
        Spacer(1, 8),
        Paragraph("1. 实验的目的、对象与搭建方式", s["section"]),
        Paragraph(
            "实验对象很明确：teacher 是 BERT-base，student 是 DistilBERT。作者不是在比较完全不同的模型家族，而是在问“同一条 BERT 技术路线下，蒸馏后还能保留多少能力”。为了让比较更公平，DistilBERT 使用与原始 BERT 相同的预训练语料，即 English Wikipedia 和 Toronto Book Corpus；训练时采用较新的 BERT 训练实践，包括大 batch、梯度累积、dynamic masking，并去掉 next sentence prediction 目标。论文还给出了计算代价：DistilBERT 在 8 张 16GB V100 上训练约 90 小时，这说明它不是一个只存在于概念层面的压缩模型，而是一个能被现实训练出来的通用 student。",
            s["body"],
        ),
        Paragraph(
            "实验评测分成四组。第一组是 GLUE，用来衡量通用语言理解和泛化能力；第二组是 IMDb 与 SQuAD，用来验证在具体下游任务上微调时是否仍然有效；第三组是 CPU 推理时间和手机端问答演示，用来证明模型缩小以后确实更适合部署；第四组是消融实验，用来拆开看 triple loss 和 teacher 初始化到底各自贡献了多少。",
            s["body"],
        ),
        box(
            "指标先认清：GLUE 宏平均分越高越好；IMDb 看准确率；SQuAD 同时看 EM 和 F1，前者要求答案边界完全一致，后者允许部分重合；CPU inference time 越低越好；手机端实验额外强调真实部署速度。",
            s["small"],
            bg="#F7F3E8",
            border="#CDBA84",
        ),
        Spacer(1, 6),
        Paragraph("2. Table 1 的作用：证明它不是只在一两个任务上碰巧有效", s["section"]),
        Paragraph(
            "Table 1 是整篇论文最核心的一张结果表。它对应的实验目的不是“展示某个单项任务最好成绩”，而是验证 DistilBERT 作为一个<b>通用预训练模型</b>，在多种语言理解任务上是不是仍然站得住。GLUE 包含语法可接受性、自然语言推理、语义相似度、情感分类、问句匹配等不同任务类型，因此如果 DistilBERT 能在 GLUE 上整体保持稳定，才说明蒸馏保住的是一般性的语言表示能力，而不是某个单点技巧。",
            s["body"],
        ),
        compact_table(
            [
                ["任务", "任务类型", "BERT-base", "DistilBERT"],
                ["CoLA", "语法可接受性", "56.3", "51.3"],
                ["MNLI", "自然语言推理", "86.7", "82.2"],
                ["MRPC", "句对复述判断", "88.6", "87.5"],
                ["QNLI", "问答改写的推理任务", "91.8", "89.2"],
                ["QQP", "重复问题检测", "89.6", "88.5"],
                ["RTE", "小数据量蕴含识别", "69.3", "59.9"],
                ["SST-2", "情感分类", "92.7", "91.3"],
                ["STS-B", "语义相似度回归", "89.0", "86.9"],
                ["WNLI", "Winograd 风格推理", "53.5", "56.3"],
            ],
            widths=[0.78 * inch, 2.12 * inch, 1.0 * inch, 1.06 * inch],
        ),
        Spacer(1, 6),
        Paragraph(
            "宏平均分上，ELMo 是 68.7，BERT-base 是 79.5，DistilBERT 是 77.0。也就是说，DistilBERT 大约保留了 BERT 97% 的整体表现。这句“97%”不是随口总结，而是由宏平均分直接支撑出来的。更重要的是，它在 9 个任务里几乎都明显优于早期的 ELMo 基线，说明蒸馏得到的 student 仍然属于强势的预训练语言模型，而不是一个只能在个别任务上工作的轻量替代品。",
            s["body"],
        ),
        Paragraph(
            "如果进一步解读细节，可以看到性能下降并不均匀。像 MRPC、QQP、SST-2 这类任务，DistilBERT 和 BERT 的差距很小；而 RTE 的下降最大。这种模式很有代表性，因为 RTE 本身数据量较小、任务更脆弱，往往更依赖完整模型的表示容量。换句话说，Table 1 传递出的不是“所有任务都等幅下降”，而是：<b>蒸馏大体保住了通用能力，但在低资源、脆弱任务上，容量压缩的代价会更明显。</b>",
            s["body"],
        ),
        Paragraph("3. Table 2 的作用：证明它不只会做通用评测，还能真正微调", s["section"]),
        Paragraph(
            "仅有 GLUE 还不够，因为 GLUE 更像“通用体检”。真正的应用还要看下游微调。于是作者又选了两个非常典型的任务：IMDb 情感分类和 SQuAD 1.1 阅读理解。这样做的好处是，两个任务对模型的要求不同。IMDb 主要看句级分类能力，SQuAD 则要求模型在上下文里定位答案跨度，对表示精细度要求更高。",
            s["body"],
        ),
        compact_table(
            [
                ["模型", "IMDb 准确率", "SQuAD EM/F1", "说明"],
                ["BERT-base", "93.46", "81.2 / 88.5", "全尺寸 teacher 作为上界"],
                ["DistilBERT", "92.82", "77.7 / 85.8", "分类任务差距很小，问答有更明显损失"],
                ["DistilBERT (D)", "-", "79.1 / 86.9", "在微调阶段再蒸馏一次，SQuAD 进一步回升"],
            ],
            widths=[1.15 * inch, 1.05 * inch, 1.35 * inch, 2.55 * inch],
        ),
        Spacer(1, 6),
        Paragraph(
            "这张表要证明两件事。第一，DistilBERT 不是只能保留预训练分布上的能力，它在真正微调到下游任务时仍然有效。IMDb 上它只比 BERT 低 0.64 个百分点，这说明分类型任务几乎没有被明显破坏。第二，作者还测试了“蒸馏两次”是否有收益，也就是先在预训练阶段蒸馏，再在 SQuAD 微调阶段用已经微调好的 BERT 继续指导 DistilBERT。结果从 77.7/85.8 提升到 79.1/86.9，说明对结构更复杂的问答任务来说，任务特定蒸馏仍然能继续补一部分能力。",
            s["body"],
        ),
        Paragraph(
            "因此 Table 2 的真正结论不是“DistilBERT 追平了 BERT”，而是：<b>通用蒸馏足以得到一个可以正常微调的轻量基础模型，而在某些复杂任务上，再加一层任务级蒸馏会更稳。</b> 这也让 DistilBERT 的定位更清楚了，它不是一次性把所有问题都解决，而是提供了一个很强的轻量起点。",
            s["body"],
        ),
        Paragraph("4. Table 3 与手机实验的作用：证明压缩带来了真实系统收益", s["section"]),
        Paragraph(
            "很多压缩论文只说参数变少，却不一定真的更快。DistilBERT 这篇论文专门补上了这一步。Table 3 比较的是 ELMo、BERT-base 和 DistilBERT 的参数量与 CPU 推理时间，因此它瞄准的是一个更工程的问题：<b>模型变小以后，真实部署环境中的延迟有没有变低。</b>",
            s["body"],
        ),
        compact_table(
            [
                ["模型", "参数量 (M)", "CPU 全量推理时间 (s)", "如何理解"],
                ["ELMo", "180", "895", "老一代强基线，但更大也更慢"],
                ["BERT-base", "110", "668", "teacher 基线"],
                ["DistilBERT", "66", "410", "参数约少 40%，CPU 推理约快 1.6 倍"],
            ],
            widths=[1.2 * inch, 1.05 * inch, 1.55 * inch, 2.1 * inch],
        ),
        Spacer(1, 6),
        Paragraph(
            "这张表之所以重要，是因为它把“压缩”从参数文件层面拉回了系统层面。DistilBERT 不只是 110M 到 66M 的纸面缩小，它在 CPU 上做完整推理时，延迟也从 668 秒降到 410 秒。无论你把它理解成大约 39% 的时间下降，还是大约 1.63 倍的吞吐提升，本质上都说明蒸馏确实换来了可感知的推理收益。",
            s["body"],
        ),
        Paragraph(
            "更进一步，作者还做了手机端问答演示：在 iPhone 7 Plus 上，去掉分词时间后，DistilBERT 比 BERT 快 71%，整模型大小约 207 MB。这个实验的价值不在于手机型号本身，而在于它给出一个很明确的信号：DistilBERT 已经不是“理论上更轻”，而是开始触碰到真实边缘部署的可行区间。论文甚至顺手提到模型还可以继续配合量化进一步缩小，这也解释了为什么后来的移动端 NLP 实践很喜欢把蒸馏和量化组合使用。",
            s["body"],
        ),
        PageBreak(),
        Paragraph("5. Table 4 的作用：说明方法为什么有效，而不是只给结果", s["section"]),
        Paragraph(
            "如果前面三张表回答的是“有没有用”，那么 Table 4 回答的是“为什么有用”。这张消融表以完整模型为基准，逐项拿掉 triple loss 里的组成部分，或者取消 teacher 初始化，然后观察 GLUE 宏平均分下降多少。表里的写法 `Lce - Lcos - Lmlm` 可以理解成三个损失槽位；某个位置写成 `∅`，就表示对应损失被拿掉了。",
            s["body"],
        ),
        compact_table(
            [
                ["消融设置", "实际含义", "GLUE 宏平均分变化"],
                ["∅ - Lcos - Lmlm", "去掉蒸馏交叉熵，只保留隐藏态对齐和 MLM", "-2.96"],
                ["Lce - ∅ - Lmlm", "去掉 cosine loss", "-1.46"],
                ["Lce - Lcos - ∅", "去掉 MLM loss", "-0.31"],
                ["Triple loss + random init", "保留三重损失，但不用 teacher 分层初始化", "-3.69"],
            ],
            widths=[1.5 * inch, 3.35 * inch, 1.0 * inch],
        ),
        Spacer(1, 6),
        Paragraph(
            "这张表最值得注意的不是某一个具体数字，而是下降顺序。第一，去掉 `L_ce` 会掉 2.96 分，说明 soft target 的蒸馏信号是这篇论文最核心的东西。第二，去掉 `L_cos` 也会明显变差，说明仅仅对齐输出还不够，内部隐藏状态方向的一致性确实有帮助。第三，去掉 `L_mlm` 只掉 0.31 分，说明在这个框架里，teacher 提供的蒸馏信号已经承担了大部分作用，原始 MLM 目标更多像一个辅助稳定器。第四，也是很多人第一次读会忽略的一点：如果不用 teacher 权重做“隔层初始化”，哪怕 triple loss 都还在，分数也会掉 3.69，这甚至比去掉 `L_ce` 还更严重。",
            s["body"],
        ),
        Paragraph(
            "因此，Table 4 最终告诉我们的不是“某个损失可有可无”，而是：<b>DistilBERT 的成功来自一个组合策略</b>。teacher 的软分布、隐藏状态对齐、原始语言建模目标，以及合理的 student 初始化，共同把一个更小的网络拉进了 teacher 已有的表示空间。如果把这张表读透，就会明白 DistilBERT 不是简单的“砍半层数 + 模仿输出”，而是一套完整的预训练蒸馏方案。",
            s["body"],
        ),
        Paragraph("6. 怎样用一句话概括实验部分的整体逻辑", s["section"]),
        Paragraph(
            "整篇实验部分其实是在逐层收紧论证。先用 GLUE 证明 DistilBERT 仍然是一个通用语言模型，再用 IMDb 和 SQuAD 说明它依旧可以像 BERT 一样被微调到具体任务上，接着用 CPU 和手机实验证明压缩真的换来了推理和部署收益，最后用消融实验说明这种收益并不是偶然，而是 triple loss 加 teacher 初始化共同作用的结果。也正因为这一套证据链比较完整，DistilBERT 才不仅是一篇“早期蒸馏论文”，而是后来很多轻量化 NLP 工作的参照系。",
            s["body"],
        ),
    ]
    return story


def build_pdf(path: Path, story: list) -> None:
    doc = make_doc(path)
    doc.build(story)


def main() -> None:
    register_fonts()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    build_pdf(PREREAD_OUT, build_prereading())
    build_pdf(EXP_OUT, build_experiments())
    print(f"Wrote {PREREAD_OUT}")
    print(f"Wrote {EXP_OUT}")


if __name__ == "__main__":
    main()
