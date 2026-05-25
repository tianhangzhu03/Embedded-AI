from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer


ROOT = Path("/Users/benjaminzth/Desktop/Courses/Embedded-AI")
OUT_PATH = ROOT / "Quantization_Pruning_and_Alternative_Architectures_summary_Tianhang_Zhu.pdf"
DOC_TITLE = "Quantization, Pruning, and Alternative Architectures summary"


def make_doc(path: Path) -> BaseDocTemplate:
    doc = BaseDocTemplate(
        str(path),
        pagesize=letter,
        leftMargin=0.72 * inch,
        rightMargin=0.72 * inch,
        topMargin=0.64 * inch,
        bottomMargin=0.58 * inch,
        title=DOC_TITLE,
        author="Tianhang Zhu",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="normal", frames=[frame], onPage=draw_footer)])
    return doc


def draw_footer(canvas, doc) -> None:
    canvas.saveState()
    canvas.setStrokeColor(colors.black)
    canvas.setLineWidth(0.55)
    canvas.line(doc.leftMargin, 0.46 * inch, doc.pagesize[0] - doc.rightMargin, 0.46 * inch)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.black)
    canvas.drawString(doc.leftMargin, 0.28 * inch, DOC_TITLE)
    canvas.drawRightString(doc.pagesize[0] - doc.rightMargin, 0.28 * inch, f"Page {canvas.getPageNumber()}")
    canvas.restoreState()


def styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "title",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=18.4,
            leading=22.0,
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
            spaceAfter=12,
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["BodyText"],
            fontName="Times-Roman",
            fontSize=10.5,
            leading=14.3,
            alignment=TA_JUSTIFY,
            textColor=colors.black,
            firstLineIndent=18,
            spaceAfter=6.2,
        ),
    }


def build_story():
    s = styles()
    story = [
        Paragraph(DOC_TITLE, s["title"]),
        Paragraph("Tianhang Zhu", s["author"]),
        Spacer(1, 2),
    ]

    paragraphs = [
        "After reading these papers on quantization and model compression, what stayed with me was not a list of bit-width settings. What stayed with me was a more practical question: if these models are really put on a robot, what do they hit first? Usually, it is not a benchmark table. It is a set of resource limits that all show up at once. For a service robot that needs to handle speech interaction, visual question answering, navigation, and status monitoring locally, compression is not just about making one model smaller. It affects whether these abilities can live on the same machine at all. Memory, bandwidth, power, heat, and latency are not side issues here. They define what the system can actually support.",
        "From this angle, SmoothQuant stood out to me quite quickly. It pushed me to think of quantization as more than shrinking a model file. It also changes the heaviest computation path in the system. If the main matrix multiplications of a language model can reliably move into a W8A8 path, the gain is not only that the model uses less memory. The whole robot gets a bit more breathing room. Bandwidth pressure is lower. Scheduling becomes easier. In practical terms, the vision encoder, the language model, the navigation stack, and the safety monitor do not have to fight so hard for the same resources. At the same time, this is also where the robotics setting makes me more cautious. A robot sees a much less stable input distribution than a standard text benchmark. Lighting changes. Cameras shake. Objects get occluded. Viewpoints become extreme. Sensors also age. Under those conditions, activation statistics can drift away from the calibration state. A result that looks nearly lossless in a paper may not stay equally stable on a real robot. The problem may not appear as a sudden failure. More often, I can imagine small errors accumulating over time and gradually affecting the consistency of the system's behavior.",
        "PB-LLM points in a more aggressive direction. It made me think more seriously about what extremely low-bit language models could mean for robotics. If methods like this continue to improve, some language capabilities that still depend on cloud resources or high-end GPUs today may move closer to the robot itself. That is appealing in scenarios where the network is unreliable, privacy matters, or response time has to stay low. Still, I do not read this as a purely optimistic story. A language model on a robot is not just a chatbot running on the side. It is often part of a larger loop, and its outputs can affect later perception, planning, and action. In that setting, compression is not only about whether the answer still sounds acceptable. It is also about whether the whole system remains reliable enough. Because of that, I find it easier to imagine extremely low-bit models taking on lower-risk roles first: local summarization, log organization, simple command parsing, or status reporting. I am less convinced by the idea of pushing them straight into high-priority decision making. For now, I would still keep that boundary.",
        "More broadly, model compression matters to me for more than the simple reason that it helps an existing model fit on a device. It also changes how robotic capabilities can be organized. It is easy to picture perception, language, and control as separate modules that are added one by one when hardware allows. But as compression methods improve, a different picture starts to emerge. More capabilities may be able to coexist on limited hardware. Local inference no longer looks only like a fallback option. It starts to look like part of the architecture itself. In a robotics context, that shift feels more meaningful to me than a small gain on any single benchmark, because it says more about what kinds of systems might actually become deployable.",
    ]

    for para in paragraphs:
        story.append(Paragraph(para, s["body"]))

    return story


def main() -> None:
    doc = make_doc(OUT_PATH)
    doc.build(build_story())
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
