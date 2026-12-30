# 01 · CODE MAP — where things are, so no session has to explore

```
Purpose:    one read replaces a repository scan.
            Written by the `mapper` subagent, checked by the researcher.
Read when:  a °task needs code it has not opened before;
            the Explore subagent reads it first.
Refresh:    when folders or entry points change (mapper), not at every session.
Built:      YYYY-MM-DD · commit <hash>
```

## Tree (code only)

```
scripts/
├── <dir_a>/         <purpose>
└── <dir_b>/         <purpose>
_scaffold/gates/
└── <wp>/            one gate_tN.py per °task
```

## Entry points

| file | kind | does | reads | writes |
|---|---|---|---|---|
| `scripts/<dir>/<file>.py` | run / import / test | | | |

## Configs and conventions

| file | used by | holds |
|---|---|---|
| | | |

## Environment
Not repeated here: see the Environment section of `CLAUDE.md`.
