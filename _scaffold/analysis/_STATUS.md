# analysis · STATUS

> One screen that says where the design stands: the files of the **°analysis**, its snapshots and
> its papers. Claude updates it at the end of every chat that touches `_scaffold/analysis/`.
> The researcher reads it first.
> The text of the **°analysis** and of the brainstorms lives in Notion (§Notion); the files of
> `_scaffold/analysis/` are its export at the last snapshot. Open comments are threads in Notion.

```
PROJECT:        <name>
PHASE:          Brainstorm · Analysis · Model / Experiment · Paper
LAST SNAPSHOT:  none
NEXT ACTION:    <one line: who does what>
UPDATED:        YYYY-MM-DD
```

```mermaid
flowchart TB
  S["<b>°seed-note</b>"] --> B["<b>°brainstorm-vN</b>"]
  B -->|Hand-off| A["<b>°analysis</b><br/>00 … 60"]
  A -->|"sections of one <b>°wp</b>, checked and reviewed"| N["<b>°analysis-snpN</b><br/>tag analysis-snpN"]
  N --> W["<b>°model</b> or <b>°experiment</b><br/>wp/"]
  W -->|"<b>°report</b>"| F["70 findings"]
  F --> A
  A -->|mature findings| P["<b>°paper</b>"]
  classDef brainstorm fill:#98D9E4,stroke:#3CA8BC,color:#1A1A1A
  classDef analysis fill:#87D180,stroke:#4E9F50,color:#1A1A1A
  classDef execution fill:#FCC66D,stroke:#EF8A0C,color:#1A1A1A
  classDef paper fill:#8DBFA8,stroke:#26897E,color:#1A1A1A
  class S,B brainstorm
  class A,N,F analysis
  class W execution
  class P paper
```

*Figure 1 — The flow of this research line. Light teal: Brainstorm; light green: Analysis; light
orange: Model / Experiment; sage: Paper. A **°report** goes back into the **°analysis** through
`70_findings`.*

A part is added from `.claude/templates/analysis/` when the **°analysis** needs it, never before.
Status `not started` means: the part does not exist yet.

| file | status | in snapshots | open comments | open **°dd-N** | updated |
|---|---|---|---|---|---|
| `00_pitch_problem` | not started | | | | |
| `20_rqs_hypotheses` | not started | | | | |
| `10_literature` | not started | | | | |
| `30_conceptual_model` | not started | | | | |
| `40_specification` | not started | | | | |
| `50_experiments` | not started | | | | |
| `55_expected_results` | not started | | | | |
| `60_implementation_plan` | not started | | | | |
| `70_findings` | not started | — | | | |
| `90_assumptions_risks_questions` | living | — | | | |
| `95_decisions` | living | — | | | |

Status: not started → open → draft → frozen (the part); living (registers, decisions).
Each file is one part of the **°analysis** page; its Markdown file appears with the first export.
Brainstorms have no row here: their pages are in §Notion.

## Notion

The pages of this research line, in Output & Deliverables. Claude adds a row when it creates a
page, and the **°analysis** page when it creates the first part.

| page | kind | URL | created |
|---|---|---|---|

<!-- Example rows:
| Analysis · flood memory | °analysis | https://www.notion.so/… | 2026-12-02 |
| Brainstorm · insurance uptake | brainstorm | https://www.notion.so/… | 2026-12-01 |
-->

## Snapshots

One row per snapshot **°analysis-snpN** (`analysis-process` §4): the sections one **°wp** uses,
🟢, checked, reviewed by the `design-reviewer`, then committed and tagged `analysis-snpN` by the
researcher. A tagged snapshot never changes.

| snapshot | date | for | sections frozen | expected and stop | review | commit |
|---|---|---|---|---|---|---|

<!-- Example row:
| analysis-snp1 | 2026-12-10 | °wp-1 toy model (°model) | 30 §1–§4; 40 §2, §5 | — | design-reviewer: PASS | a1b2c3d |
-->

## Papers

One research line can feed several papers. A paper is a subset of the RQs (`20` column `paper`).
Its Methods and Results cite the repo at one git tag.

| paper | RQs | status | tag | where the draft lives |
|---|---|---|---|---|
| | | idea | — | |

Status: idea → designing → running → drafting → in internal review → submitted → in review →
published → archived (DOI).
