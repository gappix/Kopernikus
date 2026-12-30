# 99 · WP HANDOFF — traps, measured facts and the °report

```
Purpose:    carry what no code can tell a new chat: what already bit us, what was measured,
            and what the °wp delivered.
Not here:   decisions (→ 90), °tasks, status and log (→ 20, the plan)
Read when:  §1 at the start of every chat; §2 when a °task needs a measured value.
Rule:       short entries. Created from kit bc2ca54.
```

## 1 · Traps

- **Trap-1 · Joined lines.** With LaTeX from 2022-06 on, a line that ends with a chord on its last
  word joins the next one: `songs.sty` v3.0 redefines `\par` in a way the new `\obeylines` ignores.
  `Natale26.tex` and `NataleMessa26.tex` carry a local fix; the class and `KOPERNIKUS.tex` do not.
  LaTeX repairs `songs.sty` v3.1 by itself. Found in the Christmas chat, cause found by the planner.
- **Trap-2 · A song file is shared.** A change in `Songs/` changes the full book too.
- **Trap-3 · Compile from the repo root.** Paths are relative.
- **Trap-4 · Never save a log as `<name>.out`.** hyperref owns that file; the second pass fails.
- **Trap-5 · Chords written with Italian names do not transpose.** `\[SI&]` in
  `e_camminava_con_loro`, `\[A/Si&dim]` in `nella_tua_parola`.
- **Trap-6 · git from the linked shell.** It cannot delete files, so a commit leaves lock files.
  Paolo runs the commits on the Mac.
- **Trap-7 · `^` must match.** `\memorize` records the chords of a verse, `^` repeats them in order:
  the count must be the same.

## 2 · Measured facts (planner, 2026-12-30)

- v1 A4 with chords rebuilt in the linked shell from the current sources (two stubs: Italian babel,
  ccicons) = 164 pages, as in `Releases/`. Page text differs only in ligatures and symbols, in the
  thematic index, in the date and on page 143 (one chord corrected after the print).
- Songs with a page turn in v1 A4 = 0 of 239 (217 songs, 22 also in a second key). Two take two
  pages, on facing pages: Luce del mondo (84–85), Mi hai tenuto per mano (90–91).
- First-aid test: `songs.sty` v3.0 relabelled v3.1, TeX Live 2023, booklet NataleMessa26: text equal
  to the one with the local fix; without either, 4 errors and joined lines.
- Transposition test: a macro `\canto[-2]{file}` that adds 2 semitones down only where it is called
  gives the same text as a copy edited by hand (Il canto dell'amore). The song file does not change.
- One pass of the full A4 book = 1.9 s in the linked shell.

## 3 · °report

Written by the **°orchestrator** when every **°task** is 🟢.
