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
OUT_DIR = ROOT / "Dynamic Architecture"
PREREAD_OUT = OUT_DIR / "MoE_Expert_Choice_Pre-reading_CN.pdf"
EXP_OUT = OUT_DIR / "MoE_Expert_Choice_Experiments_Guide_CN.pdf"
CN_FONT_NAME = "ArialUnicodeEmbedded"
CN_FONT_PATH = "/Library/Fonts/Arial Unicode.ttf"
FORMULA_DIR = ROOT / "tmp" / "moe_expert_choice_formulas"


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
            fontSize=20.2,
            leading=24.5,
            alignment=TA_CENTER,
            wordWrap="CJK",
            textColor=colors.HexColor("#0F1B2A"),
            spaceAfter=8,
        ),
        "subtitle": ParagraphStyle(
            "subtitle",
            fontName=CN_FONT_NAME,
            fontSize=10.0,
            leading=13.4,
            alignment=TA_CENTER,
            wordWrap="CJK",
            textColor=colors.HexColor("#51606F"),
            spaceAfter=12,
        ),
        "section": ParagraphStyle(
            "section",
            fontName=CN_FONT_NAME,
            fontSize=13.5,
            leading=17.6,
            wordWrap="CJK",
            textColor=colors.HexColor("#103B5C"),
            spaceBefore=6,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "body",
            fontName=CN_FONT_NAME,
            fontSize=10.0,
            leading=15.2,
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
            leading=15.2,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.HexColor("#1E2A36"),
            spaceAfter=6,
        ),
        "small": ParagraphStyle(
            "small",
            fontName=CN_FONT_NAME,
            fontSize=9.1,
            leading=13.0,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.HexColor("#37465A"),
        ),
        "table_head": ParagraphStyle(
            "table_head",
            fontName=CN_FONT_NAME,
            fontSize=8.8,
            leading=11.0,
            alignment=TA_LEFT,
            wordWrap="CJK",
            textColor=colors.white,
        ),
        "table_cell": ParagraphStyle(
            "table_cell",
            fontName=CN_FONT_NAME,
            fontSize=8.55,
            leading=11.0,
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
    max_width: float = 5.5 * inch,
    max_height: float = 0.34 * inch,
    *,
    font_size: int = 15,
    fig_width: float = 7.0,
    fig_height: float = 0.46,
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


def build_prereading() -> list:
    s = styles()
    pre_section = ParagraphStyle("pre_section", parent=s["section"], spaceBefore=3, spaceAfter=3.5, leading=16.2)
    pre_body = ParagraphStyle("pre_body", parent=s["body"], leading=13.95, spaceAfter=3.9)
    pre_small = ParagraphStyle("pre_small", parent=s["small"], leading=11.7)
    story = [
        Paragraph("Mixture-of-Experts with Expert Choice Routing 读前预备讲义", s["title"]),
        Paragraph(
            "围绕 Zhou et al. 2022 这篇 Expert Choice MoE 论文的读前铺垫<br/>目标：先把 MoE、routing、load balance、capacity factor 与论文中的 expert choice 机制接成一条清晰的理解链",
            s["subtitle"],
        ),
        box(
            "这篇论文讨论的核心不是“怎么再堆更多参数”，而是当模型已经采用稀疏激活的 Mixture-of-Experts 之后，路由到底该让谁来做决定。作者认为，传统做法是 token 自己挑专家，这会带来负载不均、专家训练不足和 token 被丢弃等问题；他们提出的 expert choice 反过来让专家去挑 token，从而把负载平衡直接写进路由结构里。",
            pre_small,
        ),
        Spacer(1, 6),
        Paragraph("1. 先把大背景摆正：MoE 不是白送参数，而是在做“稀疏激活”", pre_section),
        Paragraph(
            "Mixture-of-Experts 的直觉是：模型里可以放很多专家网络，但每个 token 并不需要把所有专家都跑一遍。这样，总参数量可以很大，而每个 token 的实际计算量仍然可控。对 Transformer 来说，最自然的放置位置是 FFN，因为 FFN 本来就是每层里最重的计算块。于是论文延续了 Switch Transformer 和 GShard 的基本路线：把标准 FFN 换成一组专家 FFN，只让部分专家参与当前 token 的计算。",
            pre_body,
        ),
        Paragraph(
            "如果你对这一句还没有直觉，可以先把一层 Transformer 粗分成两步看。第一步是 `attention`，让每个 token 去看别的 token，把上下文信息融合进来；第二步是 `FFN`，让每个 token 带着已经融合好的上下文，单独再过一遍两层感知机。attention 更像“大家先互相交流”，FFN 更像“每个 token 各自做深入加工”。MoE 的路由天然是 token 级别的，所以放在 FFN 位置最顺：本来就是每个 token 单独过一个子网络，现在只是把这个子网络从固定一个 FFN 变成多个可选的 FFN。",
            pre_body,
        ),
        Paragraph(
            "所谓 `专家网络 expert`，本质上通常并不是什么神秘新结构，它往往就是一份独立参数的 FFN。原来标准 Transformer 这一层里只有一个 FFN；MoE 则把它复制成很多份，每份参数不同，然后由 router 决定某个 token 该送去哪一份。这样理解就会简单很多：`expert = 一份专门的 FFN`，`router = 决定 token 去哪份 FFN 的分发器`。",
            pre_body,
        ),
        Paragraph(
            "那为什么说 FFN 是每层里最重的计算块？因为它通常包含两次很大的矩阵乘。你可以把它想成：一个 token 的隐藏向量先从 `d_model` 被投影到更大的中间维度，再压回原维度。比如常见设置会像 `4096 -> 16384 -> 4096`。这意味着每个 token 都要做两次很大的线性变换，所以 FFN 往往占据一层里很大一部分参数量和 FLOPs。也正因为这里最重，把 MoE 放在 FFN 上，节省和重分配计算才最有意义；如果硬放在 attention 上，不但更复杂，还会破坏 token 之间本来要一起交互的结构。",
            pre_body,
        ),
        Paragraph(
            "这里有两个量必须区分。`总参数量` 是模型里所有专家加起来的参数；`激活参数量` 则是某个 token 真正经过的那一部分参数。MoE 的吸引力就在于，前者可以非常大，后者却不一定同步增大。所以论文里经常把 dense 8B 和 MoE 8B/64E 放在一起比较，本质上是在问：如果每个 token 的计算预算差不多，那么把参数分散到很多专家上，能否换来更高的训练效率和更好的最终能力。",
            pre_body,
        ),
        compact_table(
            [
                ["模块", "在 Transformer 里干什么", "和 MoE 的关系"],
                ["attention", "让 token 彼此看见对方，融合上下文", "更像共享交互层，不是最自然的专家插入位置"],
                ["FFN", "每个 token 各自做两次大矩阵乘和非线性变换", "最重、最独立，因此最适合改造成 experts"],
                ["expert", "一份独立参数的 FFN 子网络", "多个 experts 共同替代原来单个 FFN"],
            ],
            widths=[1.2 * inch, 2.3 * inch, 2.6 * inch],
        ),
        Spacer(1, 5),
        Paragraph("2. 传统 token-choice routing 为什么会出问题", pre_section),
        Paragraph(
            "以前很多 MoE 的路由逻辑是：每个 token 独立地看一眼所有专家得分，然后自己选 Top-1 或 Top-2 专家。这种做法直观，但有三个常见问题。第一是 `load imbalance`，也就是有些专家特别热门，有些专家几乎没人用。第二是 `under-specialization`，如果很多专家长期吃不到足够数据，它们就学不出清晰分工。第三是 `same compute for every token`，所有 token 都被强制给到相同数量的专家，好像每个 token 的难度都一样。",
            pre_body,
        ),
        Paragraph(
            "这在工程上并不理想。热门专家会超载，系统不得不设置容量上限，结果就是多出来的 token 会被丢掉；冷门专家则白白占着参数却没怎么训练。过去的工作通常再加一个 auxiliary loss 去逼着系统做负载均衡，但作者认为这只是外加正则，不是真正从路由机制上解决问题，而且 loss 权重太大或太小都可能伤到专家分工。",
            pre_body,
        ),
        Paragraph("3. Expert choice 的关键反转：不是 token 选专家，而是专家选 token", pre_section),
        Paragraph(
            "论文里最重要的改动其实很简单：把选择方向反过来。传统方法是每个 token 看所有专家；expert choice 则是每个专家看所有 token，然后为自己选出最值得处理的 Top-k token。这样一来，每个专家的容量就是固定的 bucket size，因而天然满足负载平衡。与此同时，一个 token 可以被 0 个、1 个、2 个甚至更多专家选中，于是每个 token 受到的计算量不再被硬编码成常数，而是由 learnt affinity 决定。",
            pre_body,
        ),
        formula_block(
            r"$k=\frac{n\times c}{e}$",
            max_width=2.0 * inch,
            max_height=0.28 * inch,
            font_size=18,
            fig_width=3.4,
            fig_height=0.40,
        ),
        Paragraph(
            "这里的式子很好理解：`n` 是当前 batch 里的 token 总数，`e` 是专家数，`c` 是 capacity factor。这个 `c` 可以理解为“平均每个 token 预计会得到多少个专家”。它不是严格规定每个 token 都要去几个专家，而是用总量角度规定每个专家的桶有多大。因此 expert choice 是 `平均计算受控，但单个 token 计算可变` 的稀疏路由。",
            pre_body,
        ),
        formula_block(
            r"$S=\mathrm{Softmax}(XW_g),\qquad G,I=\mathrm{TopK}(S^\top,k)$",
            max_width=4.7 * inch,
            max_height=0.30 * inch,
            font_size=16,
            fig_width=6.5,
            fig_height=0.42,
        ),
        Paragraph(
            "读这个式子时，不必被符号吓住。`XW_g` 先算出每个 token 对每个专家的偏好分数；softmax 后得到 token-to-expert affinity；接下来不是按 token 行方向取 Top-k，而是转置以后按“每个专家”去取它最想处理的 k 个 token。`G` 是对应门控权重，`I` 是被选中的 token 索引。后面再通过 gather、expert FFN、scatter 把结果送回原位置。",
            pre_body,
        ),
        Paragraph("4. 用一个 4-token、3-expert 的小例子把 Figure 1 走一遍", pre_section),
        Paragraph(
            "下面用一个最小例子，把一个 token 在 attention 之后进入 expert choice MoE 的过程顺着走一遍。假设当前 batch 里只有 4 个 token：`t1, t2, t3, t4`，有 3 个专家：`E1, E2, E3`，并且每个专家这一轮最多接收 2 个 token，也就是 `k = 2`。这 4 个 token 此时都已经过了 attention，所以它们不再是原始词，而是带着上下文的隐藏表示。",
            pre_body,
        ),
        compact_table(
            [
                ["token", "对 E1 的分数", "对 E2 的分数", "对 E3 的分数"],
                ["t1", "0.70", "0.20", "0.10"],
                ["t2", "0.38", "0.33", "0.29"],
                ["t3", "0.12", "0.47", "0.41"],
                ["t4", "0.14", "0.52", "0.34"],
            ],
            widths=[1.0 * inch, 1.55 * inch, 1.55 * inch, 1.55 * inch],
        ),
        Spacer(1, 4),
        Paragraph(
            "如果采用传统的 `token-choice Top-2`，每个 token 自己选两个最喜欢的专家，那么 `t1 -> E1,E2`，`t2 -> E1,E2`，`t3 -> E2,E3`，`t4 -> E2,E3`。结果是 `E1` 收到 2 个 token，`E2` 收到 4 个 token，`E3` 收到 2 个 token，`E2` 立刻过载。这就是论文说的 load imbalance：路由看起来合理，但热门专家会变成瓶颈。",
            pre_body,
        ),
        Paragraph(
            "而在 `expert choice` 里，方向反过来。不是 token 自己选专家，而是每个专家看 4 个 token，挑出自己最想处理的 2 个。于是 `E1` 会选 `t1,t2`，`E2` 会选 `t4,t3`，`E3` 会选 `t3,t4`。现在每个 expert 都正好处理 2 个 token，负载天然平衡；同时 `t1,t2` 只被一个专家选中，而 `t3,t4` 被两个专家都选中。也就是说，模型自动学出：有些 token 只值得给一个 expert，有些 token 值得给两个 experts。",
            pre_body,
        ),
        Paragraph(
            "接下来发生的事就很像分拣和回收。router 先把 token 分发到各个 expert 的桶里：`E1` 收到 `t1,t2`，`E2` 收到 `t4,t3`，`E3` 收到 `t3,t4`。每个 expert 用自己的 FFN 分别处理这些 token；最后如果某个 token 被多个 experts 处理，就把这些 expert 的输出按门控权重加权求和，再放回原 token 位置。于是 `t3,t4` 最终会合并来自两个 experts 的结果，而 `t1,t2` 只接收一个 expert 的结果。",
            pre_body,
        ),
        Paragraph("5. 这篇文章真正想解决的，不只是平衡，而是“异质计算”", pre_section),
        Paragraph(
            "作者反复强调 `heterogeneous MoE`。意思是不同 token 可以消耗不同数量的专家计算。直观上，这比“所有 token 都固定 Top-2”更接近真实需求。像标点、常见词、模式很强的 token，未必需要太多专家；而信息密度更高、语义更复杂的 token，也许值得更多专家一起处理。Figure 3 后面正是用实验去验证：训练出来之后，大多数 token 的确只去 1 到 2 个专家，但也有一部分更重要的 token 会被分配到 3 个、4 个甚至更多专家。",
            pre_body,
        ),
        Paragraph(
            "所以这篇论文要你读懂的核心句子可以压成一句话：`Expert choice 不是单纯换一个 Top-k 方向，而是在同等平均计算预算下，用结构化负载平衡换取更灵活的 token 级计算分配。` 这也解释了为什么它不仅要看 pre-training perplexity，还特别强调 downstream fine-tuning，因为作者相信更好的路由应该最终体现为更好的泛化，而不只是训练过程更好看。",
            pre_body,
        ),
        box(
            "读这篇论文时，建议始终盯住三件事：一，token-choice 的问题到底是“丢 token”还是“专家没吃饱”；二，expert choice 如何把容量控制从辅助损失变成路由结构本身；三，variable number of experts per token 为什么可能比固定 Top-1 / Top-2 更合理。后面的实验几乎都在围绕这三点展开。",
            pre_small,
        ),
        Spacer(1, 6),
        compact_table(
            [
                ["术语", "读这篇论文时最实用的理解"],
                ["expert", "一个独立的 FFN 子网络。MoE 的容量主要堆在这里。"],
                ["router / gating", "根据 token 和 expert 的匹配分数做分发。"],
                ["bucket size", "每个 expert 这一步最多接收多少 token。Expert choice 用它保证负载平衡。"],
                ["capacity factor", "平均每个 token 大约会占用多少个 expert 容量，用来决定 bucket 大小。"],
                ["activated params", "某个 token 真正走过的参数量，比总参数量更接近真实计算成本。"],
                ["heterogeneity", "不同 token 去不同数量的 experts，不再所有 token 一刀切。"],
            ],
            widths=[1.55 * inch, 4.55 * inch],
        ),
        Spacer(1, 5),
        Paragraph(
            "如果你后面开始精读，Figure 1、Figure 3 和公式 `k = nc/e` 是最值得反复看的三个点。Figure 1 告诉你 token-choice 和 expert-choice 的信息流到底在谁手里；上面的 4-token 例子则是它的最小化版本；Figure 3 再告诉你“variable number of experts per token”并不是作者口头上的设想，而是模型训练后真的会发生的统计结果。",
            pre_body,
        ),
    ]
    return story


def build_experiments() -> list:
    s = styles()
    story = [
        Paragraph("Mixture-of-Experts with Expert Choice Routing 实验讲义", s["title"]),
        Paragraph(
            "围绕 Expert Choice MoE 论文实验部分的整体结构、图表作用与论证逻辑<br/>目标：弄清楚作者到底怎样证明 expert choice 更快、更稳、而且不只是 pre-training 指标更好",
            s["subtitle"],
        ),
        box(
            "这篇论文的实验不是简单比较一个新路由谁分数更高，而是分成四步：先证明它在同等计算下训练收敛更快；再证明随着 experts 变多它能继续 scale；再看这种优势是否能转移到 GLUE / SuperGLUE 的微调表现；最后通过 heterogeneity 与 capacity factor 的消融解释，说明提升不只是来自“更平衡”，还来自 token 级异质计算。",
            s["small"],
        ),
        Spacer(1, 8),
        Paragraph("1. 实验对象与搭建：作者比较的到底是谁", s["section"]),
        Paragraph(
            "实验对象主要有三类路由。第一类是 Switch Transformer 的 `Top-1 token-choice`，也就是每个 token 只去一个专家；第二类是 GShard 的 `Top-2 token-choice`，每个 token 去两个专家；第三类就是论文提出的 `Expert Choice with Capacity Factor 2`，简称 `EC-CF2`。作者这样设置，是为了让 EC 与 Top-2 在每个 token 的平均激活计算上可比，再看路由逻辑本身是否更优。",
            s["body"],
        ),
        Paragraph(
            "模型规模上，论文一方面固定单个 expert 大小在约 100M 参数附近，然后把 experts 数从 16 增到 128，观察 scaling；另一方面训练一个大规模 `8B/64E` 模型，和 dense 8B 做对比。Table 1 的作用就在这里：它不是结果表，而是整个实验区的坐标系。作者用 `nparams` 表示总参数量，用 `nact-params` 表示每个 token 实际激活到的参数量，提醒读者不要把“总模型更大”误解成“每次算得也更贵”。",
            s["body"],
        ),
        compact_table(
            [
                ["比较维度", "实验设置", "想回答的问题"],
                ["路由方式", "ST Top-1 / GS Top-2 / EC-CF2", "同等平均计算下，expert choice 是否更优"],
                ["规模变化", "100M/16E 到 100M/128E", "更多 experts 是否真的带来更好 pre-training 表现"],
                ["大模型对照", "Dense 8B vs EC 8B/64E", "稀疏专家是否能在大规模上赢过 dense baseline"],
            ],
            widths=[1.25 * inch, 2.05 * inch, 2.95 * inch],
        ),
        Spacer(1, 6),
        Paragraph("2. Figure 2(a) 的作用：先把“训练更快”这件事坐实", s["section"]),
        Paragraph(
            "Figure 2(a) 是整篇论文最关键的效率证据。作者让 EC-CF2 和 GShard Top-2 在相同 per-token 计算预算下训练，然后比较 perplexity 随 step 的下降速度。结果是 EC-CF2 达到相同 perplexity 所需的步数不到一半，论文直接给出的结论是 `training convergence time 超过 2x 提升`。这不是只因为曲线斜率更好看，还因为 GShard 的每一步本身就更慢，大约慢 20%。",
            s["body"],
        ),
        Paragraph(
            "这张图在论证上的意义非常明确：作者想说明 expert choice 的收益首先来自路由效率，而不是靠更大的计算或更久的训练换出来的。为什么会更快？论文的解释是 token-choice 容易让某些专家过载，step latency 最后被最忙的专家拖住；而 expert choice 因为每个专家桶大小固定，从结构上消掉了这种最慢专家瓶颈。",
            s["body"],
        ),
        Paragraph("3. Figure 2(b) 与 Table 1：证明它能 scale，而不是只在一个点上成立", s["section"]),
        Paragraph(
            "Figure 2(b) 继续回答第二个问题：如果保持单个 expert 大小不变，只增加 experts 数量，模型是否会继续受益。答案是会。无论是 EC 还是 GShard Top-2，随着专家数从 16 增加到 128，evaluation perplexity 都持续变好，但 EC 的曲线始终更低。这说明论文提出的方法不是某个 64E 配置上的偶然最优，而是可以跟着 experts 数一起往上扩。",
            s["body"],
        ),
        Paragraph(
            "这一部分和 Table 1 是配套看的。Table 1 告诉你，增加 experts 数主要是在拉高总参数量，不显著增加每个 token 的激活参数；Figure 2(b) 则说明，这样得到的额外容量确实被模型有效利用了。因此，这一组实验的作用是把 `more experts` 和 `better utilization of experts` 两件事区分开：不是光堆专家就行，而是 expert choice 让这些专家更有机会被真正训练起来。",
            s["body"],
        ),
        Paragraph("4. Table 2 与 Table 3：训练更快是否真的转成下游收益", s["section"]),
        Paragraph(
            "作者知道只看 perplexity 不够，所以把核心结果放到了 GLUE 和 SuperGLUE 的 11 个任务上。Table 2 比较三条路线：ST Top-1、GS Top-2 和 EC-CF2。结果相当稳定。以大模型 `8B/64E` 为例，平均分大约是 `88.9 -> 90.3 -> 92.6`，也就是 expert choice 比 GShard 再高出超过 2 个点；在 `100M/32E` 这种较小设置上，EC 也比 GS 和 ST 更强。这个表真正要说明的是：路由更平衡、训练更快，不只是 pre-training 更漂亮，而是会落到 downstream fine-tuning 上。",
            s["body"],
        ),
        Paragraph(
            "Table 3 则把比较对象换成 dense baseline。这里作者拿 `Dense 8B` 和 `EC-CF2 8B/64E` 正面对照，平均分从 `89.2` 提到 `92.6`。这张表的意义不只是“稀疏赢了稠密”，而是说明：在相近的 activated compute 下，把参数组织成专家并且把路由学好，确实可能比把所有参数平均摊在 dense FFN 里更有效率。",
            s["body"],
        ),
        compact_table(
            [
                ["图表", "它在论证什么", "关键结论"],
                ["Figure 2(a)", "同算力下谁收敛更快", "EC-CF2 达到同样 perplexity 的时间超过 2x 更快"],
                ["Figure 2(b)", "更多 experts 是否继续有效", "随着 experts 增多，EC 持续优于 GS Top-2"],
                ["Table 2", "效率优势能否转成下游任务优势", "EC 在 11 个 GLUE / SuperGLUE 任务上整体最好"],
                ["Table 3", "稀疏专家能否赢过 dense baseline", "EC 8B/64E 平均分显著高于 Dense 8B"],
            ],
            widths=[1.1 * inch, 2.1 * inch, 3.0 * inch],
        ),
        Spacer(1, 6),
        Paragraph("5. Figure 3 与 Table 4：为什么作者强调 heterogeneity matters", s["section"]),
        Paragraph(
            "如果 expert choice 只是把负载均衡做好，那作者只要证明不丢 token 就够了。但他们更进一步，想证明 `variable number of experts per token` 本身是有价值的。Figure 3 就是在回答这个问题。它统计每个 token 最终被多少个专家选中。结果显示，大多数 token 只去 1 到 2 个专家，约 23% 的 token 会去 3 到 4 个专家，约 3% 会去超过 4 个专家。也就是说，模型真的学出了异质计算分配，而不是所有 token 最终又回到固定 Top-2。",
            s["body"],
        ),
        Paragraph(
            "Table 4 是对应的消融。作者人为限制每个 token 最多只能去 2 个专家，得到 `EC-CAP2`，平均准确率下降到 `83.2 ± 0.4`；放宽到最多 3 个专家，`EC-CAP3` 能回到 `84.0 ± 0.4`，和原始 `EC-CF2` 的 `84.0 ± 0.2` 基本持平。这组结果的含义很重要：性能提升不是只来自“更平衡”，而是来自“更平衡 + 允许重要 token 去更多专家”。",
            s["body"],
        ),
        Paragraph(
            "同一张 Table 4 还比较了 Hash Layer。Hash routing 也能做负载平衡，但平均分只有 `81.3 ± 0.1`。作者借此说明，`load balance alone is not enough`。如果路由只是机械地均匀分发，而没有学习 token 和 expert 之间的匹配关系，就拿不到 expert choice 的那部分收益。",
            s["body"],
        ),
        Paragraph("6. Figure 4：capacity factor 和 dense 对照的最后补充", s["section"]),
        Paragraph(
            "Figure 4(a) 看的是 capacity factor，也就是平均每个 token 允许占用多少专家容量。把 capacity factor 从 2 降到 1，再降到 0.5，perplexity 会变差，这是很自然的，因为可分配给 token 的专家预算更少了。但即便降到 1 或 0.5，expert choice 仍然优于 Top-1 gating。作者用这张图说明，EC 的优势并不依赖“比别人多算”，而是即使在更紧的预算下，路由仍然更有效。",
            s["body"],
        ),
        Paragraph(
            "Figure 4(b) 则补上和 dense pre-training 的对比。无论是 100M 规模还是 8B 规模，EC 的 perplexity 曲线都优于 dense，而且收敛更快。结合前面的 Figure 2(b)，作者实际上把两个维度都补全了：增加 experts 数有帮助，增加 expert 容量也有帮助，而 expert choice 能把这两类容量扩展都转成真正可见的 pre-training 收益。",
            s["body"],
        ),
        Paragraph("7. 怎样用一句话收住整篇实验", s["section"]),
        Paragraph(
            "整篇实验的逻辑可以压缩成一句话：作者先用 Figure 2(a) 证明 expert choice 在同等计算下训练更快，再用 Figure 2(b) 证明它随 experts 增多仍能继续 scale，再用 Table 2 和 Table 3 证明这种 pre-training 优势会落到 GLUE / SuperGLUE 的微调表现上，最后用 Figure 3、Table 4 和 Figure 4 说明收益不仅来自负载均衡，还来自 token 级异质计算与更有效的容量利用。也正因此，这篇论文不是在说“换个 router 分数高一点”，而是在说 MoE 的路由设计本身会决定训练效率和下游泛化能否一起提升。",
            s["body"],
        ),
    ]
    return story


def build_pdf(path: Path, story: list) -> None:
    make_doc(path).build(story)


def main() -> None:
    register_fonts()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    build_pdf(PREREAD_OUT, build_prereading())
    build_pdf(EXP_OUT, build_experiments())
    print(f"Wrote {PREREAD_OUT}")
    print(f"Wrote {EXP_OUT}")


if __name__ == "__main__":
    main()
