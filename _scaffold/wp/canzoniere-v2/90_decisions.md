# 90 · DECISIONS — choices of the °wp canzoniere-v2 (°dwp-N)

> **Purpose.** Hold every choice of this **°wp** that is not a chat's to make. Register of the plan
> `20_workflow`.
> **Rule.** A chat recommends; only Paolo decides. Never delete: supersede.
> From kit bc2ca54.

---

## 1 · Open

### °dwp-4 · Scope of 6 January: what must be ready that day? · OPEN

It settles the order of the work and what is dropped first if a day is lost. Paolo set the date on
2026-12-30: v2 as soon as possible, deadline 2027-01-06.

Facts: 7 days with holidays; 10 of the 12 tasks lead to the print; the priest checks the whole book.

| option | what it buys | what it costs |
|---|---|---|
| A · the files for the printer (A4, A5, cover); documentation later; the art only if ready on 4 January | every day goes to the book; the priest has one day | documentation and Overleaf trial in the following week |
| B · everything, documentation included | the **°wp** closes in one go | less time to check songs and pages, the only things that cannot be corrected after the print |
| C · a full draft on 6 January, files for the printer some days later | time for rehearsals and for the priest | the book arrives later |

**Recommendation.** A. If the draft for the priest is not ready on 4 January, move to C.
**Choice.** open
**Trace.** raised 2026-12-30 by the planner · blocks the calendar (plan §2)

### °dwp-5 · Page cap of the A5: how many pages at most? · OPEN

It settles how much space Page design (°task-5) may spend on margins, numbers and font size. Paolo,
2026-12-30: no fixed maximum, but a reasonable growth, not twice the pages.

Facts: v1 has 126 pages. With the same layout, 20 more songs take about 11 pages (217 songs on about
112 pages): 137. The A5 has a glued spine, so the inner margin (8 mm today) must grow too.

| option | what it buys | what it costs |
|---|---|---|
| A · 144 pages (+14 %) | almost the print cost of v1 | room for the new songs, little for the margins |
| B · 160 pages (+27 %) | about 23 pages for margins, numbers and line breaks | 34 more pages per copy |
| C · 176 pages (+40 %) | a larger font too | 50 more pages per copy |

**Recommendation.** B. The first trial of Page design (°task-5) measures what the margins cost; if
the cap is too tight or too wide, it comes back here with the number.
**Choice.** open
**Trace.** raised 2026-12-30 by the planner · blocks the *done when* of °task-5

## 2 · Decided, closed, superseded

### °dwp-1 · Numbering: which number does a song have in v2 and after? · DECIDED

It settles the order of the book, the loose sheets printed after v2 and what v3 will cost. The
structure of the editions (°task-4) and every new song (°task-8) depend on it.

Facts: v1 numbers its 217 songs from 1 to 217, alphabetical inside six chapters (Alleluia 13,
Gloria 7, Liturgia 158, Taizè 17, Natale 14, Santo 8).

| option | what it buys | what it costs |
|---|---|---|
| A · renumber from 1, as in v1 | chapters whole and alphabetical | the same song has two numbers in v1 and v2; every edition repeats it |
| B · numbers for life: v1 keeps 1–217, new songs from 218 | v1 and v2 work in the same assembly; a loose sheet already has its final number; v3 only binds the sheets | new songs stand together at the end, outside their chapter; the indexes bring them back |
| C · one last renumbering, with free numbers at the end of each chapter | chapters stay whole; loose sheets get a final number | v1 and v2 do not work together; the book has gaps in the numbers |

**Recommendation.** B, as long as v1 booklets stay in use. If v1 is withdrawn, C becomes the
better one. Not recommended for the loose sheets: `167bis` (it keeps the alphabet, but v3 changes
it) and `A-12` (a second family of numbers to announce).
**Choice.** Every edition renumbers all its songs from 1, alphabetical inside the chapters. A loose
sheet printed after v2 belongs to an appendix at the end of the booklet, with its own numbers
`A-01`, `A-02`, …; the form of the number tells the reader to look there. v3 takes the appendix songs
into the chapters. Paolo, 2026-12-30: the v1 booklets are withdrawn and replaced, so the two
numberings never meet.
**Trace.** raised 2026-12-30 by the planner · decided 2026-12-30 · visible in: plan §3

### °dwp-2 · TeX lab: how do we compile on the Mac? · DECIDED

It settles where every chat and Paolo compile and check the book. Every other **°task** needs it.

Facts: the shell linked to the Mac has pdfTeX (TeX Live 2022/dev) without Libertine, Italian babel
and ccicons, and no network. The class has a second branch for XeTeX that asks for the font Lexia
Readable and for xindy.

| option | what it buys | what it costs |
|---|---|---|
| A · TinyTeX in `.texlab/` inside the repo (ignored by git), packages listed in `tex-requirements.txt`, one install script | the closest thing to a conda environment; same engine as v1 and Overleaf; removed by deleting one folder | one installation by Paolo, with network; one small script to keep |
| B · Tectonic in a conda environment | real conda; packages downloaded when needed | it is a XeTeX engine: the class takes its other branch, so fonts and pages change |
| C · nothing local, only Overleaf | nothing to install | chats cannot compile the A5 book with its font; every check passes through Paolo |

**Recommendation.** A. The chats may also read Libertine and the other packages from `.texlab/`
(assumed, checked in °step-2 of °task-1).
**Choice.** TinyTeX in `.texlab/` inside the repo, ignored by git, with the packages listed in
`tex-requirements.txt` and one install script. Paolo, 2026-12-30.
**Trace.** raised 2026-12-30 by the planner · decided 2026-12-30 · visible in: plan §3

### °dwp-3 · Working branch: where do the v2 commits go? · DECIDED

It settles what `master` shows while v2 is unfinished. It is needed before the first commit.

Facts: `master`, `origin/master`, `origin/develop` and the tag `v1.0.0` are the same commit
(29ac1be, 2019-12-12).

| option | what it buys | what it costs |
|---|---|---|
| A · work on `develop`, `master` receives v2 only at the release | `master` always equals a printed edition; the branch already exists on GitHub | one merge at the end |
| B · work on `master` | no branch to think about | between v1 and v2, GitHub shows an unfinished book |

**Recommendation.** A.
**Choice.** Work on `develop`; `master` receives v2 at the release. Paolo, 2026-12-30.
**Trace.** raised 2026-12-30 by the planner · decided 2026-12-30

Taken by Paolo before this **°wp** (handoff of the Christmas chat):
a booklet sets `\input@path` once and then uses `\input{name}`; booklets with chords keep the double
keys.
