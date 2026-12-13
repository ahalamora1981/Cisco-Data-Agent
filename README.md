# Cisco — Mechanical Quality Data Analysis AI Agent

Effort and timeline estimate for a conversational quality-data agent plus a DFM
(drawing-to-tolerance) workflow. This repository holds the **estimate package** —
the numbers, the generated deliverables and the scripts that build them. It is not
the product code base.

**Status:** v0.1 — draft for review.

| | |
|---|---|
| Requirements | [`PRD.md`](PRD.md) — product requirements, 48 functional requirements, open questions |
| Effort & timeline | this README |

---

## Deliverables

| Artifact | File | Audience | Shape |
|---|---|---|---|
| Overview | `..._Estimate_Overview.xlsx` | Submission — client and team | One `Overview` sheet, A3 landscape, 2 pages |
| Share page | `estimate-overview.html` | Anyone with the URL | Single file, no scripts, responsive |
| Detailed | `..._Effort_Estimate.xlsx` | Internal only | 4 sheets: Summary & Timeline, WBS & Effort, Role & Capacity, Risks & Assumptions |

Both workbooks carry the full prefix `Cisco_Mechanical_Quality_Data_Analysis_Agent_`.

The share page renders the same content as the Overview workbook:
**https://share.orca.dev/a/bAUEiTtYMa1r**

> The detailed workbook carries task-level WBS and role loading. It is kept out of the
> client submission on purpose — the overview is the contract, the detail is the backup
> for questions.

## At a glance

| | |
|---|---|
| Window | 04 January 2027 – 11 June 2027 · 23 working weeks |
| Team | 3 people — 1 Tech Lead + 2 Engineers, all 1.0 FTE |
| Effort | **299 person-days** |
| Capacity | 345 person-days at 3 FTE |
| Reserve | 46 person-days (13.3%) — held unallocated |
| Utilisation | 87% |
| Accuracy | −10% / +20% |

The reserve is real headroom, not padding already spent. Scope is frozen after V2.

---

## Phases

| | Phase | Weeks | PD | Share | Released |
|---|---|---|---|---|---|
| P0 | Requirements analysis & data preparation | 4 | 42 | 14.0% | — |
| P1 | Core framework, NL2SQL & human-in-the-loop UI | 8 | 108 | 36.1% | V1 |
| P2 | Multi-source deep analysis, knowledge base & reporting | 5 | 57 | 19.1% | V2 |
| P3 | DFM drawing recognition & tolerance analysis | 4 | 48 | 16.1% | V3 |
| P4 | Stabilization & delivery | 2 | 24 | 8.0% | Regional stable |
| — | Project management, across all phases | 23 | 20 | 6.7% | — |
| | **Total** | **23** | **299** | **100%** | 5 releases |

### Milestones

| | Date | Meaning |
|---|---|---|
| M0 | 29 Jan 2027 | Design and data access sign-off |
| M1 | 26 Mar 2027 | V1 minimum usable |
| M2 | 30 Apr 2027 | V2 analysis and reporting |
| M3 | 28 May 2027 | V3 feature complete |
| M4 | 11 Jun 2027 | Regional stable version handed over |

---

## Requirement scope

Eight requirement areas, of which **items 5 and 6 were withdrawn by the client** and
are now covered inside item 4:

1. Chatflow / workflow framework with a human-in-the-loop correction UI
2. LLM integration and response validation
3. Database interaction — NL2SQL, traceable, Snowflake / VMES read-only
4. Multi-source, multi-format deep analysis and a knowledge base
5. ~~withdrawn~~ → folded into 4
6. ~~withdrawn~~ → folded into 4
7. Drawing OCR / extraction / classification and SPC tolerance analysis
8. Report generation, export and scheduled e-mail

---

## Team and monthly load

| Role | PD | Owns |
|---|---|---|
| Tech Lead / AI Architect | 100 | Architecture, LLM and vision integration, secure query service, deep analysis, DFM integration, deployment, PM |
| AI & Backend Engineer | 101 | Workflow framework, memory and vector store, NL2SQL engine, ingestion, retrieval, SPC linkage, DevOps |
| Frontend & Vision Engineer | 98 | HITL UI, traceability, visualisation, drawing detection and extraction, reporting, scheduler, accuracy tuning |

| | Jan | Feb | Mar | Apr | May | Jun |
|---|---|---|---|---|---|---|
| Person-days | 45.5 | 53.5 | 62.0 | 60.8 | 51.7 | 25.6 |
| Utilisation | 76% | 89% | 90% | 92% | 82% | 95% |

February to April runs at 89–90% with no QA or PM backup. That is the pressure point
of the plan, and the reason the visual workstream starts in February rather than May.

---

## Key assumptions

The estimate is only valid while these hold. A1 and A2 are the load-bearing ones.

- **A1** The existing proof of concept — chat UI, NL2SQL flow, drawing detector — is
  reused as the code base. A rebuild adds **60–80 person-days** and breaks the
  3-person / 5.5-month plan.
- **A2** Snowflake and VMES read-only views, LLM API access and the deployment
  environment are available by end of January 2027. A four-week delay pushes V1 out
  by three to four weeks.
- **A3** Cisco IT provides an internal text and vision LLM. No training or
  fine-tuning — drawing accuracy comes from prompt engineering plus human review.
- **A4** Basic vector retrieval with source citation is enough for the knowledge base.
  No knowledge graph, no advanced re-ranking, no cross-site federation.
- **A5** Two fixed report templates with Word / Excel export cover the requirement.
  Each extra template ≈ 3 person-days.
- **A6** Single region, single tenant, English and Chinese UI. No HA, DR or
  multi-tenant support in this phase.
- **A7** Acceptance is by functional demonstration against the requirement table. No
  formal accuracy certification, no third-party audit.

## Key risks

| Risk | Level | Response |
|---|---|---|
| Data access — Snowflake / VMES provisioning and security approval slips past January | High | Approval started week 1; local sample extract as fallback; escalated weekly against M1 |
| Drawing accuracy — dimension and tolerance extraction misses the CQT target | High | KPI and evaluation set fixed in January; visual work runs from February; human correction accepted as the operating mode |
| Capacity — three people, no dedicated QA, lead is a single point of failure | Medium | Scope frozen after V2; 46-day reserve unallocated; a part-time vision specialist for 20 days would close the largest gap |

## Not included

Model training or annotation campaigns · knowledge graph, re-ranking, federation ·
PowerPoint builder, custom report designer · multi-region, HA, DR, multi-tenant ·
production hypercare, L1/L2 support, operational SLA · anything added after the
January scope baseline (goes through change control).

---

## Regenerating the deliverables

The only dependency is `openpyxl`.

```bash
python -m pip install openpyxl     # or: uv add openpyxl

python build_overview.py           # -> ..._Estimate_Overview.xlsx  (submission, 1 sheet)
python build_estimate.py           # -> ..._Effort_Estimate.xlsx    (internal, 4 sheets)
```

Both scripts are single-file and self-contained: all figures live in the `PHASES`,
`MILESTONES`, `ROLES`, `ASSUMPTIONS` and `RISKS` constants near the top. Change a
number there and re-run — do not hand-edit the `.xlsx`, it will be overwritten.

`estimate-overview.html` is hand-maintained. It is a single file with no JavaScript;
fonts come from Google Fonts. If you change the figures, update the phase table, the
monthly chart values and the phase percentages together, then re-publish:

```bash
orca artifacts update "estimate-overview.html"
```

### Conventions

- Effort is in **person-days** and **excludes price**. This package says how long, not
  how much.
- One person-day = one person, one working day. 23 working weeks at 3 FTE = 345
  person-days of capacity.
- Dates are 2027. The 4–11 June tail is deliberately light — it absorbs the M4
  hardening and handover without moving the end date.

---

## Reference

`Reference/` holds the source material this estimate was derived from: the requirement
screenshots and the conversation thread with the client contact. Nothing in it is
generated.

## Licence

Internal. Contains client material — see the repository owner before redistributing.
