# Compile certificate for item 132 r2: OUT-OF-REPO only (%TEMP%\build132r2).
# Two trees (ctrl = untouched copy, splice = appH replaced by the spliced
# bytes), pdflatex x2 each, scan logs: Overfull \hbox > 2pt, undefined or
# multiply-defined refs, page counts, payload probe via pdftotext.
# Writes cert-132-r2.txt here; deletes the trees. Repo untouched.
import io
import os
import re
import shutil
import subprocess
import sys

DEST = os.path.join(os.environ["TEMP"], "build132r2")
CERT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "cert-132-r2.txt")
L = []


def w(s):
    L.append(s)
    print(s)


def run(d, log):
    with io.open(os.path.join(d, log), "wb") as fh:
        p = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
             "namcg-book7.tex"], cwd=d, stdout=fh, stderr=subprocess.STDOUT)
    return p.returncode


def scan(d):
    txt = io.open(os.path.join(d, "pass2.log"), encoding="utf-8",
                  errors="replace").read()
    boxes = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", txt)
    big = [b for b in boxes if float(b) > 2.0]
    undef = len(re.findall(r"LaTeX Warning: (Reference|Citation).*undefined",
                           txt))
    mult = len(re.findall(r"LaTeX Warning: .*multiply.defined", txt))
    pages = re.findall(r"Output written on namcg-book7.pdf \((\d+) page",
                       txt)
    return len(boxes), len(big), undef, mult, pages


def main():
    rc = {}
    for tag in ("ctrl", "splice"):
        d = os.path.join(DEST, tag)
        rc[tag + "1"] = run(d, "pass1.log")
        rc[tag + "2"] = run(d, "pass2.log")
    w("ctrl pass2 rc=%d" % rc["ctrl2"])
    w("splice pass2 rc=%d" % rc["splice2"])
    if rc["ctrl2"] != 0 or rc["splice2"] != 0:
        w("CERT-FAIL: pdflatex halt")
    w("== Output written")
    for tag in ("ctrl", "splice"):
        boxes, big, undef, mult, pages = scan(
            os.path.join(DEST, tag))
        w("%s/pass2.log: boxes=%d overfull>2pt=%d undef=%d mult=%d "
          "pages=%s" % (tag, boxes, big, undef, mult, pages))
    w("== payload-in-pdf probe (pdftotext; token 're-entry', absent from")
    w("   live chapters/ per gk132 J26; multi-word phrases line-wrap, so a")
    w("   single hyphenated token is used; hyphen+line-break artifacts are")
    w("   rejoined before counting -- cert-132 lesson)")
    for tag in ("ctrl", "splice"):
        d = os.path.join(DEST, tag)
        try:
            subprocess.run(["pdftotext", "-q", "namcg-book7.pdf", "out.txt"],
                           cwd=d, check=True)
            t = io.open(os.path.join(d, "out.txt"), encoding="utf-8",
                        errors="replace").read().lower()
            flat = " ".join(t.split()).replace("- ", "-")
            w("%s probe-hits=%d (raw) / %d (line-wrap-normalised)"
              % (tag, t.count("re-entry"), flat.count("re-entry")))
        except Exception as e:
            w("%s pdftotext failed: %s" % (tag, e))
    io.open(CERT, "w", newline="\r\n").write("\r\n".join(L) + "\r\n"
                                             "CERT-DONE\r\n")
    shutil.rmtree(DEST, ignore_errors=True)
    w("tree deleted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
