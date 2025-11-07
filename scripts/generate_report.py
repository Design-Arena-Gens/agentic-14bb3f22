from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Image, PageBreak, Paragraph, Preformatted, SimpleDocTemplate, Spacer


BASE_DIR = Path(__file__).resolve().parents[1]
PDF_PATH = BASE_DIR / "artifacts" / "php_tasks_report.pdf"
SCREENSHOT_DIR = BASE_DIR / "artifacts" / "screenshots"
CODE_DIR = BASE_DIR / "php"


@dataclass
class TaskSection:
    heading: str
    body: str | List[str]


@dataclass
class TaskInfo:
    title: str
    aim: str
    problem_statement: str
    constraints: List[str]
    procedure: List[str]
    program_path: Path
    output_image: Path
    conclusion: str


def register_fonts() -> None:
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    mono_font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
    pdfmetrics.registerFont(TTFont("DejaVu", font_path))
    pdfmetrics.registerFont(TTFont("DejaVuMono", mono_font_path))


def cover_page(canvas, doc) -> None:
    width, height = A4
    canvas.saveState()

    canvas.setFillColor(colors.HexColor("#0b1736"))
    canvas.rect(0, 0, width, height, fill=True, stroke=False)

    canvas.setFillColor(colors.HexColor("#ffffff"))
    canvas.setFont("DejaVu", 36)
    canvas.drawCentredString(width / 2, height - 2.5 * inch, "PHP Programming Tasks Report")
    canvas.setFont("DejaVu", 20)
    canvas.drawCentredString(width / 2, height - 3.2 * inch, "Automated Documentation & Execution")

    canvas.setFont("DejaVu", 14)
    canvas.drawCentredString(width / 2, 2.5 * inch, "Prepared by: Codex Automation Agent")
    canvas.drawCentredString(width / 2, 2 * inch, "Date: Auto-generated")

    canvas.restoreState()


def later_pages(canvas, doc) -> None:
    canvas.saveState()
    width, height = A4
    canvas.setFillColor(colors.HexColor("#0b1736"))
    canvas.setFont("DejaVu", 12)
    canvas.drawString(inch, height - 0.75 * inch, "PHP Programming Tasks")
    canvas.drawRightString(width - inch, height - 0.75 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build_report(tasks: List[TaskInfo]) -> None:
    register_fonts()

    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        rightMargin=inch,
        leftMargin=inch,
        topMargin=inch,
        bottomMargin=inch,
    )

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="TaskTitle", fontName="DejaVu", fontSize=20, leading=24, spaceAfter=12))
    styles.add(ParagraphStyle(name="SectionHeading", fontName="DejaVu", fontSize=14, leading=18, spaceBefore=12, spaceAfter=6))
    styles.add(ParagraphStyle(name="BodyTextCustom", fontName="DejaVu", fontSize=12, leading=18))
    styles.add(ParagraphStyle(name="CodeBlock", fontName="DejaVuMono", fontSize=10.5, leading=15, backColor=colors.HexColor("#f6f8fa"), spaceBefore=6, spaceAfter=12))

    story = []

    # First page uses only the cover page drawing; add spacer to trigger page.
    story.append(Spacer(1, 4 * inch))

    for idx, task in enumerate(tasks, start=1):
        if idx > 1:
            story.append(PageBreak())

        story.append(Paragraph(task.title, styles["TaskTitle"]))

        story.extend(
            [
                Paragraph("Aim", styles["SectionHeading"]),
                Paragraph(task.aim, styles["BodyTextCustom"]),
                Paragraph("Problem Statement", styles["SectionHeading"]),
                Paragraph(task.problem_statement, styles["BodyTextCustom"]),
                Paragraph("Constraints", styles["SectionHeading"]),
            ]
        )

        for item in task.constraints:
            story.append(Paragraph(f"• {item}", styles["BodyTextCustom"]))

        story.append(Paragraph("Procedure", styles["SectionHeading"]))
        for step_idx, step in enumerate(task.procedure, start=1):
            story.append(Paragraph(f"{step_idx}. {step}", styles["BodyTextCustom"]))

        story.append(Paragraph("Program", styles["SectionHeading"]))
        code_text = task.program_path.read_text()
        story.append(Preformatted(code_text, styles["CodeBlock"]))

        story.append(Paragraph("Output", styles["SectionHeading"]))
        output_img = Image(str(task.output_image))
        output_img._restrictSize(5.5 * inch, 4 * inch)
        story.append(output_img)

        story.append(Paragraph("Conclusion", styles["SectionHeading"]))
        story.append(Paragraph(task.conclusion, styles["BodyTextCustom"]))

    doc.build(story, onFirstPage=cover_page, onLaterPages=later_pages)


def task_definitions() -> List[TaskInfo]:
    return [
        TaskInfo(
            title="Task 1: Largest Number Finder",
            aim="To determine the largest of three integers using nested conditional statements in PHP.",
            problem_statement=(
                "Given three integer values, develop a PHP script that determines the largest number strictly "
                "through nested if statements without employing built-in helpers or ternary operators."
            ),
            constraints=[
                "Only nested if statements may be used for comparisons.",
                "Inputs are treated as integers and predefined within the program.",
                "The script must print both the input set and the detected largest value.",
            ],
            procedure=[
                "Initialize three integer variables representing the candidate values.",
                "Assume the first value is the largest and compare it against the second value using a primary if block.",
                "Within each branch, nest an additional comparison against the third value to refine the result.",
                "Output the original numbers followed by the final largest value calculated.",
            ],
            program_path=CODE_DIR / "task1_largest.php",
            output_image=SCREENSHOT_DIR / "task1_output.png",
            conclusion="The nested conditional checks successfully identified the maximum value among the provided integers.",
        ),
        TaskInfo(
            title="Task 2: String Reversal Using strrev()",
            aim="To reverse a text string in PHP utilizing the built-in strrev() function.",
            problem_statement=(
                "Create a PHP program that accepts a predefined string, reverses it through the strrev() function, "
                "and displays both the original and reversed outputs."
            ),
            constraints=[
                "Leverage the native PHP strrev() function to perform the reversal.",
                "The input string should be present within the script for repeatable execution.",
                "The output must clearly show both original and reversed strings.",
            ],
            procedure=[
                "Store the sample phrase inside a string variable.",
                "Invoke PHP's strrev() helper and capture the returned reversed text.",
                "Display the initial string to provide reference for the reversal.",
                "Print the reversed result to demonstrate that strrev() worked as intended.",
            ],
            program_path=CODE_DIR / "task2_reverse_string.php",
            output_image=SCREENSHOT_DIR / "task2_output.png",
            conclusion="The script inverted the sequence of characters exactly as expected using strrev().",
        ),
    ]


def main() -> None:
    tasks = task_definitions()
    PDF_PATH.parent.mkdir(parents=True, exist_ok=True)
    build_report(tasks)
    print(f"Report generated at: {PDF_PATH}")


if __name__ == "__main__":
    main()
