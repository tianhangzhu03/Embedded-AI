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
OUT_DIR = ROOT / "Distillation"
PREREAD_OUT = OUT_DIR / "DINO_ViT_Pre-reading_CN.pdf"
EXP_OUT = OUT_DIR / "DINO_ViT_Experiments_Guide_CN.pdf"
CN_FONT_NAME = "ArialUnicodeEmbedded"
CN_FONT_PATH = "/Library/Fonts/Arial Unicode.ttf"
FORMULA_DIR = ROOT / "tmp" / "dino_vit_formulas"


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
    max_width: float = 5.55 * inch,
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
    pre_section = ParagraphStyle(
        "pre_section",
        parent=s["section"],
        spaceBefore=3,
        spaceAfter=3.5,
        leading=16.2,
    )
    pre_body = ParagraphStyle(
        "pre_body",
        parent=s["body"],
        leading=13.9,
        spaceAfter=3.8,
    )
    pre_small = ParagraphStyle(
        "pre_small",
        parent=s["small"],
        leading=11.7,
    )
    story = [
        Paragraph("Emerging Properties in Self-Supervised Vision Transformers 读前预备讲义", s["title"]),
        Paragraph(
            "围绕 Caron et al. 2021 这篇 DINO 论文的读前铺垫<br/>目标：先把 ViT、自监督、teacher-student 蒸馏、attention map 与论文所谓的 emerging properties 接成一条可读的理解链",
            s["subtitle"],
        ),
        box(
            "这篇论文表面上在讲一个自监督方法 DINO，但作者真正想回答的问题更深一层：Vision Transformer 在自监督预训练下，会不会出现一些传统监督训练和卷积网络里不明显的特性。最重要的两个现象是：一，self-attention 里直接长出了接近无监督分割的对象边界；二，特征用最简单的 k-NN 就能分类得很好。这也是它后来会被视作 ViT 自监督里程碑论文的原因。",
            pre_small,
        ),
        Spacer(1, 6),
        Paragraph("1. 先把大问题摆正：这篇文章不是只在做分类提分", pre_section),
        Paragraph(
            "论文一开始并不是在问“怎么把 ImageNet top-1 再抬高一点”，而是在追问一个更结构性的问题：ViT 在视觉里虽然已经能和卷积网络竞争，但在监督学习框架下并没有明显展现出自己独特的表示特性。作者怀疑，问题也许不在 ViT 本身，而在于 `监督标签太粗`。一个图像级标签通常只告诉模型“这张图里主要是猫”或“主要是车”，它会把丰富的空间结构压缩成一个单一类别；而自监督预训练也许能迫使 ViT 保留更多内部结构信息。",
            pre_body,
        ),
        Paragraph(
            "如果用机器人或具身智能场景类比，这个动机其实很好理解。假设一个本地视觉模块只被训练去回答“这张图里有没有人”，那它学到的往往是最有利于最终二分类的那部分线索；但服务机器人真正需要的，常常不只是图像级判断，而是对象在哪、边界在哪里、哪些区域值得注意、自身接下来应该盯住哪个部分。论文的核心假设就是：`自监督的训练信号可能比监督分类更接近这种结构化需求。`",
            pre_body,
        ),
        Paragraph("2. ViT 基础：为什么 patch、[CLS]、attention map 这些词会反复出现", pre_section),
        Paragraph(
            "Vision Transformer 的基本做法，是把一张图像切成许多不重叠的小 patch，然后把每个 patch 看成一个“视觉 token”。如果 patch 大小是 16×16，就记成 `/16`；如果是 8×8，就记成 `/8`。这些 patch 先通过线性层变成向量，再加上一个额外的 `[CLS]` token，一起送入标准 Transformer。`[CLS]` 的作用，是在整个序列里汇总全局信息，后面很多分类或对比学习的头都会接在它上面。",
            pre_body,
        ),
        Paragraph(
            "这里有两个概念要提前看懂。第一，`attention map` 表示某个 token 在更新自己时，去关注了哪些其他 token。第二，论文最喜欢看的不是任意 token，而是最后一层里 `[CLS]` token 的 self-attention。因为 `[CLS]` 天生承担了全局汇总角色，如果它在看某些 patch 时持续把高权重放在物体区域上，那就说明模型内部已经形成了对象级结构感知。Figure 1、Figure 3、Figure 4 全都围绕这个点展开。",
            pre_body,
        ),
        compact_table(
            [
                ["术语", "读这篇论文时最实用的理解"],
                ["patch size /16, /8", "把图像切成多大的视觉小块。patch 越小，空间分辨率越高，token 数越多。"],
                ["[CLS] token", "汇总全图信息的额外 token。论文常看它的 attention 指向了哪里。"],
                ["attention map", "某个 token 对其他 token 的关注权重分布。"],
                ["ViT-S / ViT-B", "small / base 两种 ViT 规模，主要差在通道维度和注意力头数。"],
            ],
            widths=[1.55 * inch, 4.55 * inch],
        ),
        Spacer(1, 5),
        Paragraph("3. 自监督在这里是什么意思：没有标签，但不是没有训练信号", pre_section),
        Paragraph(
            "这篇论文属于 `self-supervised learning`。意思不是“模型自己随便看图”，而是训练目标不依赖人工标签，而是从数据本身制造监督信号。常见视觉自监督方法会把同一张图做两次不同增强，得到两个 view，然后要求模型学到“这两个 view 其实来自同一张原图”。从系统角度看，这比图像级单标签丰富得多，因为它迫使模型对颜色变化、裁剪、尺度变化等扰动保持稳定。",
            pre_body,
        ),
        Paragraph(
            "DINO 的特别之处在于，它把这个过程解释成一种 `无标签蒸馏`。这里最重要的不是 teacher 有多大，而是 `teacher 给 student 提供了一个软目标`。同一张图像经过不同裁剪和增强以后，像素细节虽然差很多，但它们依然来自同一个场景或对象。DINO 不是要求 student 复原原图，也不是要求它猜某个人工类别标签，而是要求它在不同视图之间形成一致的语义判断。换句话说，自监督信号在这里来自“同一张图的不同 view 应该对齐”这个事实，而蒸馏只是把这种对齐关系写成了 teacher 分布去监督 student 分布的形式。",
            pre_body,
        ),
        Paragraph("4. DINO 的骨架：teacher-student、momentum、multi-crop、centering、sharpening", pre_section),
        Paragraph(
            "Figure 2 是这篇方法部分最关键的一张图。对一张输入图像，系统先生成两张大范围 `global views` 和若干局部 `local views`。student 会处理所有视图，teacher 只处理两张 global views。这样做不是随意设计的，而是在强迫模型学习一种很接近真实机器人视觉的能力：即使系统只看到了对象的一部分、工作台的一角或者被遮挡的一片区域，它也要能把这个局部观测对到更完整的全局语义上，这就是论文里说的 `local-to-global correspondence`。",
            pre_body,
        ),
        Paragraph(
            "真正的“teacher 告诉 student”并不是语言意义上的告诉，而是 `把 teacher 的输出分布当成 student 的训练目标`。teacher 和 student 看完各自视图后，都会输出一个 `K` 维向量，再经过 softmax 变成一个概率分布。这里的 `K` 不是 ImageNet 的真实类别数，而更像模型内部的一组语义槽位或原型空间。于是 teacher 给出的不是“这是一只猫”这种硬标签，而是“这张图在内部表示空间里更像哪些方向”的软分布。student 要做的，就是在其它视图上尽量复现这个分布。",
            pre_body,
        ),
        formula_block(
            r"$\min_{\theta_s}\sum_{x\in\{x_1^g,x_2^g\}}\sum_{x'\in V, x'\neq x} H(P_t(x), P_s(x'))$",
            max_width=5.35 * inch,
            max_height=0.33 * inch,
            font_size=14,
            fig_width=7.6,
            fig_height=0.48,
        ),
        Paragraph(
            "这条损失的核心意思只有一句：teacher 在全局视图上形成的分布，拿去监督 student 在其它视图上的分布。如果 teacher 在某几个维度上给高概率，而 student 把概率主要放到了别的维度，损失就会变大；反过来，如果 student 的分布形状越来越接近 teacher，损失就会变小。也就是说，交叉熵在这里起的作用，不是做普通监督分类，而是把“teacher 认为哪些语义方向重要”转成 student 的优化目标。",
            pre_body,
        ),
        formula_block(
            r"$H(P_t, P_s)=-\sum_i P_t(i)\log P_s(i)$",
            max_width=2.75 * inch,
            max_height=0.28 * inch,
            font_size=16,
            fig_width=4.0,
            fig_height=0.40,
        ),
        Spacer(1, 3),
        formula_block(
            r"$\theta_t \leftarrow \lambda \theta_t + (1-\lambda)\theta_s$",
            max_width=2.6 * inch,
            max_height=0.28 * inch,
            font_size=17,
            fig_width=3.7,
            fig_height=0.40,
        ),
        Spacer(1, 3),
        Paragraph(
            "训练流程真正连起来时，可以这样理解：先做一次前向传播，teacher 从全局视图得到一个软分布，student 从所有视图得到自己的分布；然后用交叉熵去量化它们之间的差距；接着做反向传播，把这个损失对 student 参数的梯度一路传回 student 网络，更新 student，让它下一轮输出更接近 teacher。这里有一个非常关键的细节：梯度 `只通过 student 回传`，不会回到 teacher，这就是图里的 `stop-gradient`。所以 teacher 不会被当前这一步的损失直接拉着跑，真正被优化的是 student；teacher 的变化来自另一条更慢的更新路径，也就是 EMA：它把 student 的历史状态做平滑平均，形成一个更稳定的参考目标。",
            pre_body,
        ),
        Paragraph(
            "这样设计的好处，是 teacher 始终比 student 平稳一些，不会跟着每一步小噪声一起摇摆。剩下两个关键词 `centering` 和 `sharpening`，则是为了防止 `collapse`。collapse 指模型学到一个无意义的常数输出，不管输入什么图都给差不多的分布，表面上 teacher 和 student 似乎“匹配得很好”，实际什么结构也没学到。centering 的作用是把 teacher 输出整体往回拉，防止某个维度长期独占；sharpening 的作用是让 teacher 分布不要太平，保留判别性。一个很好记的直觉是：centering 防“某一维太强”，sharpening 防“所有维都一样弱”；再加上 momentum teacher，三者一起把训练稳定地卡在既不塌缩、又有语义结构的区域。",
            pre_body,
        ),
        box(
            "把 DINO 的训练过程压成一句连续的话就是：同一张图先生成全局和局部多视图，teacher 在全局视图上给出一个经过 centering 与 sharpening 的软分布，student 在所有其它视图上输出自己的分布，然后用交叉熵度量两者差距；损失只通过 student 反向传播来更新 student，而 teacher 则通过 student 权重的 EMA 慢慢更新。部署或下游使用时通常只保留训练好的 student backbone，teacher 不再参与。",
            pre_small,
        ),
        Paragraph("5. 这篇文章真正新鲜的点：为什么会“长出” segmentation 和强 k-NN", pre_section),
        Paragraph(
            "作者最看重的不是“自监督也能做分类”，而是 `ViT 在自监督后出现了监督 ViT 和 convnet 里不明显的结构性性质。` 第一种是 segmentation-like property：最后一层 `[CLS]` 的 attention head 常常会自动聚焦到一个物体或语义区域上，哪怕这个 token 从头到尾都没被赋予任何显式分割标签。第二种是 k-NN property：把特征冻结住以后，直接拿最近邻做分类都能表现很好，说明特征空间本身已经组织得非常有语义结构，而不是一定要再训练一个线性头才能看出效果。",
            pre_body,
        ),
        Paragraph(
            "如果继续用具身智能做类比，这两种性质都很有价值。前者意味着模型内部已经在自发形成“对象级布局感”，这对抓取、跟踪、交互区域定位都很关键；后者意味着本地视觉表示本身就足够整齐，机器人在新环境里做少量样本检索、近邻匹配或基于记忆库的识别时会更自然。也就是说，这篇论文真正让人兴奋的地方，不只是 ImageNet 分数，而是 `ViT 的内部表示似乎开始更像一个可重用的视觉前端`。",
            pre_body,
        ),
    ]
    return story


def build_experiments() -> list:
    s = styles()
    story = [
        Paragraph("Emerging Properties in Self-Supervised Vision Transformers 实验讲义", s["title"]),
        Paragraph(
            "围绕 DINO 论文实验部分的整体结构、论证目标与关键图表解读<br/>目标：搞清楚每一张图表到底在证明什么，以及作者如何把“现象”变成“结论”",
            s["subtitle"],
        ),
        box(
            "这篇论文的实验不是单线条“谁分数更高”，而是分成三层：第一层，证明 DINO 在标准 ImageNet 自监督评测上本身就足够强；第二层，证明自监督 ViT 的内部确实出现了 retrieval、segmentation、transfer 这些新性质；第三层，通过消融说明这些性质不是偶然出现，而是和 momentum teacher、multi-crop、cross-entropy、patch size 这些部件直接相关。",
            s["small"],
        ),
        Spacer(1, 8),
        Paragraph("1. 实验对象、训练设置与评测协议", s["section"]),
        Paragraph(
            "实验对象主要有两类主干：ResNet-50 代表 convnet，ViT-S 和 ViT-B 代表 Vision Transformer。训练数据统一是 `ImageNet 无标签版本`，这样能尽量把差异归因到方法和架构，而不是数据。评测则有三种层次。第一是 `linear evaluation`：冻结 backbone，只训练一个线性分类器，测特征是否容易被线性读出。第二是 `k-NN evaluation`：完全不训练分类头，直接在特征空间里做最近邻投票。第三是 `finetuning on downstream tasks`：把预训练权重迁移到别的任务上继续训练。作者特别重视 k-NN，因为它最少依赖超参数，也最能直接暴露特征空间本身是否有语义结构。",
            s["body"],
        ),
        Paragraph(
            "你可以把这三种评测想成机器人视觉前端的三种检查方式。`linear eval` 像给视觉前端上面接一个很薄的任务头，看它是否容易用；`k-NN` 更像直接把当前图像和记忆库里的特征做近邻比对，看表示本身是否已经排布得够好；`finetuning transfer` 则像把这个视觉前端拿去适配新工位、新任务、新数据集，看看迁移性如何。",
            s["body"],
        ),
        Paragraph("2. Table 2 的作用：先证明 DINO 本身在标准 SSL 基准上就足够有竞争力", s["section"]),
        Paragraph(
            "Table 2 其实承担了两个任务。上半部分是 `同架构比较`，看 DINO 和 BYOL、MoCo v2、SwAV 等方法在同样的 ResNet-50 或 ViT-S 上谁更强；下半部分是 `跨架构比较`，不是为了严格一一公平，而是看 DINO 配 ViT 这条路线能走到多高。它的第一层结论是：DINO 放在 ResNet-50 上也已经与当时一线 SSL 方法同档，说明方法本身不是空壳。第二层更关键：一旦换到 ViT，DINO 的优势会变得明显，尤其在 k-NN 上。",
            s["body"],
        ),
        compact_table(
            [
                ["比较设置", "关键数字", "论文想证明什么"],
                ["RN50 同架构", "DINO 75.3 linear / 67.5 k-NN", "DINO 在标准 convnet 设定里已经站得住。"],
                ["ViT-S 同架构", "DINO 77.0 linear / 74.5 k-NN；BYOL 71.4 / 66.6", "一换到 ViT，DINO 相对其他 SSL 的优势迅速放大。"],
                ["跨架构最佳", "DINO ViT-B/8 80.1 linear / 77.4 k-NN", "DINO 与小 patch ViT 组合能把上限推得更高。"],
            ],
            widths=[1.45 * inch, 2.1 * inch, 2.55 * inch],
        ),
        Spacer(1, 6),
        Paragraph(
            "这里最值得讲的不是 `80.1` 本身，而是 `74.5 的 k-NN 几乎贴近 77.0 的 linear` 这个现象。对大多数表示学习系统来说，线性头通常能比 k-NN 好一截，因为线性头至少还允许再学一层读出规则。但 DINO+ViT 的 k-NN 已经几乎追上线性头，说明特征空间本身已经被组织得非常“语义友好”。作者把它当成 emerging property 之一，而不是单纯好分数。",
            s["body"],
        ),
        Paragraph(
            "Table 2 下半部分还引出另一个非常实用的工程结论：`减小 patch size 比单纯加大模型更有效。` ViT-B/8 比 ViT-B/16 提升明显，ViT-S/8 甚至在参数只有 21M 的情况下能做到 79.7 的 linear 和 78.3 的 k-NN。直观上，这意味着如果你的系统真的需要更强空间结构感知，小 patch 往往比无脑堆参数更值得优先考虑，尽管它会牺牲 throughput 和显存。",
            s["body"],
        ),
        Paragraph("3. Figure 1、Figure 3、Figure 4、Table 5：作者怎样证明 segmentation 不是错觉", s["section"]),
        Paragraph(
            "Figure 1 是这篇论文最抓人的图，但它本身只是一个现象展示：最后一层 `[CLS]` attention 看起来已经像无监督目标分割。作者知道光靠视觉印象不够，所以后面又安排了一整条证据链。Figure 3 先说明不同 attention heads 会盯住不同语义区域或物体部件，这意味着“对象结构”不是一个头的偶然噪声，而是多头分工的结果。Figure 4 再做监督 ViT 与 DINO ViT 的并排对比：同样是 ViT-S/8，监督模型在 clutter 环境下更难稳定聚焦物体，而 DINO 形成的 mask 明显更像对象区域。图下方给出 Jaccard，相当于把“看起来像”变成了可量化差距：例如 ViT-S/16，随机 22.0，监督 27.3，DINO 45.9；ViT-S/8 上则是随机 21.8，监督 23.7，DINO 44.7。",
            s["body"],
        ),
        Paragraph(
            "Table 5 则把这个现象进一步放到 `video object segmentation` 上验证。注意这里作者没有专门为 dense task 设计新头，而是直接冻结特征，用相邻帧近邻传播去做实例跟踪。结果是 DINO ViT-S/8 达到 69.9，ViT-B/8 达到 71.4，已经超过不少专门的自监督跟踪方法。这张表的真正意义在于：`如果模型不是内部保留了空间布局信息，它不可能在几乎零额外训练的情况下，在视频分割这种密集任务上仍有竞争力。` 所以 Figure 1 的“惊艳图片”在 Table 5 里被补成了更扎实的论证。",
            s["body"],
        ),
        compact_table(
            [
                ["图/表", "目的", "关键结论"],
                ["Figure 1", "先给出最直观现象", "DINO ViT 的 attention map 看起来已接近对象 mask。"],
                ["Figure 3", "排除“单头偶然”", "不同 heads 会分工关注不同物体或局部部件。"],
                ["Figure 4", "和监督 ViT 正面对照", "DINO 的 attention 更能聚焦对象，Jaccard 明显更高。"],
                ["Table 5", "放到密集任务上验证", "冻结特征也能做有竞争力的视频实例分割，说明空间信息确实被保留。"],
            ],
            widths=[1.2 * inch, 1.65 * inch, 3.25 * inch],
        ),
        Spacer(1, 6),
        Paragraph("4. Table 3、Table 4、Table 6：作者如何证明这些特征不仅“好看”，还真的能用", s["section"]),
        Paragraph(
            "如果 segmentation 只是视觉上好看，论文价值会小很多。所以作者又选了三个更务实的方向。Table 3 是 `image retrieval`，看冻结特征能不能直接做 landmark 检索。DINO 在 ImageNet 预训练后已经比监督特征强，而如果在无标签的 GLDv2 landmark 数据上继续做 DINO 预训练，ROx / RPar 的 mAP 会进一步显著提升。这在工程上很有启发：自监督的一个重要优点，是可以直接吃目标域无标签数据，而不必等人工标注。",
            s["body"],
        ),
        Paragraph(
            "Table 4 是 `copy detection`，本质上看表示对图像失真和重采样是否稳健。DINO ViT-B/8 在 Copydays strong 子集上做到 85.5 mAP，高于监督 ViT-B/16 的 76.4，也高于 MultiGrain 的 82.5。换句话说，DINO 学到的不是只适合 ImageNet 分类的脆弱纹理特征，而是对检索型相似度任务也很强。Table 6 则是最经典的 `transfer learning` 检查：把同样架构的监督预训练和 DINO 预训练都拿去微调 Cifar、iNat、Flowers、Cars 等数据集。结论相当稳定：DINO 在大多数下游任务上更好，ImageNet 自己也常常能提升 1 到 2 个点。",
            s["body"],
        ),
        Paragraph(
            "这三组结果合在一起，实际上在回答一个系统问题：`如果把 DINO ViT 当作机器人视觉前端，它是不是只对 ImageNet 验证集有效？` 作者的回答是：不是。它在检索、copy detection、迁移微调、密集跟踪这些非常不同的任务上都表现出了可复用性。这也是为什么这篇论文后来影响很大，因为它展示的是一种“多任务可重用”的视觉表示，而不是单任务技巧。",
            s["body"],
        ),
        Paragraph("5. Table 7 与 Figure 5：哪些部件是真关键，哪些只是配方装饰", s["section"]),
        Paragraph(
            "作者最后用消融把方法拆开。Table 7 很像在做一次“故障注入测试”。没有 momentum teacher 时，系统直接塌缩到 0.1/0.1；说明动量教师不是锦上添花，而是生命线。把 multi-crop 去掉，k-NN 从 72.8 掉到 67.9；把 cross-entropy 换成 MSE，掉到 52.6；说明这两个部件也非常关键。反过来，加不加 predictor 几乎没什么影响，这一点和 BYOL 很不一样。作者借此说明：`DINO 成功不是因为凑了很多当时流行的部件，而是因为 momentum teacher + multi-crop + cross-entropy 这三者形成了合适组合。`",
            s["body"],
        ),
        compact_table(
            [
                ["消融项", "最直接现象", "解释"],
                ["去掉 momentum", "训练塌缩到 0.1 / 0.1", "teacher 不稳，student 没有可靠目标。"],
                ["去掉 multi-crop", "72.8 -> 67.9 k-NN", "少了局部对齐全局的训练信号。"],
                ["CE 换成 MSE", "72.8 -> 52.6 k-NN", "输出分布匹配方式不合适，判别结构变差。"],
                ["加 predictor", "72.8 -> 71.8", "影响很小，不像 BYOL 那样关键。"],
            ],
            widths=[1.25 * inch, 1.65 * inch, 3.2 * inch],
        ),
        Spacer(1, 6),
        Paragraph(
            "Figure 5 则专门回答 `patch size 到底有多重要`。它画的是 throughput 和 k-NN 的关系。结论非常清楚：patch 从 16×16 减到 8×8，再到 5×5，k-NN 会持续上升，但吞吐会明显下降。作者想强调的不是“patch 越小越好”，而是 `ViT 在自监督里对空间分辨率极度敏感`。这对工程部署很有现实意义：如果你在做本体机器人，要在算力预算、内存预算和空间结构能力之间做权衡，patch size 是一个一等公民级别的设计旋钮，而不是无关紧要的实现细节。",
            s["body"],
        ),
        Paragraph("6. 怎样用一句话收住整篇实验", s["section"]),
        Paragraph(
            "整篇实验的逻辑可以压缩成一句话：作者先用 Table 2 证明 DINO 本身在 ViT 上就很强，再用 Figure 1/3/4 和 Table 5 证明自监督 ViT 内部真的出现了对象布局和边界信息，再用 Table 3/4/6 证明这些特征不只是“可视化好看”，而是在 retrieval、copy detection、迁移微调上都可复用，最后再用 Table 7 和 Figure 5 指出这些性质高度依赖 momentum teacher、multi-crop、cross-entropy 以及小 patch。也就是说，这篇论文不是只给出一个方法，而是在系统地论证：`自监督 + ViT` 这条路线会长出监督学习里不明显的新特性。",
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
