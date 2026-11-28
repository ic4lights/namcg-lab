# Rebuild out-of-repo compile-cert trees for item 132.
# Previous copy wrongly ignored '*.pdf' at every level and dropped figs/*.pdf.
# Ignore only .git, scratch, proposals, reports. Writes only under %TEMP%.
import io
import os
import shutil
import sys

REPO = r"C:\Users\redgi\Projects\namcg-lab@gpu"
SPliced = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "appH-spliced-132.tex")
DEST = os.path.join(os.environ["TEMP"], "build132")
IGN = shutil.ignore_patterns(".git", "scratch", "proposals", "reports")


def mk(tag):
    d = os.path.join(DEST, tag)
    if os.path.isdir(d):
        shutil.rmtree(d)
    shutil.copytree(REPO, d, ignore=IGN)
    return d


def main():
    c = mk("ctrl")
    s = mk("splice")
    app = os.path.join(s, "chapters", "appH-microscopic-proofs.tex")
    shutil.copyfile(SPliced, app)
    n = sum(1 for f in os.listdir(os.path.join(c, "figs"))
            if f.endswith(".pdf"))
    print("figs pdf count ctrl=%d" % n)
    la = os.path.getsize(os.path.join(c, "chapters",
                                      "appH-microscopic-proofs.tex"))
    lb = os.path.getsize(app)
    print("appH bytes ctrl=%d splice=%d delta=%d" % (la, lb, lb - la))
    return 0


if __name__ == "__main__":
    sys.exit(main())
