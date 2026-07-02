from datetime import datetime
from pathlib import Path
from textwrap import wrap

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    PageBreak,
)
from reportlab.platypus.flowables import HRFlowable

from config.settings import get_settings
from utils.file_utils import ensure_directory, safe_filename


def _build_pdf_styles():
    base = getSampleStyleSheet()

    return {
        "title": ParagraphStyle(
            "InsightTitle",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=26,
            leading=32,
            textColor=colors.HexColor("#102033"),
            spaceAfter=18,
        ),
        "subtitle": ParagraphStyle(
            "InsightSubtitle",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            textColor=colors.HexColor("#5d7288"),
            spaceAfter=18,
        ),
        "heading": ParagraphStyle(
            "InsightHeading",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=16,
            leading=22,
            textColor=colors.HexColor("#1877f2"),
            spaceBefore=18,
            spaceAfter=10,
        ),
        "body": ParagraphStyle(
            "InsightBody",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=16,
            textColor=colors.HexColor("#203349"),
            spaceAfter=8,
        ),
        "bullet": ParagraphStyle(
            "InsightBullet",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=15,
            leftIndent=18,
            firstLineIndent=-8,
            textColor=colors.HexColor("#203349"),
            spaceAfter=6,
        ),
    }


def _clean_markdown_line(line: str) -> str:
    return (
        line.replace("**", "")
        .replace("__", "")
        .replace("`", "")
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def _add_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#7b8fa4"))
    canvas.drawString(inch * 0.75, 0.45 * inch, "Insight · AI Market Intelligence Consultancy Report")
    canvas.drawRightString(A4[0] - inch * 0.75, 0.45 * inch, f"Page {doc.page}")
    canvas.restoreState()


def generate_report_pdf(
    company_name: str,
    industry: str,
    analysis_mode: str,
    report_markdown: str,
) -> Path:
    settings = get_settings()
    pdf_dir = ensure_directory(Path(settings.report_directory) / "pdf")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"{safe_filename(company_name)}_{analysis_mode}_insight_report_{timestamp}.pdf"
    pdf_path = pdf_dir / file_name

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        rightMargin=0.75 * inch,
        leftMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
        title=f"Insight Report - {company_name}",
        author="Insight",
    )

    styles = _build_pdf_styles()
    story = []

    story.append(Paragraph("Insight", styles["title"]))
    story.append(
        Paragraph(
            f"AI Market Intelligence Consultancy Report<br/>"
            f"Company: {company_name}<br/>"
            f"Industry: {industry}<br/>"
            f"Analysis mode: {analysis_mode.title()}<br/>"
            f"Generated: {datetime.now().strftime('%d %B %Y, %H:%M')}",
            styles["subtitle"],
        )
    )

    story.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=colors.HexColor("#d8e7f7"),
            spaceBefore=8,
            spaceAfter=18,
        )
    )

    for raw_line in report_markdown.splitlines():
        line = raw_line.strip()

        if not line:
            story.append(Spacer(1, 6))
            continue

        if line.startswith("#"):
            heading = line.lstrip("#").strip()
            story.append(Paragraph(_clean_markdown_line(heading), styles["heading"]))
            continue

        if line.startswith("- "):
            story.append(
                Paragraph(f"• {_clean_markdown_line(line[2:])}", styles["bullet"])
            )
            continue

        if line[0:2].isdigit() and ". " in line[:5]:
            story.append(Paragraph(_clean_markdown_line(line), styles["bullet"]))
            continue

        safe_line = _clean_markdown_line(line)

        # Avoid extremely wide paragraphs in PDF.
        wrapped_lines = wrap(safe_line, width=120) or [safe_line]
        for wrapped_line in wrapped_lines:
            story.append(Paragraph(wrapped_line, styles["body"]))

    story.append(PageBreak())
    story.append(Paragraph("Generated by Insight", styles["heading"]))
    story.append(
        Paragraph(
            "This report was produced using a multi-agent AI consultancy workflow. "
            "Recommendations should be reviewed by qualified business and technical stakeholders "
            "before implementation.",
            styles["body"],
        )
    )

    doc.build(story, onFirstPage=_add_footer, onLaterPages=_add_footer)

    return pdf_path