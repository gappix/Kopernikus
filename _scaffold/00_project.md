# 00 · PROJECT — the thread across work packages

```
Purpose:    the one file every chat reads first: which °wp exist,
            how they serve the research, which IDs mean what,
            and the traps and facts that hold for every °wp.
Not here:   the science (→ _scaffold/analysis/)
            the detail of a °wp (→ _scaffold/wp/<wp>/)
Paths:      relative to the research repo;
            the gates of a °wp are in _scaffold/gates/<wp>/
Authority:  one file per repo: the only record of that repo's °wp
            (the hub only points to it)
Read when:  always. Keep it under ~150 lines; move anything °wp-specific out.
Updated:    2026-12-30
```

## 1 · Work packages

One row per **°wp**. A **°wp** is a **°model** or an **°experiment**: it has its own folder, its own
gates and an end, and it starts from one snapshot of the **°analysis**.

| **°wp** | name | kind | from | serves | status | depends on | folder | one line |
|---|---|---|---|---|---|---|---|---|
| **°wp-1** | Canzoniere v2 | publishing work (no **°analysis**) | Paolo's brief, 2026-12-30 | second edition | RUNNING (**°task-1**, **°task-3**) | — | `_scaffold/wp/canzoniere-v2/` | second edition of the songbook, v1 still reprintable |

Status: PLANNED → RUNNING (current **°task**) → DONE → ARCHIVED.
A row written before kit-2026-11-30 keeps its task name as its code and its folder in
`_scaffold/tasks/`.

## 2 · ID registers

An identifier belongs to one register only and is never renumbered or reused.
Scope `project` = one research study. If a study spans several repos, its `_scaffold/analysis/` lives
in the repo that holds its main code; the other repos cite those IDs, they do not copy them.

| ID | meaning | lives in | scope |
|---|---|---|---|
| `Gap-n` | gap in the literature | `_scaffold/analysis/10_literature.md` | project |
| `RQ-n` | research question | `_scaffold/analysis/20_rqs_hypotheses.md` | project |
| `Hypothesis-n` | hypothesis, with its falsification criterion | `_scaffold/analysis/20_rqs_hypotheses.md` | project |
| `Contribution-n` | contribution claim | `_scaffold/analysis/20_rqs_hypotheses.md` | project |
| `Experiment-n` | experiment answering one or more Hypothesis-n | `_scaffold/analysis/50_experiments.md` | project |
| `KillCriterion-n` | kill / pivot criterion | `_scaffold/analysis/50_experiments.md` | project |
| `Expected-n` | expected result, written before running | `_scaffold/analysis/55_expected_results.md` | project |
| `Milestone-n` | implementation milestone | `_scaffold/analysis/60_implementation_plan.md` | project |
| `Finding-n` | finding, with its evidence | `_scaffold/analysis/70_findings.md` | project |
| `Assumption-n` · `Risk-n` · `OpenQuestion-n` | assumption · risk · open question | `_scaffold/analysis/90_assumptions_risks_questions.md` | project |
| **°dd-N** | design or scientific decision (would appear in the paper's Methods); before: `DesignDecision-n` | `_scaffold/analysis/95_decisions.md` | project |
| **°analysis-snpN** | snapshot of the **°analysis**, git tag `analysis-snpN` | `_scaffold/analysis/_STATUS.md` §Snapshots | project |
| **°wp-N** | work package | §1 above | project |
| **°task-N** | **°task** of a **°wp**; before: `Step-n`, then `°t-N` | `_scaffold/wp/<wp>/20_workflow.md` | **°wp** |
| **°dwp-N** | technical decision of a **°wp** (scientific ones are escalated to a **°dd-N**); before: `TaskDecision-n` | `_scaffold/wp/<wp>/90_decisions.md` | **°wp** |
| `Mechanism-n` | quick-doc entry (one mechanism) | `_scaffold/wp/<wp>/30_quick_doc.md` | **°wp** |
| `Trap-n` | trap worth warning the next chat about | `_scaffold/wp/<wp>/99_wp_handoff.md` | **°wp** |
| `ProjectTrap-n` · `ProjectFact-n` | trap · measured fact that holds for every **°wp** | §3 below | project |

The chain that keeps the work traceable:

```
RQ-n
 │
 ▼
Hypothesis-n
 │
 ▼
Experiment-n ────────► Expected-n   written and committed before the run
 │                        │
 ▼                        │
analysis-snpN             │         the sections the °wp uses, frozen by a tag
 │                        │
 ▼                        │
°wp: °task-N + gate       │
 │                        │
 ▼                        │
°report                   │
 │                        │
 ▼                        │
Finding-n ◄───────────────┘         compared here
 │
 ▼
paper
```

*Figure 1 — From a question to the paper. Read top to bottom; the arrow on the right says that each
`Finding-n` is compared with the `Expected-n` written before the run.*

## 3 · Cross-°wp traps and facts

Only what holds for every **°wp** of this repo (machines, data sources, tools). The others stay in
their **°wp**.

```
  ProjectTrap-1 · <what happens> · <how to avoid>
  ProjectFact-1 · <value> · <how it was measured> · <date>
```

## 4 · Glossary

| term | meaning in this project |
|---|---|
| | |

## 5 · Factotum log

One line per closed **°factotum** chat (a compact or cross-cutting job outside every **°wp**), oldest
first.

```
  YYYY-MM-DD · <name> · <what was done, with numbers> · <decisions, in words> · <commit>
```
