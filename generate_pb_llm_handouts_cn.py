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
PREREAD_OUT = OUT_DIR / "PB-LLM_Pre-reading_CN.pdf"
EXP_OUT = OUT_DIR / "PB-LLM_Experiments_Guide_CN.pdf"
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


def figure_guide_table(s):
    rows = [
        [
            Paragraph("图表", s["table_head"]),
            Paragraph("它在论文里回答什么问题", s["table_head"]),
            Paragraph("应关注的结论、数据与含义", s["table_head"]),
        ],
        [
            Paragraph("Figure 1", s["table_cell"]),
            Paragraph("PB-LLM 的基本 block 长什么样，部分二值化具体如何嵌进 Transformer 线性层。", s["table_cell"]),
            Paragraph("这张图把整篇方法压缩成一个结构图。注意力里的 Q/K/V 投影和 FFN 线性层都被替换成“部分二值化权重 + 列级缩放”的形式，而不是简单把整层直接压成 ±1。右侧 BoolQ 小图的作用是给一个直觉性的预告：PB-LLM 不是纯概念，它在极低 bit 下仍能明显高于随机猜测，并向全精度模型靠近。读这张图时要抓住的重点不是具体数字，而是作者把“保留少量显著权重”放在了整个 block 的中心。", s["table_cell"]),
        ],
        [
            Paragraph("Figure 2", s["table_cell"]),
            Paragraph("把传统视觉二值化方法直接迁移到 LLM 会怎样。", s["table_cell"]),
            Paragraph("这是整篇论文最关键的“反证图”。附录 Table 4 给出了具体数值：随机猜测的平均表现约为 0.36，而 BNN、XNOR、Bi-Real、ReCU、FDA 在 OPT-1.3B 上大约只有 0.30 到 0.32，甚至低于随机猜。这个结果说明 LLM 二值化不是普通低 bit 量化的线性延伸，而是会出现灾难性崩溃。Figure 2 的作用就是先把“现成方法直接迁移即可”这条路堵死，从而让 PB-LLM 的提出变得有必要。", s["table_cell"]),
        ],
        [
            Paragraph("Figure 3", s["table_cell"]),
            Paragraph("显著权重在矩阵里有没有列结构或明显聚类。", s["table_cell"]),
            Paragraph("图里白点表示被保留下来的约 5% 显著权重。它们在矩阵中分布较散，没有明显的列块状结构。这个观察直接支持方法设计：如果显著权重不是沿列集中，那么按列保留会一并留下大量并不重要的权重，既浪费 bit 预算，也不一定更有效。因此作者选择按元素筛选。也就是说，Figure 3 在论文里承担的是“为什么粒度要做到 element-wise，而不是更结构化但更粗的 column-wise”的解释任务。", s["table_cell"]),
        ],
        [
            Paragraph("Figure 4", s["table_cell"]),
            Paragraph("保留显著权重会不会把整体 bit 数拉回去。", s["table_cell"]),
            Paragraph("作者在这里分析总 bit 成本与二值化比例 rbinary 的关系。图想说明的是，只要大多数权重仍然被二值化，哪怕把少量显著权重保留成 8-bit，并额外付出索引存储成本，总体 bit 数依然处于很低水平，而不会退化回普通 8-bit 或 4-bit 量化。这张图的意义在于告诉读者：部分二值化不是“偷回高 bit”而已，而是在存储上仍然划算的折中。", s["table_cell"]),
        ],
        [
            Paragraph("Table 1", s["table_cell"]),
            Paragraph("PB-GPTQ 在 PTQ 框架下是否比直接舍入更有效，以及显著权重筛选标准是否重要。", s["table_cell"]),
            Paragraph("这张表看的是 C4 perplexity，越低越好。以 50% 显著权重为例，RTN-Magnitude 约为 24.57，RTN-Hessian 约为 20.25，而 PB-GPTQ-Hessian 可降到 17.76，说明引入 GPTQ 式的误差补偿确实有帮助。当显著权重降到 10% 时，PB-GPTQ-Hessian 仍然有 165.68，虽然远好于 RTN-Hessian 的 7508.78，但已经明显失稳。这张表的作用是：先证明 PTQ 路线比直接二值化强很多，再说明它在真正接近 1-bit 的区间里仍有能力边界。", s["table_cell"]),
        ],
        [
            Paragraph("Figure 5", s["table_cell"]),
            Paragraph("冻结显著权重是否能让 QAT 更容易收敛。", s["table_cell"]),
            Paragraph("Figure 5 给的是训练损失曲线。作者比较“冻结显著权重”和“不冻结显著权重”两种设置，结果显示只保留并冻结约 2% 权重时，损失下降明显更快。这里的含义不是 2% 这个数值本身神奇，而是说明少量显著权重相当于模型能力的锚点。把这些锚点保住，优化问题会简单得多。这张图在论文中的角色，是为后面的 QAT 设计提供直接经验支持。", s["table_cell"]),
        ],
        [
            Paragraph("Figure 6", s["table_cell"]),
            Paragraph("只加“冻结显著权重 + 最优缩放”而不完整训练，是否已经有帮助。", s["table_cell"]),
            Paragraph("这张图非常有方法味道。它比较 XNOR、BNN、去掉显著权重冻结的 PB-LLM、去掉最优缩放的 PB-LLM、完整 PB-LLM 和全精度 OPT1.3B 在 C4 上的 perplexity。数值上，XNOR 约 367.38，BNN 约 322.61，去掉显著权重冻结约 141.80，去掉最优缩放约 109.58，而完整 PB-LLM 约 47.82，全精度约 16.07。也就是说，哪怕不做完整训练，只把这两个机制加入预训练模型，就已经能显著改善结果。这说明显著权重冻结和最优缩放并不是边角技巧，而是抓住了问题的主矛盾。", s["table_cell"]),
        ],
        [
            Paragraph("Figure 7", s["table_cell"]),
            Paragraph("PB-LLM 在 QAT 中恢复能力的速度和极低 bit 条件下的稳定性。", s["table_cell"]),
            Paragraph("Figure 7 分成上下两组。上半部分是 30% 显著权重、约 4-bit 的 PB-LLM 与 4-bit LLM-QAT 对比；下半部分是 5% 显著权重、约 3-bit 的更极端设定。你应重点看平均性能那两张子图：在 30% 显著权重下，PB-LLM 随 epoch 增加能较快恢复七个零样本任务上的表现；而在 5% 显著权重、接近 3-bit 的条件下，普通 LLM-QAT 明显更难训练，而 PB-LLM 仍能逐步把能力拉回来。换句话说，这张图不是在证明“PB-LLM 稍微好一点”，而是在证明它在更激进低 bit 条件下更稳、更能收敛。", s["table_cell"]),
        ],
        [
            Paragraph("Table 2", s["table_cell"]),
            Paragraph("在零样本常识推理任务上，PB-LLM 与 RTN、SmoothQuant、LLM-QAT 的相对位置。", s["table_cell"]),
            Paragraph("这是整篇论文最直接的结果表。平均分上，全精度 LLaMA-7B 为 68.7，RTN 为 65.2，SmoothQuant 为 63.0，LLM-QAT 为 66.6，PB-GPTQ10% 只有 36.5，PB-GPTQ30% 为 54.2，PB-LLM10% 为 60.6，PB-LLM30% 为 66.9。这里最有意义的不是单任务波动，而是两点：第一，PB-LLM30% 已经与 LLM-QAT 打到同一量级甚至略高；第二，PB-LLM10% 虽然下降，但仍保有明显高于随机和崩溃态的推理能力。这支持了作者的核心判断：部分二值化确实让模型向 1-bit 方向推进变得现实。", s["table_cell"]),
        ],
        [
            Paragraph("Table 3", s["table_cell"]),
            Paragraph("PB-GPTQ 在 perplexity 上的变化趋势。", s["table_cell"]),
            Paragraph("这张表进一步量化 PTQ 的边界。全精度在 C4 上约为 7.34，GPTQ 4-bit 约为 8.70，而 PB-GPTQ50% 甚至可达到 8.15，说明在显著权重保留足够多时，PB-GPTQ 的 PTQ 路线相当强。但当比例降到 20%、10%、5% 时，C4 perplexity 分别恶化到 20.61、72.11 和 401.65，WikiText2 与 PTB 也同步失稳。它在论文中的作用，是把一个重要信息讲清楚：极低 bit 的真正难点不只是“能不能做 PTQ”，而是“当高 bit 保护比例继续下降时，PTQ 会快速失去支撑力”。", s["table_cell"]),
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


def build_prereading() -> None:
    s = styles()
    story = []
    story.append(Paragraph("PB-LLM 读前预备讲义", s["title"]))
    story.append(
        Paragraph(
            "关于《PB-LLM: Partially Binarized Large Language Models》<br/>目标：在正式读论文前，先把“1-bit 为什么比 4-bit 难得多”“为什么显著权重决定成败”“PB-GPTQ 和 PB-LLM 分别在做什么”这三条线接起来",
            s["subtitle"],
        )
    )
    story.append(
        box(
            "这篇论文最容易让人误读的地方，是把它当成“普通量化继续降 bit”的工作。实际上，PB-LLM 更像是在问：LLM 能不能被推进到接近二值网络的极限压缩区间，而不彻底丢掉语言推理能力。理解它的关键不只是量化，而是显著权重、二值化误差、以及 PTQ 与 QAT 在极低 bit 区间里的不同角色。",
            s["small"],
        )
    )
    story.append(Spacer(1, 8))

    story.append(Paragraph("1. 这篇论文解决的不是一般低比特，而是“接近 1-bit”的极限问题", s["section"]))
    story.append(
        Paragraph(
            "在常规 LLM 量化里，`8-bit` 已经相对成熟，`4-bit` 是一个仍有挑战但可用的区间；而这篇论文讨论的，是更激进的 `1-bit weight binarization`。二值化的含义是，大部分权重不再用整数多级表示，而只保留 `+1 / -1` 这样的符号信息。这样做的潜在收益极大，因为它把参数存储成本压到极低；但问题也同样极端。对大语言模型而言，权重不只是数值容器，它们还承载着大量细微的尺度差异。一旦只保留符号而丢掉幅值，大模型的语言推理能力很容易直接塌掉。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这也是为什么作者在开篇先复现多种经典视觉二值化方法，再用 Figure 2 说明这些方法在 LLM 上几乎比随机猜还差。这个实验的作用不是简单“打前人脸”，而是在建立问题边界：<b>LLM 的二值化不是把 CNN 二值化方法平移过来就行</b>。如果把这条边界意识到，后面提出的部分二值化就会更容易理解。",
            s["body"],
        )
    )

    story.append(Paragraph("2. 为什么“只保留少量显著权重”会变成核心思想", s["section"]))
    story.append(
        Paragraph(
            "PB-LLM 的直觉非常朴素：既然完全二值化会把模型压坏，那么也许不是所有权重都应该被同等对待。某些权重在 LLM 中更“关键”，如果把它们也粗暴压成 `±1`，带来的误差会远大于一般权重。于是作者引入 `salient weights`，也就是显著权重。方法上，大部分权重被二值化，而一小部分显著权重保留在更高 bit。论文把这种混合存储形式称为 `partially-binarized weight matrix`。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这里最值得提前理解的是两个判断。第一，显著权重不是越多越好，因为保留太多会把整体 bit 成本抬回去，失去二值化的意义；第二，显著权重也不能太少，否则模型关键能力无法被托住。作者在 Figure 4 中讨论的正是这个权衡：在仅保留少量高 bit 权重时，总体 bit 数仍然很低，因此部分二值化在存储上是划算的。换句话说，这篇论文的核心不是“放弃二值化”，而是“让二值化从全有或全无，变成结构化妥协”。",
            s["body"],
        )
    )
    story.append(
        box(
            "可以把 PB-LLM 的基本想法记成一句话：不是所有权重都值得用同样粗的尺子去量。极低 bit 里，少量关键权重需要更高精度，剩余大部分权重才适合被压到二值。",
            s["small"],
            bg="#F7F3E8",
            border="#CDBA84",
        )
    )
    story.append(Spacer(1, 6))

    story.append(Paragraph("3. 显著权重怎么找：这篇论文更偏向简单但有效的标准", s["section"]))
    story.append(
        Paragraph(
            "作者在 `3.2.1` 里专门讨论显著权重的三个问题：判别标准、粒度和存储成本。判别标准上，他们比较了按 `magnitude` 选和按 `Hessian` 选。Hessian 在 PTQ 文献里很重要，因为它反映某个权重误差对整体损失的敏感度；但作者发现，就“找出该保留哪些显著权重”这件事而言，Magnitude 与 Hessian 的差别并没有大到足以抵消复杂度，因此在最终方法里更偏向使用幅值大小这一简单标准。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "粒度上，作者还比较了按元素选和按列选。Figure 3 给出一个很关键的观察：显著权重在矩阵里分布较散，没有清晰的列结构。因此按列保留会把许多不必要的权重一并带上，既浪费 bit，也未必更有效。这个观察很有学习价值，因为它提醒你：结构化压缩虽然硬件友好，但前提是数据分布真的具有结构模式；否则，元素级筛选反而更合理。",
            s["body"],
        )
    )

    story.append(PageBreak())

    story.append(Paragraph("4. PTQ 版本的 PB-GPTQ：在不训练的前提下尽量把二值化拉回来", s["section"]))
    story.append(
        Paragraph(
            "在 PTQ 框架下，作者借鉴 GPTQ 的思路，提出了 `PB-GPTQ`。它的目标不是直接把所有权重都扔进二值化，而是先把权重拆成显著部分和待二值化部分，再用 Hessian 引导逐步补偿量化误差。读这部分时，你不必一开始完全吃透推导细节，但要抓住一个本质：`PB-GPTQ` 想做的是，在不进行完整再训练的前提下，把“极低 bit 带来的灾难性误差”尽量在层内一步步修补回来。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Table 1 和 Table 3 一起说明了 PTQ 路线的能力边界。相较直接舍入，PB-GPTQ 确实显著更好，尤其在显著权重保留比例较高时，perplexity 下降很多；但当显著权重比例从 30% 再降到 10% 或 5% 时，结果会迅速恶化。这说明：`PTQ 能救一部分，但在真正接近 1-bit 的区间仍然不够稳。` 这也自然引出为什么作者还要做 QAT。",
            s["body"],
        )
    )

    story.append(Paragraph("5. QAT 版本的 PB-LLM：冻结显著权重，加上最优缩放", s["section"]))
    story.append(
        Paragraph(
            "QAT 部分的思路同样非常清楚。作者希望训练尽量高效，所以并没有把所有部分都重新学一遍，而是提出两个关键机制：`Salient Weights Frozen` 和 `Optimal Scaling Factor for Binary Weights`。前者的含义是，在训练开始时先挑出显著权重并保持它们高 bit 冻结不动，让模型的关键信息锚点不要再被破坏；后者的含义是，对剩余二值权重按列乘一个最优缩放系数，尽量减小二值化误差。",
            s["body"],
        )
    )
    story.append(Paragraph("alpha* = ||w_F||_1 / n_w", s["formula"]))
    story.append(
        Paragraph(
            "这个最优缩放公式背后的思想并不复杂。既然二值权重只剩 `±1`，那么它们缺失的不是符号，而是幅值信息；缩放因子做的就是把丢失的平均幅值部分补回来。相比搜索式的经验调参，论文强调这一列级缩放是可以从误差最小化直接推出来的，因此更干净、更贴近方法本身。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Figure 5、Figure 6 和 Figure 7 形成一条连续逻辑。Figure 5 说明冻结少量显著权重会让训练更快收敛；Figure 6 说明即使不做完整 QAT，仅靠“冻结显著权重 + 最优缩放”也能保住一部分能力；Figure 7 进一步说明，在真正训练之后，PB-LLM 能比普通低 bit LLM-QAT 更快、更稳地恢复零样本推理能力，尤其在更激进的 3-bit 近似设定里更明显。",
            s["body"],
        )
    )

    story.append(Paragraph("6. 带着这些问题再去读论文", s["section"]))
    story.append(
        Paragraph(
            "正式阅读时，可以持续追问四个问题。第一，为什么现有视觉二值化方法在 LLM 上会直接失效？第二，显著权重到底是在保护信息，还是只是在偷回 bit？第三，PB-GPTQ 和 PB-LLM 的区别，是“有没有训练”这么简单，还是对应了两种不同的误差修复思路？第四，这篇论文真正证明的是“二值化可行”，还是“部分二值化比完全二值化更现实”？如果你带着这四个问题看方法和实验，PB-LLM 的主线会非常清楚。",
            s["body"],
        )
    )
    story.append(
        box(
            "如果只记住一句话，请记住：PB-LLM 不是在证明“LLM 可以粗暴地 1-bit 化”，而是在证明“只要保护少量关键权重，并用合适的 PTQ/QAT 机制修补误差，LLM 可以被推进到非常接近 1-bit 的极低存储区间”。",
            s["small"],
            bg="#EAF7EE",
            border="#8EBB9A",
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        Paragraph(
            "建议阅读顺序：Abstract -> Figure 1 / Figure 2 -> Section 3.2 显著权重 -> Section 3.3 PB-GPTQ -> Section 3.4 PB-LLM QAT -> Table 2 / Table 3 -> Appendix 中 Table 4。",
            s["body_noindent"],
        )
    )
    story.append(
        Paragraph(
            "配套论文：Yuzhang Shang 等，PB-LLM: Partially Binarized Large Language Models，arXiv:2310.00034。",
            s["small"],
        )
    )

    make_doc(PREREAD_OUT).build(story)


def build_experiment_guide() -> None:
    s = styles()
    story = []
    story.append(Paragraph("PB-LLM 实验讲义", s["title"]))
    story.append(
        Paragraph(
            "不是逐图逐表复述，而是把实验部分看成一条论证链<br/>目标：弄清作者在怎样证明“极低 bit 的 LLM 二值化并非完全不可行，但必须依赖显著权重保护与针对性的 PTQ/QAT 设计”",
            s["subtitle"],
        )
    )
    story.append(
        box(
            "这篇论文的实验部分有很强的递进关系：先用失败实验证明“现成二值化方法不行”；再用显著权重分析说明“问题出在极少数关键权重不能被粗暴压掉”；接着分别在 PTQ 和 QAT 下展示部分二值化如何修复性能；最后再把结果与 RTN、SmoothQuant、LLM-QAT 等已有工作对比，说明这种方法在 4-bit 甚至更接近 1-bit 的区间里有现实意义。",
            s["small"],
        )
    )
    story.append(Spacer(1, 8))

    story.append(Paragraph("1. 实验总目标：不是证明“量化有用”，而是证明“1-bit 附近仍有可行区”", s["section"]))
    story.append(
        Paragraph(
            "PB-LLM 的实验目标比一般量化论文更尖锐。它不是在讨论 8-bit 或普通 4-bit 是否可行，而是在追问：<b>当大部分权重被压到二值形式时，LLM 的语言推理能力是否还有可能被保住。</b> 为了回答这个问题，作者必须先证明三件事。第一，完全照搬现有二值化方法不行；第二，部分二值化确实比完全二值化更合理；第三，只有把 PTQ 与 QAT 都针对这个结构重新设计，才能把结果真正拉回来。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "因此，这篇论文的实验不是从“最好结果”开场，而是从“为什么直接做会失败”开始。这个结构非常值得学，因为它让后续方法不只是看起来有效，而是有了明确的必要性。",
            s["body"],
        )
    )

    story.append(Paragraph("2. 实验搭建：模型、数据、训练方式分别对应什么考虑", s["section"]))
    story.append(
        Paragraph(
            "主实验集中在 `LLaMA-7B` 上，这个选择很实际：模型足够大，能代表 LLM 的数值特性，同时还在可实验范围内。训练数据使用 `RedPajama-simple-1B`，因为原始 LLaMA 训练数据并不公开。这个数据集是 RedPajama-1T 的一个小子集，虽然规模远小于完整预训练语料，但足以支撑作者验证“在较小公开数据上，部分二值化 QAT 是否还能恢复能力”。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "评估指标主要是七个零样本常识推理任务以及 perplexity。前者回答“语言推理能力还在不在”，后者回答“语言分布有没有被压坏”。这种组合很重要，因为极低 bit 量化下，一个模型也许在某些选择题任务上还能碰巧做对，但内部语言分布已经非常扭曲；反过来，仅看 perplexity 也不足以说明推理能力完整保住。",
            s["body"],
        )
    )

    story.append(Paragraph("3. 读图导航：每张图表在实验论证中的作用", s["section"]))
    story.append(figure_guide_table(s))
    story.append(Spacer(1, 8))

    story.append(Paragraph("4. 第一层证据：Figure 2 先证明“传统二值化方法不适用”", s["section"]))
    story.append(
        Paragraph(
            "Figure 2 以及附录 Table 4 是整篇实验的起点。作者把 BNN、XNOR、Bi-Real、ReCU、FDA 等经典二值化方法迁移到 LLM 上，结果显示这些方法的表现甚至差于随机猜测。这个结论非常关键，因为它为 PB-LLM 提供了研究必要性：如果现有方法已经能工作，那么部分二值化就只是又一个小改进；但现在的结论是，`完全二值化在 LLM 上会直接失效`，因此必须重新定义二值化方式。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这组实验在逻辑上的作用，是先排除一个最自然的想法：把视觉里的 BNN 方法迁移到 LLM。排除掉这条路之后，作者才有理由把注意力集中到显著权重和混合精度存储上。",
            s["body"],
        )
    )

    story.append(Paragraph("5. 第二层证据：显著权重分析解释了为什么“部分”二值化是必要的", s["section"]))
    story.append(
        Paragraph(
            "Figure 3 和 Figure 4 负责从结构上解释论文的方法选择。Figure 3 说明显著权重在矩阵中分布比较分散，没有明显列模式，因此按元素筛选比按列筛选更合适。Figure 4 则回答一个现实问题：如果保留一部分高 bit 权重，会不会马上失去存储优势？作者给出的答案是否定的，只要保留比例足够小，总体 bit 预算依然远低于普通低 bit 量化。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这两张图其实是在把“部分二值化”从经验技巧变成一个有根据的设计。第一，它符合显著权重的实际分布；第二，它在存储成本上仍然划算。也因此，论文的方法不是退缩到高 bit，而是在极低 bit 条件下做最小必要妥协。",
            s["body"],
        )
    )

    story.append(Paragraph("6. 第三层证据：PTQ 路线说明“部分二值化先天比直接二值化更强”", s["section"]))
    story.append(
        Paragraph(
            "Table 1 和 Table 3 对应的是 PTQ 路线的 `PB-GPTQ`。Table 1 主要看不同显著权重筛选方式和比例下的 perplexity，Table 3 则把这一结果放到 LLaMA-7B 上继续验证。最重要的趋势有两个。第一，PB-GPTQ 显著优于 RTN，说明 Hessian 引导的误差补偿在部分二值化里是有效的。第二，当显著权重比例从 50% 降到 10% 甚至 5% 时，perplexity 会迅速恶化，表明单靠 PTQ 很难把模型推到极端接近 1-bit 的区间。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这组实验的作用，不是把 PTQ 吹成万能方法，而是建立一个过渡判断：在不训练的前提下，部分二值化已经明显好于粗暴二值化，但它的恢复能力仍然有限，因此还需要 QAT 进一步修复能力。",
            s["body"],
        )
    )

    story.append(PageBreak())

    story.append(Paragraph("7. 第四层证据：QAT 路线解释了 PB-LLM 为什么能在更低 bit 区间工作", s["section"]))
    story.append(
        Paragraph(
            "Figure 5、Figure 6 和 Figure 7 是整篇实验最有方法价值的部分。Figure 5 比较冻结和不冻结显著权重时的训练损失曲线，说明只保留并冻结约 2% 高 bit 权重，就能让训练更快收敛。Figure 6 进一步表明，仅加入“冻结显著权重 + 最优缩放”这两个机制，即使不完整训练，也已经能显著改善 perplexity。Figure 7 则把这种改善延伸到完整 QAT 过程：在 30% 显著权重的 4-bit 场景下，PB-LLM 能较快恢复七个零样本任务上的能力；而在更激进的 5% 显著权重、接近 3-bit 的设定下，普通 LLM-QAT 更容易失败，而 PB-LLM 仍能逐步把能力拉回来。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这说明作者并不是单靠“保留一点高 bit 权重”就赢了，而是通过两个很有针对性的 QAT 机制，让部分二值化真正变成可训练结构。换句话说，显著权重保护解决的是信息锚点问题，最优缩放解决的是二值残差的幅值恢复问题，两者配合才构成 PB-LLM 的核心训练逻辑。",
            s["body"],
        )
    )

    story.append(Paragraph("8. 最终对比：Table 2 说明 PB-LLM 在 4-bit 区间已经有竞争力", s["section"]))
    story.append(
        Paragraph(
            "Table 2 是最直接的结果对比。它把 PB-LLM 与 RTN、SmoothQuant、LLM-QAT 以及 PTQ 版 PB-GPTQ 放在同一张表里比较七个零样本任务。这里最值得注意的不是单个任务的输赢，而是整体趋势：`PB-LLM 30%` 在平均分上达到 `66.9`，已经接近甚至略高于 `LLM-QAT` 的 `66.6`；而 `PB-LLM 10%` 虽然明显下降，但仍保有一定推理能力。这个结果支撑了论文最重要的判断：部分二值化不是只在理论上成立，而是在 4-bit 甚至更接近 1-bit 的区间里确实提供了一条可行路线。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "同时，这张表也提醒你不要过度解读。`PB-GPTQ 10%` 非常差，说明如果没有 QAT，极端低 bit 仍然很脆弱；`PB-LLM 10%` 也没有接近全精度，说明“完全接近 1-bit 还能不掉点”仍然是远未解决的问题。因此，这篇论文更准确的贡献不是“LLM 可以彻底 1-bit 化”，而是“部分二值化让 LLM 向 1-bit 推进成为现实研究方向”。",
            s["body"],
        )
    )

    story.append(Paragraph("9. 读完实验后，应当留下什么理解", s["section"]))
    story.append(
        Paragraph(
            "PB-LLM 的实验部分展示了一条很清晰的方法学逻辑。先用失败实验证明问题真实存在，再用结构分析说明为什么必须引入显著权重，接着分别在 PTQ 和 QAT 下展示部分二值化如何工作，最后再和现有 4-bit 方法比较，证明它不是纯粹理论玩具。这种写法非常适合学习，因为它不是从“我们更强”开始，而是从“为什么这个问题以前做不通”开始，一步步把方法的必要性和有效性建立起来。",
            s["body"],
        )
    )
    story.append(
        box(
            "如果要一句话总结实验部分，可以这样说：作者先证明传统二值化在 LLM 上会崩，再说明只保护少量显著权重能让极低 bit 量化重新变得可行，随后通过 PB-GPTQ 与 PB-LLM 两条路线分别证明这种结构在 PTQ 和 QAT 中都能恢复一部分甚至相当多的语言推理能力。",
            s["small"],
            bg="#EAF7EE",
            border="#8EBB9A",
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        Paragraph(
            "配套论文：Yuzhang Shang 等，PB-LLM: Partially Binarized Large Language Models，arXiv:2310.00034。",
            s["small"],
        )
    )

    make_doc(EXP_OUT).build(story)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    register_fonts()
    build_prereading()
    build_experiment_guide()
    print(f"Wrote {PREREAD_OUT}")
    print(f"Wrote {EXP_OUT}")


if __name__ == "__main__":
    main()
