import os
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

pdf_path = "/data/home/.openclaw/workspace/voter_eligibility_presentation.pdf"
doc = SimpleDocTemplate(pdf_path, pagesize=landscape(letter),
                        rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    'TitleStyle',
    parent=styles['Heading1'],
    fontName='Helvetica-Bold',
    fontSize=26,
    leading=32,
    textColor=colors.HexColor('#1E3A8A'),
    alignment=0
)

subtitle_style = ParagraphStyle(
    'SubtitleStyle',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=16,
    leading=22,
    textColor=colors.HexColor('#4B5563')
)

heading_style = ParagraphStyle(
    'HeadingStyle',
    parent=styles['Heading2'],
    fontName='Helvetica-Bold',
    fontSize=20,
    leading=26,
    textColor=colors.HexColor('#1E3A8A'),
    spaceAfter=15
)

body_style = ParagraphStyle(
    'BodyStyle',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=13,
    leading=18,
    textColor=colors.HexColor('#1F2937'),
    spaceAfter=8
)

bullet_style = ParagraphStyle(
    'BulletStyle',
    parent=body_style,
    leftIndent=20,
    bulletIndent=10,
    spaceAfter=6
)

story = []

# Slide 1: Title Slide
story.append(Spacer(1, 40))
story.append(Paragraph("Voter Eligibility Verification System", title_style))
story.append(Spacer(1, 10))
story.append(Paragraph("Project Report & Implementation in C (24CS1511 Programming Practices)", subtitle_style))
story.append(Spacer(1, 40))
story.append(Paragraph("<b>Submitted by:</b> Student Project Team", body_style))
story.append(Paragraph("<b>Language:</b> C99 (Standard Library)", body_style))
story.append(Paragraph("<b>Course:</b> Programming Practices Laboratory Using C", body_style))
story.append(PageBreak())

# Slide 2: Introduction & Problem Statement
story.append(Paragraph("1. Introduction & Problem Statement", heading_style))
story.append(Paragraph("<b>The Problem:</b>", body_style))
story.append(Paragraph("• Traditional manual voter eligibility verification is slow, error-prone, and inconsistent.", bullet_style))
story.append(Paragraph("• Different officials may handle identical applicant details with varied outcomes.", bullet_style))
story.append(Spacer(1, 10))
story.append(Paragraph("<b>The Solution:</b>", body_style))
story.append(Paragraph("• Automates eligibility checks via a robust command-line program written in C.", bullet_style))
story.append(Paragraph("• Enforces identical criteria uniformly for every applicant.", bullet_style))
story.append(Paragraph("• Rejects invalid inputs (e.g. impossible dates, empty IDs) before applying rules.", bullet_style))
story.append(Paragraph("• Explains every decision with a clear, transparent reason.", bullet_style))
story.append(PageBreak())

# Slide 3: System Architecture & Layers
story.append(Paragraph("2. System Architecture & Flow", heading_style))
story.append(Paragraph("The system is structured into five distinct modular layers:", body_style))
story.append(Paragraph("<b>1. Input Layer (Presentation):</b> Collects name, voter ID, DOB, and yes/no criteria.", bullet_style))
story.append(Paragraph("<b>2. Validation Layer:</b> Validates date-month-year combinations, leap years, and non-empty IDs.", bullet_style))
story.append(Paragraph("<b>3. Rules Engine:</b> Evaluates Age (>=18), Citizenship, Residency, and Disqualification in strict sequence.", bullet_style))
story.append(Paragraph("<b>4. Data Store Layer:</b> Looks up Voter ID against the voter roll array (e.g. VID1001, VID1002, VID1003).", bullet_style))
story.append(Paragraph("<b>5. Report Layer:</b> Generates and prints the final outcome with structured reasoning.", bullet_style))
story.append(PageBreak())

# Slide 4: Core Modules Breakdown
story.append(Paragraph("3. Core Modules & Responsibilities", heading_style))
data = [
    [Paragraph("<b>Module</b>", body_style), Paragraph("<b>Responsibility</b>", body_style), Paragraph("<b>Output</b>", body_style)],
    [Paragraph("Input", body_style), Paragraph("Reads answers from keyboard, re-prompts until valid", body_style), Paragraph("Raw fields", body_style)],
    [Paragraph("Validation", body_style), Paragraph("Rejects empty IDs and invalid/future dates (leap years)", body_style), Paragraph("Accepted values", body_style)],
    [Paragraph("Age", body_style), Paragraph("Calculates whole years from DOB to current date", body_style), Paragraph("Age in years", body_style)],
    [Paragraph("Rules Engine", body_style), Paragraph("Runs Age, Citizen, Resident, Disqualified checks in order", body_style), Paragraph("Pass / Fail reason", body_style)],
    [Paragraph("Data Store", body_style), Paragraph("Searches voter roll array for existing voter ID", body_style), Paragraph("Found / Not found", body_style)],
    [Paragraph("Report", body_style), Paragraph("Formats and prints Name, ID, Result, and Reason", body_style), Paragraph("Formatted Report", body_style)]
]
t = Table(data, colWidths=[120, 360, 160])
t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#DBEAFE')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
    ('ALIGN', (0,0), (-1,-1), 'LEFT'),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ('TOPPADDING', (0,0), (-1,-1), 6),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#D1D5DB'))
]))
story.append(t)
story.append(PageBreak())

# Slide 5: Code Implementation Highlights
story.append(Paragraph("4. Code Implementation Highlights", heading_style))
story.append(Paragraph("<b>Data Structures & Enums:</b>", body_style))
story.append(Paragraph("• <code>Status</code> enum: <code>NOT_ELIGIBLE</code>, <code>ELIGIBLE_NEW</code>, <code>ALREADY_REGISTERED</code>.", bullet_style))
story.append(Paragraph("• <code>Voter</code> struct: stores name, voter ID, DOB integers, and char flags for citizen/resident/disqualified.", bullet_style))
story.append(Spacer(1, 10))
story.append(Paragraph("<b>Rule Order Precedence:</b>", body_style))
story.append(Paragraph("• Age < 18 -> Not Eligible ('Age is below 18')", bullet_style))
story.append(Paragraph("• Not a citizen / resident -> Not Eligible", bullet_style))
story.append(Paragraph("• Disqualified -> Not Eligible ('Disqualified or convicted')", bullet_style))
story.append(Paragraph("• On voter roll -> Already Registered", bullet_style))
story.append(Paragraph("• Note: Disqualification is checked before voter roll lookup (ensures criminal flags override roll presence).", bullet_style))
story.append(PageBreak())

# Slide 6: Testing & Results
story.append(Paragraph("5. Testing & Test Cases", heading_style))
story.append(Paragraph("<b>Test Suite Summary:</b>", body_style))
story.append(Paragraph("• 13 comprehensive test cases (TC01 to TC13) executed via POSIX shell script.", bullet_style))
story.append(Paragraph("• Covers boundary ages (turning 18 today vs tomorrow), leap-day birth dates, invalid dates (31 Feb), future dates, empty IDs, and rule overrides.", bullet_style))
story.append(Spacer(1, 10))
story.append(Paragraph("<b>Results:</b>", body_style))
story.append(Paragraph("• <b>13 of 13 test cases PASSED (100% success rate).</b>", bullet_style))
story.append(Paragraph("• All validation checks, age boundary logic, and rule priorities behaved exactly as designed.", bullet_style))
story.append(PageBreak())

# Slide 7: Conclusion & Future Scope
story.append(Paragraph("6. Conclusion & Future Scope", heading_style))
story.append(Paragraph("<b>Conclusion:</b>", body_style))
story.append(Paragraph("• Successfully delivered a modular, reliable C program for voter eligibility verification.", bullet_style))
story.append(Paragraph("• Eliminates human bias and inconsistencies through automated validation and rule sequencing.", bullet_style))
story.append(Spacer(1, 10))
story.append(Paragraph("<b>Future Enhancements:</b>", body_style))
story.append(Paragraph("• Persistent database or file storage for the voter roll.", bullet_style))
story.append(Paragraph("• Web or graphical user interface (GUI) development.", bullet_style))
story.append(Paragraph("• Integration with official identity verification APIs.", bullet_style))

doc.build(story)
print("PDF presentation generated successfully.")
