import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# 1. Generate Transformer Schematic Diagram using Matplotlib
def generate_schematic():
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Title
    ax.text(5, 9.2, "SINGLE-PHASE TRANSFORMER SCHEMATIC DIAGRAM", fontsize=14, fontweight='bold', ha='center', color='#0f172a')
    
    # Primary Winding (Left Sine wave / coils)
    y = np.linspace(2, 7, 100)
    x_pri = 2.5 + 0.3 * np.sin(4 * np.pi * y)
    ax.plot(x_pri, y, color='#2563eb', linewidth=2.5, label='Primary Winding (N1)')
    
    # Secondary Winding (Right Sine wave / coils)
    x_sec = 7.5 + 0.3 * np.sin(4 * np.pi * y)
    ax.plot(x_sec, y, color='#dc2626', linewidth=2.5, label='Secondary Winding (N2)')
    
    # Iron Core (Three parallel vertical lines in the middle)
    core_x = [4.7, 5.0, 5.3]
    for cx in core_x:
        ax.plot([cx, cx], [1.5, 7.5], color='#475569', linewidth=4, solid_capstyle='butt')
        
    # AC Source Terminals & Connections (Left)
    ax.plot([1.0, 2.3], [7.0, 7.0], color='#1e293b', linewidth=2)
    ax.plot([1.0, 2.3], [2.0, 2.0], color='#1e293b', linewidth=2)
    ax.text(0.8, 4.5, "V1\n(AC Input)", fontsize=11, fontweight='bold', va='center', ha='right', color='#1e293b')
    
    # Load Terminals & Connections (Right)
    ax.plot([7.7, 9.0], [7.0, 7.0], color='#1e293b', linewidth=2)
    ax.plot([7.7, 9.0], [2.0, 2.0], color='#1e293b', linewidth=2)
    ax.text(9.2, 4.5, "V2\n(Load / Output)", fontsize=11, fontweight='bold', va='center', ha='left', color='#1e293b')
    
    # Labels & Annotations
    ax.text(2.5, 7.8, "Primary (N1)\nTurns", fontsize=10, ha='center', fontweight='bold', color='#2563eb')
    ax.text(7.5, 7.8, "Secondary (N2)\nTurns", fontsize=10, ha='center', fontweight='bold', color='#dc2626')
    ax.text(5.0, 8.0, "Laminated Iron Core", fontsize=10, ha='center', fontweight='bold', color='#475569')
    
    # Magnetic Flux Arrow
    ax.annotate('', xy=(5.5, 4.5), xytext=(4.5, 4.5),
                arrowprops=dict(facecolor='#059669', edgecolor='#059669', shrink=0.05, width=2, headwidth=8))
    ax.text(5.0, 4.8, "Magnetic Flux (Φ)", fontsize=10, ha='center', color='#059669', fontweight='bold')

    plt.tight_layout()
    plt.savefig('transformer_schematic.png', dpi=300, bbox_inches='tight')
    plt.close()

generate_schematic()

# 2. Generate Excel Engineering Calculator & Schematic Grid
wb = openpyxl.Workbook()

# Sheet 1: Transformer Specifications & Calculator
ws1 = wb.active
ws1.title = "Transformer Design"
ws1.views.sheetView[0].showGridLines = True

# Styling definitions
font_title = Font(name="Calibri", size=16, bold=True, color="FFFFFF")
font_header = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
font_bold = Font(name="Calibri", size=11, bold=True, color="000000")
font_normal = Font(name="Calibri", size=11, color="000000")

fill_title = PatternFill(start_color="1e293b", end_color="1e293b", fill_type="solid")
fill_header = PatternFill(start_color="2563eb", end_color="2563eb", fill_type="solid")
fill_accent = PatternFill(start_color="f1f5f9", end_color="f1f5f9", fill_type="solid")

align_center = Alignment(horizontal="center", vertical="center")
align_left = Alignment(horizontal="left", vertical="center")
align_right = Alignment(horizontal="right", vertical="center")

border_thin = Border(
    left=Side(style='thin', color='cbd5e1'),
    right=Side(style='thin', color='cbd5e1'),
    top=Side(style='thin', color='cbd5e1'),
    bottom=Side(style='thin', color='cbd5e1')
)

# Title Block
ws1.merge_cells("A1:E1")
ws1["A1"] = "SINGLE-PHASE TRANSFORMER ENGINEERING DESIGN & CALCULATOR"
ws1["A1"].font = font_title
ws1["A1"].fill = fill_title
ws1["A1"].alignment = align_center
ws1.row_dimensions[1].height = 40

# Section 1: Input Parameters
ws1.merge_cells("A3:C3")
ws1["A3"] = "1. Design Input Parameters"
ws1["A3"].font = font_bold
ws1["A3"].fill = fill_accent

headers_in = ["Parameter", "Symbol", "Value", "Unit"]
for col_idx, h in enumerate(headers_in, start=1):
    cell = ws1.cell(row=4, column=col_idx, value=h)
    cell.font = font_header
    cell.fill = fill_header
    cell.alignment = align_center

inputs = [
    ("Primary Voltage", "V1", 230, "V"),
    ("Secondary Voltage", "V2", 24, "V"),
    ("Rated Apparent Power", "S", 1000, "VA"),
    ("Frequency", "f", 50, "Hz"),
    ("Max Core Magnetic Flux Density", "B_max", 1.2, "T"),
    ("Core Area Factor / Iron Stack", "Ai", 0.0015, "m²")
]

for row_idx, data in enumerate(inputs, start=5):
    ws1.cell(row=row_idx, column=1, value=data[0]).font = font_normal
    ws1.cell(row=row_idx, column=2, value=data[1]).font = font_bold
    ws1.cell(row=row_idx, column=2).alignment = align_center
    c = ws1.cell(row=row_idx, column=3, value=data[2])
    c.font = font_normal
    c.alignment = align_right
    ws1.cell(row=row_idx, column=4, value=data[3]).font = font_normal
    ws1.cell(row=row_idx, column=4).alignment = align_center
    for c_idx in range(1, 5):
        ws1.cell(row=row_idx, column=c_idx).border = border_thin

# Section 2: Calculated Outputs
ws1.merge_cells("A12:C12")
ws1["A12"] = "2. Calculated Design Outputs"
ws1["A12"].font = font_bold
ws1["A12"].fill = fill_accent

headers_out = ["Output Metric", "Symbol", "Formula / Calculation", "Value", "Unit"]
for col_idx, h in enumerate(headers_out, start=1):
    cell = ws1.cell(row=13, column=col_idx, value=h)
    cell.font = font_header
    cell.fill = fill_header
    cell.alignment = align_center

outputs = [
    ("Turns Ratio", "a", "V1 / V2", "=C5/C6", "Ratio"),
    ("Primary Turns", "N1", "V1 / (4.42 * f * B_max * Ai)", "=ROUND((C5*1)/(4.42*C8*C7*C9), 0)", "Turns"),
    ("Secondary Turns", "N2", "N1 / a", "=ROUND(C15/C14, 0)", "Turns"),
    ("Primary Rated Current", "I1", "S / V1", "=C7/C5", "A"),
    ("Secondary Rated Current", "I2", "S / V2", "=C7/C6", "A"),
    ("Core Cross-Sectional Area", "Ai", "Input Core Area", "=C10", "m²"),
    ("Estimated Efficiency", "η", "Assigned / Estimated", 95.5, "%")
]

for row_idx, data in enumerate(outputs, start=14):
    ws1.cell(row=row_idx, column=1, value=data[0]).font = font_normal
    ws1.cell(row=row_idx, column=2, value=data[1]).font = font_bold
    ws1.cell(row=row_idx, column=2).alignment = align_center
    ws1.cell(row=row_idx, column=3, value=data[2]).font = font_normal
    c_val = ws1.cell(row=row_idx, column=4, value=data[3])
    c_val.font = font_bold
    c_val.alignment = align_right
    ws1.cell(row=row_idx, column=5, value=data[4]).font = font_normal
    ws1.cell(row=row_idx, column=5).alignment = align_center
    for c_idx in range(1, 6):
        ws1.cell(row=row_idx, column=c_idx).border = border_thin

# Sheet 2: ASCII Schematic Grid representation
ws2 = wb.create_sheet(title="Schematic ASCII Grid")
ws2.views.sheetView[0].showGridLines = True

ws2.merge_cells("A1:K1")
ws2["A1"] = "TRANSFORMER SCHEMATIC CELL-BASED LAYOUT"
ws2["A1"].font = font_title
ws2["A1"].fill = fill_title
ws2["A1"].alignment = align_center
ws2.row_dimensions[1].height = 40

ascii_art = [
    "",
    "       AC Input (V1)                 Iron Core (Φ)               AC Output / Load (V2)",
    "        +-------+                     |     |                     +-------+",
    "        |       |                     |     |                     |       |",
    "   ---o-+       +-o---               ==     ==               ---o-+       +-o---",
    "      |           |                  ==     ==                  |           |",
    "      |  Primary  |                  ==     ==                  | Secondary |",
    "      |  Winding  |                  ==     ==                  |  Winding  |",
    "      |   (N1)    |                  ==     ==                  |   (N2)    |",
    "      |           |                  ==     ==                  |           |",
    "   ---o-+       +-o---               ==     ==               ---o-+       +-o---",
    "        |       |                     |     |                     |       |",
    "        +-------+                     |     |                     +-------+",
    "",
    "   [ Notes: Laminated silicon steel core, magnetic flux coupling via Faraday's Law of Induction ]"
]

for r_idx, line in enumerate(ascii_art, start=3):
    cell = ws2.cell(row=r_idx, column=1, value=line)
    cell.font = Font(name="Courier New", size=10, bold=True, color="0f172a")

# Auto-fit column widths
for ws in [ws1, ws2]:
    for col in ws.columns:
        max_len = max(len(str(cell.value or '')) for cell in col)
        col_letter = get_column_letter(col[0].column)
        ws.column_dimensions[col_letter].width = max(max_len + 4, 12)

wb.save("Transformer_Design_and_Schematic.xlsx")
print("Workbook and schematic generated successfully.")
