# Rebuild out-of-repo compile-cert trees for item 132 round 2.
# Ignore only .git, scratch, proposals, reports (figs/*.pdf must ship).
# Writes only under %TEMP%\build132r2; deletes nothing in the repo.
import os
import shutil
import sys

REPO = r"C:\Users\redgi\Projects\namcg-lab@gpu"
SPliced = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "appH-spliced-132-r2.tex")
DEST = os.path.join(os.environ["TEMP"], "build132r2")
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
    la = os.path.getsize(os.path.join(c, "chapters",
                                      "appH-microscopic-proofs.tex"))
    lb = os.path.getsize(app)
    print("figs pdf count ctrl=%d" % n)
    print("appH bytes ctrl=%d splice=%d delta=%d" % (la, lb, lb - la))
    return 0


if __name__ == "__main__":
    sys.exit(main())
