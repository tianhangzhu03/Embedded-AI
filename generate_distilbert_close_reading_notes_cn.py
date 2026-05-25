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
OUT_PATH = OUT_DIR / "DistilBERT_Close_Reading_Notes_CN.pdf"
CN_FONT_NAME = "ArialUnicodeEmbedded"
CN_FONT_PATH = "/Library/Fonts/Arial Unicode.ttf"
FORMULA_DIR = ROOT / "tmp" / "distilbert_close_formulas"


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
            fontSize=18.6,
            leading=22.0,
            alignment=TA_CENTER,
            wordWrap="CJK",
            textColor=colors.black,
            spaceAfter=4,
        ),
        "subtitle": ParagraphStyle(
            "subtitle",
            fontName=CN_FONT_NAME,
            fontSize=9.1,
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
            fontSize=9.0,
            leading=12.6,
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
            fontSize=9.0,
            leading=12.6,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.black,
            spaceAfter=4,
        ),
        "small": ParagraphStyle(
            "small",
            fontName=CN_FONT_NAME,
            fontSize=8.35,
            leading=10.8,
            alignment=TA_LEFT,
            wordWrap="CJK",
            splitLongWords=False,
            textColor=colors.black,
        ),
        "table_head": ParagraphStyle(
            "table_head",
            fontName=CN_FONT_NAME,
            fontSize=8.0,
            leading=9.9,
            alignment=TA_LEFT,
            wordWrap="CJK",
            textColor=colors.black,
        ),
        "table_cell": ParagraphStyle(
            "table_cell",
            fontName=CN_FONT_NAME,
            fontSize=7.95,
            leading=9.9,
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


def formula_block(tex: str, max_width: float = 5.75 * inch, max_height: float = 0.30 * inch, font_size: int = 15, fig_height: float = 0.44):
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
        Paragraph("DistilBERT 精读中文笔记讲义", s["title"]),
        Paragraph(
            "基于《DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter》精读阶段连续提问重组而成。<br/>目标不是把问答原样拼接，而是把 BERT 基础、蒸馏机制、实验术语与 related work 串成一条可复习的理解链。",
            s["subtitle"],
        ),
        callout(
            "这篇论文最需要抓住的，不是某个表格分数，而是三条主线：第一，BERT 到底在学什么，它为什么代表“通用语言理解”；第二，蒸馏不是让线上继续跑 teacher，而是把 teacher 的判断结构压进一个更小的 student；第三，DistilBERT 和很多旧工作不同，它想做的不是某个任务专用小模型，而是一个仍然能迁移到多任务的轻量语言底座。",
            s["small"],
        ),
        Spacer(1, 6),
    ]

    story.append(Paragraph("1. 先把 BERT 本体看懂：它不是续写器，而是一个语言理解前端", s["section"]))
    story.append(
        Paragraph(
            "BERT 是一个 `encoder-only Transformer`。更直白地说，它的工作不是像 GPT 那样一边看前文一边往后生成，而是把整句话读进来后，为每个 token 生成一个“理解了上下文”的表示。文本先被切成 token，再映射成 embedding，并加上位置信息；随后每一层 encoder 用 `self-attention` 从整句话里动态找线索，再用 `FFN` 对每个位置做进一步加工。最终得到的不是静态词向量，而是 `上下文化表示`：同一个词在不同句子里会得到不同向量。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "如果把它放进机器人语境里，你可以把 BERT 看成一个本地语言理解前端，而不是对话续写引擎。比如服务机器人听到“把左边桌上的蓝色药盒拿给我”，模型要做的不是继续编一句话，而是把 `左边`、`桌上`、`蓝色`、`药盒` 这些词之间的关系编码清楚。`self-attention` 的作用就像让每个词在整句范围内去查找自己最需要的线索；`FFN` 则像在每个位置上再做一次局部加工，把刚刚吸收到的上下文压进这个位置的内部表示。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "BERT 的预训练核心是 `Masked Language Modeling`。它会随机遮住一部分 token，让模型根据左右文一起把它们猜回来。也正因为是“补空”而不是“续写”，BERT 在预测某个位置时可以同时看左边和右边，所以它是 `双向` 的；GPT 做的是 next-token prediction，只能看左边，因此更像单向生成。所谓 `通用语言理解能力`，就是模型学到的不是某一个任务的小技巧，而是一套能迁移到分类、匹配、推理、问答等多任务上的基础表示能力。论文后面用 GLUE，就是在检验这套能力有没有保住。",
            s["body"],
        )
    )
    story.append(
        compact_table(
            [
                ["术语", "最直观的理解"],
                ["token", "模型处理文本的基本单位，不一定等于完整单词。"],
                ["embedding", "token 对应的数字向量，是模型真正接收的输入。"],
                ["self-attention", "每个词在整句话里动态找对自己最有用的线索。"],
                ["FFN", "每个位置各自再做一次非线性加工，把上下文吸收进去。"],
                ["通用语言理解能力", "不是只会一题，而是学到能迁移到很多任务的底层表示。"],
            ],
            widths=[1.45 * inch, 4.65 * inch],
        )
    )
    story.append(Spacer(1, 6))

    story.append(Paragraph("2. 蒸馏到底在学什么：复杂的是训练信号，不是部署结构", s["section"]))
    story.append(
        Paragraph(
            "蒸馏最容易让人误解的一点，是看到 teacher 给出的软标签更复杂，就以为部署也更复杂。其实要把 `训练时学什么` 和 `上线时跑什么` 分开。teacher 是一个更大、更贵、通常运行在服务器上的模型；student 是一个更小、更适合本地部署的模型。蒸馏做的事，是让 student 在训练阶段不仅看硬标签，还看 teacher 输出的完整分布和部分中间表示。比如一句话如果被 teacher 判断为 `positive=0.92, neutral=0.07, negative=0.01`，那 student 学到的就不只是“答案是 positive”，还学到 neutral 比 negative 更接近正确答案。这种更细的监督，对容量更小的模型尤其有价值。",
            s["body"],
        )
    )
    story.append(Paragraph("温度 softmax 的作用，是把 teacher 的分布适度拉平，让次优选项的信息更容易被 student 看见：", s["body_noindent"]))
    story.append(formula_block(r"$p_i(T)=\frac{\exp(z_i/T)}{\sum_j \exp(z_j/T)}$", max_width=2.5 * inch, max_height=0.28 * inch, font_size=18, fig_height=0.42))
    story.append(
        Paragraph(
            "这里 `T` 越大，分布越平滑；如果 teacher 太自信，输出几乎退化成 one-hot，那 student 其实学不到多少“判断结构”。蒸馏损失本质上是在逼近 teacher 的软分布，而 DistilBERT 还把原始 MLM 目标和隐藏状态方向对齐一起用上了，所以它不是只学最后答案，而是同时学输出分布、语言建模任务本身以及内部表示空间。",
            s["body"],
        )
    )
    story.append(formula_block(r"$L=\lambda_{\mathrm{ce}}L_{\mathrm{ce}}+\lambda_{\mathrm{mlm}}L_{\mathrm{mlm}}+\lambda_{\mathrm{cos}}L_{\mathrm{cos}}$", max_width=5.35 * inch, max_height=0.26 * inch, font_size=16, fig_height=0.40))
    story.append(
        Paragraph(
            "部署时并不会继续带着 teacher 一起跑。离线训练阶段，teacher 和 student 同时前向，更新的是 student；训练结束后，teacher 被丢掉，线上只保留 student checkpoint 和 tokenizer。所以推理更快，不是因为软标签让计算更简单，而是因为最终部署的网络本身更小。放到机器人系统里，这很像把原来只能跑在工作站上的语言模块，压成一个能和视觉、导航、安全监控一起共存在本体设备上的轻量模块。",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "那为什么 student 可以从 12 层减到 6 层，蒸馏又不会直接崩掉？关键不在于“6 层完全复制 12 层”，而在于 BERT 本来就有冗余，很多层的作用可以被更短的计算路径近似。DistilBERT 并不是把所有维度都一起大砍，而是主要减深度，同时保留 hidden size 和 attention heads，让每层仍然很有表达力。再加上 student 不是随机起步，而是直接拿 teacher 的隔层权重做初始化，所以它不是从零开始瞎学，而是在 teacher 表示空间附近继续压缩。",
            s["body"],
        )
    )
    story.append(
        callout(
            "工程上可以这样记：蒸馏不是“让服务器大模型在线指导机器人每一步”，而是“先离线把大模型的判断结构压进一个小模型里，之后机器人本体只跑这个小模型”。因此蒸馏带来的复杂度主要发生在训练期，部署期真正受益的是更少的层数、更低的延迟和更小的内存占用。",
            s["small"],
        )
    )
    story.append(Spacer(1, 6))

    story.append(Paragraph("3. 实验里那些训练术语，真正想表达的是什么", s["section"]))
    story.append(
        Paragraph(
            "论文实验部分里那句“为了公平比较，DistilBERT 使用与原始 BERT 相同的预训练语料，并采用较新的训练实践”其实包含两层意思。第一层是 `公平`：如果 student 用了完全不同、更强或更贴合任务的数据，你就很难判断效果变化到底来自蒸馏，还是来自数据。English Wikipedia 像一个正式、知识密度高的百科文本库；Toronto Book Corpus 更像自然叙事和长文本语料。两者结合，既提供事实性知识，也提供连续语言流。第二层是 `训练 recipe 更现代`：大 batch 让梯度估计更稳，显存不够时就用梯度累积把多个小 batch 的梯度合起来；dynamic masking 表示同一句话每次训练时被遮住的位置都可以变化，比固定挖同一个空更充分；去掉 NSP 是因为后续研究发现 BERT 的主要收益不在这个任务上。",
            s["body"],
        )
    )
    story.append(
        compact_table(
            [
                ["术语", "形象解释", "为什么在这里重要"],
                ["同预训练语料", "和 BERT 读同一套“教材库”。", "避免把数据差异误当成蒸馏效果。"],
                ["大 batch", "一次看更多样本再更新。", "梯度更稳，适合大规模并行训练。"],
                ["梯度累积", "显存装不下大 batch，就分几次算完再统一更新。", "用小显存近似实现大 batch 效果。"],
                ["dynamic masking", "同一句话每次训练时挖的空都可不同。", "让 MLM 信号更丰富，不死记固定位置。"],
                ["去掉 NSP", "不再专门做“下一句是不是连续”判断。", "训练更聚焦，符合后来更有效的 BERT 配方。"],
            ],
            widths=[1.2 * inch, 2.2 * inch, 2.7 * inch],
        )
    )
    story.append(
        Paragraph(
            "实验解读里还有一句很重要的话：`蒸馏大体保住了通用能力，但在低资源、脆弱任务上，容量压缩的代价会更明显。` 更通俗地说，就是：多数常见任务上，小模型还能稳住；但如果任务本来数据就少、边界情况多、判断又特别敏感，那么压缩之后的轻量模块就更容易暴露能力边界。放到具身智能里，可以把它理解成：机器人在常见前台问答、常规指令理解上也许差距不大，但如果到了一个样本很少、术语特殊、又容错很低的场景，比如带行业术语的维修指令解释，小模型和大模型的差距就会更明显。",
            s["body"],
        )
    )
    story.append(Spacer(1, 6))

    story.append(Paragraph("4. Related Work 怎么读：其他蒸馏路线到底在做什么", s["section"]))
    story.append(
        Paragraph(
            "这一节的作用，不是罗列文献，而是帮 DistilBERT 找到自己的位置。`task-specific distillation` 的思路是：先让大模型在某个具体任务上很强，再把这一项能力蒸给小模型。它像给机器人压一个“本地前台问答插件”或“本地分类模块”，单点实用，但换任务时往往要重新蒸。DistilBERT 认为这种路线还不够，它想做的是一个仍然能迁移到多任务的轻量基础模型，因此把蒸馏前移到预训练阶段。`multi-distillation` 则像多个专家一起带 student，例如多个问答模型同时教一个小问答模型；多语言蒸馏则强调跨语言能力。至于剪枝和量化，它们不是“教一个新 student”，而是直接裁瘦或压低原模型精度，所以论文说它们与蒸馏是 `orthogonal`，可以叠加，而不是互斥。",
            s["body"],
        )
    )
    story.append(
        compact_table(
            [
                ["路线", "在蒸什么", "更像什么", "和 DistilBERT 的区别"],
                ["任务特定蒸馏", "某个具体任务上的 teacher 行为", "专项小模块", "实用但任务一换往往要重做。"],
                ["预训练阶段蒸馏", "通用语言底座本身", "轻量基础模型", "DistilBERT 选择的主路线。"],
                ["多教师/多语言蒸馏", "多个 teacher 或跨语言知识", "多个专家一起带学生", "覆盖更广，但训练组织更复杂。"],
                ["剪枝/量化", "不是教 student，而是直接压缩原模型", "给原模型做裁剪或降精度", "和蒸馏可叠加，不是同一路线。"],
            ],
            widths=[1.25 * inch, 1.75 * inch, 1.45 * inch, 2.05 * inch],
        )
    )
    story.append(
        Paragraph(
            "如果把整篇论文的精读内容收成一句话，可以这样记：BERT 提供的是一种可迁移的语言理解底座；DistilBERT 想做的，是在不把这套底座完全打散的前提下，把它压缩成一个更适合边缘部署的学生模型；而实验和 related work 则是在回答，这种压缩究竟保住了哪些能力、在哪些任务上更容易掉，以及它和以前那些“专项蒸馏”或“直接裁剪”的方法到底差在哪里。",
            s["body"],
        )
    )

    return story


def main() -> None:
    register_fonts()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    make_doc(OUT_PATH).build(build_story())
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
