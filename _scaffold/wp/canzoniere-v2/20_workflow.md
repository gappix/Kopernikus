---
doc: 20_workflow
title: canzoniere-v2 — plan
status: active
chat_style: ste100 (80)
doc_style: ste100 (80)
version: 0.2
updated: 2026-12-30
source: Paolo's brief of 2026-12-30 (restated in 00_wp §1 and in §2 here); no analysis snapshot
register: 90_decisions.md °dwp-N
---

# 20 · canzoniere-v2 · plan

> **Purpose.** Deliver the second edition of the songbook, with the first one still reprintable.
> **Orchestrator.** The Kopernikus project chat that wrote this plan.
> **Status.** 🔴 not started · 🟡 in progress · 🟢 done · ⏸ deferred

## 0 · Ground

Reads: `Songs/`, `canzoniereonline.cls`, `songs.sty`, `KOPERNIKUS.tex`, `Releases/`, and the old
folder `/Users/gappix/Documents/Kopernikus` (read-only).
Writes: this repo only. Never changes: the tag `v1.0.0`, the PDFs of v1 in `Releases/`, `Legacy/`.

Facts measured on 2026-12-30, unless the row says `assumed`.

| fact | where | expected | measured | what it changes |
|---|---|---|---|---|
| tag of the first release | git | `v1.0.0` | exists, on 29ac1be (2019-12-12), also on GitHub: one chord later than the printed PDFs (2019-05-12) | nothing to create |
| GitHub has newer commits | `origin` | unknown | no: `master` and `origin/master` equal, last fetch today | work can start here |
| v1 A4 can be rebuilt | linked shell | 164 pages | 164 pages, text equal except known differences (99 §2) | v1 is the reference of every engine change |
| v1 A5 can be rebuilt | linked shell | 126 pages | not measured: Libertine is missing | `assumed`; checked in °step-3 of °task-1 |
| songs in the book | `_chapter_*.tex` | — | 217, all files present; 2 files not in the book: `lo_spirito_di_dio`, `jubilate_deo` | ask why in Song check (°task-3) |
| songs with a page turn, A4 | v1 rebuilt | 0 | 0 of 239 versions | the task is a guard, not a repair |
| customised packages | `songs.sty`, class | — | `songs.sty` is v3.0 untouched; all changes are in the class (447 lines differ from upstream) | songs v3.1 can replace v3.0 |
| newer songs package | CTAN | — | v3.1 (2018-09-12) is the newest; LaTeX repairs it by itself for the joined lines | no local patch any more |
| titles made smaller, A5 | PDF of v1 | many | 6 of 217, and they pass the rule by 7 pt | the title problem is small; the number is the real one |
| size of the numbers | class | — | A5: 18 pt grey; A4: 35 pt | goal of Page design (°task-5) |
| margins, A5 | class | — | inner 8 mm, outer 10 mm | goal of Page design (°task-5) |
| empty space at the foot of columns | PDFs of v1 | — | A5: 32 % on average, 46 of 232 columns over half empty; A4: 32 %, 64 of 304 | room for margins and for graphics |
| songs with no liturgical moment | `\momenti{}` | 0 | 2: Mani che si stringono, Veniamo ad incontrarti | Liturgical index (°task-6) |
| titles that start with È | alphabetical index | under E | 2, printed after Z | Liturgical index (°task-6) |
| Gloria text of the old Missal | `Songs/Gloria` | — | "buona volontà" in Gen Verde (8), Ricci (3), Giombini (1) | Song check (°task-3) |
| material only in the old folder | old folder | — | 5 songs: insieme, e_la_strada_si_apre, santo_pini, bella_storia, tutto_e_possibile; 3 booklets | Editions and collections (°task-4) |
| songs already coded but not in the book | `NataleMessa26/`, old folder | 5 | 17 titles: Alleluia la tua Parola, Santo Pini, Insieme, E la strada si apre, Bella Storia!, Tutto è possibile, Medley; the other 10 are for Christmas | many of the "about 20" new songs may exist: New songs (°task-8) |
| source of the cover | `Releases/Arts` | editable | Illustrator files that open as PDF; the watercolours are 564 × 705 px, 68 ppi on A4 | Cover (°task-10) |
| binding (Paolo) | — | — | A5 two-sided, glued spine; A4 two-sided, spiral | inner margins; odd → even is the page turn |
| time limit of Overleaf's free plan | Overleaf | — | 10 s; one pass here takes 1.9 s | `assumed` to fit; checked in Release 2.0 (°task-11) |

## 1 · Decisions

Register: `90_decisions.md`.
Decided on 2026-12-30: Numbering (**°dwp-1**) → every edition renumbers from 1, loose sheets are an
appendix `A-01`, `A-02`, …; TeX lab (**°dwp-2**) → TinyTeX in `.texlab/`; Working branch
(**°dwp-3**) → `develop`, `master` at the release.
Open: Scope of 6 January (**°dwp-4**), Page cap of the A5 (**°dwp-5**).

## 2 · Tasks

```text
TeX lab (°task-1)
 │
 ├──► Updated engine (°task-2)
 │     ├──► Editions and collections (°task-4)
 │     └──► Page design (°task-5) ──► Black and white art (°task-9)
 │
 └──► Song workshop (°task-7) ──► New songs (°task-8) ──┐
                                                        ▼
Song check (°task-3)   starts now ──────► Liturgical index (°task-6)

Cover (°task-10)   starts any time
 │
 ▼
Release 2.0 (°task-11)   needs all the tasks above
 │
 ▼
Documentation (°task-12)
```

*Figure 1 — Order of the work. An arrow means «needs the result of». What stands on different
branches can run in parallel, in different chats.*

| ID | deliverable | needs | runs as | model · effort | status | done when |
|---|---|---|---|---|---|---|
| **°task-1** | TeX lab: local TeX with a package list and one build command | — | chat | Sonnet · medium | 🟡 | `python3 _scaffold/gates/canzoniere-v2/gate_t1.py --full` prints `VERDICT: PASS`: v1 from the tag, A4 164 pages (measured), A5 126 pages (assumed), same text as `Releases/` outside the known pages |
| **°task-2** | Updated engine: songs v3.1, class cleaned, `\canto` with transposition | °task-1 | chat | Opus · high | 🔴 | the v1 song list compiles on the lab's TeX Live with 0 errors and the same text per page as v1; `\canto[-2]` equals a hand-made copy; no patch left in the booklets |
| **°task-3** | Song check: a check script and the corrected 217 songs | — | chat | Sonnet · medium | 🟡 | `python3 _scaffold/gates/canzoniere-v2/gate_t3.py --full` prints `VERDICT: PASS`: 19 known defects of v1 found out of 19 (measured), 0 open findings on the current songs; every text change is in a table Paolo approved |
| **°task-4** | Editions and collections: v1 list saved, v2 structure, booklets, appendix sheets | °task-2 | chat | Sonnet · medium | 🔴 | v1 order rebuilt from its list; Natale26 made from a song list only; one song in another key only there; one appendix sheet printed as `A-01` |
| **°task-5** | Page design: A5 and A4 | °task-2 | chat | Opus · high | 🔴 | 3 alternatives on the same 8 pages, each with the page count of the whole book; the chosen one: pages within Page cap of the A5 (**°dwp-5**), body at least 10 pt, 0 titles made smaller, 0 songs with a page turn in A4 |
| **°task-6** | Liturgical index (Ambrosian rite) and alphabetical index | °task-3, °task-8 for the new songs | chat | Opus · high | 🔴 | every song has a moment; È sorts under E; Paolo approved the list of moments and the table of the songs |
| **°task-7** | Song workshop: kickoff, template and test file to add one song | °task-1 | chat | Sonnet · medium | 🔴 | one real song goes from its source to the single PDF and to the book, and passes `tools/check_songs.py` |
| **°task-8** | New songs, about 20, one chat per group of 4–6 | °task-7, Paolo's list | chat | Sonnet · medium | 🔴 | every song of the list is in the book, passes `tools/check_songs.py` and is played once by Paolo |
| **°task-9** | Black and white art for the empty spaces | °task-5 | chat | Opus · medium | 🔴 | 3 styles tried on real pages; in the chosen one every picture is vector, pure black, with its licence written |
| **°task-10** | Cover of v2: v1 with other colours | — | chat | Sonnet · medium | 🔴 | A5 and A4 cover PDFs with the second edition on them, chosen by Paolo among 3 palettes and accepted by the printer; source in `Releases/Arts` |
| **°task-11** | Release 2.0: colophon, edition, final checks | °task-2 … °task-10 | chat | Sonnet · medium | 🔴 | the priest's corrections are in; every check above passes on the final book; 2 PDFs in `Releases/`; tag `v2.0.0` on GitHub; one booklet made on Overleaf |
| **°task-12** | Documentation | °task-11 | chat | Sonnet · medium | 🔴 | a person who does not know the repo adds a song and makes a booklet with the documentation alone |

Calendar (deadline of Paolo: 2027-01-06; it follows option A of Scope of 6 January, **°dwp-4**, still
open):

| day | chats | Paolo |
|---|---|---|
| Wed 30 Dec | TeX lab, Song check | first commit, installation, list of the new songs |
| Thu 31 Dec | Updated engine, Song workshop | approves the corrections |
| Fri 1 Jan | Page design, New songs (group 1), list of moments | approves the list of moments |
| Sat 2 Jan | Page design, Editions, New songs (group 2) | chooses the layout |
| Sun 3 Jan | New songs (last group), Liturgical index, Cover | plays the new songs, chooses the palette |
| Mon 4 Jan | full draft; Black and white art if there is time | sends the draft to the priest |
| Tue 5 Jan | corrections, colophon | collects the priest's corrections |
| Wed 6 Jan | Release 2.0 | tag, files to the printer |

## 3 · Notes per task

### °task-1 · TeX lab
**Sources.** `90_decisions` °dwp-2, `99_wp_handoff` §1–§2, `gate_t1.py`, `KOPERNIKUS.tex`, the class.
**Scope.** `tools/lab_setup.sh`, `tex-requirements.txt`, `tools/build.sh`. The build writes in
`_build/` (v1: `_build/v1/a4.pdf`, `_build/v1/a5.pdf`). `.texlab/` and `_build/` stay out of git.
Fills `01_code_map.md` and the Workspace and Environment sections of `CLAUDE.md`.
**Steps.**
- °step-1 · Package list — the packages the class and the songs load. Expected: Libertine, ccicons
  and Italian babel among them (measured).
- °step-2 · Installation — Paolo runs the script on the Mac; the chat checks that the linked shell
  can read the packages. Expected: it can (assumed, checked here).
- °step-3 · v1 rebuilt — build from the tag. Expected: A4 164 pages (measured), A5 126 (assumed,
  checked here).
- °step-4 · Build command — one command per edition and format, documented in three lines.

**Open questions.** Which TeX Live for v1: Overleaf still offers 2018 and 2019. Recommendation: the
lab follows the year of v2; v1 keeps its PDFs and an old TeX Live on Overleaf.
**Out of scope.** Any change to the class.

### °task-2 · Updated engine
**Sources.** The class, `songs.sty`, `Legacy/canzoniereonline-masterGM5/` (upstream),
`99_wp_handoff` Trap-1 and §2.
**Scope.** songs v3.1 in place of v3.0; the class overrides checked one by one against v3.1; the
macro `\canto[semitones]{file}`; build files out of git.
**Steps.**
- °step-1 · Map of the overrides — which songs macros the class redefines, and whether v3.1 changed
  them.
- °step-2 · Swap — v3.1 in, v1 list compiled. Expected: same text per page as v1 (assumed; tested
  only with v3.0 relabelled).
- °step-3 · Transposition — `\canto`, also with songs in two keys. Expected: equal to a hand-made
  copy (measured on one song).
- °step-4 · Cleaning — local patches and build files removed.

**Open questions.** pdfLaTeX or LuaLaTeX for v2. Recommendation: pdfLaTeX, unless the font chosen in
Page design (°task-5) needs the other.
**Out of scope.** The look of the page.

### °task-3 · Song check
**Sources.** `Songs/`, `99_wp_handoff` Trap-2, Trap-5, Trap-7, `gate_t3.py`; the versions of
`il_canto_dell_amore`, `voi_siete_di_dio`, `gloria_gen_verde` in the old folder.
**Scope.** `tools/check_songs.py`: one line per finding, `RULE <tab> FILE <tab> DETAIL`. Rules at
least: `italian-chord`, `no-author`, `no-moment`, `old-missal`, `spelling`, unbalanced blocks, a `^`
count that does not match `\memorize`. Then the corrections. Accepted findings, with the reason, go to
`tools/check_songs_accepted.tsv`. It needs no TeX and can run beside TeX lab (°task-1).
**Steps.**
- °step-1 · Script — first list of findings. Expected at least the 19 of the gate (measured).
- °step-2 · Sure corrections — a table for Paolo, then the edits.
- °step-3 · Doubts — chords and texts only Paolo can confirm: Alleluia la tua Parola (Lam or MI-),
  the chords of Joy to the world and Hark!, the lines `% ??` of Natale26.
- °step-4 · Gloria — "amati dal Signore" of the current Missal in Gen Verde, Ricci, Giombini. The
  corrected Gen Verde is in `NataleMessa26/`; the other two need new syllables under the notes.

**Open questions.** Why `lo_spirito_di_dio` and `jubilate_deo` are not in the book. The moments of the
two songs without one. Recommendation: Paolo answers in °step-3.
**Out of scope.** New songs; the list of moments.

### °task-4 · Editions and collections
**Sources.** `KOPERNIKUS.tex`, the `_chapter_*.tex` files, `NataleMessa26.tex`; in the old folder
`Natale26.tex`, `Matrimonio Gabbo/`, `ORW_Matrimonio_Arancione.tex`.
**Scope.** The v1 list saved; a booklet as a list of `\canto[semitones]{file}`; a song with different
words stays a copy in the booklet's folder; the appendix `A-01`, `A-02`, … for sheets after v2.
**Steps.**
- °step-1 · v1 list — the 217 songs in order, from the tag. Expected: 217 (measured).
- °step-2 · Booklet model — Natale26 as the first case.
- °step-3 · Old booklets — NataleMessa26, Matrimonio Gabbo, ORW moved to the model.
- °step-4 · Appendix sheet — one song printed alone as `A-01`, in A5 and A4.

**Open questions.** Home of the booklets. Recommendation: `Raccolte/<year>_<name>/`.
**Out of scope.** FEDERICUS, Cresime and the old NIKOLAUS (from the Christmas handoff).

### °task-5 · Page design
**Sources.** The class (sections Font, Geometria, Titoli, Numeri), `Releases/Sperimental/`.
**Scope.** A5: inner margin for the glued spine, outer margin for the fingers, larger numbers, titles
that never shrink, a font that children read well. A4: same style, inner margin for the spiral.
**Steps.**
- °step-1 · Trial pages — the same 8 pages of v1 as reference, and the cost in pages of wider margins.
- °step-2 · Three alternatives — fonts, number over or beside the title; each with the page count of
  the whole book. Paolo chooses.
- °step-3 · Whole book — the choice on every page. Expected: 0 page turns in A4 (measured in v1).
- °step-4 · Paper test — Paolo prints 4 pages and holds them.

**Open questions.** Which fonts: at least one designed for low vision or dyslexia, compared on paper
with Libertine. Recommendation: judge on paper, with a child who reads.
**Out of scope.** Pictures.

### °task-6 · Liturgical index
**Sources.** `\setposition` in the class (27 moments, 23 used), `\momenti` in the songs.
**Steps.**
- °step-1 · List of moments — checked against the Ambrosian rite; Paolo approves.
- °step-2 · Songs — a table with the present and the proposed moments, only where they differ.
- °step-3 · Alphabetical index — titles with È under E. Expected: 2 titles to move (measured).

**Out of scope.** The priest's check: it is on the whole draft, in Release 2.0 (°task-11).

### °task-7 · Song workshop
**Sources.** `Songs/TEMPLATE_Generale.tex`, `99_wp_handoff` Trap-5 and Trap-7; in the old folder
`_SONG_TESTER.tex`.
**Scope.** A short cleaned template, a test file that prints one song in A4 and A5, a kickoff prompt
that Paolo copies for each group of songs.
**Steps.**
- °step-1 · Template and test file.
- °step-2 · One real song — from its source to the book. Paolo plays it.
- °step-3 · Kickoff for the groups — with the check list.

**Open questions.** What the song sources look like. Recommendation: Paolo's list decides.

### °task-8 · New songs
**Sources.** Paolo's list; the 17 coded songs of §0; the kickoff of Song workshop (°task-7).
**Steps.** One group per chat, one °step per song. The already coded songs come first.

### °task-9 · Black and white art
**Scope.** Only where a column is more than half empty. A song never moves to make room for it.
**Steps.**
- °step-1 · Three styles on the same pages. Paolo chooses.
- °step-2 · All the spaces.

### °task-10 · Cover
**Sources.** `Releases/Arts/`.
**Scope.** The drawing of v1 with other colours, second edition on it.
**Steps.**
- °step-1 · Can the PDF be recoloured without Illustrator — one trial. Expected: yes (assumed, checked
  here).
- °step-2 · Three palettes. Paolo chooses.
- °step-3 · A5 and A4 files for the printer.

**Open questions.** The watercolours are 68 ppi on A4. Recommendation: print one page before choosing;
if the paint looks grainy, ask who drew v1 for the originals.

### °task-11 · Release 2.0
**Scope.** Edition, colophon, final checks, tag. Found in v1: "Comunitá" has the wrong accent; the
colophon cites law 159 of 1993, whose articles 1 and 2 were repealed by law 248 of 2000.
**Steps.**
- °step-1 · Colophon and title page — text for Paolo.
- °step-2 · Draft for the priest.
- °step-3 · Corrections and final checks.
- °step-4 · Merge to `master`, tag, PDFs.
- °step-5 · Overleaf — one booklet from the released files. Expected: under 10 s (assumed, checked
  here).

### °task-12 · Documentation
**Scope.** How the repo is made, add a song, make a booklet, change the style, songs after v2. Each
earlier task leaves its notes in `40_docs_notes.md`.
**Steps.**
- °step-1 · Structure — from the notes.
- °step-2 · Text.
- °step-3 · Trial — one person follows it.

## 4 · Rules for workers

1. One **°task** per chat, titled `wp-1 · task-M – <name>`. The chat starts from the kickoff prompt.
2. Read what the kickoff and the **°task**'s Sources list; anything else only after saying why.
3. Settle the open questions with Paolo before writing.
4. Write only the files the **°task** names, its gate and the files of this **°wp**.
5. Stop and report when: a number differs from the expected one without an explanation (a new
   `Trap-n` in `99_wp_handoff`); a choice comes up that `90_decisions` does not cover (a new
   **°dwp-N** with a recommendation); the rebuilt v1 changes.
6. Never loosen a gate or a *done when*. Gates live in `_scaffold/gates/canzoniere-v2/gate_tN.py`,
   created when the **°task** starts.
7. Never change the words or the chords of a song without Paolo's approval.
8. End of the chat: notes for the documentation in `40_docs_notes.md`; status in §2; one line in §5;
   then (a) the commit commands for Paolo to copy, message `wp-1 t-M: <what>`; (b) one line for the
   **°orchestrator**.

## 5 · Log

- 2026-12-30 · planner · recon done, plan drafted from the kit template (kit bc2ca54), 3 decisions
  opened
- 2026-12-30 · planner · Paolo approved the division and chose Numbering (°dwp-1), TeX lab (°dwp-2),
  Working branch (°dwp-3); plan active, needs of Song check, Song workshop and Cover made lighter,
  calendar to 2027-01-06, gates of °task-1 and °task-3 written and tried
- 2026-12-30 · orchestrator · kickoff of TeX lab (°task-1) and Song check (°task-3)

gpx:orchestrator v0.6.0 · gpx:writing/ste100 (80) v0.3.2
