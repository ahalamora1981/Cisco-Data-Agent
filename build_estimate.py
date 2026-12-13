
import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.pagebreak import Break

START = dt.date(2027, 1, 4)   # W1 Monday

NAVY   = "1F3864"
BLUE   = "2E75B6"
LBLUE  = "DCE9F7"
GREY   = "F2F2F2"
DGREY  = "404040"
WHITE  = "FFFFFF"
ORANGE = "C55A11"
GREEN  = "548235"
RED    = "C00000"
AMBER  = "BF8F00"

thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)

def hdr(ws, row, cols, fill=BLUE, size=10):
    for i, c in enumerate(cols, start=1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = Font(bold=True, color=WHITE, size=size, name="Calibri")
        cell.fill = PatternFill("solid", fgColor=fill)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BORDER
    ws.row_dimensions[row].height = 30

def style_row(ws, row, ncols, fill=None, bold=False, size=10, wrap=True):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = Font(bold=bold, size=size, name="Calibri", color=DGREY)
        cell.border = BORDER
        cell.alignment = Alignment(vertical="top", wrap_text=wrap)
        if fill:
            cell.fill = PatternFill("solid", fgColor=fill)

def widths(ws, spec):
    for col, w in spec.items():
        ws.column_dimensions[col].width = w

# ---------------------------------------------------------------- DATA
ROLES = ["Lead", "Eng A", "Eng B"]
ROLE_NAME = {
    "Lead":  "Tech Lead / AI Architect (project owner, also PM)",
    "Eng A": "AI & Backend Engineer",
    "Eng B": "Frontend & Vision Engineer",
}

# phase -> (start, end, months)
PH = {
    "P0": (dt.date(2027,1,4),  dt.date(2027,1,29),  {"Jan": 1.0}),
    "P1": (dt.date(2027,2,1),  dt.date(2027,3,26),  {"Feb": 50/108, "Mar": 58/108}),
    "P2": (dt.date(2027,3,29), dt.date(2027,4,30),  {"Apr": 1.0}),
    "P3": (dt.date(2027,5,3),  dt.date(2027,5,28),  {"May": 1.0}),
    "P4": (dt.date(2027,5,31), dt.date(2027,6,11),  {"Jun": 1.0}),
    "PM": (dt.date(2027,1,4),  dt.date(2027,6,11),  None),
}
PM_SPREAD = {"Jan":20, "Feb":20, "Mar":23, "Apr":22, "May":21, "Jun":9}
PM_TOTAL_DAYS = sum(PM_SPREAD.values())

PHASE_TITLE = {
    "P0": "P0 - Requirements Analysis & Data Preparation",
    "P1": "P1 - Core Framework, NL2SQL & HITL UI",
    "P2": "P2 - Multi-source Deep Analysis, Knowledge Base & Reporting",
    "P3": "P3 - DFM Drawing Recognition & Tolerance Analysis",
    "P4": "P4 - Stabilization & Delivery",
    "PM": "PM - Project Management & Governance (cross-cycle)",
}

# (wbs, phase, ref, task, deliverable, {role: pd})
TASKS = [
 ("P0.1","P0","1, 2, 3, 4, 7, 8","Requirement clarification & RFP alignment; scope baseline incl. written confirmation of deleted scope items 5 / 6",
  "Signed-off requirements spec & scope baseline", {"Lead":3, "Eng A":4}),
 ("P0.2","P0","3, 4, 7","Data source discovery; Snowflake / VMES read-only view access & security approval workflow",
  "Data access matrix, approved read-only views", {"Lead":4, "Eng A":5}),
 ("P0.3","P0","4, 7","Data & sample preparation (CQT drawings, SPC reports, knowledge base corpus)",
  "Curated sample dataset & KB corpus", {"Eng B":8}),
 ("P0.4","P0","All","Solution architecture, LLM / Vision model selection, POC codebase audit & reuse plan",
  "Solution architecture & reuse plan", {"Lead":5, "Eng A":2}),
 ("P0.5","P0","All","Design review, gap analysis vs. requirements & sign-off (M0)",
  "Reviewed design package, M0 sign-off", {"Lead":3, "Eng B":3}),
 ("P0.6","P0","-","Project setup, detailed plan, repository & development environment provisioning",
  "Project plan, repo, dev environment", {"Lead":2, "Eng A":3}),

 ("P1.1","P1","1","Framework hardening on top of POC: chatflow / workflow engine, workflow state & session persistence",
  "Workflow runtime", {"Lead":8, "Eng A":4}),
 ("P1.2","P1","1","Conversation history & memory management (local storage + periodic summarisation) and vector store (pgvector)",
  "Memory layer & vector store", {"Eng A":8}),
 ("P1.3","P1","1","Prompt template library & tool / skill registration mechanism",
  "Template & tool registry", {"Eng A":5}),
 ("P1.4","P1","2","LLM integration & validation: Cisco internal LLM + Vision LLM adapter, rate-limit / fallback handling, thin evaluation set",
  "LLM adapter & capability evaluation report", {"Lead":9}),
 ("P1.5","P1","1","Human-in-the-loop UI: file upload / download, result review, edit, comment, data tables",
  "Enhanced chat UI", {"Eng B":15}),
 ("P1.6","P1","3","NL2SQL engine: schema introspection, SQL generation, validation & self-repair",
  "NL2SQL module", {"Eng A":13}),
 ("P1.7","P1","3","Trustworthiness: generation logic & raw-data traceability panel",
  "Traceability panel", {"Eng B":6}),
 ("P1.8","P1","3","Secure read-only query execution service & connection management (Snowflake / VMES)",
  "Read-only query service", {"Lead":9}),
 ("P1.9","P1","3","Data visualisation: chart rendering & reviewable dashboard",
  "Visualisation module", {"Eng B":6}),
 ("P1.10","P1","-","DevOps: environments, CI/CD, logging & monitoring baseline",
  "CI/CD pipeline", {"Eng A":6}),
 ("P1.11","P1","7","Visual workstream A (starts in parallel from Feb): drawing content locate & detection box, Vision LLM prompt engineering",
  "Detection prototype", {"Eng B":6}),
 ("P1.12","P1","All","Integration test, defect fixing, V1 release & demo package (M1)",
  "V1 - minimum usable release", {"Lead":5, "Eng A":4, "Eng B":4}),

 ("P2.1","P2","4","Multi-source & multi-format ingestion (multiple DBs, knowledge base, Excel / CSV / PDF / report files)",
  "Ingestion framework", {"Lead":4, "Eng A":8}),
 ("P2.2","P2","4","Deep analysis capability: analysis templates, multi-source correlation, mining logic",
  "Analysis template library", {"Lead":8, "Eng A":2}),
 ("P2.3","P2","4","Knowledge base build & retrieval with source citation",
  "KB & retrieval service", {"Eng A":8}),
 ("P2.4","P2","8","Report generation & export (2 templates, Word / Excel)",
  "Report generator", {"Eng B":9}),
 ("P2.5","P2","8","Scheduled / recurring tasks and e-mail notification output",
  "Scheduler module", {"Eng B":4}),
 ("P2.6","P2","7","Visual workstream B (parallel): content extraction & structuring - dimension / tolerance OCR to structured dataset",
  "Extraction module v1", {"Eng B":5}),
 ("P2.7","P2","All","Integration test, defect fixing, V2 release (M2)",
  "V2 release", {"Lead":3, "Eng A":3, "Eng B":3}),

 ("P3.1","P3","7","Content extraction & structuring finalisation (OCR to structured dataset)",
  "Structured drawing dataset", {"Eng A":4, "Eng B":9}),
 ("P3.2","P3","7","Content classification & review board per CQT item list, with human correction loop",
  "Classification board", {"Eng A":2, "Eng B":5}),
 ("P3.3","P3","7","Link with SPC database (Snowflake / VMES) for tolerance design analysis",
  "Tolerance analysis module", {"Eng A":6}),
 ("P3.4","P3","7","DFM workflow integration & accuracy tuning",
  "DFM workflow", {"Lead":8, "Eng B":3}),
 ("P3.5","P3","7","Evaluation set & accuracy benchmarking",
  "Accuracy benchmark report", {"Lead":2, "Eng A":2}),
 ("P3.6","P3","All","Integration test, defect fixing, V3 release (M3)",
  "V3 - feature complete", {"Lead":2, "Eng A":2, "Eng B":3}),

 ("P4.1","P4","All","System test & UAT support","UAT sign-off", {"Lead":2, "Eng A":3, "Eng B":3}),
 ("P4.2","P4","-","Performance & security hardening","Performance / security report", {"Eng A":3}),
 ("P4.3","P4","-","Production deployment, monitoring setup & cutover","Live system", {"Lead":4, "Eng A":2}),
 ("P4.4","P4","-","Documentation, training & handover","Documentation & training pack", {"Eng B":4}),
 ("P4.5","P4","-","Defect fixing & final hardening","Stable release", {"Lead":1, "Eng A":1, "Eng B":1}),

 ("PM.1","PM","-","Project planning, weekly status reporting & stakeholder communication","Status reports", {"Lead":12}),
 ("PM.2","PM","-","Change control & scope management","Change log", {"Lead":4}),
 ("PM.3","PM","-","Deliverable reviews & quality gates","Review records", {"Lead":2, "Eng A":1, "Eng B":1}),
]

def task_months(phase, alloc):
    if PH[phase][2] is not None:
        return dict(PH[phase][2])
    w = {m: PM_SPREAD[m] / PM_TOTAL_DAYS for m in PM_SPREAD}
    # keep 4 decimal precision
    return {m: round(v, 4) for m, v in w.items()}

# ---------------------------------------------------------------- aggregates
phase_pd, role_pd, month_pd, role_month_pd = {}, {r: 0 for r in ROLES}, {}, {}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

for wbs, phase, ref, task, deliv, alloc in TASKS:
    tot = sum(alloc.values())
    phase_pd.setdefault(phase, 0)
    phase_pd[phase] += tot
    for r, v in alloc.items():
        role_pd[r] += v
    ms = task_months(phase, alloc)
    for m, frac in ms.items():
        month_pd[m] = month_pd.get(m, 0) + tot * frac
        for r, v in alloc.items():
            role_month_pd.setdefault(r, {}).setdefault(m, 0.0)
            role_month_pd[r][m] += v * frac

TOTAL = sum(phase_pd.values())
WEEKDAYS = {"Jan":20, "Feb":20, "Mar":23, "Apr":22, "May":21, "Jun":9}
CAP = {m: WEEKDAYS[m] * 3 for m in MONTHS}
CAP_TOTAL = sum(WEEKDAYS.values()) * 3

wb = Workbook()

# ================================================================ SHEET 1
ws = wb.active
ws.title = "1. Summary & Timeline"
ws.sheet_view.showGridLines = False
widths(ws, {"A": 4, "B": 46, "C": 13, "D": 11, "E": 11, "F": 30})
for i in range(7, 32):
    ws.column_dimensions[get_column_letter(i)].width = 3.6

ws.merge_cells("A1:R1")
c = ws["A1"]
c.value = "Cisco  |  Mechanical Quality Data Analysis AI Agent  -  Implementation Effort & Timeline Estimate"
c.font = Font(bold=True, size=18, color=WHITE, name="Calibri")
c.fill = PatternFill("solid", fgColor=NAVY)
c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
ws.row_dimensions[1].height = 40

ws.merge_cells("A2:R2")
c = ws["A2"]
c.value = "Data Agent (NL2SQL / cross-source deep analysis / knowledge base / reporting)  +  DFM smart drawing recognition & tolerance analysis workflow"
c.font = Font(size=10, italic=True, color=WHITE, name="Calibri")
c.fill = PatternFill("solid", fgColor=BLUE)
c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
ws.row_dimensions[2].height = 20

info = [
 ("Client / Project", "Cisco - Mechanical Quality Data Analysis AI Agent (Data Agent + DFM workflow)"),
 ("Estimating basis", "3-person core team (1 Tech Lead + 2 Engineers), POC code base reused as baseline, 5.5-month delivery window"),
 ("Planned window", "04-Jan-2027  to  11-Jun-2027   (23 working weeks)"),
 ("Total effort", f"{TOTAL} person-days   |   average {TOTAL/CAP_TOTAL*3:.2f} FTE   |   peak 3 FTE"),
 ("Capacity & float", f"{CAP_TOTAL} person-days available at 3 FTE  ->  unallocated contingency {CAP_TOTAL-TOTAL} person-days ({(CAP_TOTAL-TOTAL)/CAP_TOTAL*100:.1f}%)"),
 ("Milestones", "M0 Design sign-off (29-Jan)  |  M1 V1 minimum usable (26-Mar)  |  M2 V2 (30-Apr)  |  M3 V3 feature complete (28-May)  |  M4 Regional stable version (11-Jun)"),
]
r = 4
for k, v in info:
    ws.cell(row=r, column=2, value=k).font = Font(bold=True, size=10, color=NAVY, name="Calibri")
    ws.cell(row=r, column=2).fill = PatternFill("solid", fgColor=LBLUE)
    ws.cell(row=r, column=2).alignment = Alignment(vertical="center", indent=1)
    ws.cell(row=r, column=2).border = BORDER
    ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=18)
    cc = ws.cell(row=r, column=3, value=v)
    cc.font = Font(size=10, color=DGREY, name="Calibri")
    cc.alignment = Alignment(vertical="center", wrap_text=True, indent=1)
    for col in range(3, 19):
        ws.cell(row=r, column=col).border = BORDER
    ws.row_dimensions[r].height = 30 if k == "Milestones" else 18
    r += 1

# --- Gantt header
gr = r + 1
ws.cell(row=gr-1, column=2, value="DELIVERY TIMELINE (Gantt)").font = Font(bold=True, size=11, color=NAVY, name="Calibri")
hdr(ws, gr, ["", "Phase / Workstream", "Effort (PD)", "Start", "End", "Key milestone"])
week_cols = list(range(7, 7 + 23))
for i, col in enumerate(week_cols):
    d = START + dt.timedelta(weeks=i)
    cell = ws.cell(row=gr, column=col, value=d.strftime("%d-%b"))
    cell.font = Font(bold=True, size=7, color=WHITE, name="Calibri")
    cell.fill = PatternFill("solid", fgColor=BLUE)
    cell.alignment = Alignment(horizontal="center", vertical="center", text_rotation=90)
    cell.border = BORDER
ws.row_dimensions[gr].height = 46

GANTT = [
 ("P0", "P0  Requirements Analysis & Data Preparation", 1, 4,  "M0  Design sign-off  29-Jan"),
 ("P1", "P1  Core Framework, NL2SQL & HITL UI",         5, 12, "M1  V1 minimum usable  26-Mar"),
 ("P2", "P2  Multi-source Analysis, KB & Reporting",    13, 17,"M2  V2  30-Apr"),
 ("P3", "P3  DFM Drawing Recognition & Tolerance",      18, 21,"M3  V3 feature complete  28-May"),
 ("P4", "P4  Stabilization & Delivery",                 22, 23,"M4  Regional stable  11-Jun"),
 ("PM", "Cross-cycle  PM / QA / DevOps",                1, 23, "Continuous  (~10% of effort)"),
 ("VIS","Visual workstream (parallel, drawing OCR)",    5, 21, "Feeds P3 - de-risks the May peak"),
]
PH_COLOR = {"P0": "7F7F7F", "P1": BLUE, "P2": "7030A0", "P3": ORANGE, "P4": GREEN, "PM": "A6A6A6", "VIS": AMBER}

r = gr + 1
for key, label, w1, w2, ms in GANTT:
    ws.cell(row=r, column=2, value=label).font = Font(bold=True, size=10, color=DGREY, name="Calibri")
    pd_val = phase_pd.get(key, "")
    ws.cell(row=r, column=3, value=pd_val if pd_val != "" else "")
    if key == "VIS":
        ws.cell(row=r, column=3, value="incl. in P1/P2/P3")
    ws.cell(row=r, column=4, value=(START + dt.timedelta(weeks=w1-1)).strftime("%d-%b-%y"))
    ws.cell(row=r, column=5, value=(START + dt.timedelta(weeks=w2-1, days=4)).strftime("%d-%b-%y"))
    ws.cell(row=r, column=6, value=ms).font = Font(size=9, color=ORANGE if ms.startswith("M") else DGREY, name="Calibri")
    for col in week_cols[w1-1:w2]:
        cell = ws.cell(row=r, column=col)
        cell.fill = PatternFill("solid", fgColor=PH_COLOR[key])
        cell.border = Border(left=Side(style="thin", color=WHITE), right=Side(style="thin", color=WHITE))
    style_row(ws, r, 18)
    ws.cell(row=r, column=2).font = Font(bold=True, size=10, color=DGREY, name="Calibri")
    ws.cell(row=r, column=4).alignment = Alignment(horizontal="center", vertical="center")
    ws.cell(row=r, column=5).alignment = Alignment(horizontal="center", vertical="center")
    ws.cell(row=r, column=3).alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[r].height = 20
    r += 1

# --- phase summary table
r += 1
ws.cell(row=r, column=2, value="EFFORT BY PHASE").font = Font(bold=True, size=11, color=NAVY, name="Calibri")
r += 1
hdr(ws, r, ["", "Phase", "Effort (PD)", "% of total", "", "Duration"])
r += 1
for key in ["P0", "P1", "P2", "P3", "P4", "PM"]:
    v = phase_pd[key]
    ws.cell(row=r, column=2, value=PHASE_TITLE[key])
    ws.cell(row=r, column=3, value=v)
    ws.cell(row=r, column=4, value=round(v / TOTAL, 4))
    ws.cell(row=r, column=4).number_format = "0.0%"
    s, e, _m = PH[key]
    ws.cell(row=r, column=6, value=f"{(e - s).days // 7 + 1} weeks" if key != "PM" else "23 weeks")
    style_row(ws, r, 6)
    ws.cell(row=r, column=3).alignment = Alignment(horizontal="center")
    ws.cell(row=r, column=4).alignment = Alignment(horizontal="center")
    ws.cell(row=r, column=6).alignment = Alignment(horizontal="center")
    r += 1
ws.cell(row=r, column=2, value="TOTAL")
ws.cell(row=r, column=3, value=TOTAL)
ws.cell(row=r, column=4, value=1.0)
ws.cell(row=r, column=4).number_format = "0.0%"
style_row(ws, r, 6, fill=LBLUE, bold=True)
ws.cell(row=r, column=3).alignment = Alignment(horizontal="center")
ws.cell(row=r, column=4).alignment = Alignment(horizontal="center")
ws.freeze_panes = "A4"

# ================================================================ SHEET 2
ws2 = wb.create_sheet("2. WBS & Effort")
ws2.sheet_view.showGridLines = False
widths(ws2, {"A": 9, "B": 6, "C": 12, "D": 62, "E": 34, "F": 9, "G": 9, "H": 9, "I": 10, "J": 12, "K": 12})
ws2.merge_cells("A1:K1")
c = ws2["A1"]
c.value = "WBS  -  Task Level Effort Breakdown"
c.font = Font(bold=True, size=15, color=WHITE, name="Calibri")
c.fill = PatternFill("solid", fgColor=NAVY)
c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
ws2.row_dimensions[1].height = 32

cols = ["WBS", "Ph.", "Req Ref", "Task / Activity", "Key Deliverable", "Lead", "Eng A", "Eng B", "Total PD", "Start", "End"]
hdr(ws2, 3, cols)

r = 4
cur = None
sub = {"Lead": 0, "Eng A": 0, "Eng B": 0}
sub_start_row = None

def write_subtotal(ws2, r, phase):
    v = sum(sub.values())
    ws2.cell(row=r, column=4, value=f"Subtotal  {phase}")
    ws2.cell(row=r, column=6, value=sub["Lead"])
    ws2.cell(row=r, column=7, value=sub["Eng A"])
    ws2.cell(row=r, column=8, value=sub["Eng B"])
    ws2.cell(row=r, column=9, value=v)
    style_row(ws2, r, 11, fill=LBLUE, bold=True)
    for cc in (6, 7, 8, 9):
        ws2.cell(row=r, column=cc).alignment = Alignment(horizontal="center")
    return r + 1

for wbs, phase, ref, task, deliv, alloc in TASKS:
    if cur is not None and phase != cur:
        r = write_subtotal(ws2, r, cur)
        sub = {"Lead": 0, "Eng A": 0, "Eng B": 0}
    if phase != cur:
        ws2.merge_cells(start_row=r, start_column=1, end_row=r, end_column=11)
        cell = ws2.cell(row=r, column=1, value=PHASE_TITLE[phase])
        cell.font = Font(bold=True, size=10, color=WHITE, name="Calibri")
        cell.fill = PatternFill("solid", fgColor=PH_COLOR[phase])
        cell.alignment = Alignment(vertical="center", indent=1)
        ws2.row_dimensions[r].height = 20
        if phase == "P3":
            ws2.row_breaks.append(Break(id=r - 1))
        r += 1
        cur = phase
    s, e, _m = PH[phase]
    ws2.cell(row=r, column=1, value=wbs)
    ws2.cell(row=r, column=2, value=phase)
    ws2.cell(row=r, column=3, value=ref)
    ws2.cell(row=r, column=4, value=task)
    ws2.cell(row=r, column=5, value=deliv)
    for i, role in enumerate(ROLES):
        ws2.cell(row=r, column=6 + i, value=alloc.get(role, 0))
    ws2.cell(row=r, column=9, value=sum(alloc.values()))
    ws2.cell(row=r, column=10, value=s.strftime("%d-%b-%y"))
    ws2.cell(row=r, column=11, value=e.strftime("%d-%b-%y"))
    style_row(ws2, r, 11)
    for cc in (1, 2, 3, 6, 7, 8, 9, 10, 11):
        ws2.cell(row=r, column=cc).alignment = Alignment(horizontal="center", vertical="center")
    ws2.cell(row=r, column=9).font = Font(bold=True, size=10, color=NAVY, name="Calibri")
    ws2.row_dimensions[r].height = 30
    for role in ROLES:
        sub[role] += alloc.get(role, 0)
    r += 1

r = write_subtotal(ws2, r, cur)

ws2.cell(row=r, column=4, value="GRAND TOTAL")
for i, role in enumerate(ROLES):
    ws2.cell(row=r, column=6 + i, value=role_pd[role])
ws2.cell(row=r, column=9, value=TOTAL)
style_row(ws2, r, 11, fill=NAVY, bold=True)
for cc in range(1, 12):
    ws2.cell(row=r, column=cc).font = Font(bold=True, size=11, color=WHITE, name="Calibri")
for cc in (6, 7, 8, 9):
    ws2.cell(row=r, column=cc).alignment = Alignment(horizontal="center")
ws2.row_dimensions[r].height = 22
ws2.freeze_panes = "A4"
ws2.auto_filter.ref = f"A3:K{r-1}"

# ================================================================ SHEET 3
ws3 = wb.create_sheet("3. Role & Capacity")
ws3.sheet_view.showGridLines = False
widths(ws3, {"A": 4, "B": 22, "C": 52, "D": 13, "E": 12, "F": 12, "G": 12, "H": 12, "I": 12, "J": 12})
ws3.merge_cells("A1:J1")
c = ws3["A1"]
c.value = "Team Composition, Role Loading & Monthly Capacity Check"
c.font = Font(bold=True, size=15, color=WHITE, name="Calibri")
c.fill = PatternFill("solid", fgColor=NAVY)
c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
ws3.row_dimensions[1].height = 32

# role table
hdr(ws3, 3, ["", "Role", "Main Responsibilities", "Total PD", "Avg FTE", "Peak FTE"])
role_resp = {
 "Lead":  "Architecture & solution design, LLM / Vision model integration, NL2SQL query service, deep-analysis logic, DFM workflow integration, deployment, project management & stakeholder reporting",
 "Eng A": "Workflow framework hardening, memory & vector store, prompt / tool registry, NL2SQL engine, multi-source ingestion, knowledge base retrieval, SPC DB linkage, DevOps, documentation",
 "Eng B": "HITL chat UI, trustworthiness panel, data visualisation, drawing detection & extraction (Vision LLM), classification board, report generation, scheduler & e-mail output, visual accuracy tuning",
}
r = 4
for role in ROLES:
    peak = max(role_month_pd[role].get(m, 0) / WEEKDAYS[m] for m in MONTHS)
    ws3.cell(row=r, column=2, value=f"{role} - {ROLE_NAME[role]}")
    ws3.cell(row=r, column=3, value=role_resp[role])
    ws3.cell(row=r, column=4, value=role_pd[role])
    ws3.cell(row=r, column=5, value=round(role_pd[role] / sum(WEEKDAYS.values()), 2))
    ws3.cell(row=r, column=6, value=round(peak, 2))
    style_row(ws3, r, 6)
    for cc in (4, 5, 6):
        ws3.cell(row=r, column=cc).alignment = Alignment(horizontal="center", vertical="center")
    ws3.cell(row=r, column=4).font = Font(bold=True, size=10, color=NAVY, name="Calibri")
    ws3.row_dimensions[r].height = 52
    r += 1

ws3.cell(row=r, column=2, value="TOTAL  (3 FTE core team)")
ws3.cell(row=r, column=4, value=TOTAL)
ws3.cell(row=r, column=5, value=round(TOTAL / sum(WEEKDAYS.values()), 2))
ws3.cell(row=r, column=6, value=3.0)
style_row(ws3, r, 6, fill=LBLUE, bold=True)
for cc in (4, 5, 6):
    ws3.cell(row=r, column=cc).alignment = Alignment(horizontal="center", vertical="center")

# monthly matrix
r += 2
ws3.cell(row=r, column=2, value="MONTHLY EFFORT MATRIX  (person-days)").font = Font(bold=True, size=11, color=NAVY, name="Calibri")
r += 1
hdr(ws3, r, ["", "Month"] + MONTHS + ["Total"])
r += 1
month_rows_start = r
for role in ROLES:
    ws3.cell(row=r, column=2, value=f"{role} - {ROLE_NAME[role].split(' (')[0]}")
    tot = 0
    for i, m in enumerate(MONTHS):
        v = round(role_month_pd[role].get(m, 0), 1)
        tot += v
        ws3.cell(row=r, column=3 + i, value=v)
        ws3.cell(row=r, column=3 + i).number_format = "0.0"
    ws3.cell(row=r, column=9, value=round(tot, 1))
    style_row(ws3, r, 10)
    for cc in range(3, 10):
        ws3.cell(row=r, column=cc).alignment = Alignment(horizontal="center")
    r += 1

# demand row
ws3.cell(row=r, column=2, value="Total demand (PD)")
for i, m in enumerate(MONTHS):
    ws3.cell(row=r, column=3 + i, value=round(month_pd.get(m, 0), 1)).number_format = "0.0"
ws3.cell(row=r, column=9, value=round(sum(month_pd.values()), 1))
style_row(ws3, r, 10, fill=LBLUE, bold=True)
for cc in range(3, 10):
    ws3.cell(row=r, column=cc).alignment = Alignment(horizontal="center")
demand_row = r
r += 1

# working days
ws3.cell(row=r, column=2, value="Working days / person")
for i, m in enumerate(MONTHS):
    ws3.cell(row=r, column=3 + i, value=WEEKDAYS[m])
ws3.cell(row=r, column=9, value=sum(WEEKDAYS.values()))
style_row(ws3, r, 10)
for cc in range(3, 10):
    ws3.cell(row=r, column=cc).alignment = Alignment(horizontal="center")
days_row = r
r += 1

# capacity
ws3.cell(row=r, column=2, value="Capacity at 3 FTE")
for i, m in enumerate(MONTHS):
    ws3.cell(row=r, column=3 + i, value=CAP[m])
ws3.cell(row=r, column=9, value=CAP_TOTAL)
style_row(ws3, r, 10)
for cc in range(3, 10):
    ws3.cell(row=r, column=cc).alignment = Alignment(horizontal="center")
cap_row = r
r += 1

# utilisation
ws3.cell(row=r, column=2, value="Utilisation")
for i, m in enumerate(MONTHS):
    cell = ws3.cell(row=r, column=3 + i, value=round(month_pd.get(m, 0) / CAP[m], 4))
    cell.number_format = "0%"
    if month_pd.get(m, 0) / CAP[m] >= 0.95:
        cell.fill = PatternFill("solid", fgColor="FFC7CE")
    elif month_pd.get(m, 0) / CAP[m] >= 0.85:
        cell.fill = PatternFill("solid", fgColor="FFEB9C")
    else:
        cell.fill = PatternFill("solid", fgColor="C6EFCE")
cell = ws3.cell(row=r, column=9, value=round(sum(month_pd.values()) / CAP_TOTAL, 4))
cell.number_format = "0%"
style_row(ws3, r, 10, bold=True)
for cc in range(3, 10):
    ws3.cell(row=r, column=cc).alignment = Alignment(horizontal="center")
util_row = r
r += 1

ws3.cell(row=r, column=2, value="Float / contingency")
for i, m in enumerate(MONTHS):
    ws3.cell(row=r, column=3 + i, value=round(CAP[m] - month_pd.get(m, 0), 1)).number_format = "0.0"
ws3.cell(row=r, column=9, value=round(CAP_TOTAL - sum(month_pd.values()), 1))
style_row(ws3, r, 10)
for cc in range(3, 10):
    ws3.cell(row=r, column=cc).alignment = Alignment(horizontal="center")

r += 2
notes = [
 "Reading the matrix: Feb-Mar is the peak load window (V1 delivery). Utilisation is intentionally held at 88-90% - there is no dedicated QA or PM headcount.",
 "Any interruption in Feb-Mar (data access approval, LLM quota, drawing sample availability) cannot be absorbed locally and will move the V1 milestone.",
 "Single point of failure: the Tech Lead carries architecture, LLM integration, NL2SQL query service, DFM integration AND project management. No backup exists.",
 "If additional headcount is possible, the highest-value add is a part-time Vision / CV specialist supporting Eng B between Feb and May (approx. 20 PD).",
]
ws3.merge_cells(start_row=r, start_column=2, end_row=r+len(notes)+1, end_column=10)
cell = ws3.cell(row=r, column=2, value="NOTES\n" + "\n".join("- " + n for n in notes))
cell.font = Font(size=9, color=DGREY, name="Calibri")
cell.alignment = Alignment(vertical="top", wrap_text=True, indent=1)
cell.fill = PatternFill("solid", fgColor=GREY)
cell.border = BORDER
for rr in range(r, r + len(notes) + 2):
    ws3.row_dimensions[rr].height = 16
for cc in range(2, 11):
    ws3.cell(row=r, column=cc).fill = PatternFill("solid", fgColor=GREY)
    ws3.cell(row=r, column=cc).border = BORDER

# ================================================================ SHEET 4
ws4 = wb.create_sheet("4. Risks & Assumptions")
ws4.sheet_view.showGridLines = False
widths(ws4, {"A": 6, "B": 20, "C": 56, "D": 11, "E": 18, "F": 54, "G": 14})
ws4.merge_cells("A1:G1")
c = ws4["A1"]
c.value = "Risks, Assumptions and Basis of Estimate"
c.font = Font(bold=True, size=15, color=WHITE, name="Calibri")
c.fill = PatternFill("solid", fgColor=NAVY)
c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
ws4.row_dimensions[1].height = 32

r = 3
ws4.cell(row=r, column=1, value="A.  RISK REGISTER").font = Font(bold=True, size=11, color=NAVY, name="Calibri")
r += 1
hdr(ws4, r, ["ID", "Category", "Risk Description", "Likelihood", "Impact", "Mitigation / Response", "Affects"])
ws4.row_dimensions[r].height = 46
r += 1
risks = [
 ("R1", "Data access", "Snowflake / VMES read-only view provisioning and Cisco security approval take longer than planned; the team cannot start NL2SQL validation in Feb.", "High", "High",
  "Start the approval workflow in week 1 of P0; use a local sample extract as fallback for development; escalate weekly against the P1 milestone.", "P1 / M1"),
 ("R2", "Technical", "Drawing recognition accuracy (dimension & tolerance extraction) does not reach the acceptance level agreed with CQT, even with prompt tuning.", "High", "High",
  "Fix the accuracy KPI and evaluation set in P0; start the visual workstream in Feb rather than May; keep human-in-the-loop correction as the accepted operating mode; model fine-tuning is parked as a phase-2 option.", "P3 / M3"),
 ("R3", "Dependency", "Cisco IT has not confirmed the internal LLM (text + vision) model, quota and rate limits; the model may change mid-project.", "Medium", "High",
  "Build a provider-agnostic adapter layer (P1.4); keep a thin evaluation set so a model swap can be re-benchmarked in days, not weeks.", "P1 / P2 / P3"),
 ("R4", "Scope", "Scope items 5 and 6 were deleted and their content folded into item 4 ('cross data source deep analysis & visualisation, knowledge base, reporting'). Without written confirmation the boundary of item 4 is ambiguous.", "Medium", "Medium",
  "Obtain written sign-off on the revised scope table during P0; treat any item-5/6 feature request received later as a change request.", "All"),
 ("R5", "Capacity", "The 3-person team has no dedicated QA, BA or PM; the Tech Lead is fully loaded (approx. 0.9 FTE on delivery work).", "High", "Medium",
  "Developer-driven testing plus lead review only; freeze feature scope after M2; if any extra headcount becomes available, add a part-time Vision specialist.", "All"),
 ("R6", "Technical", "NL2SQL accuracy and explainability on complex SPC schemas / business terminology falls short of user expectation.", "Medium", "Medium",
  "Limit the first release to the top-priority query set; expose generated SQL and raw data for user verification; add a curated term / synonym layer.", "P1 / M1"),
 ("R7", "Quality", "No automated regression suite; late changes may break earlier features and consume the contingency.", "Medium", "Medium",
  "Keep a smoke-test script per milestone; reserve the integration-test tasks in P1.12 / P2.7 / P3.6 as release gates.", "P2 / P3"),
 ("R8", "Schedule", "Feb-Mar utilisation is close to the ceiling; any leave, onboarding delay or support interruption directly moves M1.", "High", "Medium",
  "Protect Feb-Mar; no leave approved in that window; keep the Jan ramp-up month below capacity as absorption room.", "P1 / M1"),
 ("R9", "Adoption", "Factory-site users do not trust the analysis output and continue working outside the tool, undermining the value case.", "Medium", "Medium",
  "Embed HITL review and traceability into V1; run a user pilot with CQT at each milestone; include training in P4.4.", "P4"),
]

for rid, cat, desc, lik, imp, mit, aff in risks:
    ws4.cell(row=r, column=1, value=rid)
    ws4.cell(row=r, column=2, value=cat)
    ws4.cell(row=r, column=3, value=desc)
    ws4.cell(row=r, column=4, value=lik)
    ws4.cell(row=r, column=5, value=imp)
    ws4.cell(row=r, column=6, value=mit)
    ws4.cell(row=r, column=7, value=aff)
    style_row(ws4, r, 7)
    for cc in (1, 2, 4, 5, 7):
        ws4.cell(row=r, column=cc).alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    for cc, val in ((4, lik), (5, imp)):
        cell = ws4.cell(row=r, column=cc)
        cell.fill = PatternFill("solid", fgColor={"High": "FFC7CE", "Medium": "FFEB9C", "Low": "C6EFCE"}[val])
    ws4.row_dimensions[r].height = 54
    r += 1

# assumptions
r += 1
ws4.row_breaks.append(Break(id=r - 1))
ws4.cell(row=r, column=1, value="B.  KEY ASSUMPTIONS").font = Font(bold=True, size=11, color=NAVY, name="Calibri")
r += 1
hdr(ws4, r, ["#", "Area", "Assumption", "", "If not true", "Effort impact", ""])
ws4.merge_cells(start_row=r, start_column=3, end_row=r, end_column=4)
ws4.merge_cells(start_row=r, start_column=6, end_row=r, end_column=7)
r += 1
assumptions = [
 ("A1", "Baseline", "The existing POC (Data Analysis Agent chat UI, NL2SQL flow, drawing detection prototype) is reused as the code baseline; no rebuild from scratch.", "Full rebuild of framework & UI", "+60 to 80 PD"),
 ("A2", "Team", "Core team of 3 (1 Tech Lead + 2 Engineers), all with AI / full-stack skills, available from 04-Jan-2027 with no ramp-up gap.", "Skill gap or staggered start", "+15 to 25 PD / month"),
 ("A3", "Infrastructure", "Snowflake / VMES read-only access, LLM API access and a deployment environment are available by end of Jan-2027.", "Access delayed by 4 weeks", "+15 PD, M1 slips 3-4 weeks"),
 ("A4", "Vision model", "A Vision LLM capable of drawing understanding is available through Cisco IT; no model training or fine-tuning effort is included.", "Fine-tuning required", "+30 to 45 PD, +6-8 weeks"),
 ("A5", "Knowledge base", "Basic vector RAG with source citation is sufficient; no knowledge graph, no advanced re-ranking, no per-site KB federation.", "Advanced KB required", "+25 to 35 PD"),
 ("A6", "Reporting", "Two report templates (weekly quality report, SPC/CPK issue tracking) with Word / Excel export are sufficient for V1-V3.", "More templates or PPT output", "+3 PD per template"),
 ("A7", "Non-functional", "Single regional deployment, single tenant, English / Chinese UI; no multi-region HA or DR requirement in this phase.", "HA / DR / multi-region", "+20 to 30 PD"),
 ("A8", "Data volume", "Analysis is performed on curated factory-site datasets of manageable size; no big-data pipeline or long-running batch job engine is required.", "Large-scale batch processing", "+15 to 20 PD"),
 ("A9", "Acceptance", "Acceptance is by functional demonstration against the requirement table; no formal accuracy certification or third-party audit.", "Formal certification", "+10 to 15 PD"),
 ("A10", "Support", "No production hypercare after M4 unless separately contracted.", "Hypercare 4 weeks", "+12 PD"),
]
for aid, area, desc, alt, imp_txt in assumptions:
    ws4.cell(row=r, column=1, value=aid)
    ws4.cell(row=r, column=2, value=area)
    ws4.cell(row=r, column=3, value=desc)
    ws4.merge_cells(start_row=r, start_column=3, end_row=r, end_column=4)
    ws4.cell(row=r, column=5, value=alt)
    ws4.cell(row=r, column=6, value=imp_txt)
    ws4.merge_cells(start_row=r, start_column=6, end_row=r, end_column=7)
    style_row(ws4, r, 7)
    for cc in (1, 2):
        ws4.cell(row=r, column=cc).alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws4.cell(row=r, column=6).font = Font(bold=True, size=10, color=RED, name="Calibri")
    ws4.row_dimensions[r].height = 42
    r += 1

# compression basis
r += 1
ws4.cell(row=r, column=1, value="C.  BASIS OF ESTIMATE  -  HOW THE EFFORT WAS COMPRESSED FROM A FULL-SCOPE ~470 PD TO THIS PLAN").font = Font(bold=True, size=11, color=NAVY, name="Calibri")
r += 1
hdr(ws4, r, ["#", "Lever", "What was changed", "", "", "Saving", ""])
ws4.merge_cells(start_row=r, start_column=3, end_row=r, end_column=5)
ws4.merge_cells(start_row=r, start_column=6, end_row=r, end_column=7)
r += 1
levers = [
 ("L1", "Reuse POC", "Existing POC code base (chat UI, NL2SQL flow, drawing detection prototype) is used as the baseline instead of a green-field build.", "-55 PD"),
 ("L2", "Buy, don't build", "Open-source vector store (pgvector) and off-the-shelf charting libraries replace custom components.", "-30 PD"),
 ("L3", "No model fine-tuning", "Vision accuracy is addressed with prompt engineering + human-in-the-loop correction; fine-tuning is deferred to a phase-2 option.", "-40 PD"),
 ("L4", "Basic RAG only", "Knowledge base limited to chunk / embed / retrieve with citation; no knowledge graph, no re-ranking tuning, no site federation.", "-25 PD"),
 ("L5", "Narrow reporting", "Two fixed report templates with Word / Excel export; no PPT builder, no custom report designer.", "-18 PD"),
 ("L6", "UI hardening only", "Existing chat UI is extended and hardened; no redesign, no design system work.", "-20 PD"),
 ("L7", "Light DevOps", "Single environment, lightweight CI, baseline logging; no full MLOps stack, no automated regression platform.", "-15 PD"),
 ("L8", "No dedicated QA / PM", "Developer-driven testing plus lead review; project management absorbed by the Tech Lead at approx. 0.15 FTE.", "-38 PD"),
 ("L9", "Trimmed non-functional", "Single-region, single-tenant deployment; security hardening limited to the read-only access model.", "-25 PD"),
]
for lid, lever, desc, saving in levers:
    ws4.cell(row=r, column=1, value=lid)
    ws4.cell(row=r, column=2, value=lever)
    ws4.cell(row=r, column=3, value=desc)
    ws4.merge_cells(start_row=r, start_column=3, end_row=r, end_column=5)
    ws4.cell(row=r, column=6, value=saving)
    ws4.merge_cells(start_row=r, start_column=6, end_row=r, end_column=7)
    style_row(ws4, r, 7)
    for cc in (1, 2):
        ws4.cell(row=r, column=cc).alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws4.cell(row=r, column=6).font = Font(bold=True, size=10, color=GREEN, name="Calibri")
    ws4.cell(row=r, column=6).alignment = Alignment(horizontal="center", vertical="center")
    ws4.row_dimensions[r].height = 32
    r += 1

# out of scope
r += 1
ws4.row_breaks.append(Break(id=r - 1))
ws4.cell(row=r, column=1, value="D.  EXPLICITLY OUT OF SCOPE FOR THIS ESTIMATE").font = Font(bold=True, size=11, color=NAVY, name="Calibri")
r += 1
oos = [
 "Vision model training / fine-tuning, and large-scale annotation campaigns.",
 "Knowledge graph construction, advanced re-ranking tuning, cross-site knowledge base federation.",
 "PPT report builder, custom report designer, ad-hoc user-defined templates.",
 "Multi-region deployment, high availability, disaster recovery, multi-tenant support.",
 "Production hypercare, L1/L2 support, and operational SLA after the M4 handover.",
 "Mobile client, SSO / full identity integration beyond what the host platform already provides.",
 "Any requirement introduced after the P0 scope baseline is signed off - handled through change control (PM.2).",
 "Cost / price build-up - this workbook covers effort and timeline only, in person-days.",
]
for i, t in enumerate(oos, start=1):
    ws4.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
    cell = ws4.cell(row=r, column=1, value=f"{i}.  {t}")
    cell.font = Font(size=10, color=DGREY, name="Calibri")
    cell.alignment = Alignment(vertical="center", indent=1, wrap_text=True)
    cell.fill = PatternFill("solid", fgColor=GREY)
    cell.border = BORDER
    ws4.row_dimensions[r].height = 18
    r += 1

for sheet in wb.worksheets:
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.fitToWidth = 1
    sheet.page_setup.fitToHeight = 0

out = "Cisco_Mechanical_Quality_Data_Analysis_Agent_Effort_Estimate.xlsx"
wb.save(out)
print("saved:", out)
print("TOTAL PD:", TOTAL, "| capacity:", CAP_TOTAL, "| float:", CAP_TOTAL - TOTAL)
print("per role:", role_pd)
print("per phase:", phase_pd)
print("per month:", {m: round(month_pd.get(m,0),1) for m in MONTHS})
print("util:", {m: f"{month_pd.get(m,0)/CAP[m]*100:.0f}%" for m in MONTHS})
