# PRD — Mechanical Quality Data Analysis AI Agent

| | |
|---|---|
| **Document** | Product Requirements Document (PRD) |
| **Version** | 0.1 — draft for review |
| **Date** | 13 December 2026 |
| **Client** | Cisco — Mechanical Quality, CQT |
| **Delivery** | Infosys, 3-person core team (1 Tech Lead + 2 Engineers) |
| **Status** | Requirements consolidated from client material. Items marked **[TBC]** need client confirmation. |
| **Companion documents** | Effort & Timeline estimate (see `README.md`) |

### Provenance

This PRD consolidates three sources, and every requirement below traces back to one of them:

| Code | Source |
|---|---|
| `[RFP]` | Requirement table *"Requirements for Mechanical Quality Data Analysis Agent Development"* — objectives 1–4 and 7–8 |
| `[POC]` | POC screenshots — *Cross Data Set Analysis With NL2SQL Chatflow Agent* and *Smart Drawing Recognizing & Tolerance Analysis Workflow* |
| `[CHAT]` | Thread with the client contact on schedule, scope deletion of items 5–6 and version cadence |

Where this document goes beyond the source material, the text says so explicitly: **[ASSUMED]** for a working assumption, **[TBC]** for an open question.

---

## 1. Background

Mechanical quality engineers at CQT work across two disconnected worlds:

- **Quality data** lives in Snowflake and in VMES read-only views, reachable today only by asking the R&D team to write or modify SQL — a request/reply cycle measured in days, and closed to anyone who does not speak the schema.
- **Drawing data** lives in mechanical drawings as dimensions, tolerances and callouts on a PDF or image. Nothing about a drawing is machine-readable, so comparing a designed tolerance against measured SPC data is a manual, per-drawing, per-dimension task.

The gap is not analytical skill. It is that the data an engineer needs is trapped in two formats that require an interpreter — SQL, and a drawing.

The POC demonstrated that both gaps are addressable with today's models: an NL2SQL chatflow that answers cross-dataset questions with traceable SQL, and a vision pipeline that locates drawing annotations, extracts dimension and tolerance values into a structured table, and can join that table to the SPC database.

This document specifies the product that turns that POC into a usable, supported capability.

## 2. Problem statement

> A mechanical quality engineer cannot answer a question that spans the quality database, a factory knowledge base and a drawing, without help — and cannot do it in one place, in one session, with an auditable result.

## 3. Goals and success metrics

### 3.1 Goals

1. **Self-service quality data.** An engineer answers a business question in natural language and gets a result without writing SQL or waiting for R&D.
2. **Traceable by construction.** Every answer exposes the SQL, the raw data and the generation logic. An engineer can defend the number in a review.
3. **One workspace across sources.** Database, knowledge base, uploaded files and drawings are queried in a single chatflow, not four tools.
4. **Drawings become data.** A mechanical drawing is converted into a structured, classified dataset of dimensions and tolerances.
5. **Tolerance analysis closes the loop.** Extracted drawing values are compared against SPC data to flag design-versus-process mismatch.
6. **Output that leaves the tool.** Analysis and classification results are exportable as a report, a dataset, or a scheduled e-mail.

### 3.2 Success metrics

The client has not specified numeric targets. The following are proposed and require agreement at the M0 design sign-off. G1–G3 are the ones that decide whether the product is adopted.

| | Metric | Proposed target | Notes |
|---|---|---|---|
| G1 | Time to answer a cross-dataset question | from days (R&D request) to **under 5 minutes** | Baseline to be measured in January |
| G2 | Answers accepted without correction | **≥ 80%** of questions in a fixed evaluation set | Evaluation set agreed in January |
| G3 | Drawing dimension extraction accuracy | **≥ 90%** on dimensions and tolerances, per annotation | **[TBC]** — the single largest driver of effort and schedule risk |
| G4 | Drawing to structured dataset turnaround | one drawing processed in **under 2 minutes** | Excludes human review time |
| G5 | Reports produced without engineer rework | **2 fixed templates** accepted as-is | **[TBC]** template count |
| G6 | Weekly active users in CQT | **≥ 10** by M4 | Proxy for adoption, not a hard gate |

> G3 is the metric to negotiate first. A target of 90% is met with a vision model, prompt engineering and human review. A target of 99% implies a fine-tuned model and a labelled evaluation corpus, which the current plan does not include (see §9 and §12).

---

## 4. Users

| Persona | Who | What they need | Primary surface |
|---|---|---|---|
| **Quality engineer** | CQT engineers running SPC, investigating tolerance issues | Ask a question in plain language, see the SQL and the data, get a chart, export it | Chat + traceability panel |
| **Drawing reviewer** | CQT engineer with drawing responsibility | Upload a drawing, confirm what was detected, correct extracted values, classify, compare to SPC | Drawing library + classification board |
| **Quality manager** | Reviews reports and escalations | Scheduled reports, action-item tracking, trend view | Dashboard + e-mail output |
| **Admin / maintainer** | Internal owner of the deployment | Configure data sources, register tools and prompts, manage knowledge base | Configuration surface |

A single person may hold several personas. The product assumes no dedicated analyst role.

---

## 5. Scope

### 5.1 In scope

Six requirement areas from the client requirement table. Original numbering is preserved so the table can be read side by side with the source.

| # | Objective | In this PRD |
|---|---|---|
| 1 | Chatflow / Workflow based AI Agent Application Framework | §7.1 |
| 2 | LLM integration & validation | §7.2 |
| 3 | Database interactive capability | §7.3 |
| 4 | Multi-data source & format deeply analysis capability | §7.4 |
| 7 | Drawing / graph content OCR, data extractor & classifier | §7.5 |
| 8 | Report generating capability | §7.6 |
| ~~5~~ | ~~Cross-source deep data analysis & visualisation~~ | **Deleted** — covered by 4 |
| ~~6~~ | ~~Report output~~ | **Deleted** — covered by 8 |

### 5.2 Deleted requirements 5 and 6

The client removed items 5 and 6 from the requirement table during requirements discussion. In the client's words:

> "5 and 6 are deleted — that is cross-data-source deep data analysis and visualisation, able to combine different databases, report files, call the knowledge base … and also produce reports."

The intent was folded into item 4 (multi-source deep analysis) and item 8 (report generation). **No separate workflow, screen or schedule is allocated to 5 and 6.** If the client later re-instates them as distinct deliverables, this is a change request against the January baseline.

### 5.3 Out of scope

Excluded deliberately, and stated here so that it is not assumed:

- Model training, fine-tuning and large-scale annotation campaigns. *(Item 7 names "fine-tuning & optimization" — see §12, open question Q1. The plan delivers accuracy through prompt engineering plus human review, and treats fine-tuning as a phase-2 option.)*
- Knowledge graph construction, advanced re-ranking, cross-site knowledge base federation.
- PowerPoint report builder, custom report designer, user-defined templates.
- Multi-region deployment, high availability, disaster recovery, multi-tenant support.
- Production hypercare, L1/L2 support and operational SLA after M4 handover.
- Write access to any production database. The product is read-only, by design and by requirement.
- Any requirement added after the January scope baseline — handled through change control.

---

## 6. Solution overview

Two workflows over one shared agent framework.

```
                        ┌──────────────────────────────┐
                        │   Agent framework (item 1)   │
                        │  orchestration · memory ·    │
                        │  prompts · tools · vector DB │
                        └───────────────┬──────────────┘
                                        │
        ┌───────────────────────────────┼───────────────────────────────┐
        │                               │                               │
┌───────▼────────┐              ┌───────▼────────┐              ┌───────▼────────┐
│  Data agent    │              │  Knowledge base│              │  DFM workflow  │
│  (items 2,3)   │              │  (item 4)      │              │  (item 7)      │
│  NL2SQL        │              │  SPC Digitize  │              │  locate        │
│  Snowflake     │              │  factory KB    │              │  extract       │
│  VMES views    │              │  uploaded files│              │  classify      │
└───────┬────────┘              └───────┬────────┘              └───────┬────────┘
        │                               │                               │
        └───────────────────────────────┼───────────────────────────────┘
                                        │
                        ┌───────────────▼──────────────┐
                        │  Human-in-the-loop surface   │
                        │  chat · SQL trace · charts   │
                        │  drawing review · correction │
                        └───────────────┬──────────────┘
                                        │
                        ┌───────────────▼──────────────┐
                        │   Output (item 8)            │
                        │   report · dataset · e-mail  │
                        └──────────────────────────────┘
```

Three properties hold across the whole product and are not negotiable per feature:

1. **Read-only.** No path writes to a production system.
2. **Traceable.** Every generated answer or extraction carries its provenance — SQL, source table, detection box, confidence.
3. **Human in the loop.** The user can review, edit, comment and re-run. The model proposes; the engineer decides.

---

## 7. Functional requirements

Priorities use MoSCoW: **M** must, **S** should, **C** could. Release column maps to the version cadence in §10.

### 7.1 Item 1 — Chatflow / Workflow based AI Agent Application Framework

`[RFP]` "AI agent development & orchestration: an AI workflow needed for running the certain functions. Centralized knowledge base setup & memory management & prompt template development. The user's chat history need to be stored locally and summarized periodically. The workflow state & all the human feedbacks need to be stored locally and summarized periodically. Vector database required. User interface for interaction: human in the loop and human able to chat, review, upload & download files, add tools & skills, human in the loop and human able to review, edit and comment the results."

| ID | Requirement | Priority | Release |
|---|---|---|---|
| FR-1.1 | **Agent orchestration.** A workflow engine executes multi-step agent functions, chaining model calls, tool calls and data access in a defined order with error handling and retry. | M | V1 |
| FR-1.2 | **Chat history — local persistence.** Conversation history is stored locally (not only in the model provider's context) and survives session restart. | M | V1 |
| FR-1.3 | **Chat history — periodic summarisation.** History is automatically summarised on a configurable cadence to keep context bounded and preserve decisions. | S | V2 |
| FR-1.4 | **Workflow state persistence.** A multi-step workflow can be paused and resumed; its state is stored locally and recoverable. | M | V1 |
| FR-1.5 | **Human feedback capture.** Every review, edit, comment and correction is stored locally and summarised periodically. This is the audit trail and the accuracy-improvement corpus. | M | V1 |
| FR-1.6 | **Vector database.** A vector store is provisioned for knowledge base retrieval and semantic memory. | M | V1 |
| FR-1.7 | **Centralised knowledge base setup.** Documents are ingested, chunked and embedded through a managed pipeline; sources, versions and re-ingest are traceable. | M | V2 |
| FR-1.8 | **Prompt template management.** Prompts are versioned artefacts, editable without a code change, with the active version identifiable per response. | M | V1 |
| FR-1.9 | **Chat UI.** A conversational surface with upload and download of files, review of results, and inline edit and comment. | M | V1 |
| FR-1.10 | **Tool & skill registry.** Tools (functions, data connectors, analytics) are registered and invoked by the agent; adding a tool is configuration, not a rewrite. | S | V2 |
| FR-1.11 | **Session and project organisation.** Conversations are grouped and searchable, so an engineer can return to last week's investigation. | C | V2 |

**Acceptance.** A three-step workflow that calls a data source, a tool and the model can be run, interrupted, resumed and audited; the human edits are visible in the stored feedback record.

### 7.2 Item 2 — LLM integration & validation

`[RFP]` "Pickup an appropriate internal LLM resource, test API & evaluate the capability. [Cisco IT for computing provider]"

| ID | Requirement | Priority | Release |
|---|---|---|---|
| FR-2.1 | **Model selection.** Select an appropriate internal LLM through Cisco IT as computing provider. Text model is the V1 dependency; vision model is the drawing dependency. | M | V1 |
| FR-2.2 | **API integration.** Authenticated, rate-limit-aware client with timeout, retry and graceful degradation when the model is unavailable. | M | V1 |
| FR-2.3 | **Capability evaluation.** A documented evaluation of the selected model against representative quality questions and drawings, recorded before build, not after. | M | V1 |
| FR-2.4 | **Response validation.** Model output is validated before it reaches the user: structured output schema checks, SQL guardrails (permitted tables and columns, read-only enforcement), and rejection of unsupported claims. The POC demonstrated the pattern — a rejected table reference returning "only PRODAM is permitted" rather than a silently wrong answer. | M | V1 |
| FR-2.5 | **Model abstraction.** The model provider is behind an interface, so a change of internal model does not require rewriting the application. | S | V2 |

**Acceptance.** A deliberately malformed or out-of-scope question produces a clear, bounded refusal with the reason — never a plausible-looking wrong answer.

### 7.3 Item 3 — Database interactive capability

`[RFP]` "Natural language to SQL (NL2SQL) for business data query, deep data analysis with algorithm, and comparison" — with the properties real-time, natural, trustworthy, data visualisation, and secure read-only access.

| ID | Requirement | Priority | Release |
|---|---|---|---|
| FR-3.1 | **NL2SQL.** A business question in natural language is translated to SQL, executed, and returned as a result set. | M | V1 |
| FR-3.2 | **Real-time.** Results arrive in the session, immediately after asking, without an R&D team intervening to modify a version. | M | V1 |
| FR-3.3 | **Natural.** The user asks in day-to-day language. No knowledge of table names, column names or SQL syntax is required. | M | V1 |
| FR-3.4 | **Trustworthy — traceable and explainable.** The user can see the generated SQL, the raw data behind the answer and the logic that produced it, for every answer. | M | V1 |
| FR-3.5 | **Data visualisation.** Results are rendered as charts and are reviewable in a UI or dashboard, not only as a table. Chart type is chosen to fit the data, and the user can switch it. | M | V1 |
| FR-3.6 | **Secure read-only access.** A secure execution path lets VMES read-only views access Snowflake and run read-only queries. No DDL, no DML, no write of any kind. Credentials are not exposed to the model. | M | V1 |
| FR-3.7 | **Schema awareness.** The agent knows the available tables, fields, types and constraints, and can answer "what is in this table" without guessing. | M | V1 |
| FR-3.8 | **Deep analysis with algorithms.** Beyond aggregation — comparison, ranking, contribution, trend and outlier analysis executed as multi-step analysis rather than a single query. | M | V2 |
| FR-3.9 | **Clarification loop.** When a question is ambiguous, the agent asks a bounded follow-up ("music-only or units-sold?") instead of guessing. Demonstrated in the POC. | S | V1 |
| FR-3.10 | **Narrative of findings.** The answer is accompanied by a short written interpretation that flags what matters and what is misleading — e.g. that a share is a share of the top 3, not of the total. | S | V2 |

**Acceptance.** An engineer asks a question spanning two tables, receives a correct answer, inspects the SQL, adjusts the question, and exports the chart — with no R&D involvement at any point.

### 7.4 Item 4 — Multi-data source & format deeply analysis capability

`[RFP]` "Seamless connection: simple configuration and easy operation to support access to multiple data sources (different DBs, KBs, dataset, file, etc.). Deeper & complicated data analysis: capable of conducting data mining and other complicated data analysis task by chatflow. Knowledge base searching for advisory: based on the knowledge base created & accumulated at factory sites with SPC Digitization tool."

This is also where deleted items 5 and 6 are absorbed.

| ID | Requirement | Priority | Release |
|---|---|---|---|
| FR-4.1 | **Seamless connection.** Multiple data sources — different databases, knowledge bases, datasets and files — are connected through simple configuration and easy operation. A new source is added by configuration, not by code. | M | V2 |
| FR-4.2 | **Multi-format ingestion.** Structured (tables, CSV, Excel) and semi-structured (report files, PDF) inputs are accepted and normalised. | M | V2 |
| FR-4.3 | **Deeper, complicated analysis.** Data mining and multi-step analysis tasks run as a chatflow over the combined sources, not as a series of disconnected single-source queries. | M | V2 |
| FR-4.4 | **Cross-source analysis.** The agent joins and compares across sources — database against knowledge base, dataset against report file — within one answer. *(Absorbs deleted item 5.)* | M | V2 |
| FR-4.5 | **Knowledge base advisory.** Retrieval over the knowledge base accumulated at factory sites with the SPC Digitization tool, answering advisory questions with citation to the source document. | M | V2 |
| FR-4.6 | **Source transparency in answers.** When an answer draws on several sources, the user can see which source each element came from. | S | V2 |

**Acceptance.** A question that needs a database figure, a knowledge base reference and an uploaded report is answered in one flow, with each element attributed to its source.

### 7.5 Item 7 — Drawing / graph content OCR, data extractor & classifier

`[RFP]` "Content locator & detection box: Vision LLM or CNN model capability required to detect the CQT team required contents of the Cisco mechanical drawing precisely and detection boxes will be required on the graph after content locate. Content data extractor: the detected content needs to be extracted accurately and output as a structured data set. Content data classifier: the extracted data should be classified properly per CQT team's required items in a visible data table or board. Fine-tuning & optimization: the detecting precision may need to be kept tuning & optimizing. Link with DB for Tolerance design analysis: by searching the SPC DB data (Snowflake or VMES), input the drawing extracted & classified data output, for generating [tolerance analysis]."

This is the DFM workflow. It is the highest-risk area in the product and is scheduled accordingly.

| ID | Requirement | Priority | Release |
|---|---|---|---|
| FR-7.1 | **Drawing library.** Upload JPG/PNG drawings (up to 10 MB each, per POC), list them with per-drawing status (not analysed / analysed / needs review), and reopen any drawing with its previous results. | M | V3 |
| FR-7.2 | **Content locator and detection box.** A vision model locates the contents CQT requires and draws a detection box on the drawing for each located item. The user sees exactly what the model saw. | M | V3 |
| FR-7.3 | **Content data extractor.** For each detection box, the value, tolerance and type are read and output as a structured dataset — not as free text. One row per dimension. | M | V3 |
| FR-7.4 | **Content data classifier.** Extracted rows are classified per the CQT-required items into a visible data table or board — dimension type, feature, unit, tolerance class, confidence, status. | M | V3 |
| FR-7.5 | **Human review and correction.** Every detection box and every extracted value is editable. Corrections are stored (FR-1.5) and feed the accuracy loop. Non-negotiable: at 90% accuracy, the review step is part of the operating model, not a fallback. | M | V3 |
| FR-7.6 | **Accuracy tracking.** Extraction accuracy is measured against a fixed evaluation set from January, per drawing and per dimension type, and reported — so "it got worse" becomes a number with a date. | M | V3 |
| FR-7.7 | **Detection precision tuning.** The pipeline is tuned and re-tuned over the release cycle against the evaluation set. *(Fine-tuning of model weights is out of scope — see §12 Q1.)* | M | V3 |
| FR-7.8 | **SPC linkage for tolerance design analysis.** Extracted and classified drawing data is joined to SPC data from Snowflake or VMES by part, feature and dimension, and a tolerance analysis is generated — design tolerance against measured process capability. | M | V3 |
| FR-7.9 | **Tolerance analysis output.** The result shows which dimensions are at risk, with the basis for the call, and is exportable (§7.6). | M | V3 |
| FR-7.10 | **Annotation-range confirmation.** The user confirms the range the system should read before values are extracted — the POC's Locate → Read → Review sequence — so a wrong crop is caught before it produces wrong values. | S | V3 |

**Acceptance.** A CQT reviewer uploads a drawing, sees boxes over the annotations, corrects two misread values, and receives a classified table joined to SPC data that identifies the dimensions whose capability is marginal.

### 7.6 Item 8 — Report generating capability

`[RFP]` "Report generator & exporter: the analyzed and visualized data can be summarized and output by the report generator. Data exporter: the classified data and detected graph should be able to output & store locally by certain requirement. Mail or notification recurring task output: the periodically mail or other recurring tasks can be scheduled. Like weekly report or SPC&CPK issue action item tracking."

| ID | Requirement | Priority | Release |
|---|---|---|---|
| FR-8.1 | **Report generator.** An analysis session — narrative, tables, charts — is assembled into a report document. | M | V2 |
| FR-8.2 | **Report export.** Export to Word and Excel. Two fixed templates. **[TBC]** whether PDF and PowerPoint are needed. | M | V2 |
| FR-8.3 | **Data exporter.** Classified data and detected drawings are exported and stored locally on demand — the drawing image with its detection boxes, and the extracted dataset as a file. | M | V3 |
| FR-8.4 | **Scheduled recurring tasks.** Report generation is schedulable — weekly report is the stated case — with delivery by e-mail. | M | V2 |
| FR-8.5 | **SPC & CPK action item tracking.** Recurring output can carry open SPC/CPK issues and their action items forward across cycles, so an issue is not lost between weeks. | M | V2 |
| FR-8.6 | **Template extensibility.** Additional report templates can be added without a rebuild. | C | Post-M4 |

**Acceptance.** A weekly report is scheduled once, arrives by e-mail without intervention, and a recurring SPC action item appears in consecutive issues until it is closed.

---

## 8. Non-functional requirements

| ID | Category | Requirement |
|---|---|---|
| NFR-1 | **Security** | Read-only access to all production data. No DDL or DML path exists. Credentials are held server-side and never sent to the model. Least-privilege service accounts. |
| NFR-2 | **Confidentiality** | Cisco Confidential material stays inside the Cisco environment. Chat history, workflow state and feedback are stored locally per FR-1.2 / FR-1.4 / FR-1.5. |
| NFR-3 | **Auditability** | Every answer and extraction is reconstructable: SQL, source, prompt version, model version, detection box and confidence are retained. |
| NFR-4 | **Performance** | Interactive response for NL2SQL answers. Drawing processing under 2 minutes per drawing. Exact latency targets **[TBC]** — to be set at M0 against a measured baseline. |
| NFR-5 | **Scale** | Concurrent user count **[TBC]**. The design assumes a single region and a single CQT tenant, tens of users, not thousands. |
| NFR-6 | **Language** | English and Chinese UI. Drawing annotations and dimensions are read as they appear on the drawing. |
| NFR-7 | **Deployment** | Deployed on the Cisco internal network using Cisco IT as computing provider. Containerised. Single region, single tenant. No HA or DR in this phase. |
| NFR-8 | **Maintainability** | Data sources, tools, prompts and report templates are configuration artefacts. Changing them does not require a release. |
| NFR-9 | **Browser support** | Current Chrome and Edge. No Internet Explorer support. |
| NFR-10 | **File limits** | Drawing upload up to 10 MB per file, JPG/PNG, per the POC capability. |

---

## 9. Data and integration requirements

| Source | Type | Access | Used by |
|---|---|---|---|
| **Snowflake** | Quality data warehouse | Read-only, via secure execution path | FR-3.x, FR-4.x, FR-7.8 |
| **VMES read-only views** | View layer over Snowflake | Read-only views only; "leverage mechanical CQT VMES.AI" per RFP note | FR-3.6, FR-7.8 |
| **SPC Digitization tool KB** | Knowledge base accumulated at factory sites | Retrieval, read-only | FR-4.5, FR-7.8, FR-8.5 |
| **Mechanical drawings** | JPG/PNG images | Upload and local storage | FR-7.x |
| **Report files** | Excel, Word, PDF, CSV | Upload and ingestion | FR-4.2 |
| **Internal LLM** | Text + vision models | Cisco IT as computing provider | FR-2.x, FR-7.x |

**Data quality is a dependency, not a deliverable.** If the SPC tables do not share a stable part/feature key with the drawing dimensions, FR-7.8 is a matching problem before it is an analysis problem. This is the reason data preparation is a full phase (P0) in January and not a task inside development.

---

## 10. Release plan

Requirement-to-release mapping follows the client's stated cadence: requirements and data preparation in January, development from February, minimum usable version end of March, a release in April, a release end of May, regional stable version after that.

| Release | Date | Contents | Client description |
|---|---|---|---|
| **M0** | 29 Jan 2027 | Design sign-off, data access granted, evaluation sets fixed, scope baseline frozen | — |
| **V1** | 26 Mar 2027 | FR-1 (core), FR-2, FR-3 core — NL2SQL over the quality data stack with traceable answers, charts and human review | "minimum usable" |
| **V2** | 30 Apr 2027 | FR-4 — multi-source and multi-format deep analysis, knowledge base retrieval with citation | "one version in April" |
| **V3** | 28 May 2027 | FR-7 — drawing recognition, extraction, classification and tolerance analysis against SPC | "one version end of May" |
| **M4** | 11 Jun 2027 | Stabilisation, UAT sign-off, hardening, handover — regional stable version | "regional stable version" |

Report generation (item 8) lands in V2 so that the reporting path is proven before the drawing data it must carry in V3.

---

## 11. Assumptions and constraints

| ID | Assumption | Impact if wrong |
|---|---|---|
| A1 | The existing POC — chat UI, NL2SQL flow, drawing detector — is reused as the code base. | A rebuild adds 60–80 person-days and breaks the 3-person, 5.5-month plan. |
| A2 | Snowflake and VMES read-only access, LLM API access and the deployment environment are available by end of January 2027. | A four-week delay pushes V1 out by three to four weeks. |
| A3 | Cisco IT supplies an internal text and vision LLM. No model training or fine-tuning is included. | If fine-tuning is mandatory for item 7, add a labelled corpus, a training pipeline and 40+ person-days. |
| A4 | Basic vector retrieval with source citation is sufficient for the knowledge base. | A knowledge graph or advanced re-ranking adds scope in V2. |
| A5 | Two fixed report templates with Word/Excel export cover the reporting need. | Each additional template adds about 3 person-days. |
| A6 | Single region, single tenant, English and Chinese UI. | HA, DR or multi-tenant would not fit the current window. |
| A7 | Acceptance is by functional demonstration against the requirement table. | Formal accuracy certification or third-party audit adds a phase. |

**Constraint.** Three people: 1 Tech Lead, 2 Engineers. No dedicated QA, no analyst, no project manager. The Tech Lead carries architecture, LLM integration, NL2SQL, deployment and project management.

---

## 12. Open questions

Each needs an owner and a date. Q1 to Q4 block the January baseline.

| ID | Question | Why it matters | Needed by |
|---|---|---|---|
| **Q1** | Item 7 names "fine-tuning & optimization". Is model fine-tuning in scope, or is prompt tuning plus human review acceptable? | Fine-tuning requires a labelled corpus and adds 40+ person-days. The plan assumes it is **not** in scope. | M0 |
| **Q2** | What exact drawing-extraction accuracy will CQT accept? | Drives G3, and the −10%/+20% estimate range more than any other factor. | M0 |
| **Q3** | Which VMES read-only views and Snowflake tables are in scope? What is the real schema for SPC? | NL2SQL quality is bounded by schema quality; unknown tables cannot be queried. | M0 |
| **Q4** | How is tolerance pass/fail computed? Cp/Cpk against which limits? | FR-7.8 and FR-7.9 cannot be specified without it. | M0 |
| **Q5** | Which report templates, in which formats, for which audience? | FR-8.2 and A5. | V2 start |
| **Q6** | What is the knowledge base corpus, who owns it, and how current is it? | FR-4.5 and FR-1.7. Stale content produces confident wrong advice. | V2 start |
| **Q7** | Deployment target: VM, container platform, GPU availability? | Vision inference latency and NFR-7. | M0 |
| **Q8** | Expected user count and concurrency? | NFR-5, sizing. | M0 |
| **Q9** | Chat history retention period and summarisation cadence? | FR-1.3, NFR-2. | V1 |
| **Q10** | Who runs UAT, and against what acceptance script? | A7, M4 sign-off. | V3 start |

---

## 13. Risks

| Risk | Level | Why | Response |
|---|---|---|---|
| **Drawing accuracy below target** | High | Dimension and tolerance extraction may not reach the CQT-agreed level, even after prompt tuning. Vision models misread dense annotation clusters and stacked tolerances. | Accuracy KPI and evaluation set fixed in January (Q2); visual work starts February, not May; human correction accepted as the operating mode (FR-7.5). |
| **Data access delay** | High | Snowflake/VMES read-only provisioning and security approval may exceed the January window, blocking NL2SQL validation. | Approval started in week 1; local sample extract as development fallback; escalated weekly against M1. |
| **Capacity and single point of failure** | Medium | Three people, no QA, no PM; the lead is fully loaded and holds architecture, LLM, NL2SQL, deployment and PM. | Scope frozen after V2; 46-day reserve held unallocated; a part-time vision specialist for 20 days would close the largest gap. |
| **Scope creep from deleted items** | Medium | Items 5 and 6 were folded into 4 and 8 without separate effort. If treated as distinct deliverables later, they are unfunded. | Re-instatement goes through change control against the January baseline. |
| **Schema and SPC key mismatch** | Medium | FR-7.8 assumes drawing dimensions and SPC rows can be matched reliably. If they cannot, tolerance analysis stalls. | Test the join against real data in P0, before P3 starts. |

---

## 14. Definition of done

A requirement is done when:

1. It is demonstrated against its acceptance statement in §7, on real Cisco data — not on POC sample data.
2. The traceability property holds: the SQL, source, prompt and model version behind the result are retrievable.
3. The human-in-the-loop path works: a reviewer can correct the output and the correction is stored.
4. It runs in the deployed environment on the Cisco internal network, not only on a developer machine.
5. Documentation for the operator exists — how to configure the data source, the prompt, the template.

M4 sign-off is by functional demonstration against this requirement table, per A7. No formal accuracy certification is included.

---

## 15. Glossary

| Term | Meaning |
|---|---|
| **NL2SQL** | Natural language to SQL — the model translates a business question into a query. |
| **HITL** | Human in the loop — a person reviews and can correct the machine output. |
| **CQT** | Cisco quality team, the client organisation for this product. |
| **VMES** | Cisco Mechanical Virtual Manufacturing Execution System — exposes read-only views over Snowflake. |
| **SPC** | Statistical Process Control — measured process data, the basis for capability analysis. |
| **CPK** | Process capability index — how well a process fits its tolerance band. |
| **DFM** | Design for Manufacturing — here, the drawing-to-tolerance workflow (item 7). |
| **Detection box** | The bounding box the vision model draws around a located annotation on a drawing. |
| **Tolerance analysis** | Comparison of designed tolerance against measured process capability, per dimension. |
| **SPC Digitization tool** | The factory-site system that accumulated the knowledge base referenced in item 4. |

---

## Appendix A — Requirement traceability

| Source # | Objective | Sub-requirement | PRD | Release |
|---|---|---|---|---|
| 1 | Chatflow/Workflow AI Agent Framework | Agent development & orchestration | FR-1.1, FR-1.10 | V1 / V2 |
| 1 | | Knowledge base setup & memory management | FR-1.2, FR-1.3, FR-1.6, FR-1.7 | V1 / V2 |
| 1 | | Prompt template development | FR-1.8 | V1 |
| 1 | | Chat history stored & summarised locally | FR-1.2, FR-1.3 | V1 / V2 |
| 1 | | Workflow state & human feedback stored & summarised | FR-1.4, FR-1.5 | V1 |
| 1 | | UI: chat, review, upload/download, add tools & skills, edit & comment | FR-1.9, FR-1.10, FR-1.11 | V1 / V2 |
| 2 | LLM integration & validation | Internal LLM via Cisco IT | FR-2.1, FR-2.2 | V1 |
| 2 | | Test API & evaluate capability | FR-2.3, FR-2.5 | V1 / V2 |
| 3 | Database interactive capability | NL2SQL for business data query | FR-3.1 | V1 |
| 3 | | Real-time | FR-3.2 | V1 |
| 3 | | Natural | FR-3.3 | V1 |
| 3 | | Trustworthy — traceable, explainable, raw data, generation logic | FR-3.4, FR-2.4 | V1 |
| 3 | | Data visualisation, chart rendering, UI/dashboard | FR-3.5 | V1 |
| 3 | | Secure read-only access — VMES views to Snowflake | FR-3.6, FR-3.7 | V1 |
| 3 | | Deep data analysis with algorithm, comparison | FR-3.8, FR-3.9, FR-3.10 | V2 |
| 4 | Multi-source & multi-format deep analysis | Seamless connection, simple configuration | FR-4.1, FR-4.2 | V2 |
| 4 | | Deeper & complicated analysis by chatflow | FR-4.3, FR-4.4 | V2 |
| 4 | | Knowledge base searching for advisory | FR-4.5, FR-4.6 | V2 |
| ~~5~~ | ~~Cross-source analysis & visualisation~~ | Absorbed into 4 | FR-4.4 | V2 |
| ~~6~~ | ~~Report output~~ | Absorbed into 8 | FR-8.1, FR-8.2 | V2 |
| 7 | Drawing OCR, extractor & classifier | Content locator & detection box | FR-7.1, FR-7.2, FR-7.10 | V3 |
| 7 | | Content data extractor → structured dataset | FR-7.3 | V3 |
| 7 | | Content data classifier → visible table/board | FR-7.4 | V3 |
| 7 | | Fine-tuning & optimization (precision tuning) | FR-7.6, FR-7.7 **(see Q1)** | V3 |
| 7 | | Link with DB for tolerance design analysis | FR-7.8, FR-7.9 | V3 |
| 8 | Report generating capability | Report generator & exporter | FR-8.1, FR-8.2 | V2 |
| 8 | | Data exporter — classified data & detected graph stored locally | FR-8.3 | V3 |
| 8 | | Mail / recurring task output, SPC & CPK action item tracking | FR-8.4, FR-8.5 | V2 |
