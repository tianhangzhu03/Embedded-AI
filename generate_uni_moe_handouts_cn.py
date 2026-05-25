from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle


ROOT = Path("/Users/benjaminzth/Desktop/Courses/Embedded-AI")
OUT_DIR = ROOT / "Dynamic Architecture"
PREREAD_OUT = OUT_DIR / "Uni_MoE_Pre-reading_CN.pdf"
EXP_OUT = OUT_DIR / "Uni_MoE_Experiments_Guide_CN.pdf"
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


def build_prereading() -> list:
    s = styles()
    pre_section = ParagraphStyle("pre_section", parent=s["section"], spaceBefore=3, spaceAfter=3.5, leading=16.2)
    pre_body = ParagraphStyle("pre_body", parent=s["body"], leading=14.0, spaceAfter=4.0)
    pre_small = ParagraphStyle("pre_small", parent=s["small"], leading=11.7)
    story = [
        Paragraph("Uni-MoE: Scaling Unified Multimodal LLMs With Mixture of Experts 读前预备讲义", s["title"]),
        Paragraph(
            "围绕 Li et al. 2025 这篇 Uni-MoE 论文的读前铺垫<br/>目标：先把统一多模态模型、MoE、connectors 与 progressive training 接成一条清晰的理解链",
            s["subtitle"],
        ),
        box(
            "这篇论文想解决的问题不是单纯把一个图像-文本模型做成 MoE，而是尝试构造一个真正统一的多模态大模型，让图像、视频、音频、语音和文本都能进入同一套语言模型框架里，再用稀疏专家结构把计算成本压下来。作者强调的重点有两个：一是 `unified`，也就是不同模态最后都要进入统一的语言空间；二是 `scaling with MoE`，也就是随着模态和数据类型增多，模型不能只靠密集参数硬撑。",
            pre_small,
        ),
        Spacer(1, 6),
        Paragraph("1. 先把任务边界说清楚：Uni-MoE 不是普通视觉语言模型", pre_section),
        Paragraph(
            "很多早期 MLLM 其实主要处理的是 `image + text`，最多再扩到简单视频问答。但 Uni-MoE 想做的是更完整的统一框架：图像、视频、音频、语音、文本都能进入模型。这个目标一旦扩大，难点立刻变了。问题不再只是“视觉信息怎么接到 LLM 上”，而是“这么多模态如何被统一表示、统一训练，并且在推理时不把成本推得过高”。所以论文一开始就把自己放在 `unified multimodal LLM + efficient scaling` 这个位置上。",
            pre_body,
        ),
        Paragraph(
            "这也是为什么它要引入 MoE。对于单模态模型，增大 dense LLM 参数已经很贵；对统一多模态模型来说，输入更杂、任务更多、训练数据更混合，如果仍然让所有 token 每次都走完整个模型，训练和推理成本会更难承受。MoE 在这里扮演的角色，不只是“让模型更大”，而是让不同模态、不同任务的 token 有机会激活不同专家，从而在保留总容量的同时减少每次真正需要跑的参数量。",
            pre_body,
        ),
        Paragraph("2. Uni-MoE 的整体结构：先各自编码，再统一进语言空间", pre_section),
        Paragraph(
            "Uni-MoE 的结构可以粗分成三层。第一层是 `modality-specific encoders`，也就是不同模态各自用最合适的基础编码器：图像用 CLIP，视频用多帧图像特征池化，音频用 BEATs，语音用 Whisper，文本则直接用 LLM 的词嵌入。第二层是 `connectors`，把这些不同编码器的输出映射到 LLM 能理解的统一表示空间。第三层才是带 MoE 的语言模型本体。",
            pre_body,
        ),
        Paragraph(
            "这里的 connectors 很关键。作者不是把不同模态直接硬拼到一起，而是先把它们都翻译成“语言模型读得懂的软 token”。图像和视频主要通过 MLP 投影进入语言空间；音频和语音则更复杂，因为它们序列长、信息密度高，所以作者引入了 Audio-QFormer 和 Speech-QFormer，用固定长度的可学习 query 去从 BEATs 和 Whisper 的输出里蒸馏出比较紧凑的表示，再投影到 LLM 的隐藏维度里。这一步可以理解成：`先把不同模态压缩成 LLM 可消费的统一 token 形式。`",
            pre_body,
        ),
        compact_table(
            [
                ["组件", "在 Uni-MoE 里负责什么", "直观理解"],
                ["CLIP / video frame pooling", "提取图像和视频视觉特征", "先把视觉内容变成视觉 token"],
                ["BEATs / Whisper", "提取音频和语音特征", "先把声音内容变成高层声学表示"],
                ["Q-Former / projection", "把多模态特征压到语言空间", "把不同模态都翻译成 LLM 能读的软 token"],
                ["LLM + MoE blocks", "统一做理解、推理与生成", "真正跨模态融合和回答问题的主体"],
            ],
            widths=[1.45 * inch, 2.05 * inch, 2.6 * inch],
        ),
        Spacer(1, 5),
        Paragraph("3. MoE 在这里和普通 MoE 有什么不同", pre_section),
        Paragraph(
            "Uni-MoE 里的 MoE 仍然沿用一个熟悉思路：在 LLM 内部的 block 里，把 FFN 位置改造成 sparse experts。这样不同 token 可以被 router 分配给不同专家。和前一篇 expert choice 不同的是，这篇论文的重点不在于发明新的 router，而在于把 MoE 放进一个统一多模态 LLM 后，专家到底会不会学出跨模态分工，以及怎样训练它们才能真的协作起来。",
            pre_body,
        ),
        Paragraph(
            "所以你读这篇时，不要只盯着“MoE 有几个 experts”。更重要的是问：`这些 experts 最初有没有被赋予不同经验？` 如果所有专家一开始参数都一样，又马上扔进混合多模态数据里训练，专家很可能很难快速形成清晰分工。作者后面提出三阶段训练，正是在试图解决这个问题。",
            pre_body,
        ),
        Paragraph("4. 三阶段 progressive training 是这篇论文的方法核心", pre_section),
        Paragraph(
            "作者自己最强调的是 progressive training。第一阶段叫 `cross-modality alignment`。这一步先不碰整个 Uni-MoE，而是分别训练各模态 connector，让图像、视频、音频、语音都能顺利投影到统一的语言空间。目标很朴素：不同模态先学会“说同一种内部语言”。",
            pre_body,
        ),
        Paragraph(
            "第二阶段叫 `training modality-specific experts`。这一步开始训练单模态或偏单模态专家，让某些专家先在特定模态数据上获得更强偏好和能力。作者认为，这样做比让所有专家从同样初始化直接进入混合训练更好，因为专家先有一点“各自擅长什么”的基础，后面协作才会更稳。",
            pre_body,
        ),
        Paragraph(
            "第三阶段才是 `tuning Uni-MoE`。这时把前面训练过的 experts 整合进整个 MoE-LLM，用混合多模态 instruction data 做联合调优。这里作者又用了 LoRA，只对注意力和专家相关部分做轻量更新，而不是把整个大模型都重新全量训练。这样能显著降低训练成本，也让多专家协作更容易稳定下来。",
            pre_body,
        ),
        compact_table(
            [
                ["阶段", "训练对象", "核心目的"],
                ["Stage 1", "各模态 connector", "把不同模态先对齐到统一语言空间"],
                ["Stage 2", "modality-specific experts", "先让不同专家形成各自模态偏好和专长"],
                ["Stage 3", "整个 Uni-MoE + LoRA", "在混合多模态指令数据上做统一协作与泛化"],
            ],
            widths=[1.05 * inch, 2.2 * inch, 2.8 * inch],
        ),
        Spacer(1, 5),
        Paragraph("5. 这篇论文最值得带着的问题去读", pre_section),
        Paragraph(
            "如果你准备开始精读，最值得一直带着的不是“它比谁高了几分”，而是三个更结构性的问题。第一，统一多模态模型里，为什么仅仅把更多模态接进来并不够，必须先做 alignment。第二，为什么作者认为专家最好先做 `modality-specific pretraining`，而不是所有专家一起从同一起点训练。第三，当输入变成视频、长语音和混合模态时，MoE 的好处到底体现为“更高精度”，还是体现为“更稳的泛化与更少的 performance bias”。后面的实验基本都在围绕这三点展开。",
            pre_body,
        ),
        box(
            "一句话抓住 Uni-MoE：它不是把“多模态输入 + 一个大 LLM + 若干专家”机械拼在一起，而是先把不同模态翻译到统一语言空间，再让预先带有模态偏好的专家进入一个稀疏协作框架，最后用混合 instruction data 把它们调成一个真正可用的 unified MLLM。",
            pre_small,
        ),
    ]
    return story


def build_experiments() -> list:
    s = styles()
    story = [
        Paragraph("Uni-MoE: Scaling Unified Multimodal LLMs With Mixture of Experts 实验讲义", s["title"]),
        Paragraph(
            "围绕 Uni-MoE 论文实验部分的整体结构、图表作用与论证逻辑<br/>目标：弄清楚作者到底怎样证明统一多模态 + MoE + progressive training 能带来更稳的跨模态性能",
            s["subtitle"],
        ),
        box(
            "这篇论文的实验不是单看某个基准分数，而是分成三层。第一层是总体效果：在语音-图像、音频-文本、图像-文本、视频问答等多类任务上，Uni-MoE 能否整体优于 dense 多模态模型。第二层是机制分析：专家是否真的学出跨模态分工，训练是否更稳。第三层是消融：多专家数目、Top-k、MoE 层放在哪、三阶段训练是否真的必要、auxiliary balancing loss 到底有没有帮助。",
            s["small"],
        ),
        Spacer(1, 8),
        Paragraph("1. 实验对象与搭建：作者为什么要准备这么多任务和数据", s["section"]),
        Paragraph(
            "Uni-MoE 的实验设置本身就带着方法假设。作者不是只在一个图像问答基准上比较模型，而是有意识地准备了短语音、长语音、音频问答、音频 caption、图像文本理解、视频问答等多种任务。原因很直接：如果一个 unified MLLM 只在单一模态上表现好，那它并不能证明“统一框架”真的成立；只有当它在多种模态组合上都比较稳，论文的主张才站得住。",
            s["body"],
        ),
        Paragraph(
            "Table I 和 Table II 在实验区里扮演的是“坐标系”角色。Table I 交代 Uni-MoE 的总体结构，并和 MoE-LLaVA 这类视觉语言 MoE 做架构对照，说明 Uni-MoE 真正扩展到的是更多模态。Table II 则列出所有训练任务，尤其区分了 `single-modality expert tasks` 和 `MoE tasks`。这不是普通实验配表，而是在提前告诉你：作者后面的对比不仅在比模型大小或数据多少，更在比训练组织方式。",
            s["body"],
        ),
        compact_table(
            [
                ["实验层次", "代表图表", "它要回答的问题"],
                ["总体效果", "Tables III-VI", "Uni-MoE 在多类模态任务上是否整体更强"],
                ["训练稳定性", "Fig. 3", "三阶段训练和多专家设置是否让损失更稳、更易收敛"],
                ["专家分工", "Fig. 4", "不同专家是否真的学出模态偏好"],
                ["机制消融", "Tables VII-IX", "性能来自什么，不来自什么"],
            ],
            widths=[1.25 * inch, 1.65 * inch, 3.1 * inch],
        ),
        Spacer(1, 6),
        Paragraph("2. Fig. 2 和 Fig. 3 的作用：先证明训练路线本身是合理的", s["section"]),
        Paragraph(
            "虽然 Fig. 2 放在方法部分，但它对理解实验很重要。它把三阶段训练画成了一个流程图：先做模态到语言的对齐，再训练模态特定专家，最后做统一 MoE 调优。实验区后面的很多结果，其实都在回到这个图上问一句：这三步是不是都必要。",
            s["body"],
        ),
        Paragraph(
            "Fig. 3 则是第一个直接回答这个问题的证据。它比较不同 MoE 配置的 loss 曲线，尤其比较有无单模态专家预训练、有无 auxiliary balancing loss、专家数不同的情况。作者想证明两点。第一，Stage 2 训练过的 experts 在后续混合模态训练里收敛更快、更稳。第二，面对视频、音频、图像、文本混合输入时，更多 experts 的配置能让训练波动更小。也就是说，progressive training 不是为了写得漂亮，而是为了让专家协作真正稳定下来。",
            s["body"],
        ),
        Paragraph("3. Tables III-VI：总体效果不是一个分数，而是四类模态能力", s["section"]),
        Paragraph(
            "Tables III-VI 才是论文最核心的结果区。Table III 看 `speech-image` 和 `long speech`，包括作者新加的 English High School Listening Test。这张表很重要，因为它不只是普通语音识别，而是更接近“长语音理解 + 跨模态推理”的场景。作者强调，Uni-MoE 在这类复杂长语音任务上比 dense 变体更稳，也比很多基线更强。对这篇论文来说，这一部分其实最能体现 unified MLLM 的价值，因为长语音最容易暴露多模态模型的偏科。",
            s["body"],
        ),
        Paragraph(
            "Table IV 看 `audio-text`，包括 audio captioning 和音频问答。这里作者报告 Uni-MoE 在 ClothoV1 和 ClothoAQA 上明显超过基线，说明 MoE 不只是对视觉任务有利，它对音频文本协同理解也有帮助。Table V 看 `image-text`，Uni-MoE 的最好结果整体优于基线和对应的 dense fine-tuning 版本，但作者也诚实指出：如果把太多长语音数据和多模态数据混在一起，图像理解会出现轻微下降。这一点很有价值，因为它说明 unified 模型不是无代价地“所有模态一起更好”，而是真正在做资源和专家分工的权衡。",
            s["body"],
        ),
        Paragraph(
            "Table VI 看 `video QA`。尽管 Uni-MoE 的视频表示只是简单地对八帧视觉特征做平均池化，没有使用特别复杂的视频时序建模，但它在 ActivityNet-QA 上仍能超过一些强视频基线。作者据此想说明：如果多专家里有的更擅长视觉，有的更擅长音频或语音，那么视频理解这种天然混合模态任务会从跨模态协作里受益。",
            s["body"],
        ),
        compact_table(
            [
                ["图表", "评测哪类能力", "论文想证明什么"],
                ["Table III", "短语音-图像与长语音理解", "Uni-MoE 在复杂长语音场景下更稳、更强"],
                ["Table IV", "音频文本理解", "MoE 对音频 caption 和 QA 也有效，不只对视觉有效"],
                ["Table V", "图像文本理解", "统一多模态不会必然毁掉图像能力，但存在跨模态权衡"],
                ["Table VI", "视频问答", "跨模态专家协作能补强视频理解"],
            ],
            widths=[1.1 * inch, 1.8 * inch, 3.1 * inch],
        ),
        Spacer(1, 6),
        Paragraph("4. Fig. 4：作者怎样证明专家真的学出了分工", s["section"]),
        Paragraph(
            "如果 Uni-MoE 只是一个带 MoE 名字的多模态模型，那么专家最好真的有分工。Fig. 4 就是在验证这个点。作者可视化了不同跨模态输入下的 expert loading 和 modality preference，观察哪些专家更常处理图像、哪些更常处理音频、哪些在更深层开始接手更多 token。图里最重要的不是某一条曲线，而是整体趋势：专家 2 和 4 在音频文本与图像文本任务里承担更多职责，而其他专家在更深层逐步参与，说明专家没有完全平均，也没有完全塌缩成同一个角色。",
            s["body"],
        ),
        Paragraph(
            "这张图在论证上的价值很大，因为它把“progressive training 让专家带着不同模态偏好进入联合训练”这个主张，从抽象叙事变成了可观察现象。换句话说，Fig. 4 是论文里最接近机制解释的一张图。",
            s["body"],
        ),
        Paragraph("5. Tables VII-IX：真正的核心在消融", s["section"]),
        Paragraph(
            "Table VII 主要看架构层面的消融。作者在这里问了几个很直接的问题：Top-k 设成 1 还是 2 更好？experts 数增多后是否真的有帮助？MoE 层放在模型前半、后半、间隔放置、还是全部替换更好？结果显示，Top-k 从 1 提到 2 会明显更好，说明专家协作本身有价值；把专家数扩到 4 个通常比 dense 更好；而 `Interval` 式交替放置 MoE 和 dense 层，是他们测试中最稳妥的架构。这个表的作用是告诉读者：Uni-MoE 的效果不是随便堆几个 experts 就能得到，架构放置本身非常关键。",
            s["body"],
        ),
        Paragraph(
            "Table VIII 看训练策略与 auxiliary balancing loss。这里作者真正想捍卫的是三阶段训练。结果显示，先做单模态专家训练，再做统一调优，明显比让所有专家从相同初始化直接进入混合训练更稳。与此同时，auxiliary balancing loss 并不是在所有设置里都决定性有效。作者的观察是：当 experts 还是比较少时，这个 loss 未必是主要收益来源；但当 experts 扩到 8 个、路由搜索空间更大后，balancing loss 对协作会更有帮助。",
            s["body"],
        ),
        Paragraph(
            "Table IX 则把比较拉到更大的 dense visual-language models 上。这里作者一方面承认，像 LLaVA-v1.5-13B 和 LLaMA-VID-13B 这种更大的视觉语言模型，在某些 image-text 任务上仍然能更强；另一方面又指出，Uni-MoE 在相近规模下对统一多模态能力更均衡，而且加更多 image-text 数据还能反过来帮助视频理解。这张表的意义不是证明 Uni-MoE 全面碾压所有大模型，而是说明 unified multimodal MoE 的增长路径和传统纯视觉语言大模型不完全一样。",
            s["body"],
        ),
        Paragraph("6. 怎样用一句话收住整篇实验", s["section"]),
        Paragraph(
            "整篇实验的逻辑可以压缩成一句话：作者先用 Tables III-VI 证明 Uni-MoE 在语音、音频、图像、视频这些不同模态任务上整体更稳，再用 Fig. 4 证明专家确实学出了模态分工，最后用 Tables VII-VIII-IX 说明这种优势不是偶然得分，而是来自三阶段训练、合理的 MoE 架构放置、适度的专家协作以及在更大专家空间下更有效的路由约束。也就是说，这篇论文真正想证明的不是“MoE 放进多模态模型就会更强”，而是“如果统一表示、专家初始化和联合训练顺序都设计对了，MoE 才能在统一多模态模型里真正发挥作用”。",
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
