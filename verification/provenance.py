# SPDX-License-Identifier: MIT
"""Compare the frozen draft and optionally a read-only clone of Paleygraph1."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from subprocess import check_output

HERE = Path(__file__).resolve().parents[1]
DRAFT = "89a2819d780237eac27d820ecae4eb1b99fa014a"
ORIGINAL = [
    (DRAFT, "paper/main.tex", "bb111fd08a6852914c19dc2a00bd346ad71d1b7e98660c3791ac1496f8db4ab3"),
    (DRAFT, "paper/main.pdf", "4db1831c4f2d8e30be6f2771a94f3cdf8c124ed1b0402fb075770f90e1e2a1ae"),
]
HISTORY = [
    ("a2983f49fdee56fbd44fca983ebe7945c5931507", "research/round-341-acceptance.json",
     "a3012cdaa948996ae2b441541b484d3f27fdab0d4c172df12a59279db748e127"),
    ("3d64bf0674073e92d530dad2de8f6e807e4e04e1", "research/round-342-acceptance.json",
     "95973941a7b1bea39bbf2feeec0ca76efac7b720bb3312ba3ac0d07f02b3092e"),
    ("faba4b35e6d7d0bd83031784578d98b7cb7275f9", "site/near-cliques.md",
     "b34508c26bb6e5bd09ce99074f2501ce20e651b6e0fe324f682501cda8c3cac7"),
]


def verify(root, sources):
    for rev, path, expected in sources:
        blob = check_output(["git", "-C", root, "cat-file", "blob", f"{rev}:{path}"])
        if sha256(blob).hexdigest() != expected:
            raise SystemExit(f"Unexpected SHA-256 for {rev}:{path}")
        print("SHA-256 OK", rev[:10], path)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--history", type=Path, help="Optional local Paleygraph1 clone")
    args = parser.parse_args()
    verify(HERE, ORIGINAL)
    if args.history:
        verify(args.history, HISTORY)
