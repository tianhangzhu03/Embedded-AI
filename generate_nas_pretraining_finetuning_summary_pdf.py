from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer


ROOT = Path("/Users/benjaminzth/Desktop/Courses/Embedded-AI")
DOC_TITLE = "Neural Architecture Search, Pretraining, and Finetuning Summary"
OUT_PATH = ROOT / "Neural_Architecture_Search_Pretraining_and_Finetuning_summary_Tianhang_Zhu.pdf"


def make_doc(path: Path) -> BaseDocTemplate:
    doc = BaseDocTemplate(
        str(path),
        pagesize=letter,
        leftMargin=0.86 * inch,
        rightMargin=0.86 * inch,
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
            fontSize=18.0,
            leading=21.6,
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
            spaceAfter=11,
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["BodyText"],
            fontName="Times-Roman",
            fontSize=11.3,
            leading=15.6,
            alignment=TA_JUSTIFY,
            textColor=colors.black,
            firstLineIndent=18,
            spaceAfter=7.0,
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
        "The main idea I take from this topic is that embodied AI needs two different kinds of adaptation. Before deployment, the model has to match the hardware and timing budget of the physical system. After deployment, it has to adjust to new users, tasks, and environments without being rebuilt from scratch. LightNAS and parameter-efficient fine-tuning point to these two problems from different directions.",
        "LightNAS is especially interesting because it treats latency as a strict constraint during architecture search. This matters more in autonomous driving than in many standard vision benchmarks. A camera model may need to finish before the next planning cycle. A collision warning model may need to respond before the vehicle gets too close to an obstacle. In these cases, a model that is accurate but occasionally late is not clearly better. The missed time budget can affect planning and control, so latency becomes part of the safety problem.",
        "This also changes how I understand the value of neural architecture search. NAS is most useful here when it connects architecture choice with a real device and a real timing requirement. A network with fewer FLOPs may still be slow if its operators do not run well on the target hardware. For a robot or vehicle, the deployment platform is part of the model design problem. LightNAS makes this connection explicit by searching for architectures that satisfy the required latency instead of relying on repeated manual tuning of a trade-off weight.",
        "At the same time, the LightNAS perspective should be pushed further for robotics. A single model latency number is still a simplified view. Real systems also have tail latency, scheduling conflicts, power limits, and thermal effects. A perception model that runs within a target time by itself may behave differently when localization, mapping, planning, and monitoring are running together. For me, this suggests a stronger version of hardware-aware NAS: system-aware NAS. The search objective should eventually include worst-case timing and shared resources, rather than the average runtime of one network alone.",
        "Parameter-efficient fine-tuning raises the second issue: how a deployed robot can keep adapting. A home robot may need to learn a user's language habits and preferred commands. A delivery robot may face different sidewalks, lighting conditions, and local traffic patterns. Fully fine-tuning and storing a separate large model for each setting would be expensive. Adapters and prefix-tuning offer a cleaner option. The base model stays fixed, and each new task or domain adds only a small set of trainable parameters.",
        "This modularity is appealing for lifelong embodied learning. Since the base model is frozen, adding a new adapter does not directly overwrite the parameters used by older tasks. A robot could keep one adapter for a user's language preferences, another for a home layout, and another for a local instruction style. This is a practical way to reduce one source of catastrophic forgetting. It seems especially suitable for low-risk adaptation, such as language interaction, user preference modeling, command parsing, local vocabulary, or limited domain adaptation.",
        "Still, I would be careful about treating PEFT as a full solution for lifelong robotics. Many changes in embodied systems are physical, not just semantic. They can involve geometry, sensor drift, lighting, occlusion, friction, contact, and control stability. A small adapter may help with a visual domain shift, but it may not be enough when the robot's action changes the next observation. The risk is also higher when adaptation affects motion. A weak generated sentence is one kind of error; a bad movement decision is another.",
        "For that reason, I see PEFT as an auxiliary adaptation mechanism rather than the core of safety-critical control. It can make interaction and local customization cheaper, but it should be paired with validation, uncertainty checks, monitoring, and fallback behavior when physical action is involved. Together, LightNAS and PEFT show a useful pattern: model design for embodied AI has to consider both the machine that runs the model and the changing world around it. Efficiency and adaptability matter, but they only become meaningful when the whole system remains reliable.",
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
