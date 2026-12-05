from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


def _text(value):
    text = str(value).strip()
    if not text or text.lower() in {"nr", "nan", "none", "none listed", "none visible"}:
        return "Not reported in the supplied source"
    return text


def build_pdf(analysis):
    def paragraph_text(value):
        return escape(_text(value)).replace("\n", "<br/>")

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=16*mm, leftMargin=16*mm,
                            topMargin=15*mm, bottomMargin=15*mm)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="Small", parent=styles["Normal"], fontSize=8, leading=10))
    story = [Paragraph("HypertensionGuard AI", styles["Title"]),
             Paragraph("Medicine combination source-table report", styles["Heading2"]),
             Paragraph("Generated: " + datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z"), styles["Small"]),
             Paragraph(
                 "<b>Evidence status:</b> Supplied project records have not been independently verified.",
                 styles["Small"],
             ),
             Spacer(1, 5*mm)]

    medicines = analysis["medicines"]
    story.append(Paragraph("Entered medicines", styles["Heading2"]))
    story.append(Paragraph(", ".join(escape(str(medicine)) for medicine in medicines), styles["Normal"]))

    story.append(Paragraph("Individual medicine information", styles["Heading2"]))
    drug_rows = analysis.get("drug_rows", [])
    for row in drug_rows:
        story.append(Paragraph(paragraph_text(row.get("generic_name")), styles["Heading3"]))
        for label, key in [
            ("Drug class", "drug_class"), ("Mechanism", "mechanism_of_action_class_level"),
            ("Therapeutic use", "therapeutic_indication"), ("Common reactions", "common_adrs_class_level"),
            ("Serious reactions", "serious_adrs"), ("Contraindications", "contraindications"),
            ("Precautions", "precautions_class_level"), ("Monitoring", "monitoring_class_level"),
            ("Source citation text", "supporting_reference_in_text"),
            ("Source pages", "source_pages")]:
            story.append(
                Paragraph(
                    "<b>%s:</b> %s" % (escape(label), paragraph_text(row.get(key))),
                    styles["Small"],
                )
            )
        story.append(Spacer(1, 2*mm))
    if not drug_rows:
        story.append(
            Paragraph(
                "No matching medicine profile is present in the supplied source table.",
                styles["Normal"],
            )
        )

    story.append(Paragraph("Adverse-reaction source records", styles["Heading2"]))
    adr_rows = analysis.get("adr_rows", [])
    if adr_rows:
        story.append(
            Paragraph(
                "These are narrative source-table records, usually class-level. "
                "They do not establish incidence, causality, or medicine-specific risk.",
                styles["Small"],
            )
        )
        for row in adr_rows:
            story.append(
                Paragraph(paragraph_text(row.get("adverse_drug_reaction")), styles["Heading3"])
            )
            for label, key in [
                ("Applicable class", "drug_class"),
                ("Record level", "record_level"),
                ("Severity", "severity"),
                ("Frequency", "frequency"),
                ("Evidence type", "evidence_type"),
                ("Monitoring", "management_or_monitoring"),
                ("Source citation text", "reference_resolved_final_list"),
                ("Source pages", "source_pages"),
            ]:
                story.append(
                    Paragraph(
                        "<b>%s:</b> %s" % (escape(label), paragraph_text(row.get(key))),
                        styles["Small"],
                    )
                )
    else:
        story.append(
            Paragraph(
                "No matching ADR source records were available for the selected medicines.",
                styles["Normal"],
            )
        )

    story.append(Paragraph("Pairwise interactions", styles["Heading2"]))
    if analysis["found"]:
        for a, b, row in analysis["found"]:
            story.append(
                Paragraph(
                    "<b>%s + %s</b>" % (escape(a.title()), escape(b.title())),
                    styles["Heading3"],
                )
            )
            story.append(
                Paragraph(
                    "<b>Evidence status:</b> Listed in the supplied source table; not independently verified.",
                    styles["Small"],
                )
            )
            for label, key in [
                ("Mechanism", "interaction_mechanism_as_stated"), ("Clinical effect", "clinical_effect"),
                ("Potential consequence", "potential_adverse_consequences"),
                ("Risk level", "interaction_severity"), ("Monitoring", "recommended_monitoring"),
                ("Management", "clinical_management_recommendation"),
                ("Evidence", "evidence_supporting_interaction"),
                ("Source citation text", "supporting_research_reference"),
                ("Source pages", "source_pages")]:
                story.append(
                    Paragraph(
                        "<b>%s:</b> %s" % (escape(label), paragraph_text(row.get(key))),
                        styles["Small"],
                    )
                )
    else:
        story.append(
            Paragraph(
                "No matching interaction was found in the supplied source table. "
                "This does not establish that the combination is safe.",
                styles["Normal"],
            )
        )

    story.append(Spacer(1, 3*mm))
    unmatched = analysis.get("unmatched", [])
    if unmatched:
        story.append(Paragraph("Pairs with no matching database record", styles["Heading2"]))
        data = [["Medicine A", "Medicine B"]] + [
            [escape(str(a)), escape(str(b))] for a, b in unmatched
        ]
        table = Table(data, repeatRows=1)
        table.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#12345b")),
                                   ("TEXTCOLOR",(0,0),(-1,0),colors.white),
                                   ("GRID",(0,0),(-1,-1),0.25,colors.grey),
                                   ("FONTSIZE",(0,0),(-1,-1),8),
                                   ("VALIGN",(0,0),(-1,-1),"TOP")]))
        story.append(table)

    story.append(Spacer(1, 5*mm))
    story.append(Paragraph("Medical disclaimer", styles["Heading2"]))
    story.append(Paragraph(
        "This educational academic prototype is not a clinically validated medical decision system. "
        "A source-table match is not an independently verified clinical assessment, and an absent record "
        "does not establish safety. Do not start, stop or change medicines based on this report. "
        "Consult a qualified healthcare professional.",
        styles["Small"]))

    def footer(canvas, document):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.drawRightString(A4[0]-16*mm, 8*mm, "Page %d" % document.page)
        canvas.restoreState()

    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    buffer.seek(0)
    return buffer.getvalue()
