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
OUT_PATH = OUT_DIR / "SmoothQuant_Close_Reading_Notes_CN.pdf"
CN_FONT_NAME = "ArialUnicodeEmbedded"
CN_FONT_PATH = "/Library/Fonts/Arial Unicode.ttf"
FORMULA_DIR = ROOT / "tmp" / "smoothquant_close_formulas"


def register_fonts() -> None:
    pdfmetrics.registerFont(TTFont(CN_FONT_NAME, CN_FONT_PATH))


def draw_footer(canvas, doc) -> None:
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#C8CDD4"))
    canvas.setLineWidth(0.5)
    canvas.line(doc.leftMargin, 0.47 * inch, doc.pagesize[0] - doc.rightMargin, 0.47 * inch)
    canvas.setFont("Helvetica", 8.0)
    canvas.setFillColor(colors.black)
    canvas.drawRightString(doc.pagesize[0] - doc.rightMargin, 0.30 * inch, f"Page {canvas.getPageNumber()}")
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
            leading=22.2,
            alignment=TA_CENTER,
            wordWrap="CJK",
            textColor=colors.black,
            spaceAfter=4,
        ),
        "subtitle": ParagraphStyle(
            "subtitle",
            fontName=CN_FONT_NAME,
            fontSize=9.2,
            leading=11.8,
            alignment=TA_CENTER,
            wordWrap="CJK",
            textColor=colors.black,
            spaceAfter=10,
        ),
        "section": ParagraphStyle(
            "section",
            fontName=CN_FONT_NAME,
            fontSize=12.1,
            leading=14.8,
            wordWrap="CJK",
            textColor=colors.black,
            spaceBefore=5,
            spaceAfter=3,
        ),
        "body": ParagraphStyle(
            "body",
            fontName=CN_FONT_NAME,
            fontSize=9.1,
            leading=12.8,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            firstLineIndent=18,
            textColor=colors.black,
            spaceAfter=4,
        ),
        "body_noindent": ParagraphStyle(
            "body_noindent",
            fontName=CN_FONT_NAME,
            fontSize=9.1,
            leading=12.8,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.black,
            spaceAfter=4,
        ),
        "small": ParagraphStyle(
            "small",
            fontName=CN_FONT_NAME,
            fontSize=8.4,
            leading=10.8,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.black,
        ),
        "table_head": ParagraphStyle(
            "table_head",
            fontName=CN_FONT_NAME,
            fontSize=8.1,
            leading=10.0,
            alignment=TA_LEFT,
            wordWrap="CJK",
            textColor=colors.black,
        ),
        "table_cell": ParagraphStyle(
            "table_cell",
            fontName=CN_FONT_NAME,
            fontSize=8.0,
            leading=10.2,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.black,
        ),
    }


def callout(text: str, style):
    tbl = Table([[Paragraph(text, style)]], colWidths=[None])
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F2F3F5")),
                ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#B6BAC0")),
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
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E7E9EC")),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#B5BAC1")),
                ("INNERGRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#CDD1D6")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F7F7F8")]),
                ("LEFTPADDING", (0, 0), (-1, -1), 5.5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5.5),
                ("TOPPADDING", (0, 0), (-1, -1), 4.5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    return tbl


_formula_counter = 0


def formula_block(tex: str, max_width: float = 5.75 * inch, max_height: float = 0.34 * inch, font_size: int = 15, fig_height: float = 0.48):
    global _formula_counter
    _formula_counter += 1
    FORMULA_DIR.mkdir(parents=True, exist_ok=True)
    path = FORMULA_DIR / f"formula_{_formula_counter:02d}.png"

    fig = plt.figure(figsize=(7.0, fig_height), dpi=300)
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


def build_story():
    s = styles()
    story = [
        Paragraph("SmoothQuant 精读中文笔记讲义", s["title"]),
        Paragraph(
            "基于《SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models》精读阶段的连续问题重组而成。<br/>目标不是按问答顺序堆概念，而是把系统动机、基础符号、关键图表和部署含义接成一条更容易复习的理解链。",
            s["subtitle"],
        ),
        callout(
            "这篇论文真正重要的地方，不是“又做了一个 INT8 量化器”，而是把问题看得非常系统化：如果 activation 的 outlier 不解决，纯 W8A8 就很难既保精度又保硬件效率。SmoothQuant 的核心不是删除 outlier，而是通过一个数学等价变换，把量化难度从更脆弱的 activation 迁移到更能承受的 weight。",
            s["small"],
        ),
        Spacer(1, 6),
    ]

    story.append(Paragraph("1. 先把系统问题摆对：为什么这篇论文一直强调 W8A8", s["section"]))
    story.append(
        Paragraph(
            "读这篇论文时，最容易先陷进公式，但作者真正想解决的是系统约束。对大语言模型来说，最重的部分通常不是某几个标量操作，而是反复出现的大矩阵乘法。在线性层里，权重 `W` 是长期存放在显存中的模型参数；激活 `X` 则是推理时不断产生、不断搬运的中间表示。两者既影响显存占用，也影响带宽和主干算子的吞吐。",
            s["body"],
        )
    )
    story.append(formula_block(r"$Y = XW,\qquad X\in \mathbb{R}^{T\times C_i},\qquad W\in \mathbb{R}^{C_i\times C_o}$"))
    story.append(
        Paragraph(
            "如果把权重和激活都从 `FP16` 压到 `INT8`，一个最直接的变化是：每个数从大约 `2 byte` 变成 `1 byte`，所以参数和中间张量占用都会下降。同时，主干矩阵乘法有机会进入标准的 `INT8 GEMM/BMM` 内核，这通常比高精度路径更省带宽、吞吐更高。问题在于，权重往往比较容易量化，而 activation 尤其在超大 LLM 里会出现幅值特别大的 outlier channel。于是模型并不是“不会 INT8”，而是 activation 这边首先把纯 W8A8 卡住了。",
            s["body"],
        )
    )

    story.append(Paragraph("2. 先把几个基础词说清楚：tensor、token 特征向量、量化步长、粒度", s["section"]))
    story.append(
        Paragraph(
            "`tensor` 可以先按最简单的方式理解成“装数字的数组”。一张二维表就是 2 维 tensor，也就是矩阵。论文里写 activation tensor，并不意味着它是什么更神秘的对象，很多时候它只是一个矩阵。假设某层的 activation 写成 `X ∈ R^(T×C_i)`，那它就有 `T` 行、`C_i` 列：每一行对应一个 token 在当前层的表示，每一列对应一个 feature 或 channel。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "`token 的特征向量` 就是 activation 矩阵的一行。例如某个 token 在当前层被表示成 `[1, 2, 80, 1]`，这四个数共同构成这个 token 的特征向量。这里重要的不是每个数字各自代表什么语义，而是它们一起描述了这个 token 在当前层的内部状态。SmoothQuant 讨论的 activation outlier，很多时候就是在说：某一列也就是某个 channel，对许多 token 来说都异常大。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "`量化步长 Δ` 可以把它想成一把尺子的刻度间距。量化时不是保留所有连续浮点值，而是把数四舍五入到一组离散格点上。格点之间的距离就是步长。步长越大，量化越粗，普通值越容易丢细节；步长越小，表示更细，但需要量化范围不要被极端值拉得太宽。",
            s["body"],
        )
    )
    story.append(formula_block(r"$\bar{X}_{\mathrm{INT8}}=\mathrm{round}(X_{\mathrm{FP16}}/\Delta),\qquad \Delta=\max(|X|)/(2^{N-1}-1)$"))
    story.append(
        Paragraph(
            "粒度上，`per-tensor` 表示整张矩阵共用一个 scale；`per-token` 表示每一行也就是每个 token 单独一个 scale；`per-channel` 表示每一列也就是每个 channel 单独一个 scale。数值上看，per-channel 往往最能对准 activation outlier 的真实结构，因为问题常常就集中在少量固定通道上；但硬件实现上，它又最不容易直接映射到标准高吞吐 INT8 GEMM，这也是 SmoothQuant 要绕一步去做离线平滑的原因。",
            s["body"],
        )
    )
    story.append(
        compact_table(
            [
                ["概念", "最直白的理解"],
                ["tensor", "装数字的数组；在这篇论文里，activation 很多时候就是一个矩阵。"],
                ["token 特征向量", "activation 矩阵的一行，表示一个 token 在当前层的内部状态。"],
                ["per-tensor", "整块数据一把量化尺子。"],
                ["per-token", "每个 token 一把量化尺子，即每一行一个 scale。"],
                ["per-channel", "每个特征通道一把量化尺子，即每一列一个 scale。"],
            ],
            [1.6 * inch, 5.55 * inch],
        )
    )

    story.append(Paragraph("3. LayerNorm 和 Softmax 到底是什么，为什么不一起压成 INT8", s["section"]))
    story.append(
        Paragraph(
            "LayerNorm 和 SmoothQuant 很容易被混在一起，因为它们都在“调尺度”，但性质完全不同。LayerNorm 是模型原本就有的运算，它对每个 token 的特征向量单独做一次归一化。也就是说，对一行向量先求均值和方差，再把这一行拉回更稳定的范围。它的目标是让不同层之间的数值尺度更可控，而不是为了量化。",
            s["body"],
        )
    )
    story.append(formula_block(r"$\mathrm{LayerNorm}(x)=\gamma\cdot \frac{x-\mu}{\sqrt{\sigma^2+\epsilon}}+\beta$", max_height=0.38 * inch))
    story.append(
        Paragraph(
            "Softmax 则通常出现在 attention 里，它把一组原始相关性分数变成“加起来等于 1 的注意力权重”。这一步本质上在决定：当前 token 应该把注意力分给谁。因为其中包含指数和归一化，小的数值误差可能被放大，所以 Softmax 对精度比较敏感。LayerNorm 也类似，它依赖求均值、方差、开方和除法，不像大矩阵乘法那样只是重复的乘加，因此数值上更娇气。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "所以 Figure 6 的设计并不是随意拆分，而是很务实地把算子分成两类：`linear layers` 和 attention 里的 `BMM` 是 compute-heavy 的，它们才是真正吃掉大部分 FLOPs、带宽和延迟的大头，最值得进入 INT8；而 `Softmax`、`LayerNorm`、残差加法这类算子并不占主要算力，却更敏感，于是保留在 FP16。可以把作者的策略记成一句话：把 INT8 用在“最值得省”的地方，把 FP16 留给“最不该乱”的地方。",
            s["body"],
        )
    )

    story.append(Paragraph("4. Figure 4：为什么作者判断 activation 难量化，而 weight 相对容易", s["section"]))
    story.append(
        Paragraph(
            "Figure 4 是整篇论文最关键的诊断图。它不是在展示训练效果，而是在展示某个线性层里 activation 和 weight 的数值幅值长什么样。图中最重要的观察有三点。第一，原始 activation 中只有少数几个 channel 特别大，形成尖锐的 outlier；第二，同一个 outlier channel 在很多 token 上都持续偏大，也就是“固定列出问题”，不是随机噪声；第三，原始 weight 分布相对平滑，没有 activation 那么夸张的尖峰结构。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这三点合起来就得出一个结论：最难量化的不是权重，而是 activation 的少量异常大通道。因为对 per-tensor INT8 来说，量化步长会由最大值决定。一旦少数 activation channel 特别大，整把尺子就被它们拉粗了，结果大多数正常 channel 只能共用一把很粗的尺子，等于把有效 bits 浪费在照顾 outlier 上。weight 相对容易量化，不是因为它毫无误差，而是因为它原本就更平、更稳、更有承受量化扰动的余量。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "你前面问过一个很关键的问题：既然 activation 波动大，为什么把难度转移给 weight，weight 不会也变坏吗？Figure 4 的答案是：会变难一点，但通常还没坏到 activation 原来那么严重。原始 state 下，activation 已经非常不均衡，而 weight 还相对平滑，所以 weight 是有“余量”的。SmoothQuant 不是消灭量化难度，而是把一个原本极不均衡的问题重新分配，让 activation 不再特别糟，而 weight 只承担一部分新增难度。",
            s["body"],
        )
    )

    story.append(Paragraph("5. SmoothQuant 的核心变换：不是删掉 outlier，而是做等价重参数化", s["section"]))
    story.append(
        Paragraph(
            "这篇论文最容易误解的地方，是把 SmoothQuant 当成一种裁剪或截断。实际上它没有直接删除 activation outlier，而是对输入通道做一个等价变换：先把 activation 中过大的通道按 channel 缩小，再把 weight 中与这些通道对应的行按相反方向放大。因为这两步在乘法里刚好抵消，所以线性层输出不变。",
            s["body"],
        )
    )
    story.append(formula_block(r"$Y=XW=(X\mathrm{diag}(s)^{-1})(\mathrm{diag}(s)W)=\hat{X}\hat{W}$", max_height=0.30 * inch, font_size=17))
    story.append(
        Paragraph(
            "如果只看第 `j` 个输入通道，原来它对输出的贡献是 `X_:,j · W_j,:`。SmoothQuant 之后变成 `(X_:,j / s_j) · (s_j W_j,:)`。前后正好抵消，所以这不是近似替代，而是数学上完全等价的重参数化。作者真正优化的不是模型函数本身，而是量化友好性：让 activation 更平滑，让 weight 虽然更难一点，但仍停留在可量化区间。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "如果把某个 activation 通道完全压平，当然会让 activation 很好量化，但对应的 weight 行会被放大得太厉害，于是问题只是从 activation 彻底搬到 weight。反过来如果几乎不迁移，activation 问题就没解决。所以作者引入 `α` 作为迁移强度，让两边都停在一个还算舒服的位置，而不是让其中一边极度轻松、另一边彻底崩掉。",
            s["body"],
        )
    )
    story.append(formula_block(r"$s_j=\frac{\max(|X_j|)^{\alpha}}{\max(|W_j|)^{1-\alpha}}$", max_width=4.3 * inch, max_height=0.38 * inch, font_size=17, fig_height=0.54))
    story.append(
        Paragraph(
            "所以 SmoothQuant 最适合记成一句话：不是删除 outlier，而是把量化最难的那部分从 activation 迁移给更能承受的 weight，并用 `α` 控制迁移多少。Figure 10 之所以会有 sweet spot，本质上就是在说：`α` 太小，activation 还是难量化；`α` 太大，weight 会变得太难量化。只有中间区间，两边都不会太糟。",
            s["body"],
        )
    )

    story.append(Paragraph("6. Figure 6 和 Table 2：部署时为什么要分层处理算子和量化粒度", s["section"]))
    story.append(
        Paragraph(
            "Figure 6 画的是 Transformer block 的精度映射方案。最重的几类操作是：Q/K/V 投影、attention 输出投影、FFN 的 FC1/FC2，以及 attention 内部的两次 batched matrix multiplication。它们都属于 compute-heavy 算子，因此是 INT8 最值得施加的地方。反过来，Softmax、LayerNorm 和一些逐元素操作虽然也会被执行，但不是主瓶颈，而且更敏感，所以保留在 FP16。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Table 2 则给出了 SmoothQuant 的三档量化设置。`O1` 最保守：权重 per-tensor，激活 per-token dynamic，精度最好但运行时最重；`O2` 进一步把激活改成 per-tensor dynamic，精度和效率做折中；`O3` 最激进：权重 per-tensor，激活 per-tensor static，也就是运行前用校准数据把 scale 定好，推理时直接用。这一档最粗、最快、最硬件友好，所以作者最看重它。如果 SmoothQuant 连 O3 都能把精度保住，才真正说明 activation 已经被平滑到足以支撑最干净的 INT8 推理路径。",
            s["body"],
        )
    )
    story.append(
        compact_table(
            [
                ["设置", "真正含义", "为什么这样定义"],
                ["O1", "weight per-tensor；activation per-token dynamic", "给每个 token 单独 activation scale，最细、最稳，但运行时要现场算 scale。"],
                ["O2", "weight per-tensor；activation per-tensor dynamic", "减少粒度，仍保留动态适应输入分布的能力。"],
                ["O3", "weight per-tensor；activation per-tensor static", "最粗、最快；推理时不再计算 activation scale，最像真正部署方案。"],
            ],
            [0.8 * inch, 2.2 * inch, 3.0 * inch],
        )
    )
    story.append(Spacer(1, 4))
    story.append(
        Paragraph(
            "这里也能顺便解释一个实验结论：为什么 `LLM.int8()` 能保住精度，但作者仍然认为它不够理想。原因在于它依赖 mixed precision，也就是普通部分走 INT8，但那一小部分最难量化的 outlier 继续保留 FP16 路径。这样当然能保住关键信息，但计算路径就不再干净，运行时要拆分、合并和混合执行，因此速度收益会打折，有时甚至不如纯 FP16 顺滑。",
            s["body"],
        )
    )

    story.append(Paragraph("7. Figure 8 和 Table 8：为什么它不只是在整段输入编码时快，而是在生成阶段也快", s["section"]))
    story.append(
        Paragraph(
            "`context stage` 也常叫 prefill，指的是模型先把整段 prompt 一次性读完、算出隐藏状态并建立 `KV cache` 的阶段。这个阶段最大的特点是：很多 token 可以并行处理，大矩阵乘法特别多，所以非常容易体现 W8A8 的收益。Figure 8 测的就是这一步，在单卡 PyTorch 上作者看到最高约 `1.51×` 的速度提升和接近 `1.96×` 的显存节省。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "`decoding stage` 则是自回归生成阶段，也就是模型已经有了上下文，之后每次只生成一个新 token，再继续下一个。你前面困惑“只生成一个 token 为什么还会快”，关键在于：虽然新输入少了，但每一步仍要经过所有层，仍要重复读取大权重并执行线性层和 attention 相关计算。只要主干仍然是 INT8 友好的路径，权重更小、带宽更低、线性层更快，这些收益依旧存在。所以 Table 8 才会说明，SmoothQuant 不只是 prefill 快，在真正逐 token 生成时也能持续减少 latency，并把显存几乎压到一半。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这也是为什么作者特别强调 Figure 8 和 Table 8 要一起看。前者说明它在“整段输入一次过”的阶段确实加速；后者说明它不是只在一个过渡阶段占便宜，而是在用户真正感受到的生成阶段也持续有效。对聊天、问答或者机器人对话类应用而言，decoding latency 往往比 context latency 更直接影响体验，因此这部分系统收益是论文里很重要的一条论证线。",
            s["body"],
        )
    )

    story.append(Paragraph("8. 用一个最小流程例子把整套机制串起来", s["section"]))
    story.append(
        Paragraph(
            "假设输入是 `which state does Los Angeles belong to?`。模型不会直接把整句当成一个整体处理，而是先切成 token，再把每个 token 映射成 embedding。某一层里，这些 token 会形成一个 activation 矩阵 `X`，其中每一行就是一个 token 的特征向量。假设某个 token 在当前层的表示近似是 `[0.8, 1.2, 72, 0.5]`，第三个通道显然特别大，是 outlier channel。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "如果没有 SmoothQuant，这层 activation 的量化步长会被 `72` 主导，于是 `0.8、1.2、0.5` 这些普通值都会被量化得很粗。SmoothQuant 部署前先根据校准数据算出这个通道的平滑因子，例如 `s_3 = 12`。然后运行时实际进入量化的不是原来的 activation，而是平滑后的 `\u005Chat{X}`：第三个通道从 `72` 变成 `6`；与此同时，对应的 weight 行乘上 `12`，使得这一通道对输出的乘积保持不变。于是模型知识没有变，但 activation 更好量化了。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "接下来，进入 Transformer block 时：Q/K/V 投影、attention 里的 BMM、输出投影、FFN 的 FC1/FC2 尽量走 INT8；LayerNorm 和 Softmax 保留 FP16。模型层层推进后，最后一个位置的 hidden state 会被送去输出词表概率，正确情况下会把 `California` 的概率抬高。SmoothQuant 整套机制要保证的，就是在这个最终预测不被明显破坏的前提下，让中间最重的计算部分尽可能用更高效的 INT8 路径完成。",
            s["body"],
        )
    )
    story.append(
        callout(
            "最后速记：这篇论文不是在教模型新知识，而是在部署前重新整理数值分布。它先用校准数据找出 activation 的 outlier channel，再通过等价变换把一部分量化难度转移给 weight，随后把最重的矩阵乘法放到 INT8，把轻而敏感的算子留在 FP16。于是模型函数几乎不变，但系统路径变得更适合 W8A8。",
            s["small"],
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
