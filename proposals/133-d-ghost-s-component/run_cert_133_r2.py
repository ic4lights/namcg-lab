# Compile certificate for item 133 r2: OUT-OF-REPO only (%TEMP%\build133).
# Two trees (ctrl = copy of the repo, splice = appH replaced by the spliced
# bytes); copy ignores .git, scratch, proposals, reports. pdflatex x2 each;
# scan pass-2 logs for Overfull \hbox > 2pt, undefined / multiply-defined
# references, page counts; payload probe via pdftotext. Writes cert-133.txt
# here and deletes the trees. Repository untouched.
import io
import os
import re
import shutil
import subprocess
import sys

REPO = r"C:\Users\redgi\Projects\namcg-lab@gpu"
HERE = os.path.dirname(os.path.abspath(__file__))
SPL = os.path.join(HERE, "appH-spliced-133-r2.tex")
DEST = os.path.join(os.environ["TEMP"], "build133r2")
CERT = os.path.join(HERE, "cert-133-r2.txt")
PROBE = "connection laplacian"
L = []


def w(s):
    L.append(s)
    print(s, flush=True)


def mktrees():
    ign = shutil.ignore_patterns(".git", "scratch", "proposals", "reports")
    for tag in ("ctrl", "splice"):
        d = os.path.join(DEST, tag)
        if os.path.isdir(d):
            shutil.rmtree(d)
        shutil.copytree(REPO, d, ignore=ign)
    shutil.copyfile(SPL, os.path.join(DEST, "splice", "chapters", "appH-microscopic-proofs.tex"))
    a = os.path.getsize(os.path.join(DEST, "ctrl", "chapters", "appH-microscopic-proofs.tex"))
    b = os.path.getsize(os.path.join(DEST, "splice", "chapters", "appH-microscopic-proofs.tex"))
    w("trees built under %s; appH bytes ctrl=%d splice=%d delta=%d" % (DEST, a, b, b - a))


def run(d, log):
    with io.open(os.path.join(d, log), "wb") as fh:
        p = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "namcg-book7.tex"],
                           cwd=d, stdout=fh, stderr=subprocess.STDOUT)
    return p.returncode


def scan(d):
    txt = io.open(os.path.join(d, "pass2.log"), encoding="utf-8", errors="replace").read()
    boxes = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", txt)
    big = [b for b in boxes if float(b) > 2.0]
    undef = len(re.findall(r"LaTeX Warning: (Reference|Citation).*undefined", txt))
    mult = len(re.findall(r"LaTeX Warning: .*multiply.defined", txt))
    pages = re.findall(r"Output written on namcg-book7.pdf \((\d+) page", txt)
    mx = max([float(b) for b in boxes], default=0.0)
    return len(boxes), len(big), undef, mult, pages, mx


def main():
    mktrees()
    rc = {}
    for tag in ("ctrl", "splice"):
        d = os.path.join(DEST, tag)
        rc[tag + "1"] = run(d, "pass1.log")
        rc[tag + "2"] = run(d, "pass2.log")
        w("%s pass1 rc=%d pass2 rc=%d" % (tag, rc[tag + "1"], rc[tag + "2"]))
    for tag in ("ctrl", "splice"):
        boxes, big, undef, mult, pages, mx = scan(os.path.join(DEST, tag))
        w("%s/pass2.log: boxes=%d overfull>2pt=%d max=%.2fpt undef=%d mult=%d pages=%s"
          % (tag, boxes, big, mx, undef, mult, pages))
    for tag in ("ctrl", "splice"):
        d = os.path.join(DEST, tag)
        try:
            subprocess.run(["pdftotext", "-q", "namcg-book7.pdf", "out.txt"], cwd=d, check=True)
            t = io.open(os.path.join(d, "out.txt"), encoding="utf-8", errors="replace").read().lower()
            flat = " ".join(t.split()).replace("- ", "-")
            w("%s probe '%s' hits=%d (line-wrap-normalised)" % (tag, PROBE, flat.count(PROBE)))
        except Exception as e:
            w("%s pdftotext failed: %s" % (tag, e))
    io.open(CERT, "w", newline="\r\n").write("\n".join(L) + "\nCERT-DONE\n")
    shutil.rmtree(DEST, ignore_errors=True)
    print("tree deleted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
