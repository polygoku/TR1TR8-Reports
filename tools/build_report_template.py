#!/usr/bin/env python3
"""Generate the editable Flushing Engineering Service Company inspection template.

Install python-docx (see tools/requirements.txt). Generates a blank template only:
keep actual project files in the controlled job folder, not in this repository.
"""
import argparse
from pathlib import Path
from docx import Document
from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

FIRM = "Flushing Engineering Service Company"
NAVY = "142D3E"
MUTED = "45545E"
TEAL = "12635E"

def node(tag, **attrs):
    result = OxmlElement("w:" + tag)
    for key, value in attrs.items():
        result.set(qn("w:" + key), str(value))
    return result

def field(paragraph, code, placeholder):
    paragraph.add_run()._r.append(node("fldChar", fldCharType="begin", dirty="true"))
    ins = node("instrText")
    ins.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    ins.text = " " + code + " "
    paragraph.add_run()._r.append(ins)
    paragraph.add_run()._r.append(node("fldChar", fldCharType="separate"))
    paragraph.add_run(placeholder)
    paragraph.add_run()._r.append(node("fldChar", fldCharType="end"))

def configure(doc):
    for name in ("Normal", "Title", "Subtitle", "Heading 1", "Heading 2", "Caption", "Header", "Footer"):
        s = doc.styles[name]
        s.font.name = "Times New Roman"
        s.font.size = Pt(11)
        s.font.color.rgb = RGBColor.from_string(NAVY)
        fonts = s.element.get_or_add_rPr().rFonts
        for key in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme", "csTheme"):
            fonts.attrib.pop(qn("w:" + key), None)
        s.paragraph_format.space_after = Pt(6)
    for name, size, color in (("Title", 34, NAVY), ("Subtitle", 15, MUTED),
                              ("Heading 1", 18, NAVY), ("Heading 2", 13, TEAL),
                              ("Caption", 10, MUTED), ("Header", 9, MUTED), ("Footer", 9, MUTED)):
        s = doc.styles[name]
        s.font.size = Pt(size)
        s.font.color.rgb = RGBColor.from_string(color)
    s = doc.styles["Normal"]
    s.paragraph_format.line_spacing = 1.12
    s.font.color.rgb = RGBColor.from_string("202A31")
    for b in doc.styles["Title"].element.xpath(".//w:pBdr/*"):
        b.set(qn("w:val"), "nil")
    doc.styles["Caption"].paragraph_format.keep_with_next = True
    section = doc.sections[0]
    section.page_width, section.page_height = Inches(8.5), Inches(11)
    section.top_margin, section.bottom_margin = Inches(.85), Inches(.8)
    section.left_margin = section.right_margin = Inches(1)
    section.header_distance, section.footer_distance = Inches(.4), Inches(.4)
    section.different_first_page_header_footer = True
    header = section.header.paragraphs[0]
    header.add_run(FIRM).bold = True
    header.add_run("\tTR1 / TR8")
    header.paragraph_format.tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT)
    footer = section.footer.paragraphs[0]
    footer.add_run("Inspection report   \tPage ")
    footer.paragraph_format.tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT)
    field(footer, "PAGE", "2")
    doc.settings.element.append(node("updateFields", val="true"))

def cover(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(73)
    p.paragraph_format.space_after = Pt(27)
    r = p.add_run(FIRM.upper())
    r.font.bold = True
    r.font.size = Pt(13)
    r.font.color.rgb = RGBColor.from_string(TEAL)
    doc.add_paragraph("TR1 / TR8 Inspection Report", "Title")
    doc.add_paragraph("[Inspection category or scope]", "Subtitle")
    p = doc.add_paragraph("[Project name and address]")
    p.paragraph_format.space_before = Pt(16)
    for line in (
        "Prepared for: [Owner or authorized recipient]",
        "Prepared by: Ky Fu, P.E.",
        "Date: [Report date]",
        "DOB job / permit: [Job number and permit]",
        "Report No. / revision: [Identifier and revision]",
        "Status: DRAFT FOR PROFESSIONAL REVIEW",
    ):
        doc.add_paragraph(line)
    p = doc.add_paragraph("This blank template is not an inspection record, certification, signature, or seal.")
    p.paragraph_format.space_before = Pt(29)
    p.runs[0].italic = True

def index(doc, title, code, entries):
    p = doc.add_paragraph(title, "Title")
    p.runs[0].font.size = Pt(18)
    for i, (label, page) in enumerate(entries):
        p = doc.add_paragraph()
        style = p.paragraph_format
        style.space_after = Pt(3)
        style.tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        if i == 0:
            p.add_run()._r.append(node("fldChar", fldCharType="begin", dirty="true"))
            ins = node("instrText")
            ins.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            ins.text = " " + code + " "
            p.add_run()._r.append(ins)
            p.add_run()._r.append(node("fldChar", fldCharType="separate"))
        p.add_run(label + "\t" + str(page))
        if i == len(entries) - 1:
            p.add_run()._r.append(node("fldChar", fldCharType="end"))

def indexes(doc):
    doc.add_page_break()
    index(doc, "Table of Contents", r'TOC \o "1-2" \h \z \u', [
        ("1. Executive summary", 3),
        ("2. Project and inspection record", 3),
        ("3. Approved documents and acceptance criteria", 3),
        ("4. Findings and disposition", 3),
        ("5. Tests and attachments", 4),
        ("6. Inspection conclusion and issue controls", 4),
        ("7. References", 4),
        ("Appendix A. Photograph record", 5),
        ("Appendix B. Supporting evidence", 5),
    ])
    index(doc, "List of Figures", r'TOC \h \z \c "Figure"', [
        ("Figure 1. [P-01: exact subject / location]", 5),
    ])
    index(doc, "List of Tables", r'TOC \h \z \c "Table"', [
        ("Table 1. Project and inspection particulars", 3),
        ("Table 2. Acceptance criteria by inspection item", 3),
        ("Table 3. Findings with traceable evidence", 3),
        ("Table 4. Test and supporting record index", 4),
    ])

def caption(doc, label, title):
    p = doc.add_paragraph(style="Caption")
    p.add_run(label + " ")
    field(p, "SEQ " + label + r" \* ARABIC", "1")
    p.add_run(". " + title)
    return p

def table(doc, title, heads, values, sizes):
    caption(doc, "Table", title)
    t = doc.add_table(rows=1, cols=len(heads))
    t.style = "Table Grid"
    t.autofit = False
    for c, width in zip(t.columns, sizes):
        c.width = Inches(width)
    for i, text in enumerate(heads):
        t.rows[0].cells[i].width = Inches(sizes[i])
        t.rows[0].cells[i].text = text
    t.rows[0]._tr.get_or_add_trPr().append(node("tblHeader"))
    for values_row in values:
        row = t.add_row()
        for i, value in enumerate(values_row):
            row.cells[i].width = Inches(sizes[i])
            row.cells[i].text = value
    for n, row in enumerate(t.rows):
        row._tr.get_or_add_trPr().append(node("cantSplit"))
        for cell in row.cells:
            cell._tc.get_or_add_tcPr().append(node("shd", fill="EAF2F2" if n == 0 else ("F5F7F8" if n % 2 == 0 else "FFFFFF")))
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.space_before = Pt(3)
                for r in p.runs:
                    r.bold = n == 0
                    r.font.size = Pt(10.5)

def body(doc):
    doc.add_page_break()
    doc.add_heading("1. Executive summary", 1)
    doc.add_paragraph("[State purpose, extent, method and results. Address field conformance only where verified. Describe what photo evidence supports; do not equate a portal status with inspection evidence.]")
    doc.add_heading("2. Project and inspection record", 1)
    table(doc, "Project and inspection particulars", ["Field", "Entry"], [
        ("Address and identifiers", "[Address, borough, ZIP, BBL and BIN]"),
        ("Filing and location", "[DOB system, job, permit, work type, floors/areas]"),
        ("Date, time and personnel", "[Actual visit start/end, SIA number, inspector, supervision, persons present; or explicitly no visit]"),
        ("Notice and conditions", "[Notice date, sender and method; site conditions if material]"),
        ("Scope and sampling", "[Population, stage, selected sample/frequency, areas not inspected, and approved exclusions]"),
    ], (2,4.5))
    doc.add_heading("3. Approved documents and acceptance criteria", 1)
    doc.add_paragraph("[Name controlling filing edition, approved plan revision/date and PAA. If not confirmed, identify cited references as conditional and hold the determination.]")
    table(doc, "Acceptance criteria by inspection item", ["ID / category", "Controlling references", "Acceptance condition"], [
        ("[C-01; exact TR1/TR8 row]", "[Code edition + subsection, standard edition + clause, drawing/revision/detail, specification, product listing]", "[Required condition, limit or test]"),
    ], (1.45,2.65,2.4))
    doc.add_heading("4. Findings and disposition", 1)
    table(doc, "Findings with traceable evidence", ["Finding / location", "Evidence and observation", "Criterion / disposition"], [
        ("[F-01; floor, room, grid or landmark]", "[Photo ID and visible fact, or measured/witnessed evidence ID and result. State what the evidence verifies.]", "[C-01; exact criterion; disposition and scope limit]"),
    ], (1.45,2.65,2.4))
    doc.add_paragraph("[Address substantiated discrepancies and disposition as required. Keep unresolved verification items in the separate follow-up register. Material limitations that affect reliance remain in this report.]")
    doc.add_heading("5. Tests and attachments", 1)
    table(doc, "Test and supporting record index", ["ID / issuer / date", "Record and scope", "Result / supported finding"], [
        ("[A-01; issuer/date]", "[Record type, test scope, test method and witness]", "[Result or not available; F-01]"),
    ], (1.65,2.55,2.3))
    doc.add_heading("6. Inspection conclusion and issue controls", 1)
    doc.add_paragraph("[State which conditions were verified and which could not be determined. Document statutory notices or correction disposition where required. Record authorized distribution and applicable signature/seal only after licensed review.]")
    doc.add_heading("7. References", 1)
    doc.add_paragraph("[R-01] [Publisher / authority, title, edition or approval date, exact section/specification/detail, URL or controlled source].")
    doc.add_paragraph("[R-02] [Approved drawing set, sheet and revision or PAA, approval date, controlled locator].")
    doc.add_page_break()
    doc.add_heading("Appendix A. Photograph record", 1)
    caption(doc, "Figure", "[P-01: exact subject / location]")
    doc.add_paragraph("[Insert annotated working copy here. Keep the original intact in the job file.]")
    doc.add_paragraph("Source: [original filename, capture timestamp/time zone or not verified, camera direction, location/key-map mark or not established]. Supports [F-01].")
    doc.add_paragraph("[State what is visible and what requires a measurement, field observation or record.]")
    doc.add_heading("Appendix B. Supporting evidence", 1)
    doc.add_paragraph("[Attach approved drawing excerpts, accepted product data, field and test records or documentation index as appropriate. Use attachment IDs from Table 4.]")

def build(output):
    doc = Document()
    configure(doc)
    doc.core_properties.title = "TR1 / TR8 Inspection Report Template"
    doc.core_properties.author = FIRM
    cover(doc)
    indexes(doc)
    body(doc)
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, nargs="?", default=Path("templates/FLUSHING-INSPECTION-REPORT.docx"))
    args = parser.parse_args()
    build(args.output)
