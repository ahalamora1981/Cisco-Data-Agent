
import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

START = dt.date(2027, 1, 4)

NAVY, BLUE, LBLUE = "1F3864", "2E75B6", "DCE9F7"
GREY, DGREY, WHITE = "F2F2F2", "404040", "FFFFFF"
ORANGE, GREEN, AMBER, TEAL = "C55A11", "548235", "BF8F00", "2E7D74"
PB, SB = "7030A0", "A6A6A6"

thin = Side(style="thin", color="BFBFBF")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)

def fill(hexcolor):
    return PatternFill("solid", fgColor=hexcolor)

def band(ws, row, text, last_col="AB", color=NAVY, size=10, height=22):
    ws.merge_cells(f"A{row}:{last_col}{row}")
    c = ws[f"A{row}"]
    c.value = text
    c.font = Font(bold=True, size=size, color=WHITE, name="Calibri")
    c.fill = fill(color)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[row].height = height

def head(ws, row, labels, last_col="AB", height=30):
    for col, txt in labels.items():
        c = ws.cell(row=row, column=col, value=txt)
        c.font = Font(bold=True, size=9, color=WHITE, name="Calibri")
        c.fill = fill(BLUE)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BOX
    ws.row_dimensions[row].height = height

def cells(ws, row, first, last, bold=False, size=10, halign="left", bg=None, color=DGREY):
    for col in range(first, last + 1):
        c = ws.cell(row=row, column=col)
        c.border = BOX
        c.font = Font(bold=bold, size=size, name="Calibri", color=color)
        c.alignment = Alignment(horizontal=halign, vertical="center", wrap_text=True, indent=1)
        if bg:
            c.fill = fill(bg)

def put(ws, row, col, value, bold=False, size=10, halign="left", bg=None, color=DGREY, fmt=None):
    c = ws.cell(row=row, column=col, value=value)
    c.border = BOX
    c.font = Font(bold=bold, size=size, name="Calibri", color=color)
    c.alignment = Alignment(horizontal=halign, vertical="center", wrap_text=True, indent=1)
    if bg:
        c.fill = fill(bg)
    if fmt:
        c.number_format = fmt
    return c

def bullet(ws, row, text, first="B", last="AB"):
    ws.merge_cells(f"{first}{row}:{last}{row}")
    c = ws[f"{first}{row}"]
    c.value = text
    c.font = Font(size=10, name="Calibri", color=DGREY)
    c.alignment = Alignment(vertical="center", wrap_text=True, indent=1)
    c.fill = fill(GREY)
    for col in range(ws[f"{first}1"].column, ws[f"{last}1"].column + 1):
        ws.cell(row=row, column=col).border = BOX
        ws.cell(row=row, column=col).fill = fill(GREY)
    ws.row_dimensions[row].height = 16

# ------------------------------------------------------------------ data
PHASES = [
    ("P0", "Requirements analysis & data preparation", 4, 42, "42%", PB,
     "Signed-off requirements & scope baseline, approved Snowflake / VMES read-only access, "
     "curated drawing & report samples, agreed architecture and POC reuse plan."),
    ("P1", "Core framework, NL2SQL & human-in-the-loop UI", 8, 108, "26%", BLUE,
     "V1 - conversational NL2SQL over the quality data stack, secure read-only query execution, "
     "traceable answers, chart rendering, file review and correction by the user."),
    ("P2", "Multi-source deep analysis, knowledge base & reporting", 5, 57, "18%", BLUE,
     "V2 - multi-database and multi-format analysis, knowledge base retrieval with citation, "
     "report generation and export, scheduled e-mail output."),
    ("P3", "DFM drawing recognition & tolerance analysis", 4, 48, "15%", ORANGE,
     "V3 - drawing content location and detection, dimension and tolerance extraction into a "
     "structured dataset, classification board, tolerance analysis against SPC data."),
    ("P4", "Stabilization & delivery", 2, 24, "9%", GREEN,
     "Regional stable version - system test and UAT sign-off, performance and security hardening, "
     "production cutover, documentation and handover."),
]
MILESTONES = [
    (4, "M0", "Design & access sign-off", "29 Jan 27"),
    (12, "M1", "V1 minimum usable", "26 Mar 27"),
    (17, "M2", "V2 analysis & reporting", "30 Apr 27"),
    (21, "M3", "V3 feature complete", "28 May 27"),
    (23, "M4", "Regional stable version", "11 Jun 27"),
]
ROLES = [
    ("Tech Lead / AI Architect", "1.0",
     "Architecture and solution design, LLM and Vision model integration, secure query service, "
     "deep-analysis logic, DFM workflow integration, deployment, project management and reporting."),
    ("AI & Backend Engineer", "1.0",
     "Workflow framework, memory and vector store, prompt and tool registry, NL2SQL engine, "
     "multi-source ingestion, knowledge base retrieval, SPC database linkage, DevOps."),
    ("Frontend & Vision Engineer", "1.0",
     "Human-in-the-loop UI, traceability panel, visualisation, drawing detection and extraction, "
     "classification board, report generation, scheduler and e-mail output, accuracy tuning."),
]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
UTIL = [0.76, 0.89, 0.90, 0.92, 0.82, 0.95]
ASSUMPTIONS = [
    "A1  The existing proof of concept (chat UI, NL2SQL flow, drawing detector) is reused as the code base. A rebuild would add 60 to 80 person-days.",
    "A2  Snowflake and VMES read-only views, LLM API access and the deployment environment are available by the end of January 2027. A four-week delay pushes V1 out by three to four weeks.",
    "A3  Cisco IT provides an internal text and vision LLM. No model training or fine-tuning is included; drawing accuracy is met with prompt engineering plus human review.",
    "A4  Basic vector retrieval with source citation is sufficient for the knowledge base - no knowledge graph, no advanced re-ranking, no cross-site federation.",
    "A5  Two fixed report templates with Word / Excel export cover the reporting requirement. Each additional template adds about three person-days.",
    "A6  Single region, single tenant, English and Chinese UI. No high availability, disaster recovery or multi-tenant support in this phase.",
    "A7  Acceptance is by functional demonstration against the requirement table. No formal accuracy certification or third-party audit.",
]
RISKS = [
    ("Data access", "High",
     "Snowflake / VMES read-only provisioning and the security approval may exceed the January window and block NL2SQL validation.",
     "Approval started in week 1; local sample extract as a development fallback; escalated weekly against the V1 milestone."),
    ("Drawing accuracy", "High",
     "Dimension and tolerance extraction may not reach the accuracy level agreed with CQT, even after prompt tuning.",
     "Accuracy KPI and evaluation set fixed in January; visual workstream runs from February, not May; human correction accepted as the operating mode."),
    ("Capacity", "Medium",
     "Three people with no dedicated QA, analyst or project manager. The lead is fully loaded and is a single point of failure.",
     "Scope frozen after V2; the 46-day reserve is held unallocated; a part-time vision specialist for 20 days would remove the largest gap."),
]
OUT_OF_SCOPE = [
    "Model training, fine-tuning and large-scale annotation campaigns.",
    "Knowledge graph construction, advanced re-ranking, cross-site knowledge base federation.",
    "PowerPoint report builder, custom report designer, user-defined templates.",
    "Multi-region deployment, high availability, disaster recovery, multi-tenant support.",
    "Production hypercare, L1 / L2 support and operational SLA after the M4 handover.",
    "Any requirement added after the January scope baseline is signed off - handled through change control.",
]

TOTAL_PD = sum(p[3] for p in PHASES) + 20
WK_TOTAL = 23
CAP = 345
FLOAT = CAP - TOTAL_PD

# ------------------------------------------------------------------ sheet
wb = Workbook()
ws = wb.active
ws.title = "Overview"
ws.sheet_view.showGridLines = False

LAST = 28  # column AB
ws.column_dimensions["A"].width = 2
ws.column_dimensions["B"].width = 46
ws.column_dimensions["C"].width = 10
ws.column_dimensions["D"].width = 10
for col in range(5, 5 + WK_TOTAL):
    ws.column_dimensions[get_column_letter(col)].width = 2.7
ws.column_dimensions[get_column_letter(5 + WK_TOTAL)].width = 3
ws.column_dimensions[get_column_letter(LAST)].width = 38

WEEK_FIRST = 5
WEEK_LAST = WEEK_FIRST + WK_TOTAL - 1   # 27
MS_COL = LAST                            # 28

# --- title
ws.merge_cells(f"A1:{get_column_letter(LAST)}1")
c = ws["A1"]
c.value = "Mechanical Quality Data Analysis AI Agent  -  Implementation Effort & Timeline Overview"
c.font = Font(bold=True, size=17, color=WHITE, name="Calibri")
c.fill = fill(NAVY)
c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
ws.row_dimensions[1].height = 38

ws.merge_cells(f"A2:{get_column_letter(LAST)}2")
c = ws["A2"]
c.value = ("Cisco  |  Data Agent for cross-source quality analysis, knowledge base and reporting  +  "
           "DFM smart drawing recognition and tolerance analysis workflow")
c.font = Font(size=10, italic=True, color=WHITE, name="Calibri")
c.fill = fill(BLUE)
c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
ws.row_dimensions[2].height = 22

ws.merge_cells(f"A3:{get_column_letter(LAST)}3")
c = ws["A3"]
c.value = "Version 0.1  -  draft for review  |  Prepared 12 Dec 2026  |  Effort and timeline only; prices are not included"
c.font = Font(size=9, color=DGREY, name="Calibri")
c.alignment = Alignment(horizontal="right", vertical="center", indent=1)
ws.row_dimensions[3].height = 16

# --- information block
info = [
    ("Scope", "Conversational agent for NL2SQL and cross-source deep analysis over the quality data stack "
              "(Snowflake / VMES), knowledge base retrieval, visualisation and report generation; plus a DFM "
              "workflow that reads mechanical drawings, extracts dimensions and tolerances and links them to SPC data. "
              "Scope items 5 and 6 of the requirement list were withdrawn by the client and are covered inside item 4."),
    ("Delivered in", "5 phases, 5 releases, 23 working weeks"),
    ("Planned window", "04 January 2027  -  11 June 2027"),
    ("Total effort", f"{TOTAL_PD} person-days  |  3-person core team (1 lead, 2 engineers)  |  87% utilisation of available capacity"),
    ("Capacity", f"{CAP} person-days available at 3 FTE  ->  {FLOAT} person-days held as contingency ({FLOAT/CAP*100:.1f}%)"),
    ("Estimate accuracy", "-10% / +20%. The spread is driven by two things only: the drawing-recognition accuracy that CQT will accept, "
                          "and the date on which Snowflake / VMES read-only access is granted."),
    ("Estimating basis", "Effort derived from the eight requirement areas in the RFP workbook, using the existing proof of "
                         "concept as the starting code base and a 3-person delivery team."),
]
r = 5
for label, value in info:
    c = ws.cell(row=r, column=2, value=label)
    c.font = Font(bold=True, size=10, color=NAVY, name="Calibri")
    c.fill = fill(LBLUE)
    c.alignment = Alignment(vertical="center", indent=1)
    c.border = BOX
    ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=LAST)
    ws.cell(row=r, column=3, value=value).font = Font(size=10, color=DGREY, name="Calibri")
    ws.cell(row=r, column=3).alignment = Alignment(vertical="center", wrap_text=True, indent=1)
    for col in range(3, LAST + 1):
        ws.cell(row=r, column=col).border = BOX
    ws.row_dimensions[r].height = {"Scope": 40, "Estimating basis": 30, "Estimate accuracy": 30}.get(label, 18)
    r += 1

# --- gantt
r += 1
band(ws, r, "DELIVERY TIMELINE", get_column_letter(LAST))
r += 1
gh = r
head(ws, r, {2: "Phase / workstream", 3: "Effort (PD)", 4: "Duration",
             MS_COL: "Milestone"}, height=26)
for i in range(WK_TOTAL):
    col = WEEK_FIRST + i
    c = ws.cell(row=r, column=col, value=(START + dt.timedelta(weeks=i)).strftime("%d-%b"))
    c.font = Font(bold=True, size=7, color=WHITE, name="Calibri")
    c.fill = fill(BLUE)
    c.alignment = Alignment(horizontal="center", vertical="center", text_rotation=90)
    c.border = BOX
ws.row_dimensions[r].height = 44

r += 1
week = 0
gantt_rows = []
for code, name, wk, pd, pct, colour, outcome in PHASES:
    start_w, end_w = week, week + wk
    week = end_w
    put(ws, r, 2, f"{code}   {name}", bold=True, size=10, color=DGREY)
    put(ws, r, 3, pd, halign="center")
    put(ws, r, 4, f"{wk} weeks", halign="center")
    for w in range(start_w, end_w):
        c = ws.cell(row=r, column=WEEK_FIRST + w)
        c.fill = fill(colour)
        c.border = Border(left=Side(style="thin", color=WHITE), right=Side(style="thin", color=WHITE))
    put(ws, r, MS_COL, "")
    cells(ws, r, 2, MS_COL)
    ws.cell(row=r, column=2).value = f"{code}   {name}"
    ws.cell(row=r, column=2).font = Font(bold=True, size=10, color=DGREY, name="Calibri")
    ws.cell(row=r, column=2).alignment = Alignment(vertical="center", indent=1, wrap_text=True)
    ws.cell(row=r, column=3).value = pd
    ws.cell(row=r, column=3).alignment = Alignment(horizontal="center", vertical="center")
    ws.cell(row=r, column=4).value = f"{wk} weeks"
    ws.cell(row=r, column=4).alignment = Alignment(horizontal="center", vertical="center")
    for w in range(start_w, end_w):
        c = ws.cell(row=r, column=WEEK_FIRST + w)
        c.fill = fill(colour)
        c.border = Border(left=Side(style="thin", color=WHITE), right=Side(style="thin", color=WHITE))
    for w, tag, label, date in MILESTONES:
        if w == end_w:
            ws.cell(row=r, column=MS_COL).value = f"{tag}   {label}  ·  {date}"
            ws.cell(row=r, column=MS_COL).font = Font(bold=True, size=9, color=ORANGE, name="Calibri")
            ws.cell(row=r, column=MS_COL).alignment = Alignment(vertical="center", indent=1, wrap_text=True)
    ws.row_dimensions[r].height = 26
    gantt_rows.append(r)
    r += 1

# parallel + pm rows
put(ws, r, 2, "Visual workstream   (runs in parallel, February to May)", size=9, color=TEAL)
put(ws, r, 3, "incl.", halign="center")
put(ws, r, 4, "16 weeks", halign="center")
for w in range(4, 21):
    ws.cell(row=r, column=WEEK_FIRST + w).fill = fill("D6E9E6")
put(ws, r, MS_COL, "Supports P3 - takes pressure off the May peak", size=9, color=TEAL)
cells(ws, r, 2, MS_COL)
ws.cell(row=r, column=2).value = "Visual workstream   (parallel, February to May)"
ws.cell(row=r, column=2).font = Font(size=9, color=TEAL, name="Calibri")
ws.cell(row=r, column=2).alignment = Alignment(vertical="center", indent=1, wrap_text=True)
ws.cell(row=r, column=3).value = "incl."
ws.cell(row=r, column=3).alignment = Alignment(horizontal="center", vertical="center")
ws.cell(row=r, column=4).value = "Feb-May"
ws.cell(row=r, column=4).alignment = Alignment(horizontal="center", vertical="center")
for w in range(4, 21):
    ws.cell(row=r, column=WEEK_FIRST + w).fill = fill("D6E9E6")
ws.cell(row=r, column=MS_COL).value = "De-risks the DFM peak in May"
ws.cell(row=r, column=MS_COL).alignment = Alignment(vertical="center", indent=1, wrap_text=True)
ws.cell(row=r, column=MS_COL).font = Font(size=9, color=TEAL, name="Calibri")
ws.row_dimensions[r].height = 18
r += 1

put(ws, r, 2, "Project management & governance   (cross-cycle)", size=9, color=DGREY)
put(ws, r, 3, 20, halign="center")
put(ws, r, 4, "23 weeks", halign="center")
for w in range(0, WK_TOTAL):
    ws.cell(row=r, column=WEEK_FIRST + w).fill = fill("D9D9D9")
put(ws, r, MS_COL, "Weekly status, change control, quality gates", size=9, color=DGREY)
cells(ws, r, 2, MS_COL)
ws.cell(row=r, column=2).value = "Project management & governance   (cross-cycle)"
ws.cell(row=r, column=2).font = Font(size=9, color=DGREY, name="Calibri")
ws.cell(row=r, column=2).alignment = Alignment(vertical="center", indent=1, wrap_text=True)
ws.cell(row=r, column=3).value = 20
ws.cell(row=r, column=3).alignment = Alignment(horizontal="center", vertical="center")
ws.cell(row=r, column=4).value = "23 weeks"
ws.cell(row=r, column=4).alignment = Alignment(horizontal="center", vertical="center")
for w in range(0, WK_TOTAL):
    ws.cell(row=r, column=WEEK_FIRST + w).fill = fill("D9D9D9")
ws.cell(row=r, column=MS_COL).alignment = Alignment(vertical="center", indent=1, wrap_text=True)
ws.row_dimensions[r].height = 18
r += 1

# total row
put(ws, r, 2, "TOTAL", bold=True, size=11, color=WHITE, bg=NAVY)
put(ws, r, 3, TOTAL_PD, bold=True, size=11, color=WHITE, bg=NAVY, halign="center")
put(ws, r, 4, "23 weeks", bold=True, size=11, color=WHITE, bg=NAVY, halign="center")
ws.merge_cells(start_row=r, start_column=MS_COL, end_row=r, end_column=LAST)
put(ws, r, MS_COL, f"5 releases  |  {FLOAT} person-days contingency", bold=True, size=10, color=WHITE, bg=NAVY)
for col in range(5, MS_COL):
    ws.cell(row=r, column=col).fill = fill(NAVY)
    ws.cell(row=r, column=col).border = BOX
ws.row_dimensions[r].height = 22

# --- phase outcomes
r += 2
band(ws, r, "WHAT EACH PHASE DELIVERS", get_column_letter(LAST))
r += 1
head(ws, r, {2: "Phase", 3: "Effort (PD)", 4: "% of total"}, height=24)
ws.merge_cells(start_row=r, start_column=5, end_row=r, end_column=LAST)
for col in range(5, LAST + 1):
    ws.cell(row=r, column=col).fill = fill(BLUE)
    ws.cell(row=r, column=col).border = BOX
c = ws.cell(row=r, column=5, value="Key outcome at the end of the phase")
c.font = Font(bold=True, size=9, color=WHITE, name="Calibri")
c.alignment = Alignment(horizontal="center", vertical="center")
r += 1
for code, name, wk, pd, pct, colour, outcome in PHASES:
    put(ws, r, 2, f"{code}   {name}", bold=True, size=10, color=DGREY)
    put(ws, r, 3, pd, halign="center")
    put(ws, r, 4, f"{pd/TOTAL_PD*100:.1f}%", halign="center")
    ws.merge_cells(start_row=r, start_column=5, end_row=r, end_column=LAST)
    put(ws, r, 5, outcome, size=9, color=DGREY)
    for col in range(5, LAST + 1):
        ws.cell(row=r, column=col).border = BOX
    ws.cell(row=r, column=2).border = BOX
    ws.cell(row=r, column=3).border = BOX
    ws.cell(row=r, column=4).border = BOX
    ws.row_dimensions[r].height = 34
    r += 1

# --- team
r += 2
band(ws, r, "TEAM AND CAPACITY", get_column_letter(LAST))
r += 1
head(ws, r, {2: "Role (3-person core team)", 3: "Avg FTE", 4: "Peak FTE"}, height=22)
ws.merge_cells(start_row=r, start_column=5, end_row=r, end_column=LAST)
for col in range(5, LAST + 1):
    ws.cell(row=r, column=col).fill = fill(BLUE)
    ws.cell(row=r, column=col).border = BOX
c = ws.cell(row=r, column=5, value="Responsibility")
c.font = Font(bold=True, size=9, color=WHITE, name="Calibri")
c.alignment = Alignment(horizontal="center", vertical="center")
r += 1
PEAK = {"Tech Lead / AI Architect": 1.0, "AI & Backend Engineer": 1.0, "Frontend & Vision Engineer": 0.96}
for name, fte, resp in ROLES:
    put(ws, r, 2, name, bold=True, size=10, color=DGREY)
    put(ws, r, 3, float(fte), halign="center", fmt="0.0")
    put(ws, r, 4, PEAK[name], halign="center", fmt="0.00")
    ws.merge_cells(start_row=r, start_column=5, end_row=r, end_column=LAST)
    put(ws, r, 5, resp, size=9, color=DGREY)
    for col in range(5, LAST + 1):
        ws.cell(row=r, column=col).border = BOX
    ws.row_dimensions[r].height = 32
    r += 1

r += 1
put(ws, r, 2, "Utilisation by month", bold=True, size=10, color=NAVY, bg=LBLUE)
put(ws, r, 3, "", bg=LBLUE)
put(ws, r, 4, "", bg=LBLUE)
for i, (m, u) in enumerate(zip(MONTHS, UTIL)):
    a = 5 + i * 3
    b = a + 2
    ws.merge_cells(start_row=r, start_column=a, end_row=r, end_column=b)
    tone = "FFC7CE" if u >= 0.92 else ("FFEB9C" if u >= 0.89 else "C6EFCE")
    c = ws.cell(row=r, column=a, value=f"{m}  {u*100:.0f}%")
    c.font = Font(bold=True, size=9, color=DGREY, name="Calibri")
    c.alignment = Alignment(horizontal="center", vertical="center")
    for col in range(a, b + 1):
        ws.cell(row=r, column=col).fill = fill(tone)
        ws.cell(row=r, column=col).border = BOX
tail = 5 + len(MONTHS) * 3
ws.merge_cells(start_row=r, start_column=tail, end_row=r, end_column=LAST)
put(ws, r, tail, "Peak 95% in June; April and June have no second buffer behind them.", size=9, color=DGREY, bg=LBLUE)
for col in range(tail, LAST + 1):
    ws.cell(row=r, column=col).border = BOX
    ws.cell(row=r, column=col).fill = fill(LBLUE)
ws.row_dimensions[r].height = 20

# --- assumptions
r += 2
band(ws, r, "KEY ASSUMPTIONS  -  the estimate holds while these hold", get_column_letter(LAST))
r += 1
for a in ASSUMPTIONS:
    bullet(ws, r, a)
    ws.row_dimensions[r].height = 18
    r += 1

# --- risks
r += 2
band(ws, r, "KEY RISKS", get_column_letter(LAST))
r += 1
head(ws, r, {2: "Risk", 3: "Level"}, height=22)
ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=5)
ws.merge_cells(start_row=r, start_column=6, end_row=r, end_column=16)
ws.merge_cells(start_row=r, start_column=17, end_row=r, end_column=LAST)
for col, txt in ((3, "Level"), (6, "Description"), (17, "Response")):
    c = ws.cell(row=r, column=col, value=txt)
    c.font = Font(bold=True, size=9, color=WHITE, name="Calibri")
    c.alignment = Alignment(horizontal="center", vertical="center")
for col in range(2, LAST + 1):
    ws.cell(row=r, column=col).fill = fill(BLUE)
    ws.cell(row=r, column=col).border = BOX
r += 1
for name, level, desc, resp in RISKS:
    put(ws, r, 2, name, bold=True, size=10, color=DGREY)
    ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=5)
    c = put(ws, r, 3, level, halign="center", bold=True, size=9)
    c.fill = fill({"High": "FFC7CE", "Medium": "FFEB9C", "Low": "C6EFCE"}[level])
    ws.merge_cells(start_row=r, start_column=6, end_row=r, end_column=16)
    put(ws, r, 6, desc, size=9)
    ws.merge_cells(start_row=r, start_column=17, end_row=r, end_column=LAST)
    put(ws, r, 17, resp, size=9)
    for col in range(2, LAST + 1):
        ws.cell(row=r, column=col).border = BOX
    ws.row_dimensions[r].height = 40
    r += 1

# --- out of scope
r += 2
band(ws, r, "NOT INCLUDED IN THIS ESTIMATE", get_column_letter(LAST))
r += 1
for t in OUT_OF_SCOPE:
    bullet(ws, r, "-   " + t)
    ws.row_dimensions[r].height = 16
    r += 1

# --- footer
r += 1
ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=LAST)
c = ws.cell(row=r, column=2,
            value="Detail behind this overview (task-level WBS, role loading, full risk register, basis of estimate) is available on request. "
                  "Effort is stated in person-days and excludes price.")
c.font = Font(size=9, italic=True, color=DGREY, name="Calibri")
c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
ws.row_dimensions[r].height = 28

ws.freeze_panes = "A5"
ws.page_setup.orientation = "landscape"
ws.page_setup.paperSize = ws.PAPERSIZE_A3
ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.page_setup.fitToWidth = 1
ws.page_setup.fitToHeight = 2
ws.print_options.horizontalCentered = True

out = "Cisco_Mechanical_Quality_Data_Analysis_Agent_Estimate_Overview.xlsx"
wb.save(out)
print("saved:", out, "| total", TOTAL_PD, "| float", FLOAT, "| rows", r)
