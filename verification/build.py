# SPDX-License-Identifier: MIT
"""Build outside the source tree. Verify a standalone source bundle if requested."""

from argparse import ArgumentParser
from pathlib import Path
import os
import re
import shutil
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper"
OUT = ROOT / "build"
# Fixed date for PDF metadata, so repeated builds use the same timestamp.
ENV = dict(os.environ, SOURCE_DATE_EPOCH="1797206400", FORCE_SOURCE_DATE="1", TZ="UTC")


def run(cwd, command, *args):
    result = subprocess.run([command, *args], cwd=cwd, env=ENV,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if result.returncode:
        raise SystemExit(result.stdout[-4500:])


def compile_paper(cwd, has_bib):
    def latex():
        run(cwd, "pdflatex", "-interaction=nonstopmode", "-halt-on-error",
            "-file-line-error", "-no-shell-escape", "main.tex")
    latex()
    if has_bib:
        run(cwd, "bibtex", "main")
        blg = (cwd / "main.blg").read_text()
        if "Warning--" in blg:
            raise SystemExit(blg)
    latex()
    latex()
    log = (cwd / "main.log").read_text()
    issues = [line for line in log.splitlines()
              if re.search(r"Overfull|undefined|multiply defined|Missing character|Rerun to get", line)]
    if issues:
        raise SystemExit("\n".join(issues))
    print(next(line for line in log.splitlines() if line.startswith("Output written")))


def build(bundle):
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=OUT) as name:
        work = Path(name)
        for file in ("main.tex", "references.bib"):
            shutil.copyfile(PAPER / file, work / file)
        compile_paper(work, True)
        if bundle:
            archive = work / "paley-review-source.zip"
            with zipfile.ZipFile(archive, "w") as z:
                for file in ("main.tex", "main.bbl"):
                    z.writestr(zipfile.ZipInfo(file, (2026, 12, 14, 0, 0, 0)),
                               (work / file).read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
            proof = work / "replay"
            with zipfile.ZipFile(archive) as z:
                z.extractall(proof)
            compile_paper(proof, False)
            if (proof / "main.pdf").read_bytes() != (work / "main.pdf").read_bytes():
                raise SystemExit("The two builds disagree.")
            shutil.copyfile(archive, OUT / archive.name)
            print("Verified standalone source archive:", OUT / archive.name)
        shutil.copyfile(work / "main.pdf", PAPER / "main.pdf")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", action="store_true")
    build(parser.parse_args().bundle)
