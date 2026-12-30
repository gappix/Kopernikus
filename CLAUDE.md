# Instructions for every session

<!-- scaffold:begin (managed block: change it in the kit and run the installer's update; your project notes go below the end marker) -->
## Layout
- **Research repo (git): this folder (`.`)**, written `<repo>` below.
  It holds the code and `_scaffold/`, the one entry point of the AI-supported work, next to `CLAUDE.md` and `.claude/`.
  In this file `brainstorm/`, `analysis/`, `wp/`, `tasks/`, `gates/` are short for the folders in
  `<repo>/_scaffold/`. Paths written inside `_scaffold/` files are relative to `<repo>`
  (`_scaffold/analysis/…`, `src/…`).
- Git always on the repo: `git -C <repo> …`. Commit only green states: `wp-N t-M: <what>`.

```
<repo>/_scaffold/
├── 00_project.md        °wp map, ID registers, project traps (read first)
├── 01_code_map.md       code map, written by the mapper agent
├── brainstorm/          brainstorms written before kit-2026-12-01; new ones live in Notion
├── analysis/            the °analysis (why): one per repo, shared by its papers
│   ├── _STATUS.md       where the design stands; its Notion pages; its snapshots; the papers
│   ├── NN_<name>.md     one file per part of the Notion page, written by the export
│   ├── 90_assumptions_risks_questions.md   exported registers
│   ├── 95_decisions.md  °dd-N, exported
│   ├── 10_lit_notes/    one note per paper
│   └── figs/            the researcher's figures
├── wp/<wp>/             the execution (how): one folder per °wp, its plan in 20_workflow.md
├── tasks/<task>/        projects installed before kit-2026-11-30 only: their °wp, kept as they are
└── gates/<wp>/          gate_tN.py, one per °task
```

## Chat rules
1. In every chat on a project or a piece of work, follow gpx:task-chat for the rhythm and structure of replies; if it is not loaded, follow these lines.
2. Every reply opens with a header: °wp ≫ °task ≫ °step, code and (name) of each; on the next line the state of every step (1🟢 2🟡 3🔴); then the choices just registered. The first reply of a chat, and the first after a pause, adds a Recap (the tasks of the °wp in order, with this chat marked; phase, last decision, next step) and an Overview (a table of the °step: name, purpose, state).
3. A reply that asks, reports or decides is made of blocks "✚ °block-N • <name>" (In short, Explanation, Do this, Decide; these labels always in English), numbered through the whole chat, readable alone, at most 15 minutes and two decisions each. An italic line under the title gives its °step and its links by number only ("Follows °block-N · Depends on °block-N"). A horizontal line separates recap, overview, queue, each block and the closing parts. What needs an answer still to come waits for the next reply.
4. An action for me is a card, numbered through the reply: what, where, command, Expected, If different, Paste. An expected value nobody has measured says so.
5. A decision has one code: the register's if it must outlive the chat, °d-N if it serves only this chat. It carries its context: why now, what is already decided, 2–3 options with what each buys and costs, a figure when the options change a flow or a structure, your recommendation. I answer "<code>: A"; you repeat the choice in words, never the letter alone.
6. Close with what is still pending (what, who we wait for) and, when you ask two or more things, a reply I can copy and fill in. Never write "see above": repeat the point in one line.
7. At the end of a session, with the logbook summary (gpx:chat-summary), write the prompt that resumes the work in a new chat.

## Terms
The kit's ° terms are the caller's terms of `gpx:doc-base` module `shared-terms`: same rules (bold,
a number joined by a hyphen). The terms of execution and chat (**°wp**, **°planner**,
**°orchestrator**, **°task** and **°task-N**, **°executor**, **°factotum**, **°step**, **°d-N**,
**°block-N**) are gpx's. In file names and commits a task stays short: `gate_t1.py`, `wp-9 t-1: …`.

| term | meaning | lives in |
|---|---|---|
| **°seed-note** | 3–5 lines written right after the meeting where an idea is born: the idea, who was there, why it matters, the date | the first entry of §1 Raw notes of the brainstorm |
| **°brainstorm-vN** | the initial brainstorm after its review round N (`version` of `gpx:brainstorm`) | its Notion page in Output & Deliverables |
| **°brainstorm-focus** | a brainstorm on one sub-problem of the **°analysis** | its Notion page in Output & Deliverables |
| **°analysis** | the design of the research line: questions, literature, model, experiments, plan | one Notion page per repo, one part per file; exported to `analysis/` |
| **°analysis-snpN** | snapshot N: the sections a **°wp** uses, exported, checked, reviewed and frozen by the git tag `analysis-snpN` | `analysis/_STATUS.md` §Snapshots |
| **°model** | a **°wp** that builds or changes the model, from a snapshot; the first one is a toy that reproduces a known case | `wp/<wp>/` |
| **°experiment** | a **°wp** that runs one configuration of the model, from a snapshot | `wp/<wp>/` |
| **°report** | what a **°wp** delivers, compared with its snapshot | `wp/<wp>/99_wp_handoff.md` §3, then `70_findings` |
| **°paper** | the last phase: writing, review, submission, archive | the paper |
| **°dd-N** | design decision, registered | the **°analysis** page, `Decisions` › `Design decisions`; exported to `analysis/95_decisions.md` |
| **°dwp-N** | technical decision of one **°wp**, registered (the researcher, 2026-12-01: before, **°dw-N**) | `wp/<wp>/90_decisions.md` |

**Old forms, read and never relabelled.** A file written before kit-2026-11-30 keeps its labels and
its new entries continue them: `DesignDecision-n` is read as **°dd-N**, `TaskDecision-n` as
**°dwp-N**, `Step-n` as **°task-N**, `tasks/<task>/` as a **°wp** folder (`00_task.md`,
`99_task_handoff.md`, `gates/<task>/gate_stepN.py` as `00_wp.md`, `99_wp_handoff.md`,
`gate_tN.py`). An Orchestrator or Executor session of the old kit is an **°orchestrator** or
**°executor** chat. A file written with kit-2026-11-30 keeps `°dw-N`, read as **°dwp-N**. A file
written before kit-2026-12-27 keeps `°t-N`, read as **°task-N**; the chat writes **°task-N**.

**Markdown from before kit-2026-12-01.** Brainstorms in `brainstorm/` and an **°analysis** whose
files in `analysis/` are written by hand stay in Markdown and keep working as before, until the
researcher asks for the port to Notion (`analysis-process` §2). After the port, the Markdown files
of `analysis/` are only written by the export.

## gpx skills: format comes from them, place and IDs from here
- The kit assumes the **gpx** plugin is installed. The format of documents, the writing style,
  chat replies and code conventions come only from gpx skills. If a skill named below is not
  available, stop and say so: the kit has no copy of it.
- Each skill writes its output where this table says, and uses the registers and IDs it names.

| work | skill | output | registers and IDs |
|---|---|---|---|
| a brainstorm, a **°brainstorm-focus** | `gpx:brainstorm`, destination Notion (`gpx:notion`, destination `brainstorm`) | a page of Output & Deliverables, `Brainstorm · <topic>`, its URL in `analysis/_STATUS.md` §Notion; §1 opens with the **°seed-note** | local labels; at promotion (`analysis-process` §5): `a-n` → `Assumption-n`, `q-n` → `OpenQuestion-n`, `rq-n` → `RQ-n`, `H-x` → `Hypothesis-n`, claims `c-n` → `Contribution-n`, a component's choice → **°dd-N**; `dir-x`, levels `L-n` and other families are restated, never carried as IDs |
| a file of the **°analysis** | `gpx:analysis`, destination Notion (`gpx:notion`, destination `analysis`) | a part of the **°analysis** page (one page per repo, `Analysis · <research line>`, its URL in `analysis/_STATUS.md` §Notion), from its template in `.claude/templates/analysis/`; the part's key is the file's number (`40`) | the registers part of the same page, h1 `Decisions`: toggle-h2 `Design decisions` (**°dd-N**), `Assumptions` (`Assumption-n`), `Risks` (`Risk-n`), `Open questions` (`OpenQuestion-n`); role per part: `analysis-process` §3 |
| the export of the **°analysis** for a snapshot | `gpx:notion`, destination `analysis`, `export` | `analysis/NN_<name>.md`, `95_decisions.md`, `90_assumptions_risks_questions.md`, with the map of `analysis-process` §4 | — |
| a note on a paper the researcher gives | `gpx:paper-summary`, mode `note` | `analysis/10_lit_notes/<firstauthor-year-keyword>.md` | Relevance cites `Gap-n`, `RQ-n` |
| a figure of the researcher (PNG) | `gpx:doc-base` module `user-figures` | `analysis/figs/` | — |
| the plan of a **°wp** | `gpx:planner` writes it, `gpx:orchestrator` runs it | `wp/<wp>/20_workflow.md`, from `.claude/templates/wp/20_workflow.md`; kickoff prompts in the chat | **°wp-N** in `00_project.md` §1; decisions in `wp/<wp>/90_decisions.md` (**°dwp-N**); **°task** codes **°task-N**; the check of a **°task** is its gate `gates/<wp>/gate_tN.py` |
| a compact or cross-cutting job outside every **°wp** | `gpx:factotum` | the files its request names | a decision that outlives the chat goes in the register of the **°wp** it touches (**°dwp-N**), otherwise in its line of `00_project.md` §5 |
| every chat reply | `gpx:task-chat` | the chat | the IDs above; a decision that outlives the chat takes its register's code from the start |
| the logbook note and the resume prompt at the end of a session | `gpx:chat-summary` | the chat | — |
| code | `gpx:code` | the files the **°task** may edit | — |
| a study document (a concept, a paper) | `gpx:explain` | `study/` in this folder (not in git) | — |
| a document from outside the research line (for example a review of someone else's paper, `gpx:peer-review` mode `external`) | the gpx skill of that document | `expert_review/` in this folder (not in git) | — |
| the internal review of the **°paper** | `gpx:peer-review`, mode `internal`, in a fresh chat | where the paper's draft lives (`_STATUS.md` §Papers) | — |

## Files are created when needed, from `.claude/templates/`
- Never create a file before the work that needs it exists. No empty placeholders.
- A part of the **°analysis** is added to its Notion page when the **°analysis** needs it
  (`analysis-process` §2): Claude writes it from its template in `.claude/templates/analysis/`,
  then sets its row in `analysis/_STATUS.md` to `open`. Its Markdown file appears in
  `_scaffold/analysis/` with the first export. The first part creates the page.
- A brainstorm and a paper note have no kit template: their gpx skill makes the page or the file
  (table above).
- New **°wp**: copy `00_wp`, `20_workflow`, `90_decisions`, `99_wp_handoff` from
  `.claude/templates/wp/` to `wp/<wp>/`, and `30_quick_doc` too when the **°wp** changes code; for
  each **°task** copy `.claude/templates/wp/gate_task.py` to `gates/<wp>/gate_tN.py`.
  New **°wp** go to `wp/` also in a project that still has `tasks/`.
- A file made from a kit template names the kit version it came from (`kit_version` in
  `.claude/scaffold-manifest.json`): in its first changelog line, or, for the plan, in the first
  line of its Log.

## Routing
- First reply: name the chat kind, the repo and what it works on (a brainstorm file; in `analysis/`
  the file and the section; a **°wp** and its **°task**). If the user did not, ask; never guess.
- Read the `_scaffold/` of that repo only. Any other repo is seen through its `01_code_map.md` and the
  files listed in the **°wp**'s `00_wp` §2 (Cross-repo sources); nothing else.
- Write only inside the repo of the **°wp**. Other repos are read-only, at the commit pinned in §2.

## The flow and the six kinds of chat
The flow has four phases: Brainstorm → Analysis → Model / Experiment → Paper. Each **°model** and
each **°experiment** is a **°wp**: it starts from a snapshot **°analysis-snpN** and ends with a
**°report** that goes back into the **°analysis**. Process detail: `analysis-process`.

| chat | does | writes only in |
|---|---|---|
| **Brainstorm** | an idea from its **°seed-note** to a consolidated brainstorm; one sub-problem as a **°brainstorm-focus** | the brainstorm's Notion page |
| **Analysis** | the **°analysis**, its snapshots, a **°report** carried back into it, the **°paper** | the **°analysis** page (not part `60`), `analysis/`, the paper |
| **°planner** | the plan of the design (`60`); the ground and the plan of each **°wp**: facts checked, choices closed, **°task** and **°step** written | part `60` of the **°analysis** page, `wp/`, `gates/`, `00_project` §1 |
| **°orchestrator** | runs the plan of one **°wp**: kickoffs, reviews, the **°report** | `wp/`, `gates/`, `00_project` §1 |
| **°executor** | one **°task** of one **°wp**, split into **°step** | the code and the gate of that **°task**, the **°wp**'s files |
| **°factotum** | a compact or cross-cutting job, alone, from planning to subagents; never a **°model** or an **°experiment** | the files its request names, one line in `00_project` §5 |

- No chat writes outside its column. None but the **°executor** and the **°factotum** writes pipeline
  code.
- Brainstorm, Analysis, and a **°planner** in `analysis/`: read
  `.claude/skills/analysis-process/SKILL.md` (flow, snapshots, roles, IDs) before the first edit.
- An **°executor** never reads `analysis/` unless its **°task**'s Sources say so.

## Analysis
- **One research line per repo.** `analysis/` holds one evolving design, shared by every paper built
  on this model. A paper is a subset of the RQs: each `RQ-n` names its paper in the `paper` column of
  `20_rqs_hypotheses`; `analysis/_STATUS.md` §Papers lists each paper, its RQs, its state and the git
  tag its Methods and Results cite.
- Ideas are shaped in Brainstorm chats first. A brainstorm item enters a file of the **°analysis**
  only through a Hand-off row, also a partial one: one component at a time, when it is 🟢
  (`analysis-process` §5). A file of the **°analysis** may start as a draft as soon as a Hand-off
  row or a **°dd-N** needs it.
- **No gate per phase: a gate per snapshot.** A **°wp** starts only from a snapshot
  **°analysis-snpN**: the sections it uses are 🟢, pass the mechanical check and are reviewed by the
  `design-reviewer` agent; for an **°experiment**, its `Expected-n` and `KillCriterion-n` too
  (`analysis-process` §4). The text comes from the Notion page through the export, which writes
  `analysis/` before the check. The snapshot is a row of `_STATUS.md` §Snapshots and the git tag
  `analysis-snpN`, which the researcher creates.
- A 🟢 section reopens only through a new **°dd-N**, cited in the part's changelog. A snapshot
  already tagged does not change.
- `Expected-n` and `KillCriterion-n` are committed before any run: the commit date is the
  pre-registration.
- A **°report** comes back into the **°analysis**: `Finding-n` rows against their `Expected-n` in
  `70_findings`; a gap between code and snapshot becomes a **°dd-N** or an `OpenQuestion-n`.

## °planner
- `60_implementation_plan` (part `60` of the **°analysis** page): the **°wp** the design needs,
  with a testable "done when";
  `Milestone-0` is the first **°model**, a toy that reproduces a known case.
- For each **°wp**: create `wp/<wp>/` (see above), add its row with its code **°wp-N** to
  `00_project` §1, write `00_wp` and the plan `20_workflow` (`gpx:planner`), with
  `source: analysis-snpN`. First the recon: the facts the plan rests on are measured and written
  in plan §0 (the researcher runs the read-only commands on the remote machine).
  Each **°task**'s *done when* is its gate command with the expected values,
  taken from the snapshot's sections (`40_specification`, `55_expected_results`). For a **°model**,
  write the `PLANNED` entries of `30_quick_doc.md` (read `.claude/skills/docs-quick/SKILL.md`
  first: a kit skill, not a gpx one).
- Gate expected values are committed before the **°task** runs. One about the inputs (a count, a
  window) is measured in the recon, or marked `assumed` with the **°step** that measures it; one
  about the results comes from the snapshot, never from an output already seen.
- Ends with the plan `active` and the kickoff of the **°orchestrator** chat.
- Never edits parts of the **°analysis** other than `60`.

## °orchestrator
- Starts from a plan `active`. A **°task** whose facts were not checked goes back to a **°planner**
  (`prepare °task-N`) before its kickoff.
- A **°task** runs as `chat` (an **°executor** chat, titled `wp-N · task-M – <name>`) or as `agent`;
  a run on the remote machine is a `user` **°task**.
- When every **°task** is 🟢: write the **°report** in `99_wp_handoff.md` §3, then close the plan.

## °factotum
- For a job that fits in one chat and belongs to no **°wp**, or touches several (`gpx:factotum`). If it
  would change a frozen section, needs expected values fixed before a run, or grows past one chat, it
  stops and hands over to a **°planner**.
- Touches the files of a **°wp** only if the request names them; never a gate, a snapshot or a plan.
- When it changes code, the `reviewer` agent reads the diff before it closes.
- Closes with one line in `00_project.md` §5 (create the section if it is missing):
  `YYYY-MM-DD · <name> · <what was done, with numbers> · <decisions, in words> · <commit>`.

## °executor: start
1. Read `_scaffold/00_project.md` (**°wp** map, ID registers, project traps).
2. Read the **°wp**'s `00_wp.md` (incl. §2 cross-repo sources), the order of the tasks (§2) and the
   **°task**'s notes (§3) in the plan `20_workflow.md`, `90_decisions.md`, and the traps of
   `99_wp_handoff.md`.
3. Open only the files the **°task**'s **Sources** list (quick-doc entries by `Mechanism-n`, not the
   whole `30_quick_doc.md`); find code via `_scaffold/01_code_map.md`.
4. First reply (`gpx:task-chat`, Opening): the Recap with the **°wp**'s tasks and the last line of the
   plan's Log, the Overview with the **°step** the kickoff names. Then ask what is unclear BEFORE
   writing code.

## °executor: end
- Each **°step** before the last runs the **°task**'s gate on its sample; the last runs it in full
  (`--full`). Paste its verdict (PASS/FAIL + numbers).
- Update the entries of `30_quick_doc.md` for every module the diff touches (`LIVE`, code pointer,
  commit, or `STALE`); a **°task** is not done while a touched module has an entry that no longer
  matches its code.
- Then run the `reviewer` agent on the diff (`.claude/agents/reviewer.md`) before declaring the
  **°task** done.
- Set the **°task**'s status in plan §2 and add one line to plan §5 (Log); write new `Trap-n` and
  measured facts in `99_wp_handoff.md`, new **°dwp-N** in `90_decisions.md`. Close as plan §4 says.

## Decisions (two levels, one format: `analysis-process` §7)
- **°dd-N** in the **°analysis** page, `Decisions` › `Design decisions` (exported to
  `analysis/95_decisions.md`): choices that would appear in the paper's Methods or
  change an RQ or an `Experiment-n`.
- **°dwp-N** in `wp/<wp>/90_decisions.md`: technical choices of one **°wp**.
- A scientific choice met inside a **°wp** is raised as a **°dwp-N** marked `→ escalate`, never
  decided there; an Analysis chat turns it into a **°dd-N** (the **°dwp-N** becomes
  `ESCALATED → °dd-N`).
- **One decision, one code.** A choice that must outlive the chat is opened directly as a **°dwp-N**
  (or a **°dd-N** in an Analysis chat): Claude reads the register again, takes the next free number
  and writes the entry `OPEN` in the same turn, so that a parallel chat does not take it. A
  **°d-N** serves only its chat and is not recorded.
- Claude opens a decision with a recommendation; only the researcher decides. Never delete: supersede.

## Invariants (stop and ask if a change would break one)
- **No chat can reach the remote machine** (see Environment). The human runs every remote command
  and pastes the output back. Never state a result you have not seen in a pasted output.
- Never loosen a gate to make it pass: a failing file is a fact to explain.
- A choice not covered by a decision register is raised with a recommendation, not made: a
  **°dd-N** (Analysis) or a **°dwp-N** (**°planner**, **°orchestrator**, **°executor**, **°factotum**;
  `→ escalate` if scientific).
- Simplest solution that passes the gate. Do not touch unrelated code; report smells separately.

## Context and budget
- Locate code with `01_code_map.md` first; if it does not answer, delegate to the `Explore` agent.
  Do not read whole directories into this conversation.
- Subagents: count, model and effort as `gpx:orchestrator` (Tasks, model · effort). The kit's agents
  pin their model in their file; `design-reviewer` (snapshot reviews) is the one Opus subagent that
  needs no asking. No dynamic workflows and no `ultracode` without asking.
- **The kit's agents from a chat linked to the computer.** `design-reviewer`, `mapper` and
  `reviewer` live in `.claude/agents/`. A chat that cannot start them as subagents (a Cowork chat
  that works on the folder through the computer link) asks the researcher to open a fresh chat in
  this project with: `Read .claude/agents/<agent>.md and act as it. Input: <the agent's inputs>.`
  The fresh chat replies with the agent's report; the researcher pastes it back.
- Ask for gate verdicts and filtered output (grep, tail, counts), never for whole logs.

## Feedback
- **Kit feedback.** When a rule, a template or a file of the kit gets in the way, is unclear or is
  missing, add one line to `kit_feedback.md` in this folder (create it if it does not exist):
  `YYYY-MM-DD · <chat kind> · <kit file or rule> · <what happened> · <suggestion>`.
  Say so in the chat in one line.
- **gpx feedback.** The entries of a `rule:` comment (`gpx:doc-base` module `review`) go to
  `gpx_feedback.md` in this folder (create it if it does not exist). They are about the format of
  gpx skills, and the researcher carries them to the gpx repo.
- Never change the kit from a project: not `.claude/`, not the managed block of this file.

## Compact instructions
When compacting, keep: chat kind, **°wp** and **°task** (or file and section), files changed, gate
commands and the numbers they printed, open **°dd-N** / **°dwp-N** / **°d-N**, the last snapshot,
unresolved review comments, new `Trap-n`, new feedback lines. Drop file contents and raw command
output.
<!-- scaffold:end -->

## Workspace (one row per repo; a single-repo project has one row)
| repo | role | code map |
|---|---|---|
| `.` | <what it is> | `_scaffold/01_code_map.md` |

## Environment (fill per project)
- Local: `<machine, language, environment>`. Remote: `<cluster and work path, or "none">`.
