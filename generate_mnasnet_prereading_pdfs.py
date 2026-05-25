from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageTemplate,
    PageBreak,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path("/Users/benjaminzth/Desktop/Courses/Embedded-AI")
CN_OUT = ROOT / "MnasNet_Pre-reading_CN.pdf"
EN_OUT = ROOT / "MnasNet_Pre-reading_EN.pdf"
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
        topMargin=0.65 * inch,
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
    doc.addPageTemplates(
        [
            PageTemplate(id="normal", frames=[frame], onPage=draw_footer),
        ]
    )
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


def styles_cn():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "cn_title",
            parent=base["Title"],
            fontName=CN_FONT_NAME,
            fontSize=21,
            leading=26,
            alignment=TA_CENTER,
            wordWrap="CJK",
            textColor=colors.HexColor("#0F1B2A"),
            spaceAfter=8,
        ),
        "subtitle": ParagraphStyle(
            "cn_subtitle",
            fontName=CN_FONT_NAME,
            fontSize=10.2,
            leading=13.8,
            alignment=TA_CENTER,
            wordWrap="CJK",
            textColor=colors.HexColor("#51606F"),
            spaceAfter=12,
        ),
        "section": ParagraphStyle(
            "cn_section",
            fontName=CN_FONT_NAME,
            fontSize=14,
            leading=18,
            wordWrap="CJK",
            textColor=colors.HexColor("#103B5C"),
            spaceBefore=6,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "cn_body",
            fontName=CN_FONT_NAME,
            fontSize=10.0,
            leading=15.6,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            firstLineIndent=18,
            textColor=colors.HexColor("#1E2A36"),
            spaceAfter=6,
        ),
        "body_noindent": ParagraphStyle(
            "cn_body_noindent",
            fontName=CN_FONT_NAME,
            fontSize=10.0,
            leading=15.6,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.HexColor("#1E2A36"),
            spaceAfter=6,
        ),
        "small": ParagraphStyle(
            "cn_small",
            fontName=CN_FONT_NAME,
            fontSize=9.2,
            leading=13.4,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.HexColor("#37465A"),
        ),
        "formula": ParagraphStyle(
            "cn_formula",
            fontName="Helvetica",
            fontSize=9.8,
            leading=12.5,
            alignment=TA_LEFT,
            textColor=colors.HexColor("#122B45"),
            leftIndent=10,
            spaceBefore=2,
            spaceAfter=3,
        ),
    }


def styles_en():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "en_title",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=21,
            leading=26,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#0F1B2A"),
            spaceAfter=8,
        ),
        "subtitle": ParagraphStyle(
            "en_subtitle",
            fontName="Helvetica",
            fontSize=10.5,
            leading=14,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#51606F"),
            spaceAfter=12,
        ),
        "section": ParagraphStyle(
            "en_section",
            fontName="Helvetica-Bold",
            fontSize=14,
            leading=18,
            textColor=colors.HexColor("#103B5C"),
            spaceBefore=6,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "en_body",
            fontName="Times-Roman",
            fontSize=10.2,
            leading=15.2,
            alignment=TA_JUSTIFY,
            firstLineIndent=18,
            textColor=colors.HexColor("#1E2A36"),
            spaceAfter=5,
        ),
        "body_noindent": ParagraphStyle(
            "en_body_noindent",
            fontName="Times-Roman",
            fontSize=10.2,
            leading=15.2,
            alignment=TA_JUSTIFY,
            textColor=colors.HexColor("#1E2A36"),
            spaceAfter=5,
        ),
        "small": ParagraphStyle(
            "en_small",
            fontName="Times-Italic",
            fontSize=9,
            leading=12.5,
            alignment=TA_JUSTIFY,
            textColor=colors.HexColor("#37465A"),
        ),
        "formula": ParagraphStyle(
            "en_formula",
            fontName="Courier",
            fontSize=9.8,
            leading=12.5,
            alignment=TA_LEFT,
            textColor=colors.HexColor("#122B45"),
            leftIndent=10,
            spaceBefore=2,
            spaceAfter=3,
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


def build_cn() -> None:
    s = styles_cn()
    story = []
    story.append(Paragraph("MnasNet 读前预习讲义", s["title"]))
    story.append(
        Paragraph(
            "给第一次系统阅读 CNN、MobileNet 与 NAS 论文的同学<br/>目标：在正式读论文之前，先把 CNN、强化学习搜索与硬件部署三条线连起来",
            s["subtitle"],
        )
    )
    story.append(
        box(
            "如何使用这份讲义：先通读一遍，不必急着背公式。你需要先把三个问题建立起来。第一，卷积网络到底在对什么做运算，为什么它会贵。第二，FLOPs、MACs、参数量、延迟这些词分别在说什么，它们为什么不能互相替代。第三，MnasNet 里的强化学习控制器到底在学什么。带着这三个问题再回到原论文，理解会集中很多。",
            s["small"],
        )
    )
    story.append(Spacer(1, 8))

    story.append(Paragraph("1. 先知道：这篇论文同时站在三个语境里", s["section"]))
    story.append(
        Paragraph(
            "MnasNet 不是一篇单纯讲 CNN 的论文，也不是一篇单纯讲强化学习的论文。它处在三个语境的交叉处。第一条线是视觉模型本身，也就是 CNN 怎样从图像里提取特征。第二条线是自动化结构设计，也就是神经网络架构搜索怎样替代人工反复试错。第三条线是部署平台，也就是当模型真正跑在手机或嵌入式芯片上时，哪些设计会快，哪些设计虽然“数学上便宜”却不一定“工程上高效”。如果你没有先把这三条线分开，读原文时就很容易把很多词混在一起。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这篇论文试图解决的核心问题可以用一句非常朴素的话概括：<b>如果目标平台是手机，那么“好模型”的定义必须包含真实手机上的运行时间，而不能只看论文里常见的抽象指标。</b> 作者观察到，两个看起来计算量接近的网络，真正放到手机 CPU 上跑时，延迟可以差很多。于是 MnasNet 的问题设置不是“怎样找到准确率最高的网络”，而是“怎样在准确率和真实设备延迟之间找到更好的折中”。这就是所谓 platform-aware，也就是“由平台约束共同定义的模型设计”。",
            s["body"],
        )
    )

    story.append(Paragraph("2. 先把几个最容易混淆的词讲清楚", s["section"]))
    story.append(
        Paragraph(
            "第一，<b>张量</b>。张量可以先理解成“带形状的数字块”。一张 RGB 彩色图片可以写成一个三维张量，形状大致是高度 H、宽度 W、通道数 C，也就是 H x W x C。比如 224 x 224 x 3 表示一张高 224、宽 224、有 3 个颜色通道的图片。网络中间层的输出也都是张量，只不过其中的 3 不再表示红绿蓝，而表示若干个被网络学出来的特征通道。你在论文里看到 shape、resolution、feature map，本质上都和张量的尺寸有关。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "第二，<b>通道</b>。在输入图像里，通道是红、绿、蓝；在 CNN 中间层里，通道更像是一组并排摆放的“特征平面”。某些通道可能更关注边缘，某些更关注纹理，某些更关注目标的部件。通道数越多，模型通常表达能力越强，但计算量和内存占用也往往会上升。第三，<b>卷积核</b>。卷积核可以理解成一个会在图像上滑动的小窗口，例如 3 x 3 或 5 x 5。它每停在一个位置，就拿窗口里的局部像素或局部特征与自身参数做一次加权求和，从而得到输出张量上的一个值。卷积核越大，它一次能“看到”的局部范围越大，这和感受野有关，但代价通常也更高。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "第四，<b>参数和激活值不是一回事</b>。参数是训练后存下来的权重，决定了模型“会什么”；激活值是推理时中间层临时算出来的张量，决定了模型“此刻在想什么”。在桌面 GPU 训练语境里，很多初学者更习惯关心参数量，因为它和模型大小有关。但在嵌入式或移动部署中，中间激活值同样重要，因为它们要占用运行时内存。换句话说，参数更像长期仓库里的零件，激活值更像生产线上临时堆放的半成品。二者都可能成为硬件瓶颈。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "为了后面读公式方便，你可以先把论文中最常见的符号记成一句话：H 和 W 表示特征图的高和宽，C_in 与 C_out 分别是输入和输出通道数，K 表示卷积核边长，T 表示作者设定的目标延迟。后面你看到一个算子为什么更慢，往往就是因为这几个量里有一个或几个变大了。",
            s["body"],
        )
    )
    story.append(
        box(
            "术语速记：feature map 可以理解为“中间特征图”；tensor shape 可以理解为“张量形状”；kernel size 是“卷积核大小”；resolution 是“空间分辨率”；channel width 是“通道宽度”。这些词在论文里不是装饰，它们直接决定了算子成本和硬件行为。",
            s["small"],
            bg="#F7F3E8",
            border="#CDBA84",
        )
    )
    story.append(Spacer(1, 6))

    story.append(Paragraph("3. 怎样从数学上理解“卷积为什么贵”", s["section"]))
    story.append(
        Paragraph(
            "标准卷积的计算量常用乘加次数来近似估计。若输入特征图大小为 H x W，输入通道数为 C_in，输出通道数为 C_out，卷积核大小为 K x K，那么一个常见近似式是：",
            s["body"],
        )
    )
    story.append(Paragraph("MACs_standard ~= H * W * K^2 * C_in * C_out", s["formula"]))
    story.append(
        Paragraph(
            "这个式子非常值得反复看，因为它几乎把移动端 CNN 的代价来源都写出来了。第一，H 和 W 大，说明特征图分辨率高，那么同一个卷积核要在更多位置上滑动，计算量就会被放大。第二，K 变大，例如从 3 x 3 变成 5 x 5，单次滑动时要处理的局部区域也更大。第三，输入和输出通道数越多，说明每次卷积都要处理更多特征并生成更多特征，因此代价进一步上升。也正因为如此，网络前几层往往更“烧钱”，因为此时 H、W 还很大。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "移动模型之所以偏爱深度可分离卷积，是因为它把一个标准卷积拆成了两个更便宜的步骤。第一步对每个输入通道分别做空间卷积；第二步用 1 x 1 卷积在通道之间做信息混合。其乘加次数近似为：",
            s["body"],
        )
    )
    story.append(Paragraph("MACs_depthwise-separable ~= H * W * (K^2 * C_in + C_in * C_out)", s["formula"]))
    story.append(
        Paragraph(
            "你不必一次把这个式子算熟，但要抓住直觉：标准卷积里四项几乎是“乘在一起”的，而深度可分离卷积把代价拆成了“两项相加”。这就是为什么 MobileNet 一类网络在移动端很有吸引力。不过 MnasNet 的一个关键提醒是，<b>数学上乘加少，不自动等于真实手机上更快</b>。原因在于硬件执行时间不仅取决于算了多少，还取决于怎样算、怎样读写内存、算子是否被硬件厂商优化过、张量形状是否让缓存和向量化执行变得顺手。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这里顺便解释两个经常被混用的词。<b>MAC</b> 是一次乘加，也就是一次乘法加一次加法；<b>FLOP</b> 是一次浮点运算。在有些语境里，人们把一次 MAC 近似看作 2 次 FLOPs；在另一些论文里，作者又会比较松散地把乘加次数也叫 FLOPs。因此你读表格时，不要机械地纠结单位名称，更要看作者到底在统计什么。MnasNet 的表 1 同时给出 multiply-adds 和真实 latency，正是在提醒读者：算术成本和部署时间是两个相关但不同的维度。",
            s["body"],
        )
    )

    story.append(Paragraph("4. 在硬件语境里，为什么 FLOPs 不等于延迟", s["section"]))
    story.append(
        Paragraph(
            "延迟就是单次推理真正花掉的墙钟时间，也就是用户点一下拍照或分类后，需要等待多久。它和吞吐量不同。吞吐量关心单位时间处理多少样本，而这篇论文更关心移动端单样本、低批量场景下的响应时间。对手机这类设备而言，用户体验往往直接由延迟决定，而不是由训练时常用的大批量吞吐量决定。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "为什么两个 FLOPs 接近的模型，延迟却能差很多？因为真实硬件会暴露出许多“公式外”的因素。第一，<b>内存访问</b>。如果一个网络频繁读写大张量，或者张量形状让缓存命中率很差，那么时间会被内存拖慢。第二，<b>算子实现</b>。某些卷积形式有高度优化的内核，另一些则没有。第三，<b>并行与向量化</b>。同样的运算量，如果一种结构更适合 SIMD、缓存行和流水线，它可能显著更快。第四，<b>网络碎片化程度</b>。图结构越零碎，算子调度和数据搬运越可能吃亏。因此，FLOPs 更像“理论工作量”，延迟更像“真实工期”。MnasNet 的贡献之一，就是坚持用真实手机测量延迟，而不是只用代理指标猜。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "这也是为什么“硬件感知 AI”与“纯算法指标优化”不是一回事。在硬件感知语境里，你不仅关心模型会不会分类，还关心它会不会卡顿、会不会爆内存、会不会耗电过快、会不会落在硬件供应商已经优化好的执行路径之外。你可以把 MnasNet 看成一个很典型的过渡点：它把深度学习从“只在数学世界里找最优”推进到“在真实设备世界里找最优”。",
            s["body"],
        )
    )

    story.append(Paragraph("5. 这篇论文里的强化学习到底在做什么", s["section"]))
    story.append(
        Paragraph(
            "神经网络架构搜索可以先理解成“自动试网络结构”。研究者先定义一个搜索空间，也就是一张很大的菜单，菜单上写着每个网络块能选哪些操作、卷积核大小、是否使用 SE、输出通道宽度、重复次数等等。真正的困难在于，这些离散选择一旦组合起来，候选网络数量会指数级增长，人手工试根本试不过来。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "MnasNet 里的强化学习控制器，可以把它想成一个会不断改进提案质量的“结构提案器”。它每次输出一串离散决策，例如第一个块选什么操作、第二个块选什么卷积核、是否加 SE、重复几层。论文把这串离散选择记为动作序列。动作序列确定之后，就得到一个具体网络 m。接着作者对这个网络做两件事：先快速训练一小段时间，拿到准确率；再把它真正跑在手机上，拿到延迟。最后把这两个量合成为奖励。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "在强化学习语境里，<b>policy</b> 是产生动作的规则，<b>reward</b> 是这条规则得到的反馈，<b>controller</b> 则是学这条规则的网络。这里并没有机器人或游戏环境，环境本身就是“候选架构经过训练和手机测试后的反馈系统”。所以不要把 RL 只想成玩 Atari；在这篇论文里，它只是一个优化离散决策序列的方法。",
            s["body"],
        )
    )
    story.append(Paragraph("J(theta) = E_m [ R(m) ]", s["formula"]))
    story.append(
        Paragraph(
            "这条公式的意思是：控制器参数 theta 会被训练到让“采样出的架构平均奖励尽量高”。这里的平均是因为控制器每次会采样不同架构，作者希望它越来越倾向于采样那些在准确率和延迟之间折中更好的网络。这个目标和普通监督学习不同。普通监督学习是在固定网络结构上学参数；这里则是在学“以后更应该尝试什么结构”。",
            s["body"],
        )
    )

    story.append(Paragraph("6. MnasNet 真正新在哪里", s["section"]))
    story.append(
        Paragraph(
            "第一，作者把真实手机延迟直接放进目标函数，而不是拿 FLOPs 代替。若记 A(m) 为准确率，L(m) 为真实延迟，T 为目标延迟，那么论文使用的奖励思想可以写成：",
            s["body"],
        )
    )
    story.append(Paragraph("R(m) = A(m) * ( L(m) / T )^w", s["formula"]))
    story.append(
        Paragraph(
            "这意味着延迟不再只是实验报告里顺手写上的附加指标，而是会直接反过来塑造搜索方向。若一个模型太慢，奖励会受罚；若它在预算内，搜索器就会更愿意在这个延迟附近争取更高准确率。这就是为什么论文里会区分硬约束和软约束。目标函数一旦变了，搜索出来的模型分布也会跟着变，这一点你在 Figure 3 和 Figure 6 中会看得很明显。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "第二，作者没有像许多早期 NAS 一样只搜索一个可重复的 cell，然后把它在全网堆很多次。MnasNet 把网络分成多个块，每个块分别决定操作类型、卷积核大小、是否使用 squeeze-and-excitation、是否跳连、输出通道数和重复次数。这种设计叫作 factorized hierarchical search space。它背后的物理直觉很强：网络前段面对大分辨率输入，对延迟更敏感；网络后段更接近语义抽象，适合的结构不一定一样。因此“层间多样性”在移动端是有价值的。",
            s["body"],
        )
    )
    story.append(Paragraph("7. 再补五个你读正文时会反复遇到的词", s["section"]))
    story.append(
        Paragraph(
            "第一，<b>SE</b>，也就是 squeeze-and-excitation。你可以先把它理解成“给通道重新打分”的小模块。它先把一个通道的整体响应压缩成少量统计量，再学出每个通道的重要性权重，最后把这些权重乘回原特征图。作用是让网络更有能力强调重要通道、压低不重要通道，但它会带来一些额外开销，所以在移动模型里它是否值得加入，本身就是一个需要权衡的设计点。第二，<b>skip connection</b>，也就是跳连。它允许输入沿着捷径直接加到后面的输出上，作用通常是让信息和梯度更容易通过网络，也能减少某些块必须“从零重学”的负担。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "第三，<b>cell 与 block</b>。很多 NAS 论文喜欢先搜索一个 cell，再把它重复堆满全网；MnasNet 更强调按 block 分阶段决定结构。你可以粗略地把 cell 理解成“较小的可重复结构单元”，把 block 理解成“在某一网络阶段重复若干次的结构块”。第四，<b>proxy metric</b>，也就是代理指标。FLOPs、参数量、MACs 都可以是 proxy，因为它们不是用户真正感受到的东西，只是在一定程度上帮助我们猜测真实部署效果。第五，<b>batch size 1</b>。论文在手机上测延迟时强调单样本推理，是因为移动应用往往是一张图一张图地实时处理，用户关心的是这一次响应快不快，而不是服务器那种高吞吐批处理场景。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "如果你第一次读这篇论文，我建议顺序不要从头到尾逐句啃，而是先读 Abstract，再看 Figure 1 和 Figure 2，接着跳到 Problem Formulation 看奖励函数，再看 Figure 4 的搜索空间，最后回来看 Table 1、Figure 6 和 Figure 7。这个顺序能先把“问题定义”和“结构选择”抓住，再去理解实验数字。",
            s["body"],
        )
    )
    story.append(
        box(
            "如果你只记住一句话，请记住：MnasNet 最重要的词不是搜索，而是 platform-aware。搜索只是方法，平台约束才是这篇论文在 Embedded AI 语境里的真正主张。",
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

    make_doc(CN_OUT).build(story)


def build_en() -> None:
    s = styles_en()
    story = []
    story.append(Paragraph("MnasNet Pre-reading Handout", s["title"]))
    story.append(
        Paragraph(
            "For readers who are new to CNNs, mobile inference, and neural architecture search<br/>Goal: build enough intuition, mathematical structure, and engineering context before opening the paper",
            s["subtitle"],
        )
    )
    story.append(
        box(
            "How to use this handout: read it once for structure, not memorization. Three ideas matter most. First, why convolutional networks are expensive. Second, why FLOPs are not the same thing as real latency on a phone. Third, what MnasNet actually searches over, and what it keeps fixed. If these three ideas are clear, the paper becomes much easier to parse.",
            s["small"],
        )
    )
    story.append(Spacer(1, 8))

    story.append(Paragraph("1. What problem is this paper really solving?", s["section"]))
    story.append(
        Paragraph(
            "If a neural network is a factory, training is the phase where the factory keeps redesigning its workflow, while inference is the phase where the product actually goes onto the production line. On a phone or an embedded device, the question is not only whether a model is accurate, but whether it can run inside a tight budget of time, memory, power, and software support. MnasNet starts from a practical observation: two models with similar headline computation can behave very differently on the same mobile device. Therefore, optimizing an abstract paper metric is not enough.",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "The most important engineering claim in the paper is this: <b>FLOPs measure how much arithmetic is performed, but latency measures how long the user actually waits.</b> These are not identical. Real latency depends on parallelism, memory movement, cache behavior, operator implementation, tensor shapes, and whether the hardware vendor has optimized kernels for that operator. A useful analogy is moving boxes in a warehouse. The total weight may be the same, but the actual time depends on whether the boxes are bulky, fragmented, easy to stack, or poorly matched to the available tools.",
            s["body"],
        )
    )

    story.append(Paragraph("2. The minimum CNN background you need", s["section"]))
    story.append(
        Paragraph(
            "A convolution layer learns local spatial patterns. If the input feature map has height H, width W, input channels C_in, output channels C_out, and kernel size K x K, then a standard convolution has roughly the following multiply-accumulate count:",
            s["body"],
        )
    )
    story.append(Paragraph("MACs_standard ~= H * W * K^2 * C_in * C_out", s["formula"]))
    story.append(
        Paragraph(
            "This equation is worth pausing on. It shows that cost scales with spatial resolution, kernel size, and channel dimensions. Early layers are often particularly expensive because H and W are still large. This is one reason the paper argues against repeating a single cell everywhere. Different stages of the network live in different computational regimes, so a good architecture for an early block may be a poor one for a late block.",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Mobile models often rely on depthwise separable convolution because it factorizes a standard convolution into two cheaper steps. First, a depthwise convolution applies a spatial filter per input channel. Second, a 1 x 1 pointwise convolution mixes information across channels. The approximate cost becomes:",
            s["body"],
        )
    )
    story.append(Paragraph("MACs_dw-sep ~= H * W * (K^2 * C_in + C_in * C_out)", s["formula"]))
    story.append(
        Paragraph(
            "Mathematically, this can be much cheaper than standard convolution. But notice the subtle point: mathematically cheaper does not automatically mean physically faster on every device. Whether an operator is actually efficient depends on implementation quality and hardware friendliness. This gap between arithmetic cost and real execution time sits at the heart of MnasNet.",
            s["body"],
        )
    )
    story.append(
        box(
            "You will see MBConv blocks throughout the paper because MnasNet inherits much of its mobile design vocabulary from MobileNetV2. An MBConv block can be read as: expand channels, apply an efficient depthwise spatial transform, then project back to a smaller channel dimension. It is a compact way to gain expressivity without paying the full price of a dense convolution everywhere.",
            s["small"],
            bg="#F7F3E8",
            border="#CDBA84",
        )
    )
    story.append(Spacer(1, 6))

    story.append(Paragraph("3. What NAS is doing here, and why reinforcement learning appears", s["section"]))
    story.append(
        Paragraph(
            "Neural Architecture Search is simply automated model design over a predefined search space. Think of the search space as a menu. For each block, one may choose a convolution type, a kernel size, whether to include squeeze-and-excitation, whether to use a skip connection, how many filters to output, and how many times to repeat the block. The challenge is combinatorial explosion: once many such choices are combined across many blocks, manual exploration becomes unrealistic.",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "MnasNet uses a reinforcement learning controller to propose architectures. For a newcomer, it helps to interpret the controller as a structured proposal mechanism rather than as mysterious intelligence. It samples an architecture, the architecture is trained briefly to estimate accuracy, then it is executed on a real phone to measure latency, and both signals are folded into a reward. The controller then updates itself to increase the expected reward:",
            s["body"],
        )
    )
    story.append(Paragraph("J(theta) = E_m [ R(m) ]", s["formula"]))
    story.append(
        Paragraph(
            "Here theta denotes controller parameters, m is a sampled architecture, and R(m) is the score assigned to that architecture. In plain language, the controller gradually learns which kinds of design decisions are worth proposing more often. You do not need to master PPO to read the paper, but you should understand that the search procedure is training a policy over architectures, not directly training the final production model from scratch.",
            s["body"],
        )
    )

    story.append(Paragraph("4. Where the real novelty lies: multi-objective optimization and layer diversity", s["section"]))
    story.append(
        Paragraph(
            "If we optimize only for accuracy, the search will naturally drift toward larger and slower models. MnasNet instead formulates the problem as multi-objective optimization. Let A(m) denote accuracy, L(m) the measured latency, and T a target latency budget. The paper uses the following reward idea:",
            s["body"],
        )
    )
    story.append(Paragraph("R(m) = A(m) * ( L(m) / T )^w", s["formula"]))
    story.append(
        Paragraph(
            "The exponent w changes depending on whether the model satisfies the latency budget. Intuitively, models that violate the budget are penalized more strongly, while models within budget compete more on accuracy. This is how the paper interpolates between hard and soft latency constraints. The design is mathematically simple but conceptually important: the reward couples accuracy and latency so that the search process learns the trade-off instead of treating speed as an afterthought.",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "The second major idea is the factorized hierarchical search space. Many earlier NAS methods search for a single cell and then repeat that cell across the whole network. That reduces search complexity, but it also assumes that all stages should share the same structural motif. MnasNet relaxes that assumption. It partitions the network into blocks and allows each block to choose its own operator type, kernel size, SE usage, skip behavior, output width, and repetition count. This matters because early blocks process large feature maps and influence latency much more strongly than late blocks. The paper later shows through ablation that such layer diversity improves the accuracy-latency trade-off.",
            s["body"],
        )
    )

    story.append(PageBreak())

    story.append(Paragraph("5. Why this paper matters beyond one benchmark result", s["section"]))
    story.append(
        Paragraph(
            "MnasNet became influential not merely because it improved ImageNet numbers, but because it reframed what it means to design an efficient model for deployment. The key lesson is that <b>efficient model design must be defined jointly by the network and the target platform.</b> In other words, model architecture and hardware context should not be separated. This is one of the core themes of embedded AI and hardware-aware machine learning.",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "From an engineering perspective, the paper also teaches a broader methodological lesson: do not collapse a complex system into a single proxy unless you know the distortion you are introducing. FLOPs, parameter count, and MACs are useful summaries, but they are only proxies. Real deployment performance depends on microarchitecture, memory traffic, thread scheduling, operator kernels, tensor dimensions, and software frameworks. So when the authors insist on measuring latency on an actual phone, that is not a minor implementation detail. It is a correction to the problem definition.",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "The paper does have limitations. The search cost is still nontrivial. The target platform is a mobile phone rather than the much harsher microcontroller regime. And its reinforcement-learning search pipeline was later challenged by cheaper differentiable NAS methods. Yet precisely because the paper is focused, concrete, and experimentally well motivated, it remains an excellent entry point for understanding hardware-aware neural architecture design.",
            s["body"],
        )
    )

    story.append(Paragraph("6. Three questions to carry into the paper", s["section"]))
    story.append(
        Paragraph(
            "First, why do the authors insist on real device latency instead of FLOPs? As you read the tables, look for models that have similar arithmetic cost but very different measured latency. Second, what expressive power is gained by the factorized hierarchical search space compared with repeating one cell everywhere? When you study Figure 4 and Figure 7, ask why front-end and back-end network stages should differ. Third, how does reward design shape the distribution of searched models? Figures 3 and 6 are especially useful here because they show how hard and soft latency constraints produce different search behaviors.",
            s["body"],
        )
    )
    story.append(
        box(
            "If you remember only one sentence, let it be this: the most important word in MnasNet is not search, but platform-aware. Search is the method. Platform-aware is the actual scientific claim.",
            s["small"],
            bg="#EAF7EE",
            border="#8EBB9A",
        )
    )
    story.append(Spacer(1, 10))
    story.append(
        Paragraph(
            "A practical reading order is: Abstract -> Figure 1 and Figure 2 -> Section 3 Problem Formulation -> Figure 4 -> Table 1 -> Figure 6 -> Figure 7. This preserves the narrative spine before you dive into details.",
            s["body_noindent"],
        )
    )
    story.append(
        Paragraph(
            "Companion paper: Mingxing Tan et al., MnasNet: Platform-Aware Neural Architecture Search for Mobile, arXiv:1807.11626.",
            s["small"],
        )
    )

    make_doc(EN_OUT).build(story)


if __name__ == "__main__":
    register_fonts()
    build_cn()
    build_en()
    print(f"Wrote {CN_OUT}")
    print(f"Wrote {EN_OUT}")
