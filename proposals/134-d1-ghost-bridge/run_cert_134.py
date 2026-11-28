# Compile certificate for item 134 r1: OUT-OF-REPO only (%TEMP%\build134).
# Two trees (ctrl = copy of the repo, splice = appH replaced by the spliced bytes
# and bib/namcg.bib with bib-134-new.bib appended); copy ignores .git, scratch,
# proposals, reports. Each tree: pdflatex, bibtex, pdflatex, pdflatex. Scan the
# final logs for Overfull \hbox > 2pt, undefined / multiply-defined references
# and citations, page counts; payload probe via pdftotext. Writes cert-134.txt
# here and deletes the trees. Repository untouched.
import hashlib
import io
import os
import re
import shutil
import subprocess
import sys

REPO = r"C:\Users\redgi\Projects\namcg-lab@gpu"
HERE = os.path.dirname(os.path.abspath(__file__))
SPL = os.path.join(HERE, "appH-spliced-134.tex")
NEWBIB = os.path.join(HERE, "bib-134-new.bib")
POST_SHA1 = "7cfdb9b5bbe4819bef95d63e77cfe51b2d7ac731"
DEST = os.path.join(os.environ["TEMP"], "build134")
CERT = os.path.join(HERE, "cert-134.txt")
PROBES = ["holonomy sheet", "multiplicity space that commutes"]
L = []


def w(s):
    L.append(s)
    print(s, flush=True)


def mktrees():
    spl = io.open(SPL, "rb").read()
    if hashlib.sha1(spl).hexdigest() != POST_SHA1:
        raise AssertionError("spliced file is not the pinned POST")
    ign = shutil.ignore_patterns(".git", "scratch", "proposals", "reports")
    for tag in ("ctrl", "splice"):
        d = os.path.join(DEST, tag)
        if os.path.isdir(d):
            shutil.rmtree(d)
        shutil.copytree(REPO, d, ignore=ign)
    shutil.copyfile(SPL, os.path.join(DEST, "splice", "chapters", "appH-microscopic-proofs.tex"))
    bibp = os.path.join(DEST, "splice", "bib", "namcg.bib")
    old = io.open(bibp, "rb").read()
    io.open(bibp, "wb").write(old + b"\r\n" + io.open(NEWBIB, "rb").read())
    a = os.path.getsize(os.path.join(DEST, "ctrl", "chapters", "appH-microscopic-proofs.tex"))
    b = os.path.getsize(os.path.join(DEST, "splice", "chapters", "appH-microscopic-proofs.tex"))
    w("trees built under %s; appH bytes ctrl=%d splice=%d delta=%d; splice appH sha1=%s (pinned POST)"
      % (DEST, a, b, b - a, POST_SHA1))


def run(d, cmd, log):
    with io.open(os.path.join(d, log), "wb") as fh:
        p = subprocess.run(cmd, cwd=d, stdout=fh, stderr=subprocess.STDOUT)
    return p.returncode


def scan(d):
    txt = io.open(os.path.join(d, "namcg-book7.log"), encoding="utf-8", errors="replace").read()
    boxes = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", txt)
    big = [b for b in boxes if float(b) > 2.0]
    undef = len(re.findall(r"LaTeX Warning: (Reference|Citation).*undefined", txt))
    mult = len(re.findall(r"LaTeX Warning: .*multiply.defined", txt))
    pages = re.findall(r"Output written on namcg-book7.pdf \((\d+) page", txt)
    mx = max([float(b) for b in boxes], default=0.0)
    return len(boxes), len(big), undef, mult, pages, mx


def main():
    mktrees()
    pdf = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "namcg-book7.tex"]
    for tag in ("ctrl", "splice"):
        d = os.path.join(DEST, tag)
        rcs = [run(d, pdf, "p1.out"), run(d, ["bibtex", "namcg-book7"], "bib.out"),
               run(d, pdf, "p2.out"), run(d, pdf, "p3.out")]
        w("%s rc pdflatex/bibtex/pdflatex/pdflatex = %s" % (tag, rcs))
        blg = io.open(os.path.join(d, "namcg-book7.blg"), encoding="utf-8", errors="replace").read()
        w("%s bibtex warnings=%d errors=%s" % (tag, blg.count("Warning--"),
                                               re.findall(r"There (?:were|was) (\d+) error", blg)))
    for tag in ("ctrl", "splice"):
        boxes, big, undef, mult, pages, mx = scan(os.path.join(DEST, tag))
        w("%s/final log: boxes=%d overfull>2pt=%d max=%.2fpt undef=%d mult=%d pages=%s"
          % (tag, boxes, big, mx, undef, mult, pages))
    for tag in ("ctrl", "splice"):
        d = os.path.join(DEST, tag)
        bbl = io.open(os.path.join(d, "namcg-book7.bbl"), encoding="utf-8", errors="replace").read()
        w("%s bbl has AmbroseSinger1953/KobayashiNomizu1963/InonuWigner1953: %s"
          % (tag, [k in bbl for k in ("AmbroseSinger1953", "KobayashiNomizu1963", "InonuWigner1953")]))
        try:
            subprocess.run(["pdftotext", "-q", "namcg-book7.pdf", "out.txt"], cwd=d, check=True)
            t = io.open(os.path.join(d, "out.txt"), encoding="utf-8", errors="replace").read().lower()
            flat = " ".join(t.split()).replace("- ", "-")
            for pr in PROBES:
                w("%s probe '%s' hits=%d (line-wrap-normalised)" % (tag, pr, flat.count(pr)))
        except Exception as e:
            w("%s pdftotext failed: %s" % (tag, e))
    io.open(CERT, "w", newline="\r\n").write("\n".join(L) + "\nCERT-DONE\n")
    shutil.rmtree(DEST, ignore_errors=True)
    print("tree deleted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
