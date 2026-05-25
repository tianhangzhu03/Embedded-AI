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
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path("/Users/benjaminzth/Desktop/Courses/Embedded-AI")
OUT_DIR = ROOT / "Quantization"
PREREAD_OUT = OUT_DIR / "SmoothQuant_Pre-reading_CN.pdf"
EXP_OUT = OUT_DIR / "SmoothQuant_Experiments_Guide_CN.pdf"
CN_FONT_NAME = "ArialUnicodeEmbedded"
CN_FONT_PATH = "/Library/Fonts/Arial Unicode.ttf"
FORMULA_DIR = ROOT / "tmp" / "smoothquant_formulas"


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
            leading=11.4,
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
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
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


def formula_card(label: str, tex: str, style, *, max_height: float = 0.52 * inch, font_size: int = 18):
    img = formula_block(
        tex,
        max_width=5.25 * inch,
        max_height=max_height,
        font_size=font_size,
        fig_width=7.2,
        fig_height=0.72,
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
        Paragraph("SmoothQuant 读前预备讲义", s["title"]),
        Paragraph(
            "关于《SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models》<br/>目标：在正式精读前，先把“为什么 LLM 的激活比权重更难量化”“SmoothQuant 的平滑变换到底在做什么”“为什么它既保精度又保硬件效率”这三条线接起来。",
            s["subtitle"],
        ),
        box(
            "这篇论文的关键不是提出一个更复杂的 INT8 校准技巧，而是提出一个非常干净的判断：LLM 量化真正的瓶颈不在权重，而在激活里的 outlier。SmoothQuant 不是去硬顶这些 outlier，而是通过一个数学等价的离线变换，把量化难度从激活迁移到更容易承受的权重上，因此最终实现了训练无关、硬件友好的 W8A8。",
            s["small"],
        ),
        Spacer(1, 8),
    ]

    story.append(Paragraph("1. 读这篇论文前，先把问题摆对：为什么大家执着于 W8A8", s["section"]))
    story.append(
        Paragraph(
            "对大语言模型来说，真正昂贵的不只是参数存储，还有推理时反复进行的矩阵乘法与显存带宽。只量化权重当然能省一些显存，但如果激活仍保持高精度，很多最重的算子仍不能完全落到 INT8 的高效内核上。SmoothQuant 之所以重要，是因为它试图实现 `W8A8`，也就是权重和激活都使用 8-bit 整数表示。这样做的系统收益很直接：显存占用明显下降，矩阵乘法可转入通用的 INT8 GEMM/BMM 内核，吞吐通常显著提升。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "如果把系统视角说得再具体一点，`权重` 是长期驻留显存的模型参数，主要决定模型本身有多大；`激活` 是每次推理时不断生成和搬运的中间张量，决定运行时内存和数据流量。在 `Y=XW` 这类线性层里，两者都是矩阵乘法的输入。把它们从 `FP16` 压到 `INT8`，等于把每个数从 `2 byte` 压到 `1 byte`，因此参数和中间张量占用都大约减半，显存带宽同一时间也能搬运更多元素。更关键的是，只有当权重和激活两侧都能进入 `INT8`，主干矩阵乘法才能比较干净地走标准 `INT8 GEMM/BMM` 内核；如果激活仍是高精度，系统往往需要混合精度路径或额外转换，速度收益就会明显打折。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "但这里的难点恰恰在于，LLM 的激活并不像 CNN 或较小的 Transformer 那样容易量化。作者观察到，当模型规模上去之后，激活里会出现幅值极大的 outlier channel。这些 outlier 把整个量化范围拉得很宽，导致大多数普通值只能挤在极少数有效量化等级里，误差一下变大。换句话说，问题不是 INT8 本身不够，而是 activation 的分布太不友好。",
            s["body"],
        )
    )

    story.append(Paragraph("2. 量化基础只需要抓住三件事：步长、粒度、硬件映射", s["section"]))
    story.append(
        Paragraph(
            "论文在 `Preliminaries` 里采用的是最常见的均匀整数对称量化。直观上，就是先用一个量化步长 `Δ` 把浮点张量缩放到整数网格上，再做四舍五入。这里真正值得记住的不是公式细节，而是量化误差和量化范围之间的关系：范围越大，步长越粗，普通值越容易丢精度；范围越小，步长越细，但容易把极端值裁坏。",
            s["body"],
        )
    )
    story.append(formula_block(r"$\bar{X}_{\mathrm{INT8}}=\mathrm{round}(X_{\mathrm{FP16}}/\Delta),\qquad \Delta=\max(|X|)/(2^{N-1}-1)$"))
    story.append(
        Paragraph(
            "第二个概念是量化粒度。`per-tensor` 用一个步长量化整个矩阵，最省事也最符合高性能内核；`per-token` 为每个 token 单独定步长；`per-channel` 为每个通道单独定步长。论文的一个关键洞见是：如果单看精度，activation 的 per-channel 量化几乎能把精度追回到 FP16；但它和标准 INT8 GEMM 的执行方式不匹配，因为高效内核要求缩放主要沿外维度完成，而不是在内积过程中插入细粒度重缩放。因此 SmoothQuant 不是说 per-channel 思路不准，而是说它在现有硬件上“不合算”。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "第三个概念是矩阵乘法在 Transformer 中的位置。对于一个线性层，作者把它写成 `Y = XW`，其中 `X` 是激活，`W` 是权重。SmoothQuant 关注的不是某个零散层，而是几乎所有计算最重的线性层和 attention 中的 BMM。只要这些算子都能稳定落在 INT8 上，整个模型的推理效率才会真正提升。",
            s["body"],
        )
    )
    story.append(formula_block(r"$Y=XW,\qquad X\in \mathbb{R}^{T\times C_i},\ W\in \mathbb{R}^{C_i\times C_o}$"))

    story.append(Paragraph("3. 这篇论文最重要的经验观察：outlier 不是随机噪声，而是固定通道现象", s["section"]))
    story.append(
        Paragraph(
            "作者在 `Figure 4` 和 `Table 1` 里先做了一件非常关键的工作：不是急着给方法，而是先把 activation 难量化的结构性原因钉住。结论有三层。第一，权重分布相对平滑、均匀，INT8 量化通常问题不大；第二，激活里确实存在比普通值大得多的 outlier；第三，这些 outlier 往往持续出现在固定通道中，而不是每个 token 都随机换位置。这一点很关键，因为它说明问题具有“channel structure”，不是纯随机扰动。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这也解释了为什么 `per-token` 激活量化帮助不大。因为问题不在于“某个 token 偶尔特别大”，而在于“某几个通道一直很大”。如果某个通道始终有高幅值，那么按 token 切分步长并不能真正缓解这个通道把量化范围撑开的事实。反过来，如果能按 channel 平滑这些 outlier，量化误差就会显著下降。SmoothQuant 整篇方法其实都建立在这个经验观察之上。",
            s["body"],
        )
    )
    story.append(
        compact_table(
            [
                ["你在读原文时要注意的对比", "论文给出的含义"],
                ["权重 vs 激活", "权重量化相对容易，真正的瓶颈是 activation outliers。"],
                ["per-token vs per-channel", "per-channel 更能对准问题结构，但原生实现不利于 INT8 GEMM。"],
                ["精度 vs 硬件效率", "很多方法只在一边做得好；SmoothQuant 的目标是两边同时保住。"],
            ],
            [2.1 * inch, 4.45 * inch],
        )
    )
    story.append(Spacer(1, 6))

    story.append(Paragraph("4. SmoothQuant 的核心变换：不是压掉 outlier，而是迁移量化难度", s["section"]))
    story.append(
        Paragraph(
            "理解 SmoothQuant 的最好方式，是把它看成一个“等价重参数化”。作者对输入激活按通道除以一个平滑因子 `s`，同时对权重按相反方向乘上同一个 `s`。这样前向函数保持不变，但激活的通道尺度会被压平，原本集中在激活里的 outlier 被迁移到了权重中。因为权重本来就比激活更平滑、更好量化，所以整体上模型变得更适合做 W8A8。",
            s["body"],
        )
    )
    story.append(
        formula_block(
            r"$Y=(X\,\mathrm{diag}(s)^{-1})(\mathrm{diag}(s)\,W)=\hat{X}\hat{W}$",
            max_width=5.65 * inch,
            max_height=0.26 * inch,
            font_size=17,
            fig_width=7.2,
            fig_height=0.42,
        )
    )
    story.append(
        Paragraph(
            "这里最值得注意的是“等价”二字。SmoothQuant 不是重新训练模型去学一套新参数，而是在离线阶段对参数表示做一次搬运。运行时你看到的是已经被平滑后的激活和被调整后的权重，不需要额外插一个慢的运行时缩放过程。这个设计是它保持高硬件效率的关键。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "平滑因子并不是随便选的。论文引入了迁移强度 `α` 来控制“把多少难度从激活推到权重”。`α` 小，说明迁移得不够，激活还是难量化；`α` 大，说明迁移过头，权重反而变得难量化。所以 SmoothQuant 不是在说“把 activation 完全抹平就行”，而是在权重和激活之间找一个平衡点。",
            s["body"],
        )
    )
    story.append(
        formula_block(
            r"$s_j=\dfrac{\max(|X_j|)^{\alpha}}{\max(|W_j|)^{1-\alpha}}$",
            max_width=4.2 * inch,
            max_height=0.36 * inch,
            font_size=17,
            fig_width=6.0,
            fig_height=0.52,
        )
    )
    story.append(
        Paragraph(
            "你可以把这条式子理解成一个折中器。它让对应通道上的激活最大值和权重最大值在同一个量级上重新分配，从而把原本高度不均衡的量化难度拆成两份。论文经验上发现，OPT 和 BLOOM 这类模型用 `α=0.5` 往往是甜点区，而 GLM-130B 因为 activation outlier 更严重，需要更大的 `α`，例如 `0.75`。",
            s["body"],
        )
    )

    story.append(Paragraph("5. 读实验前先知道作者想证明什么：不是只有精度，还有“可部署”", s["section"]))
    story.append(
        Paragraph(
            "SmoothQuant 的实验结构其实很有层次。第一步，作者先用 `Table 1` 和 `Figure 4` 证明问题诊断成立：activation outlier 确实是主瓶颈。第二步，用 `Table 3/4/5/6/7` 和 `Figure 7` 证明方法能跨模型、跨规模、跨架构保住精度。第三步，用 `Figure 8/9`、`Table 8/10/11` 证明它不只是“精度没掉”，而是真的更快、更省显存，甚至能把 530B 模型压进单机 8 卡。最后再用 `Figure 10` 说明 `α` 不是玄学，而是存在稳定甜点区的。",
            s["body"],
        )
    )
    story.append(
        box(
            "读正文时可以一直带着三个问题往下走：第一，作者为什么强调 activation 比 weight 难量化；第二，等价平滑为什么不会破坏模型函数；第三，SmoothQuant 相比 LLM.int8() 的真正优势，到底是精度、速度，还是二者兼得。只要这三问能回答顺，整篇论文的主线就抓住了。",
            s["small"],
            bg="#F7F3E8",
            border="#CDBA84",
        )
    )
    return story


def build_experiments() -> list:
    s = styles()
    story = [
        Paragraph("SmoothQuant 实验讲义", s["title"]),
        Paragraph(
            "关于《SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models》<br/>目标：把实验部分按“要证明什么、怎么搭、怎么比、结果说明了什么”这条线重排出来，便于课堂汇报和后续精读。",
            s["subtitle"],
        ),
        box(
            "这篇论文的实验不是单一地比一个准确率，而是分四层推进：先确认激活 outlier 确实是问题根源，再证明 SmoothQuant 能在多个超大模型上保持精度，然后证明它比混合精度方法更硬件友好，最后再用消融实验说明平滑强度和量化粒度的取舍。",
            s["small"],
        ),
        Spacer(1, 8),
    ]

    story.append(Paragraph("1. 实验总体结构：作者在按四个层次论证", s["section"]))
    story.append(
        Paragraph(
            "第一层是问题诊断。作者用 `Table 1`、`Figure 3`、`Figure 4` 先回答“为什么 activation 难量化，以及为什么 naïve W8A8 会崩”。第二层是准确性验证。作者在 OPT-175B、BLOOM-176B、GLM-130B 这些超大模型上做零样本任务和语言建模评测，再扩展到不同规模的 OPT、instruction-tuned 的 OPT-IML，以及 LLaMA/Llama-2/Falcon/Mistral/Mixtral 等架构，证明 SmoothQuant 的适用范围不是个案。第三层是系统效率验证。作者分别在 PyTorch 和 FasterTransformer 后端上测 context stage 与 decoding stage 的时延、显存，并进一步把方法扩展到 530B 模型。第四层是消融。通过 `Table 11` 和 `Figure 10`，作者解释为什么 O1/O2/O3 的效率不同，以及为什么 `α` 存在甜点区。",
            s["body"],
        )
    )

    story.append(Paragraph("2. 实验对象与搭建：模型、数据、基线、量化设置", s["section"]))
    story.append(
        Paragraph(
            "模型方面，论文主测三类大模型：OPT、BLOOM 和 GLM-130B，并在后续版本里补上了 LLaMA、Llama-2、Falcon、Mistral 和 Mixtral。任务方面，作者主要用零样本常识与语言建模基准，例如 LAMBADA、HellaSwag、PIQA、WinoGrande、OpenBookQA、RTE、COPA 和 WikiText；对 GLM-130B 则改用 MMLU、MNLI、QNLI 与 LAMBADA，以避开训练数据污染问题。实验关注的是量化前后相对变化，而不是绝对榜单位置。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "基线方面，作者对比了四类 PTQ 方法：`W8A8 naïve quantization`、`ZeroQuant`、`LLM.int8()` 和 `Outlier Suppression`。其中 LLM.int8() 的特点是保精度，但要对 outlier 保留 FP16 混合表示；ZeroQuant 与 Outlier Suppression 则试图用更便宜的方式做 PTQ，但在超大 LLM 上不稳定。SmoothQuant 自己又分成 O1、O2、O3 三档：从更细粒度、动态的设置，逐步走向更粗粒度、静态的设置，效率越来越高。",
            s["body"],
        )
    )
    story.append(
        compact_table(
            [
                ["设置", "含义"],
                ["O1", "权重 per-tensor，激活 per-token dynamic；最保守、精度最稳，但运行时开销较大。"],
                ["O2", "权重 per-tensor，激活 per-tensor dynamic；比 O1 更硬件友好。"],
                ["O3", "权重 per-tensor，激活 per-tensor static；最粗、最快，也是论文最强调的高效设置。"],
            ],
            [1.15 * inch, 5.4 * inch],
        )
    )
    story.append(Spacer(1, 4))
    story.append(
        Paragraph(
            "校准方面，作者通常从 Pile 中随机取 512 句做激活统计，用它们同时估计平滑因子和静态量化步长。`α` 的选择不是每个样本都调，而是先在一小部分验证数据上快速 grid search，选出适合该模型家族的迁移强度。这个实验设计说明作者的目标非常明确：SmoothQuant 要是一个可离线校准、可直接部署的 turn-key PTQ 方案，而不是需要反复重训的定制 pipeline。",
            s["body"],
        )
    )

    story.append(Paragraph("3. 核心结果怎么读：精度、效率、可扩展性三条线要分开看", s["section"]))
    story.append(
        Paragraph(
            "如果先看最核心的 `Table 3`，结论非常干净：在 OPT-175B 上，naïve W8A8、ZeroQuant 和 Outlier Suppression 基本都退化到接近随机的水平，平均准确率只有 `35.5%` 到 `36.0%`，WikiText perplexity 更是爆到 `8万到9万` 量级；`LLM.int8()` 能保住精度，平均 `66.7%`，perplexity `11.10`，但它依赖混合精度；SmoothQuant-O1/O2/O3 则分别达到 `66.5% / 66.4% / 66.8%`，对应 perplexity `11.11 / 11.14 / 11.17`，几乎贴着 FP16 的 `66.9% / 10.99`。这张表实际上已经把论文的主张立住了：SmoothQuant 在不引入 FP16 outlier 分解的情况下，也能把超大模型做成近乎无损的 W8A8。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "`Table 4` 和 `Figure 7` 进一步说明它不是只在一个模型上偶然成立。对 OPT-175B、BLOOM-176B、GLM-130B，SmoothQuant 都能稳定接近 FP16。BLOOM-176B 本身更容易量化，连 naïve W8A8 都还有 `64.2%` 平均准确率，但 SmoothQuant O1/O2 仍能维持在 `68.3% / 68.4%`，贴近 FP16 的 `68.2%`；GLM-130B 更难，naïve 和 ZeroQuant 都掉到 `26%` 左右，但 SmoothQuant-O1 还能做到 `73.7%`，几乎与 FP16 的 `73.8%` 持平。Figure 7 则表明，在不同规模的 OPT 模型上，O3 这一最激进、最高效的设置也能稳定追平 FP16，而 LLM.int8() 因为混合精度，虽然精度也高，但速度更吃亏。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "`Table 5/6/7` 的意义在于回答泛化性。Table 5 显示 SmoothQuant 对 instruction-tuned 的 OPT-IML-30B 也成立，LAMBADA 从 `69.12%` 到 `69.77%`，WikiText 从 `14.26` 到 `14.37`，几乎无损。Table 6 和 Table 7 则把方法扩展到 LLaMA、Llama-2、Falcon、Mistral、Mixtral 等更新架构，perplexity 变化通常只有百分之几甚至更小，比如 LLaMA-65B 从 `6.17` 到 `6.20`，Llama-2-13B 甚至从 `4.950` 到 `4.929`。这里的重点不是某个数字小胜，而是证明 SmoothQuant 抓住的是更普适的量化结构，而不是只适配 OPT。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "效率方面要把 context stage、decoding stage 和大规模部署分开看。`Figure 8` 给的是 PyTorch 单卡下的 context stage，SmoothQuant-O3 在 OPT-30B 上可达 `1.51×` 加速、`1.96×` 显存节省，而 LLM.int8() 往往还比 FP16 更慢。`Table 8` 看的是 decoding stage，按 token 逐步生成时，SmoothQuant 仍然能带来 `1.19×` 到 `1.42×` 的加速，并把显存压到接近一半。`Figure 9` 和 `Table 10` 则把重点转向生产后端 FasterTransformer 与 530B 级模型：对 OPT-66B 和 OPT-175B，SmoothQuant 能用一半 GPU 数量达到相近甚至更快的延迟；对 MT-NLG 530B，更是把原本需要 16 卡的 FP16 推理，压到 8 卡 INT8 且延迟相近，从而首次让 >500B 模型进入单机 8 卡节点。",
            s["body"],
        )
    )

    story.append(Paragraph("4. 图表导航：每张图和表在论证里分别承担什么作用", s["section"]))
    story.append(
        compact_table(
            [
                ["图表", "它在论文里回答什么问题", "应重点看的结论与含义"],
                ["Figure 1", "为什么需要量化这件事。", "它不是方法图，而是系统动机图。模型参数规模的增长速度快于 GPU 显存供给，说明量化不是锦上添花，而是在大模型推理里逐渐变成基础设施问题。"],
                ["Figure 2", "SmoothQuant 的直觉到底是什么。", "左图说明 activation outlier 把量化范围撑开，普通值只剩很少有效 bits；右图说明作者不是去强行裁掉 outlier，而是把量化难度迁移到更容易量化的 weights 上。读这张图时要抓住“migrate difficulty”四个字。"],
                ["Table 1 + Figure 3", "为什么 per-token 帮助有限，而 per-channel 虽然准却不适合硬件。", "Table 1 的数值很关键：OPT-175B 上 FP16 是 `71.6%`，INT8 per-tensor/per-token 只有 `32.3% / 31.7%`，但 simulated per-channel activation quantization 能回到 `71.4%`。这说明问题结构是对的，但 Figure 3 同时指出这种粒度很难直接映射到高效 INT8 GEMM。"],
                ["Figure 4", "激活 outlier 到底长什么样。", "它把作者的三条经验观察画出来了：原始激活确实有少数大通道、这些通道沿 token 方向变化小、权重本身较平滑。SmoothQuant 后激活显著变平，而权重虽然变大一些，整体仍处于可量化区间。"],
                ["Figure 5", "平滑等价变换如何在数值上起作用。", "这张图是读懂式(3)(4)最好的辅助。它把 `X` 按列缩小，再把 `W` 按对应行放大，从而保持乘积不变。图的作用不是给新结果，而是把数学等价和直觉对应起来。"],
                ["Figure 6 + Table 2", "SmoothQuant 最终怎样落到 Transformer block 与量化实现上。", "Figure 6 说明不是整个模型都全 INT8，而是把 linear 和 attention 里的 BMM 这类 compute-heavy 算子放到 INT8，把 Softmax、LayerNorm 等轻算子留在 FP16。Table 2 则定义了 O1/O2/O3 三档精度-效率取舍。"],
                ["Table 3", "在最难的 OPT-175B 上能不能既保精度又不靠 FP16 outlier 分解。", "这是整篇最核心的结果表。SmoothQuant-O3 的平均准确率 `66.8%` 几乎贴住 FP16 的 `66.9%`，而 naïve W8A8/ZeroQuant/Outlier Suppression 几乎崩掉。它直接证明了方法有效。"],
                ["Table 4 + Figure 7", "这种效果是个案还是跨模型、跨规模稳定存在。", "Table 4 显示它在 OPT-175B、BLOOM-176B、GLM-130B 上都成立；Figure 7 则把视角拉到不同大小的 OPT，说明最激进的 O3 设置也能稳定贴住 FP16。"],
                ["Table 5/6/7", "SmoothQuant 能否泛化到 instruction-tuned 和新架构模型。", "Table 5 说明它不依赖“纯预训练 OPT”这个特例；Table 6/7 说明方法能扩展到 LLaMA、Llama-2、Falcon、Mistral、Mixtral 乃至 MoE 架构，perplexity 变化通常很小。"],
                ["Figure 8 + Table 8", "单卡 PyTorch 下，SmoothQuant 是否真的更快。", "Figure 8 看 context stage，Table 8 看 decoding stage。两者合起来说明它不是只在整段输入编码时快，而是在自回归生成阶段也能稳定加速，同时显存几乎减半。"],
                ["Figure 9 + Table 10", "在高性能 serving 框架和超大模型下，系统收益是否还能保留。", "Figure 9 显示在 FasterTransformer 中，SmoothQuant-O3 对 OPT-13B/30B 仍有 `最高 1.56×` 加速；对 OPT-66B/175B 甚至能用半数 GPU 达到相近或更低延迟。Table 10 则把这一点放大到 MT-NLG 530B，说明 8 卡部署成为可能。"],
                ["Table 11 + Figure 10", "为什么论文最后推荐更粗粒度的 O3，以及 α 为什么不能乱选。", "Table 11 说明量化越粗、越静态，延迟通常越低，所以 O3 最快；Figure 10 则说明 α 太小会让 activation 仍难量化，太大会让 weights 难量化，`0.4~0.6` 左右存在甜点区。这个消融把方法从“经验好用”推进成“原理自洽”。"],
            ],
            [0.95 * inch, 2.05 * inch, 3.05 * inch],
        )
    )
    return story


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    register_fonts()

    pre_doc = make_doc(PREREAD_OUT)
    pre_doc.build(build_prereading())
    print(f"Wrote {PREREAD_OUT}")

    exp_doc = make_doc(EXP_OUT)
    exp_doc.build(build_experiments())
    print(f"Wrote {EXP_OUT}")


if __name__ == "__main__":
    main()
