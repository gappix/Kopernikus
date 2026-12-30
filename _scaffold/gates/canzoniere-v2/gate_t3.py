"""Check the song checker on the first edition, then the current songs.

Logic:
    • extract the songs of the first edition from the git tag into a temporary folder
    • the checker must find there every defect already known (a checker that finds less is wrong)
    • on the current songs, every finding must be in the list of accepted findings

    The checker prints one finding per line: RULE <tab> FILE <tab> DETAIL. FILE is the file name.
    The accepted list has the same first two columns, then the reason.

Usage:
    Run from the repo root: python3 _scaffold/gates/canzoniere-v2/gate_t3.py [--full]
    Without --full, only the test on the first edition runs.
"""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

# ==============================================================================
# EXPECTED VALUES (written before the task ran)
# ==============================================================================

CHECKER = Path("tools/check_songs.py")
ACCEPTED = Path("tools/check_songs_accepted.tsv")
TAG = "v1.0.0"
KNOWN = {
    "italian-chord": {"e_camminava_con_loro.tex", "nella_tua_parola.tex"},
    "no-author": {
        "e_camminava_con_loro.tex",
        "santo_campagnolo.tex",
        "spirito_santo_discendi_tra_noi.tex",
    },
    "no-moment": {"mani_che_si_stringono.tex", "veniamo_ad_incontrarti.tex"},
    "old-missal": {"gloria_gen_verde.tex", "gloria_giombini.tex", "gloria_ricci.tex"},
    "spelling": {
        "benedici_il_signore.tex",
        "camminero.tex",
        "come_ti_ama_dio.tex",
        "ecco_gli_angeli_cantare.tex",
        "giullare_dei_campi.tex",
        "gloria_giombini.tex",
        "non_di_solo_pane.tex",
        "senti_l_angelo.tex",
        "tu_scendi_dalle_stelle.tex",
    },
}

# ==============================================================================
# CHECKS
# ==============================================================================


def run_checker(songs: Path) -> set[tuple[str, str]]:
    """Run the checker on a folder of songs.

    Args:
        songs: folder that holds the chapters

    Returns:
        pairs (rule, file name)
    """
    out = subprocess.run(
        [sys.executable, str(CHECKER), str(songs)], capture_output=True, text=True, check=False
    ).stdout
    return {tuple(line.split("\t")[:2]) for line in out.splitlines() if "\t" in line}


def check_first_edition() -> tuple[bool, str]:
    """Look for the known defects in the songs of the first edition.

    Returns:
        (passed, one-line report)
    """
    with tempfile.TemporaryDirectory() as folder:
        archive = subprocess.run(["git", "archive", TAG, "Songs"], capture_output=True, check=True)
        subprocess.run(["tar", "-x", "-C", folder], input=archive.stdout, check=True)
        found = run_checker(Path(folder) / "Songs")
    known = {(rule, name) for rule, names in KNOWN.items() for name in names}
    missed = sorted(known - found)
    return not missed, f"{TAG}: {len(known) - len(missed)} known defects / {len(known)} {missed[:6]}"


def check_current() -> tuple[bool, str]:
    """Look for findings that nobody accepted in the current songs.

    Returns:
        (passed, one-line report)
    """
    accepted = set()
    if ACCEPTED.is_file():
        rows = ACCEPTED.read_text(encoding="utf-8").splitlines()
        accepted = {tuple(row.split("\t")[:2]) for row in rows if row.count("\t") >= 2}
    open_findings = sorted(run_checker(Path("Songs")) - accepted)
    line = f"current: {len(open_findings)} open findings, {len(accepted)} accepted"
    return not open_findings, f"{line} {open_findings[:6]}"


# ==============================================================================
# CLI
# ==============================================================================


def main() -> int:
    """Run the checks, print one line each and the verdict.

    Returns:
        0 on PASS, 1 on FAIL
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true", help="check the current songs too")
    args = parser.parse_args()
    if not CHECKER.is_file():
        print(f"FAIL {CHECKER} does not exist\nVERDICT: FAIL")
        return 1

    results = [check_first_edition()] + ([check_current()] if args.full else [])
    for passed, line in results:
        print(("OK   " if passed else "FAIL ") + line)
    verdict = all(passed for passed, _ in results)
    print("VERDICT:", "PASS" if verdict else "FAIL")
    return 0 if verdict else 1


if __name__ == "__main__":
    sys.exit(main())
