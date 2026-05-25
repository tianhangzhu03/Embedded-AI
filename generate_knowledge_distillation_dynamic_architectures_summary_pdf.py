from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer


ROOT = Path("/Users/benjaminzth/Desktop/Courses/Embedded-AI")
DOC_TITLE = "Knowledge Distillation and Dynamic Architectures summary"
OUT_PATH = ROOT / "Knowledge_Distillation_and_Dynamic_Architectures_summary_Tianhang_Zhu.pdf"


def make_doc(path: Path) -> BaseDocTemplate:
    doc = BaseDocTemplate(
        str(path),
        pagesize=letter,
        leftMargin=0.94 * inch,
        rightMargin=0.94 * inch,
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
            spaceAfter=10.5,
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["BodyText"],
            fontName="Times-Roman",
            fontSize=12.05,
            leading=16.65,
            alignment=TA_JUSTIFY,
            textColor=colors.black,
            firstLineIndent=18,
            spaceAfter=7.2,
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
        "What stood out to me in the distillation and dynamic architectures part of the course was how much the result depended on training design. In papers like DistilBERT and DINO, teacher-student is only the outer frame. The real issue is what the student is asked to keep, what kinds of variation it is told to ignore, and whether the optimization stays stable long enough for anything useful to form. DistilBERT works because masked language modeling, soft targets, temperature, and the rest of the setup are arranged carefully. DINO makes this even more obvious. Momentum teacher, multi-crop views, centering, sharpening, and cross-entropy are not side details. They are the reason the method does not collapse. That made me take the training pipeline more seriously. In these papers, it is not just implementation. It is part of the idea.",
        "This is also why distillation feels more meaningful to me than the simple phrase of making a model smaller. A student model cannot keep everything the teacher knows, so the training process has to choose what should survive compression. Dynamic architectures ask a related question later, at inference time. Do all inputs really need the same amount of computation? For embodied systems, that feels like the right question. A delivery robot moving through an empty hallway does not need the same level of processing as a robot entering a crowded elevator, reading a hand gesture, and avoiding a half-open cart at the same time. Some situations are routine. Others are messy. From that angle, distillation and dynamic computation feel less like separate tricks and more like two ways of budgeting limited resources.",
        "The self-supervised vision part was interesting for a similar reason. DINO is attractive not only because it avoids labels, but because it can keep more structure than a standard classification pipeline usually needs. For a robot, that matters. Real tasks are often about matching a partial view to a whole object, finding a graspable handle, separating foreground from clutter, or staying stable when the camera angle changes. A self-supervised model trained on large streams of unlabeled observations has a real advantage here. It can use the kind of data robots naturally collect every day, and it can build a visual front end that is useful for more than one downstream task. At the same time, I do not think it is safe to treat self-supervised vision as automatically more robust. These methods work by teaching the model which changes should not matter. On paper, color jitter, cropping, and view alignment are effective signals. In a real robot, some of those changes may carry task-critical information. A reflective floor can matter for navigation. A bright edge on a metal tool can matter for grasp planning. A partially hidden person may still need to be recognized before a safety stop. If a model learns to smooth over too much of that variation, the representation may look stable on average while becoming unreliable in exactly the scenes that matter most.",
        "That concern becomes more concrete in deployment. A robot never runs a vision model by itself. The visual backbone has to live next to localization, planning, speech, language understanding, safety checks, and hard timing constraints. Because of that, a strong self-supervised model may hit system limits before accuracy is even the first problem. Smaller patches and richer views may improve representation quality, but they also raise token count, memory use, latency, and power draw. On a real machine, the best model on paper may simply be too expensive to keep beside everything else. Even when the compute budget is manageable, debugging is still hard. If a supervised classifier fails, it is often possible to ask what it confused with what. When a self-supervised representation starts drifting inside a larger embodied pipeline, the source of error is harder to isolate. Maybe the pretraining objective pushed the feature in the wrong direction. Maybe the lighting in a warehouse changed after sunset. Maybe the downstream module is using the feature badly. That uncertainty is expensive in engineering, because it slows iteration and makes long-term reliability harder to guarantee.",
        "For me, that is the most useful takeaway from this part of the course. The question is not only whether a model is strong. It is whether its training objective, internal representation, and deployment cost still make sense once it has to live inside a larger embodied system.",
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
