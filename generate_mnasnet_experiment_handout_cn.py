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
OUT = ROOT / "MnasNet_Experiments_Guide_CN.pdf"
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
        "table_head": ParagraphStyle(
            "table_head",
            fontName=CN_FONT_NAME,
            fontSize=9.1,
            leading=11.5,
            alignment=TA_LEFT,
            wordWrap="CJK",
            textColor=colors.white,
        ),
        "table_cell": ParagraphStyle(
            "table_cell",
            fontName=CN_FONT_NAME,
            fontSize=8.9,
            leading=11.7,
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


def figure_guide_table(s):
    rows = [
        [
            Paragraph("图表", s["table_head"]),
            Paragraph("它在论文里回答什么问题", s["table_head"]),
            Paragraph("你读它时应抓住的结论", s["table_head"]),
        ],
        [
            Paragraph("Table 1", s["table_cell"]),
            Paragraph("MnasNet 在 ImageNet 上，相比现有移动模型和早期 NAS 模型，是否真的更优。", s["table_cell"]),
            Paragraph("它给出主结论：在典型手机延迟约束下，MnasNet 把准确率与延迟的折中点整体往前推了。", s["table_cell"]),
        ],
        [
            Paragraph("Table 2", s["table_cell"]),
            Paragraph("SE 模块是否值得进入搜索空间。", s["table_cell"]),
            Paragraph("它说明 SE 在这里不是装饰，而是以很小代价带来可观精度收益。", s["table_cell"]),
        ],
        [
            Paragraph("Figure 5", s["table_cell"]),
            Paragraph("如果不重新设计模型，只做常见缩放，MnasNet 还比 MobileNetV2 强吗。", s["table_cell"]),
            Paragraph("它说明 MnasNet 的优势不是单点偶然，而是在一整条缩放曲线上都成立。", s["table_cell"]),
        ],
        [
            Paragraph("Table 4", s["table_cell"]),
            Paragraph("面对新的超低延迟目标，直接缩放旧模型和重新做搜索，哪个更好。", s["table_cell"]),
            Paragraph("它证明“重新搜索一个目标特化模型”往往优于把旧模型硬缩小。", s["table_cell"]),
        ],
        [
            Paragraph("Table 3", s["table_cell"]),
            Paragraph("分类任务上的优势能否迁移到检测任务。", s["table_cell"]),
            Paragraph("它提供外部效度，说明搜索出的 backbone 不只会做分类。", s["table_cell"]),
        ],
        [
            Paragraph("Figure 6", s["table_cell"]),
            Paragraph("硬约束和软约束会怎样改变搜索行为。", s["table_cell"]),
            Paragraph("它说明 reward 不是形式主义，而是会真实改变控制器探索到的模型分布。", s["table_cell"]),
        ],
        [
            Paragraph("Table 5", s["table_cell"]),
            Paragraph("论文收益到底来自 reward，还是来自 search space。", s["table_cell"]),
            Paragraph("它是最重要的因果拆解：只改 reward 不够，reward 和新搜索空间要一起工作。", s["table_cell"]),
        ],
        [
            Paragraph("Figure 7 / Table 6", s["table_cell"]),
            Paragraph("最终架构长什么样，层间多样性是否真的重要。", s["table_cell"]),
            Paragraph("它们共同说明：不同阶段用不同 block，是移动端网络效率提升的重要来源。", s["table_cell"]),
        ],
    ]
    tbl = Table(rows, colWidths=[0.86 * inch, 2.28 * inch, 3.02 * inch])
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E537C")),
                ("BOX", (0, 0), (-1, -1), 0.7, colors.HexColor("#8BA7BF")),
                ("INNERGRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#B7C8D6")),
                ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F7FAFC")),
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


def build() -> None:
    s = styles()
    story = []
    story.append(Paragraph("MnasNet 实验部分讲义", s["title"]))
    story.append(
        Paragraph(
            "不是把表格和图逐个复述，而是把整套实验看成一条论证链<br/>目标：读懂作者为什么这样做实验、每组实验在证明什么、结果之间如何互相支撑",
            s["subtitle"],
        )
    )
    story.append(
        box(
            "读实验部分时，最容易犯的错是把每张图当成独立信息。MnasNet 的实验实际上像法庭举证：先建立主结果，再证明它能迁移、能缩放、能适应不同预算，最后再做因果拆解，说明提升到底来自哪里。这份讲义的目的，就是帮你把这些证据串起来。",
            s["small"],
        )
    )
    story.append(Spacer(1, 8))

    story.append(Paragraph("1. 整体结构：这是一套层层递进的实验设计", s["section"]))
    story.append(
        Paragraph(
            "如果只看论文标题，你会以为作者只是想报告一个新的移动端模型。但从实验结构看，作者真正想证明的是一个更强的命题：<b>当搜索目标中直接包含真实设备延迟，并且搜索空间允许网络不同阶段使用不同结构时，NAS 可以找到比现有移动网络更适合部署的模型。</b> 为了支撑这个命题，实验部分并不是简单的性能表，而是按“主结果、泛化性、实用性、机制解释”四个层次展开。Table 1 负责回答“是不是整体更强”，Figure 5 和 Table 4 负责回答“面对不同预算时是不是仍然有价值”，Table 3 回答“能不能迁移到下游任务”，Figure 6、Table 5、Figure 7 和 Table 6 则回答“为什么它会更强”。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "换句话说，实验部分不是在重复说“我们模型很厉害”，而是在一步步排除读者可能提出的质疑。你可能会问：是不是只在一个数据集上有效？是不是只是挑了一个对自己有利的点？是不是提升只是因为加入了 SE？是不是 reward 起作用但搜索空间没什么贡献？是不是最后还是一个普通的 MobileNet 变体？论文后面的图表几乎都在回应这些问题。",
            s["body"],
        )
    )

    story.append(Paragraph("2. 实验搭建：为什么作者要这样搭实验环境", s["section"]))
    story.append(
        Paragraph(
            "实验搭建首先体现了作者的立场。很多早期 NAS 为了省成本，会在 CIFAR 这类小数据集上搜索，再把结果迁移到更大的任务上。但 MnasNet 认为，这种做法一旦把真实延迟纳入目标，就会失真，因为小任务上的模型结构未必能直接代表大任务上的延迟-准确率关系。因此作者直接在 ImageNet 上做搜索，只是把每个候选模型训练得较短，以便控制搜索成本。这里的逻辑非常重要：他们宁可缩短训练过程，也不愿把搜索目标从真正关心的问题上挪开。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "第二个关键搭建是延迟测量方式。搜索本身用 `64 TPUv2` 跑，说明搜索是靠大算力完成的；但每个候选架构的 latency 却不是在 TPU 上估计，而是在 `Pixel 1` 手机的单线程大核 CPU 上实际测量。这一设置看似麻烦，实际上正是论文主张的核心体现。作者不愿再用 FLOPs 当代理，而是让目标设备真正参与评分。对读者来说，这意味着：实验环境本身就是论文论点的一部分，而不是中性的背景板。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "第三个关键搭建是比较对象的选择。作者没有只和一个 MobileNetV2 比，而是把手工设计的移动网络、自动搜索得到的 NAS 网络，以及后续的下游检测模型都放进比较中。这样做的作用是防止结论只在某一类基线下成立。你可以把它理解成：作者想证明的不只是“我们比前一篇更好”，而是“在移动端这个问题上，我们把一整条基线家族都向前推了一步”。",
            s["body"],
        )
    )

    story.append(Paragraph("3. 读图导航：每个图表在论证链中的角色", s["section"]))
    story.append(figure_guide_table(s))
    story.append(Spacer(1, 8))

    story.append(Paragraph("4. 主结果：Table 1 和 Table 2 在证明什么", s["section"]))
    story.append(
        Paragraph(
            "主结果从 `ImageNet classification` 开始，因为这是最标准、最容易和前人工作的主干结果对齐的地方。Table 1 的作用不是让你记住所有数字，而是让你看见一条新的 Pareto 前沿。作者给出 `MnasNet-A1/A2/A3` 三个模型，对应不同延迟-准确率折中点，再和 MobileNetV1、V2、NASNet、AmoebaNet 等模型比较。你真正应该抓住的是：MnasNet 不是在一个固定延迟点上偶然赢，而是在同类移动端模型常见的预算范围内，持续呈现更好的精度速度关系。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "紧跟着的 Table 2 看起来像一个小附录，实际上承担了两个作用。第一，它说明 SE 的加入确实有帮助，因此搜索空间里加入 SE 是合理的，而不是事后堆模块。第二，它也在提醒读者不要把整篇论文误读成“只是因为加了 SE 才提升”。因为即使不带 SE，自动搜索出来的模型依旧明显优于 MobileNetV2 与 NASNet。这张表的学习价值在于：它教你如何分辨“局部技巧的贡献”和“整体方法的贡献”。",
            s["body"],
        )
    )

    story.append(Paragraph("5. 实用性结果：Figure 5 和 Table 4 为什么重要", s["section"]))
    story.append(
        Paragraph(
            "Figure 5 的意义并不是再说一次“蓝线高于红线”，而是在验证架构是否具有稳定的缩放性能。现实部署里，开发者最常做的不是重新设计网络，而是调宽度、调输入尺寸，把模型塞进不同设备预算里。作者因此用两种最典型的缩放方式来考验 MnasNet：一种改 depth multiplier，也就是整体改变网络宽度；另一种改 input size，也就是改变输入分辨率。Figure 5 要证明的是，当你沿着这些常见工程操作去缩放网络时，MnasNet 的优势仍然保留。这说明它不是单点优化出来的脆弱解，而是一个结构上更稳健的架构。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Table 4 更进一步，它提出了一个非常工程化的问题：如果应用突然要求超低延迟，比如二十多毫秒，是不是把现有模型缩小就够了？作者的答案是否定的。与简单缩放相比，重新围绕这个新目标延迟做一次专门搜索，得到的模型更准。这张表的重要性在于，它把 NAS 从“自动找一个好模型”推进到“针对不同部署预算找不同的好模型”。换句话说，它强调的是目标特化，而不是统一模板。",
            s["body"],
        )
    )

    story.append(Paragraph("6. 外部效度：Table 3 为什么不能省略", s["section"]))
    story.append(
        Paragraph(
            "如果论文只做到 Table 1，读者仍然可能怀疑：这是不是一个只在分类任务上表现好的 backbone。Table 3 的作用，就是把这种怀疑往前推进一步。作者把 MnasNet 放进 `SSDLite` 检测框架中，在 COCO 上测试。这里的关键不是绝对 mAP 数字本身，而是它表明：MnasNet 在分类任务中学到的高效特征提取结构，并没有只为 ImageNet 定制死，而是能迁移到目标检测这种更复杂的下游任务。对于课堂讲解来说，这张表常常比想象中更重要，因为它告诉听众：论文不是只做 benchmark tuning，而是在证明方法的可迁移性。",
            s["body"],
        )
    )

    story.append(Paragraph("7. 机制解释：Figure 6、Table 5、Figure 7 与 Table 6", s["section"]))
    story.append(
        Paragraph(
            "实验到了这里，作者已经证明“结果更好”。但一篇好论文通常还要回答“为什么更好”。Figure 6 首先研究 reward 设计的影响。它展示当延迟被当成硬约束或软约束时，控制器采样模型的分布会发生明显变化。这个图的价值不在于某个点的数值，而在于它把 reward 从抽象公式变成了可观察的搜索行为。读到这里，你应该意识到：目标函数不是实验前随手设的超参数，而是会改变控制器探索策略的核心机制。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Table 5 则是整篇实验中最像“因果拆解”的一张表。作者把两项关键贡献分开比较：只保留传统 cell-based search space 且只优化准确率；把 reward 改成多目标但仍沿用旧搜索空间；再把新的 reward 和新的分层搜索空间都用上。结果显示，只改 reward 会让模型明显更快，但准确率有所牺牲；只有 reward 和新搜索空间一起工作，才同时拿到更低延迟和更高准确率。这张表特别值得学习，因为它展示了消融实验最理想的写法：不是简单说“每个模块都有效”，而是把论文贡献拆成结构化的因果问题来回答。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Figure 7 和 Table 6 负责完成最后一步解释。Figure 7 画出 `MnasNet-A1` 的整体架构，让读者看到最终搜出的网络并不是在全网重复一个 block，而是在不同阶段使用不同的结构组合。Table 6 紧接着把这种“层间多样性”与几种单一 block 重复的变体比较，说明如果全网只用一种结构，要么很快但不够准，要么准确率不错但延迟大幅增加。两者合起来，构成了作者关于 layer diversity 的核心论证：移动端网络的不同阶段面临不同计算环境，因此最优结构不应统一。",
            s["body"],
        )
    )

    story.append(Paragraph("8. 把整套实验压成一句话，你应该学到什么", s["section"]))
    story.append(
        Paragraph(
            "MnasNet 的实验部分真正教给读者的，不只是“某个模型赢了某个基线”，而是一种研究移动端深度学习的方法论。首先，不要用单一代理指标替代真实部署目标；其次，不要把一个搜索结果只在单一预算点上验证，而要看它在缩放与迁移中是否仍然成立；最后，当论文声称两个因素共同带来提升时，必须设计能拆开这两个因素的消融实验。也正因为如此，MnasNet 的实验读起来会比普通结果表更有学习价值，因为它展示的是一整套“如何把系统约束写进模型研究”的思路。",
            s["body"],
        )
    )
    story.append(
        box(
            "如果你要在课堂上用一句话总结实验部分，可以这样说：作者先用主结果证明 MnasNet 更强，再用缩放和迁移证明它不是偶然成立，最后用消融实验证明提升确实来自“真实延迟驱动的多目标目标函数”与“允许层间多样性的搜索空间”这两点。",
            s["small"],
            bg="#EAF7EE",
            border="#8EBB9A",
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        Paragraph(
            "配套论文：Mingxing Tan 等，MnasNet: Platform-Aware Neural Architecture Search for Mobile，arXiv:1807.11626。",
            s["small"],
        )
    )

    make_doc(OUT).build(story)


if __name__ == "__main__":
    register_fonts()
    build()
    print(f"Wrote {OUT}")
