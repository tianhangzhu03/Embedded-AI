from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path("/Users/benjaminzth/Desktop/Courses/Embedded-AI")
OUT_PATH = ROOT / "Intro_ML_Generative_AI_summary_Tianhang_Zhu.pdf"


def make_doc(path: Path) -> BaseDocTemplate:
    doc = BaseDocTemplate(
        str(path),
        pagesize=letter,
        leftMargin=0.68 * inch,
        rightMargin=0.68 * inch,
        topMargin=0.62 * inch,
        bottomMargin=0.56 * inch,
        title="Intro + ML + Generative AI summary",
        author="Tianhang Zhu",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="normal", frames=[frame], onPage=draw_footer)])
    return doc


def draw_footer(canvas, doc) -> None:
    canvas.saveState()
    canvas.setStrokeColor(colors.black)
    canvas.setLineWidth(0.6)
    canvas.line(doc.leftMargin, 0.46 * inch, doc.pagesize[0] - doc.rightMargin, 0.46 * inch)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.black)
    canvas.drawString(doc.leftMargin, 0.28 * inch, "Intro + ML + Generative AI summary")
    canvas.drawRightString(doc.pagesize[0] - doc.rightMargin, 0.28 * inch, f"Page {canvas.getPageNumber()}")
    canvas.restoreState()


def styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "title",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=18.5,
            leading=22,
            alignment=TA_CENTER,
            textColor=colors.black,
            spaceAfter=3,
        ),
        "author": ParagraphStyle(
            "author",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10.3,
            leading=12.8,
            alignment=TA_CENTER,
            textColor=colors.black,
            spaceAfter=10,
        ),
        "lead": ParagraphStyle(
            "lead",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=9.8,
            leading=13.2,
            alignment=TA_LEFT,
            textColor=colors.black,
            spaceAfter=8,
        ),
        "section": ParagraphStyle(
            "section",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=11.6,
            leading=14.4,
            textColor=colors.black,
            spaceBefore=6,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["BodyText"],
            fontName="Times-Roman",
            fontSize=10.45,
            leading=14.15,
            alignment=TA_JUSTIFY,
            textColor=colors.black,
            firstLineIndent=18,
            spaceAfter=5.5,
        ),
        "note": ParagraphStyle(
            "note",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=8.8,
            leading=11.3,
            alignment=TA_LEFT,
            textColor=colors.black,
        ),
    }


def build_story():
    s = styles()
    story = []

    story.append(Paragraph("Intro + ML + Generative AI summary", s["title"]))
    story.append(Paragraph("Tianhang Zhu", s["author"]))
    story.append(Spacer(1, 4))
    story.append(
        Paragraph(
            "Taken together, Lectures 2, 3, and 4 outline a broader transition in modern AI. Rather than suggesting a simple sequence in which one model family replaces another, the course materials trace a shift in how intelligence is represented and computed. Lecture 2 begins with rule-based systems, expert knowledge, and physically grounded methods, all of which rely on explicit human structure. These methods remain relevant because they are transparent, controllable, and still widely used in industrial settings such as planning, safety constraints, and parts of autonomy pipelines. The transition to machine learning and deep learning can therefore be read not as a complete break from earlier AI, but as a reallocation of where structure is specified and where it is learned.",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "What changed with the perceptron, backpropagation, multilayer perceptrons, CNNs, and RNNs was not only model complexity, but the source of useful representation. Instead of requiring engineers to define all relevant features in advance, neural models began to infer structure from data through optimization. CNNs provided a practical inductive bias for spatial data, while RNNs offered a corresponding mechanism for temporal data. In this way, Lecture 2 serves as more than introductory background. It helps explain why later systems could move beyond narrow tasks: once representation learning became central, progress depended less on hand-crafted rules and more on whether a model could discover abstractions that transferred across examples.",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Lecture 3 extends this trajectory into sequence modeling and generative AI. Traditional sequence models such as RNNs and seq2seq architectures already established that time and order cannot be processed in the same way as static features. Attention introduced an important refinement by allowing the model to select which parts of the context should matter at each step, rather than compressing everything into a single recurrent state. The Transformer generalized this idea into a full architecture in which relationships across tokens are computed directly. This design improved long-range dependency modeling and enabled much greater training parallelism, which helps account for why Transformers became the dominant foundation for modern generative AI.",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "The significance of the Transformer is not limited to language modeling. Encoder-only models such as BERT, decoder-only models such as GPT, and later adaptations such as Vision Transformers all rely on the same core principle: attention provides a flexible way to determine what context is relevant at a given moment. This is one reason the architecture scaled so effectively across tasks and modalities. Recent industrial systems illustrate the same pattern. OpenAI's description of GPT-4o image generation, for example, presents a pipeline that combines token-based reasoning with a diffusion-style image decoder. This makes the Transformer look less like a purely text-centered model and more like a general control and reasoning layer inside a larger multimodal system.",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "At the same time, the course material shows that Transformer dominance should not be interpreted as architectural finality. Attention offers strong global context modeling, but it also introduces quadratic cost, substantial feed-forward computation, and, in autoregressive settings, growing KV-cache memory demands. These issues are not only theoretical. In large-scale services they influence throughput and inference cost, and in embedded settings they become immediate constraints on latency, energy use, and memory budget. A model can therefore be highly capable in the cloud and still be poorly matched to deployment on resource-constrained devices.",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Lecture 4 extends the discussion by introducing alternative architectures and hybrid design choices. Residual networks show that trainability is itself an architectural problem. U-Net demonstrates how a structural design can persist across domains, from segmentation to diffusion models. GANs, VAEs, and diffusion models show that generative capability is not tied to a single model family. More recent interest in state space models and Mamba can be read in the same way: these approaches revisit long-sequence modeling, efficiency, and hardware-friendly computation without discarding expressive sequence processing. This perspective also aligns with current industrial practice. Stability AI continues to develop diffusion-based systems for enterprise image generation, while edge deployment platforms such as Qualcomm AI Hub focus on profiling, quantization, runtime conversion, and device-side validation. In both cases, architecture appears as part of a larger systems problem rather than as an isolated benchmark choice.",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "Seen as a sequence, the three lectures suggest that AI architecture evolves through repeated rebalancing rather than one-directional replacement. The field alternates between flexibility and structure, between learning broadly from data and reintroducing architectural bias where task geometry or computational limits require it. The Transformer represents a major expansion of generality, but its success also makes earlier concerns reappear in sharper form: memory, latency, context length, and deployment cost. Alternative architectures remain relevant for this reason. They do not negate the role of Transformers; they address limitations that become more visible once a powerful architecture is used at scale.",
            s["body"],
        )
    )
    story.append(
        Paragraph(
            "In an Embedded AI context, this reading is especially useful. Model choice depends less on generic benchmark performance alone and more on whether inductive bias, computational path, and deployment profile match the task and the hardware. The lectures therefore point toward a practical conclusion: architecture design remains open because intelligence is always conditioned by where and how it has to run.",
            s["body"],
        )
    )

    return story


def main() -> None:
    doc = make_doc(OUT_PATH)
    doc.build(build_story())
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
