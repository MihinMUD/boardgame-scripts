import json

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

# ----------------------------
# Load boards from JSON
# ----------------------------
with open("boards.json", "r", encoding="utf-8") as f:
    categories = json.load(f)


# ----------------------------
# Create PDF function
# ----------------------------
def make_pdf(filename="chameleon_boards.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=30,
        leftMargin=30,
        topMargin=30,
        bottomMargin=30,
    )
    elements = []

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "title_style",
        parent=styles["Heading1"],
        fontSize=20,
        leading=24,
        alignment=TA_CENTER,
    )
    word_style = ParagraphStyle(
        "word_style",
        parent=styles["BodyText"],
        fontSize=14,
        leading=18,
        alignment=TA_CENTER,
    )

    boards_per_page = 2
    counter = 0

    for category, words in categories.items():

        # --- Category Title ---
        elements.append(Paragraph(category.replace("_", " "), title_style))
        elements.append(Spacer(1, 12))

        # --- 4x4 Grid ---
        grid = []
        for i in range(0, len(words), 4):
            row = [
                Paragraph(words[j], word_style)
                for j in range(i, min(i + 4, len(words)))
            ]
            grid.append(row)

        table = Table(grid, colWidths=120, rowHeights=60)

        table.setStyle(
            TableStyle(
                [
                    ("GRID", (0, 0), (-1, -1), 1, colors.black),
                    ("BOX", (0, 0), (-1, -1), 2, colors.black),
                    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                    ("BACKGROUND", (0, 0), (-1, -1), colors.whitesmoke),
                ]
            )
        )

        elements.append(table)
        elements.append(Spacer(1, 24))  # space between boards

        counter += 1
        if counter % boards_per_page == 0:
            elements.append(PageBreak())  # new page after 2 boards

    doc.build(elements)
    print("PDF generated:", filename)


# ----------------------------
# Run PDF creation
# ----------------------------
if __name__ == "__main__":
    make_pdf()
