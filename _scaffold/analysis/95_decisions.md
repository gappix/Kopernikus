---
doc: 95_decisions
title: Decisions — design and scientific choices
phase: all
status: living
version: 0.1
updated: YYYY-MM-DD
---

# 95 · DECISIONS — design and scientific choices (°dd-N: decisions of the °analysis)

> **Purpose.** Every choice that changes the science: scope, model purpose, theory, abstraction,
> methods, experiments. Becomes the backbone of the paper's Methods.
> **Not here.** Technical choices of one **°wp** (**°dwp-N** in `_scaffold/wp/<wp>/90_decisions.md`).
> **Which level?** Ask: *would this choice appear in the paper's Methods, or change an RQ or an `Experiment-n`?*
> Yes → **°dd-N** here. No → **°dwp-N** in the **°wp**.
> **Rule.** Append-only. A decision is never deleted or rewritten: a new one supersedes it.
> Claude opens a decision with a recommendation; only the researcher decides.

---

## 1 · Lifecycle
```
OPEN
 │
 ▼
DECIDED ──► SUPERSEDED by °dd-M
 │            the reason no longer holds; °dd-M explains why
 ▼
CLOSED      visible in the design files (or in code, via a °wp)
```
A **°wp**'s **°dwp-N** that turns out to be scientific is escalated: the chat that meets it raises the
**°dwp-N** marked `→ escalate`; an Analysis chat opens a **°dd-N** with `from: <wp> °dwp-N`, and the
**°dwp-N** takes the status `ESCALATED → °dd-N`. Only Analysis chats write here.
A register written before kit-2026-11-30 keeps `DesignDecision-n`, and its new decisions continue
that form.

## 2 · Format (the same one is used for °dwp-N in a °wp)
The block under the heading is `gpx:doc-base` module `decision`; this register adds the status in
the heading and the lines **Revisit if**, **Blocks** and **Trace**.
```markdown
### °dd-N · <the question in one line> · OPEN

<lead sentence: what the choice settles, and where it is used>

| option | what it buys | what it costs |
|---|---|---|
| A · … | … | … |
| B · … | … | … |

**Recommendation.** <Claude's, with the reason and what it depends on>
**Choice.** <the researcher's, with date and why> — or `open`
**Revisit if.** —
**Blocks.** <the files or sections no snapshot can freeze until this is decided; "—" if nothing>
**Trace.** raised YYYY-MM-DD in <file / chat> · from: — · decided — · visible in: —
```

## 3 · Open

None.

## 4 · Decided, closed, superseded

None.

---

## Changelog
- v0.1 · YYYY-MM-DD · all · created from template
