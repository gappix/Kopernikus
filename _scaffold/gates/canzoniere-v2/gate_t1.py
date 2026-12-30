"""Check that the first edition, rebuilt with the TeX lab, equals the released PDFs.

Logic:
    • count the pages of each rebuilt PDF and compare with the expected value
    • compare the letters of each page with the same page of the released PDF
    • accept a different page only if it is in the list of known differences

    The letters f, i, l are left out: ligatures and drawn symbols map to them in the old PDFs.
    Chord symbols, digits and spaces are left out for the same reason.

Usage:
    Run from the repo root, in a shell with pdfinfo and pdftotext:
    python3 _scaffold/gates/canzoniere-v2/gate_t1.py [--full] [--a4 FILE] [--a5 FILE]
    Without --full, only the A4 book is checked.
"""

import argparse
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

# ==============================================================================
# EXPECTED VALUES (written before the task ran)
# ==============================================================================

RELEASES = Path("Releases")
BOOKS = {
    # Pages 155-157 are the thematic index. Page 164 holds the build date.
    # Page 143 has one chord that was corrected after the print.
    "A4": {
        "built": Path("_build/v1/a4.pdf"),
        "released": RELEASES / "Danza la Vita - Chorded - A4 - 2col.pdf",
        "pages": 164,
        "known": {143, 155, 156, 157, 164},
    },
    # The thematic index starts on page 119. The last page holds the build date.
    "A5": {
        "built": Path("_build/v1/a5.pdf"),
        "released": RELEASES / "Danza la Vita - Lyric - A5 - 2col.pdf",
        "pages": 126,
        "known": set(range(119, 127)),
    },
}

# ==============================================================================
# CHECKS
# ==============================================================================


def read_pages(pdf: Path) -> list[Counter]:
    """Count the letters of each page of a PDF.

    Args:
        pdf: file to read

    Returns:
        one letter count per page
    """
    text = subprocess.run(
        ["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True
    ).stdout
    pages = text.split("\f")[:-1]
    return [Counter(re.sub(r"[\W\d_fil]", "", page.lower())) for page in pages]


def check_book(name: str) -> tuple[bool, str]:
    """Compare one rebuilt book with its released PDF.

    Args:
        name: key of BOOKS

    Returns:
        (passed, one-line report)
    """
    book = BOOKS[name]
    if not book["built"].is_file():
        return False, f"{name}: {book['built']} does not exist"
    built, released = read_pages(book["built"]), read_pages(book["released"])
    if len(built) != book["pages"]:
        return False, f"{name}: {len(built)} pages / expected {book['pages']}"
    different = {i for i, (a, b) in enumerate(zip(built, released), 1) if a != b}
    unknown = sorted(different - book["known"])
    line = f"{name}: {len(built)} pages, {len(unknown)} pages with unexpected text {unknown[:12]}"
    return not unknown, line


# ==============================================================================
# CLI
# ==============================================================================


def main() -> int:
    """Run the checks, print one line each and the verdict.

    Returns:
        0 on PASS, 1 on FAIL
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true", help="check the A5 book too")
    parser.add_argument("--a4", type=Path, help="A4 PDF to check instead of the default")
    parser.add_argument("--a5", type=Path, help="A5 PDF to check instead of the default")
    args = parser.parse_args()
    BOOKS["A4"]["built"] = args.a4 or BOOKS["A4"]["built"]
    BOOKS["A5"]["built"] = args.a5 or BOOKS["A5"]["built"]

    results = [check_book(name) for name in (("A4", "A5") if args.full else ("A4",))]
    for passed, line in results:
        print(("OK   " if passed else "FAIL ") + line)
    verdict = all(passed for passed, _ in results)
    print("VERDICT:", "PASS" if verdict else "FAIL")
    return 0 if verdict else 1


if __name__ == "__main__":
    sys.exit(main())
