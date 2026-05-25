from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer


ROOT = Path("/Users/benjaminzth/Desktop/Courses/Embedded-AI")
DOC_TITLE = "TinyML, On-Device Training, and Federated Learning Summary"
OUT_PATH = ROOT / "TinyML_On_Device_Training_and_Federated_Learning_summary_Tianhang_Zhu.pdf"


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
            leading=15.7,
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
        "For wearable devices, TinyML is best understood as local gatekeeping near the sensor. It should not be treated as a smaller version of cloud AI. Its job is often to decide whether a signal deserves more attention. This role fits wearables very well. They collect continuous and sensitive signals, but they have small batteries, limited memory, and strong privacy constraints.",
        "Once-for-All helped me think about the diversity of wearable hardware. The paper trains one large network and then selects smaller sub-networks for different devices and constraints. This is useful because wearable devices are not one hardware class. A high-end watch, a cheap fitness band, and a medical patch may all need local sensing. Their memory, latency, and energy budgets can be very different. A fixed model is therefore not always the right unit of deployment. The model has to be specialized to the device.",
        "MCUNet and MicroNets push the discussion closer to real TinyML. They show that microcontroller deployment cannot be reduced to FLOPs or parameter count. Peak memory, activation size, and runtime overhead can decide whether the model runs at all. MCUNet makes this point through model-system co-design. MicroNets also focuses on practical MCU deployment and standard TinyML tasks. A wearable model can look small on paper and still fail if the buffers, feature maps, or runtime stack do not fit.",
        "This matters most because wearable sensing is continuous. A smartwatch should not upload every IMU window to a phone or cloud server. A better design is to run a small local model first. The model can screen for falls, abnormal motion, or basic activity states. Most movement is ordinary, so the device should stay quiet most of the time. Only when the signal looks unusual should it store more context, wake a heavier model, or notify another component.",
        "A health patch gives another example. It may track physiological signals for long periods, but it does not need to transmit long raw windows all the time. It can first run a low-power anomaly check close to the sensor. If the signal looks normal, the device can summarize or discard it locally. If the signal looks concerning, it can save a longer window or send more data for further analysis. In this design, the local model protects battery life and also reduces how much raw personal data leaves the device.",
        "The same view also applies to on-device training. Wearable data is personal. People move differently, wear devices differently, and have different health baselines. A model may improve if it can adapt after deployment. But local training should not mean that the device keeps learning all the time. Training costs memory and energy. A bad update can also make the model less reliable. For wearables, the safer idea is selective adaptation. The device should update only when the expected benefit is worth the cost, and only the parts that are safe to change.",
        "Federated learning fits the same pattern. A wearable device should not need to upload raw personal signals to improve a shared model. At the same time, a model trained only on one user may be too narrow. Federated learning offers a possible middle ground. Devices can contribute updates while keeping raw data local. Still, the hard part is not privacy alone. Wearable data is highly non-IID. Users have different routines, sensors are worn in different ways, and the signal quality changes over time. A useful federated system must handle this variation instead of averaging it away.",
        "Overall, wearable TinyML can be seen as selective attention under constraints. The local model should decide what deserves more computation, more storage, or more communication. OFA is useful because it treats deployment diversity as a real problem. MCUNet and MicroNets are useful because they show that memory-aware system design matters as much as compact architecture. On-device training and federated learning extend this idea over time. The device can adapt, but it should do so carefully. For wearables, intelligence may come less from doing more computation and more from knowing when computation is needed.",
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
