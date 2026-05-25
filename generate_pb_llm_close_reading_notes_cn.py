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
OUT_PATH = OUT_DIR / "PB-LLM_Close_Reading_Notes_CN.pdf"
CN_FONT_NAME = "ArialUnicodeEmbedded"
CN_FONT_PATH = "/Library/Fonts/Arial Unicode.ttf"
FORMULA_DIR = ROOT / "tmp" / "pb_llm_close_formulas"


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
        "formula": ParagraphStyle(
            "formula",
            fontName=CN_FONT_NAME,
            fontSize=8.9,
            leading=11.0,
            alignment=TA_LEFT,
            wordWrap="CJK",
            textColor=colors.black,
            leftIndent=10,
            spaceBefore=1,
            spaceAfter=2,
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


def formula_block(tex: str, max_width: float = 5.75 * inch, max_height: float = 0.34 * inch):
    global _formula_counter
    _formula_counter += 1
    FORMULA_DIR.mkdir(parents=True, exist_ok=True)
    path = FORMULA_DIR / f"formula_{_formula_counter:02d}.png"

    fig = plt.figure(figsize=(7.0, 0.48), dpi=300)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    ax.text(0.5, 0.52, tex, ha="center", va="center", fontsize=15, family="serif", color="black")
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
        Paragraph("PB-LLM 精读中文笔记讲义", s["title"]),
        Paragraph(
            "基于《PB-LLM: Partially Binarized Large Language Models》精读阶段的连续问题重组而成。<br/>目标不是把问答机械拼接起来，而是把 Transformer 结构、二值化预备知识、PB-LLM 的两个核心机制，以及关键公式推导接成一条可复习的理解链。",
            s["subtitle"],
        ),
        callout(
            "整篇论文真正要回答的不是“能不能保留一点高 bit 权重”，而是更具体的三个问题：第一，为什么传统 BNN 直接搬到 LLM 会崩；第二，在只剩 ±1 的情况下，哪些信息绝不能丢；第三，怎样让这种部分二值化结构仍然可训练。抓住这三点，后面的图、公式和代码实现就会自然连起来。",
            s["small"],
        ),
        Spacer(1, 6),
    ]

    story.append(Paragraph("1. 从 Figure 1 读起：PB-LLM 实际在替换 Transformer 的什么部分", s["section"]))
    story.append(
        Paragraph(
            "Figure 1(a) 不是在画一个全新模型，而是在画一个标准 Transformer block 被部分二值化之后的样子。结构主干仍然是两步：先做 attention，让当前 token 从上下文里取信息；再做 FFN，让当前 token 在自己内部把这些信息重新加工。PB-LLM 改造的重点，不是 LayerNorm、残差或者 softmax，而是这些 block 中最重的线性层，也就是 Q、K、V、输出投影以及 FFN 里的矩阵乘法。",
            s["body"],
        )
    )
    story.append(formula_block(r"$Q = XW_Q,\qquad K = XW_K,\qquad V = XW_V$"))
    story.append(formula_block(r"$\mathrm{Attention}(Q,K,V)=\mathrm{softmax}\!\left(\frac{QK^{T}}{\sqrt{d_k}}\right)V$"))
    story.append(
        Paragraph(
            "这里最容易抽象的是 Q、K、V 的角色。可以把它们看成一次检索过程。`Query` 表示“当前 token 现在想找什么信息”，`Key` 表示“每个 token 身上贴着什么标签、能不能被找到”，`Value` 表示“如果被找到，它真正能贡献什么内容”。因此三者虽然都来自同一输入 `X`，但经过的是三套不同的线性投影，因为“拿来检索”“被别人检索”“把内容交出去”不是同一种功能。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "`Self-attention` 和 `cross-attention` 的区别也可以放在这个框架里理解。自注意力里，Q、K、V 都来自同一段序列，所以它解决的是“这段序列内部谁该关注谁”。交叉注意力里，Q 来自当前序列，而 K、V 来自另一段序列，所以它解决的是“当前这组 token 应该去另一组 token 里取什么信息”。PB-LLM 所在的 decoder-only LLM 主体里，核心是 self-attention，不是 encoder-decoder 式的 cross-attention。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "多头注意力的意义也不在于“重复算很多遍同样的东西”，而在于让不同 head 在不同子空间里学不同类型的关系。有的 head 更偏向局部依赖，有的 head 更偏向长距离关联，有的 head 更像在做句法，有的更像在做指代。每个 head 都给当前 token 产出一份上下文摘要，随后这些摘要被 `concat` 到一起，再通过一个线性层投回统一维度。这个输出线性层整合的不是“更多 token”，而是“同一个 token 在多个关系视角下得到的多份特征”。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "FFN 则经常被初学者误会。`Feed-Forward Network` 里的“前馈”不是“前馈反馈”连在一起的意思，而是说这个子网络内部没有循环反馈结构，信息就是从输入流到输出。它通常是一个对每个 token 独立作用的两层 MLP，例如 `FFN(x) = W_2 σ(W_1 x)`。注意这里的“独立”非常重要：attention 是 token 和 token 之间交换信息，而 FFN 是每个 token 自己在特征维度上重写自己的表示，因此也常被称为 `token 内部的表示变换`。你可以把它理解成，attention 像是开会收集别人的意见，FFN 则是回到自己脑子里把这些意见重新整理一遍。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "生成时为什么缓存的是 `K/V` 而不是 `Q`，也能用公式直接看出来。第 `t` 步真正要算的是 `z_t = softmax(q_t K_{1:t}^T / sqrt(d_k)) V_{1:t}`。当前步只需要当前的 `q_t`，但需要历史所有位置的 `K` 和 `V`。过去的 `q_1, q_2, ..., q_(t-1)` 不再参与当前输出，因此没有必要缓存。PB-LLM 在这些 Q、K、V、FFN 线性层上的部分二值化，真正影响的就是 LLM 主干最核心的参数与算子。",
            s["body"],
        )
    )

    story.append(Paragraph("2. 3.1 Preliminaries：所谓 binarization 到底在干什么", s["section"]))
    story.append(
        Paragraph(
            "论文在 `3.1` 先回顾网络二值化。它要做的事情非常具体：把原来连续的浮点权重 `W_F`，以及在某些 BNN 设定中连同浮点激活 `a_F`，一起压成只剩两个取值的表示。最典型的二值集合就是 `{+1, -1}`。如果一个网络主要依赖这种表示，它就被称为 `BNN`。把它放回 LLM 语境中，你就会发现，二值化并不是一个抽象概念，而是在说：原本 attention 和 FFN 里那些大矩阵，不再存细致的浮点数，而是尽量只存符号。",
            s["body"],
        )
    )
    story.append(formula_block(r"$W_B=\mathrm{sign}(W_F),\qquad \mathrm{sign}(x)=+1\ (x\geq 0),\ -1\ (x<0)$", max_height=0.36 * inch))
    story.append(
        Paragraph(
            "这一步最关键的后果是：方向还在，幅值没了。比如 `0.2` 和 `3.1` 都会被压成 `+1`，`-0.1` 和 `-5.0` 都会被压成 `-1`。所以二值化不是“稍微粗糙一点的量化”，而是把一整块数值细节几乎全部拿掉，只保留符号方向。这也是为什么 1-bit 比 4-bit 难得多。4-bit 还有 16 个离散等级，1-bit 只剩两种状态，很多原本靠幅值差异携带的信息会直接消失。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "从量化谱系上说，二值化就是最极端的量化。普通量化是把浮点压到 8-bit、4-bit 这样的有限等级；二值化则把等级数压到 2。它的潜在收益也最诱人，因为存储和带宽都能大幅下降。但在 LLM 中，最敏感的恰恰是这些大型线性层。如果它们只剩 ±1，而没有任何补偿，attention 和 FFN 的输出分布就会严重失真，语言推理能力会迅速塌掉。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "因此，理解 PB-LLM 最好不要把它想成“整个模型都变成二值激活 + 二值权重”的早期视觉 BNN，而是把它理解为：在 LLM 最重的线性层上，尽量把大多数权重压成二值，同时保留必要的结构性补偿，让这个近似还不至于把模型压坏。这也是为什么论文后面会非常强调显著权重和最优缩放。",
            s["body"],
        )
    )

    story.append(Paragraph("3. 为什么 backward 会出问题：sign 虽然前向简单，但反向几乎不可用", s["section"]))
    story.append(
        Paragraph(
            "前向传播里写 `sign(W_F)` 很容易，但训练时麻烦马上出现。原因在于，`sign(x)` 在大多数地方的导数是 0，在 `x = 0` 的地方还不连续。直观地说，只要某个权重还是正数，不管它从 `0.1` 变到 `0.2`，还是从 `3.0` 变到 `4.0`，经过 sign 以后都还是 `+1`；轻微的连续变化根本不会反映到输出里。这样一来，严格按照真实导数反传，梯度几乎传不过去，参数也就学不动。",
            s["body"],
        )
    )
    story.append(formula_block(r"$\mathrm{Forward:}\qquad W_B=\mathrm{sign}(W_F)$"))
    story.append(formula_block(r"$\mathrm{Backward:}\qquad \frac{\partial L}{\partial W_F}\approx \frac{\partial L}{\partial W_B}\cdot \mathbf{1}(|W_F|\leq 1)$", max_height=0.38 * inch))
    story.append(
        Paragraph(
            "这就是为什么 BNN 训练几乎总要借助 `STE`，即 `Straight-Through Estimator`。它的想法并不神秘：前向时认真地用二值权重模拟部署条件，反向时则不按真实导数来，而是人为指定一个近似梯度，让优化器还能工作。可以把它理解成一种工程妥协。模型在前向阶段被迫适应 1-bit 世界，但反向阶段仍然借助连续世界的近似梯度来慢慢修正底层浮点权重。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "因此训练时真正被优化的通常不是“硬邦邦的 ±1 本身”，而是一份隐藏的浮点底稿。流程是：保留浮点权重 `W_F` 作为主参数，前向时把它投影成 `W_B = sign(W_F)` 来算输出，反向时用 STE 把梯度近似传回 `W_F`，优化器更新的还是这份浮点底稿。下一轮前向再把更新后的 `W_F` 重新二值化。QAT 在 1-bit 里的可训练性，实际上就建立在这种“前向低 bit，反向近似连续”的结构上。",
            s["body"],
        )
    )
    story.append(
        callout(
            "到这里可以先记住一句最重要的话：二值化真正困难的不是把数压成 ±1，而是压完之后还能不能训练。传统 BNN 里的 STE 给了一个“能训”的通道，但它并没有解决 LLM 在极端低 bit 下为什么会严重失真，这正是 PB-LLM 后面两个机制要补的位置。",
            s["small"],
        )
    )
    story.append(Spacer(1, 4))

    story.append(Paragraph("4. 机制一：显著权重保护解决的是信息锚点问题", s["section"]))
    story.append(
        Paragraph(
            "PB-LLM 的第一个核心判断是：并不是所有权重都同样重要。完全二值化之所以容易让模型崩，不只是因为整体误差变大，更因为少量真正关键的权重也被粗暴压成了 ±1。于是作者引入 `salient weights`，也就是显著权重。方法不是“放弃二值化”，而是让大多数权重保持二值，仅把少量关键权重保留为更高 bit。这些权重像信息锚点，负责托住模型最脆弱的表达能力。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "显著权重怎么找，论文在 `3.2.1` 讨论了两种标准：按幅值大小 `magnitude` 选，或者按 Hessian 相关敏感度选。后者更复杂，理论上更贴近“哪个参数改一点会让损失涨得更多”；前者更直接，谁绝对值大、谁更可能承载重要信息。PB-LLM 的经验结论并不极端理论化，而是偏工程：在这件事情上，简单而稳定的筛选标准已经足够有用，真正决定方法成败的不是把显著性定义得多复杂，而是保留下来的那批权重是否确实保护住了关键结构。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Figure 3 讨论的是另外一个常被忽略的问题：显著权重究竟是按列聚集，还是像散点一样分布在矩阵里。图中白点表示被保留下来的显著权重，作者观察到它们分布得比较随机和均匀，并没有明显的列结构。这个观察直接推翻了 `column-wise filtration` 的吸引力。如果重要权重并不沿某几列成块集中，那么按列保留就会连带保留很多本来不重要的元素，既浪费 bit 预算，也不一定更有效。因此作者最终选择的是 `element-wise` 筛选，即按单个元素逐点决定谁保留高 bit。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "存储成本也必须一起算。既然是元素级保留，就不仅要存显著权重的值，还要存它们的位置。论文在 `Eq. 3` 给出一个上界分析：如果 `r_binary` 表示被二值化的比例，而显著权重用 `N_salient-bit` 位存储，那么整体平均 bit 数最多近似为“二值部分的成本 + 显著权重的高 bit 成本 + 索引成本”。作者用 bitmap 做最保守的索引估计，于是写成一个 `≤` 关系，而不是严格等号。",
            s["body"],
        )
    )
    story.append(formula_block(r"$N_{\mathrm{bit}}\leq 1\cdot r_{\mathrm{binary}} + N_{\mathrm{sal}}\cdot (1-r_{\mathrm{binary}})+1$", max_height=0.38 * inch))
    story.append(
        Paragraph(
            "这个式子想表达的不是严密到每一位的存储方案，而是一个数量级判断。比如保留 10% 权重为 8-bit，另外 90% 二值化，那么整体 bit 数最多也只是约 `0.9×1 + 0.1×8 + 1 = 2.7` bit。也就是说，部分二值化并没有把模型“偷偷变回 8-bit”，它仍然处在一个非常低的平均 bit 区间。显著权重保护的意义是：用很少的高精度预算，把模型最不能丢的那部分信息先钉住。",
            s["body"],
        )
    )

    story.append(Paragraph("5. 机制二：最优缩放解决的是二值残差的幅值恢复问题", s["section"]))
    story.append(
        Paragraph(
            "光有显著权重还不够，因为剩下那一大批被二值化的权重仍然只剩方向，没有幅值。于是 `3.4.2` 引入第二个核心机制：`optimal scaling factor for binary weights`。这部分不是在优化最终任务 loss，而是在做一个更局部、更直接的补偿优化。目标是给已经二值化的权重乘上一个合适的缩放因子 `α`，让它们在 L2 意义下尽量逼近原始浮点权重。换句话说，方向由 `sign` 决定，强度由 `α` 补回来。",
            s["body"],
        )
    )
    story.append(formula_block(r"$\bar{w}_B=\mathrm{sign}(w_F),\qquad w_F\approx \alpha\cdot \bar{w}_B$"))
    story.append(formula_block(r"$\alpha^{*}=\arg\min_{\alpha}\|w_F-\alpha\cdot \bar{w}_B\|_{2}^{2}$"))
    story.append(
        Paragraph(
            "这里的“优化”很容易被误解。它不是说作者又设计了一个额外的训练目标去反复搜索 `α`，而是说当二值方向 `w_B_bar` 已经固定以后，这个关于 `α` 的问题本身就是一元二次最小化，因此最优解可以解析地写出来，不需要像某些量化工作那样做经验搜索。这也是论文里那句“there is no need to search”真正想表达的意思。",
            s["body"],
        )
    )
    story.append(formula_block(r"$J(\alpha)=\|w_F-\alpha\cdot \bar{w}_B\|_{2}^{2}$"))
    story.append(formula_block(r"$\alpha^{*}=\frac{w_{F}^{T}\bar{w}_{B}}{\bar{w}_{B}^{T}\bar{w}_{B}}$"))
    story.append(formula_block(r"$\mathrm{if}\ \bar{w}_B=\mathrm{sign}(w_F),\qquad \alpha^{*}=\frac{\|w_F\|_{1}}{n}$"))
    story.append(
        Paragraph(
            "最后这个结果非常直观：对一个长度为 `n` 的权重列向量而言，最优缩放其实就是这列浮点权重绝对值的平均值。它不是把每个元素原样救回来，而是给整列二值权重补一个合适的总体幅值。所以论文说的是 `column-wise scaling`，即每一列各自配一个 `α`。这和前面的 `element-wise salient selection` 并不矛盾。前者是在决定“哪些元素不能二值化”，后者是在决定“已经二值化的那一大批元素，用什么尺度补偿最合理”。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "如果把两个机制放在一起看，就会更清楚。显著权重保护解决的是“最关键的点不要丢”；最优缩放解决的是“剩下的大多数点虽然只剩正负号，但整体幅值不能完全失真”。一个保锚点，一个补强度。Figure 6 之所以能显示“去掉显著权重冻结”或者“去掉最优缩放”都会明显恶化，就是因为这两个机制分别修补了不同维度的误差来源。",
            s["body"],
        )
    )

    story.append(Paragraph("6. 从论文到代码：显著权重与最优缩放在实现里是怎么落地的", s["section"]))
    story.append(
        Paragraph(
            "如果把论文翻成代码逻辑，PB-LLM 的训练并不神秘。开源实现里首先把原有的 `nn.Linear` 替换成部分二值化版本的线性层。新的层内部会先根据权重幅值或预先计算好的敏感度信息生成一个 `outlier_mask`，也就是显著权重掩码。这个掩码决定矩阵里哪些位置走高 bit 分支，哪些位置走二值分支。代码里常把这些显著权重称为 `outliers`。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "前向阶段可以概括成一句话：显著位置走“保留高精度”的路径，非显著位置走“二值符号乘缩放”的路径，然后再用 `torch.where` 拼回一整个权重矩阵。显著权重之所以叫 `salient-frozen`，不是因为它们在代码里被单独删出优化器，而是因为实现中对这一支使用了 `detach()`，让这部分在训练时不再接收梯度更新，相当于把它们当成稳定锚点固定下来。",
            s["body"],
        )
    )
    story.append(formula_block(r"$W_{\mathrm{mix}}=\mathrm{where}(\mathrm{mask},\ W_{\mathrm{sal}}^{\mathrm{frozen}},\ \mathrm{STEBinary}(W_F)\cdot s_{\mathrm{bin}})$", max_height=0.40 * inch))
    story.append(
        Paragraph(
            "二值分支里的 `STEBinary` 前向就是 `sign`，反向则使用 straight-through estimator 近似传梯度。`binary_scale` 则对应论文里的最优缩放思想。实现上，它通常由未被标记为显著的那部分浮点权重的绝对值统计量得到，用来给二值残差补回一个合理的整体幅值。注意这里的代码实现会在工程上做一些简化，例如通过张量广播让缩放更容易落到矩阵运算里，但它的思想和论文是一致的：显著权重负责信息锚点，缩放因子负责幅值恢复。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "因此，从训练机制上看，PB-LLM 不是单靠“保留一点高 bit 权重”取胜，而是通过一个可训练的混合结构把两种补偿同时接进 QAT 流程。模型仍然在低 bit 条件下做前向，仍然通过近似梯度训练，但因为最关键的权重被保护住、普通二值权重又有缩放补偿，这个优化问题比“整层全压成 ±1”稳定得多。",
            s["body"],
        )
    )

    story.append(Paragraph("7. 复习这篇论文时，建议始终用这四个问题回看原文", s["section"]))
    story.append(
        Paragraph(
            "第一，PB-LLM 改的是 Transformer 里的哪一类参数。答案是 attention 和 FFN 中最重的线性层，因此它直接触碰 LLM 能力的核心载体。第二，为什么传统 BNN 不够。答案是它只给出“能前向、能反传”的基本机制，却没有解决 LLM 在 1-bit 下幅值丢失和关键信息点丢失的问题。第三，显著权重和最优缩放分别修什么误差。前者修的是信息锚点，后者修的是整体幅值。第四，为什么它仍然算低 bit。因为少量高 bit 元素的额外成本，在整体平均 bit 上仍然是可接受的。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "如果再把这一页速记得更短一些，可以直接记成：PB-LLM 不是在证明“全二值 LLM 已经成熟”，而是在证明“极端低 bit 的 LLM 可以通过部分二值化变得可训练、可部署、而且不至于完全丢掉推理能力”。整篇论文最值得反复看的地方，正是它如何把这个判断拆成显著权重保护、最优缩放和 QAT 训练三层结构，并让三者在公式、图示和实现上互相对齐。",
            s["body"],
        )
    )
    story.append(
        compact_table(
            [
                ["概念", "精读时应留下的最短理解"],
                ["Self-attention", "同一段序列内部做检索与信息聚合，Q/K/V 都来自同一输入。"],
                ["FFN", "每个 token 独立做非线性表示变换，不与别的 token 直接交互。"],
                ["Binarization", "把大部分浮点权重压成 ±1，只保留方向，幅值基本丢失。"],
                ["STE", "前向认真模拟二值，反向人为近似导数，让训练还能继续。"],
                ["Salient Weights", "少量不能粗暴二值化的关键权重，是模型能力的锚点。"],
                ["Optimal Scaling", "给非显著二值权重补回整体幅值，减少重建误差。"],
                ["PB-LLM", "把锚点保护和幅值补偿同时接入 QAT 的部分二值化结构。"],
            ],
            [1.55 * inch, 5.6 * inch],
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
