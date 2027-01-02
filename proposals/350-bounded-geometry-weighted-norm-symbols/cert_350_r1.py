"""Package 350 round 1: out-of-repo compile certificate for the spliced appH.

Run from the repository root:

    python scripts/run_capped.py --timeout 575 -- python -I proposals/350-bounded-geometry-weighted-norm-symbols/cert_350_r1.py baseline
    python scripts/run_capped.py --timeout 575 -- python -I proposals/350-bounded-geometry-weighted-norm-symbols/cert_350_r1.py

`baseline` compiles the UNMODIFIED PRE tree; the default compiles the spliced
tree.  The pair is the control that decides whether an Overfull hbox belongs to
this payload or predates it: the payload is clean iff its >2pt box count matches
the baseline's.

This is the pdflatex half of scripts/payload_kit.py compile_cert.  The kit's
throwaway-repository `git diff --check` step is deliberately NOT run here: the
dispatch for this package forbids every git write command, and `git init` plus
`git commit` in a scratch tree is a write.  The whitespace consequence of that
omission is covered instead by the byte-level checks in gen_350_r1.py (CRLF-only,
no BOM, no trailing whitespace, escape survival) and by the kit's own guards,
all 22 positive controls of which fired.

The scratch tree is created OUTSIDE the repository and removed at the end.
No repository file is written.
"""
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SCRATCH = os.path.abspath(os.path.join(os.environ.get("TEMP", "/tmp"),
                                       "namcg350cert"))
D = os.path.join(SCRATCH, "src")
FAIL_PT = 2.0
APP = os.path.join("chapters", "appH-microscopic-proofs.tex")

assert not os.path.normcase(SCRATCH).startswith(os.path.normcase(ROOT)), \
    "scratch dir must be outside the repository"

BASELINE = len(sys.argv) > 1 and sys.argv[1] == "baseline"
print("MODE %s" % ("baseline (PRE bytes, no replacement)" if BASELINE
                   else "post (spliced)"))
spliced = None if BASELINE else \
    open(os.path.join(HERE, "appH-spliced-r1.tex"), "rb").read()

if os.path.exists(SCRATCH):
    shutil.rmtree(SCRATCH, onerror=lambda f, p, e: (os.chmod(p, 0o700),
                                                    shutil.rmtree(p))[1])
os.makedirs(D)
for f in ["namcg-book7.tex", "namcg-book.jpg", "namcg-cover2.pdf"]:
    if os.path.exists(os.path.join(ROOT, f)):
        shutil.copy2(os.path.join(ROOT, f), D)
for f in os.listdir(ROOT):
    if f.startswith("graphic-") and f.endswith(".png"):
        shutil.copy2(os.path.join(ROOT, f), D)
for sub in ["chapters", "bib", "figs", "frontmatter"]:
    if os.path.isdir(os.path.join(ROOT, sub)):
        shutil.copytree(os.path.join(ROOT, sub), os.path.join(D, sub))
print("scratch %s" % D)

tgt = os.path.join(D, *APP.split(os.sep))
if spliced is not None:
    before = open(tgt, "rb").read()
    assert before != spliced, "spliced file identical to PRE: nothing was spliced"
    open(tgt, "wb").write(spliced)
    print("replaced %s: %d B -> %d B" % (APP, len(before), len(spliced)))
else:
    print("PRE bytes kept: %d B" % os.path.getsize(tgt))

run = lambda cmd: subprocess.run(cmd, cwd=D, capture_output=True, text=True,
                                 errors="replace", timeout=520)
tex = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "namcg-book7.tex"]
rcs = [run(c).returncode for c in (tex, ["bibtex", "namcg-book7"], tex, tex)]
print("sequence pdflatex; bibtex; pdflatex; pdflatex  rc=%s" % rcs)

log = ""
lp = os.path.join(D, "namcg-book7.log")
if os.path.exists(lp):
    log = open(lp, "rb").read().decode("latin-1")
ucit = len(re.findall(r"Citation `.*' on page .* undefined", log))
uref = len(re.findall(r"Reference `.*' on page .* undefined", log))
mult = len(re.findall(r"multiply[- ]defined", log))
print("undefined citations %d, undefined references %d, multiply defined %d"
      % (ucit, uref, mult))
boxes = [float(m.group(1)) for m in
         re.finditer(r"Overfull \\hbox \(([\d.]+)pt too wide\)", log)]
big = sorted([b for b in boxes if b > FAIL_PT], reverse=True)
print("Overfull hbox: total %d, > %.1fpt %d, max %.3fpt, list %s"
      % (len(boxes), FAIL_PT, len(big), max(boxes) if boxes else 0.0,
         ["%.3f" % b for b in big[:12]]))
# Locate every overfull box by its raw log context, so the baseline/post
# comparison is by CONTENT and not merely by count, and so the offending
# source line can be identified without keeping the scratch tree.
ll = log.split("\r\n") if "\r\n" in log else log.split("\n")
for k, ln in enumerate(ll):
    if "Overfull \\hbox" in ln or "Underfull \\hbox" in ln:
        print("  LOG[%d] %s" % (k, ln.strip()))
        for j in range(k + 1, min(k + 4, len(ll))):
            if ll[j].strip():
                print("        ctx: %s" % ll[j].strip()[:150])
m = re.search(r"Output written on .*?\((\d+) pages, (\d+) bytes\)", log)
print("Output written: %s" % (m.group(0) if m else "NO OUTPUT"))

probe_ok = True
pp = os.path.join(D, "namcg-book7.pdf")
probes = [] if BASELINE else [
    "The degree-two dressing class: principal symbol, pointwise",
    "completion PROGRAMME CONDITIONAL.",
    "rules out for every weight whose translation action factorizes.",
    "These are statements within the affine dressing subclass"]
if shutil.which("pdftotext") and m:
    txt = subprocess.run(["pdftotext", "-enc", "UTF-8", pp, "-"],
                         capture_output=True).stdout.decode("utf-8", "replace")
    flat = re.sub(r"\s+", " ", re.sub(r"-\s*\n\s*", "", txt))
    for pr in probes:
        n = flat.count(pr)
        print("probe %r: %d" % (pr[:52], n))
        probe_ok = probe_ok and n > 0
else:
    print("probes SKIPPED (pdftotext missing or no PDF)")
    probe_ok = False if probes else True

shutil.rmtree(SCRATCH, ignore_errors=True)
print("scratch removed: %s" % (not os.path.exists(SCRATCH)))

ok = (rcs[0] == 0 and rcs[2] == 0 and rcs[3] == 0 and ucit == 0 and uref == 0
      and mult == 0 and m is not None and probe_ok)
print("CERT350 %s %s" % ("BASELINE" if BASELINE else "POST",
                         "PASS" if ok else "FAIL"))
if not BASELINE:
    print("The payload's own verdict is the DIFFERENCE against the baseline: "
          "it adds no Overfull hbox above %.1fpt iff the >%.1fpt list printed "
          "above equals the baseline's." % (FAIL_PT, FAIL_PT))
sys.exit(0 if ok else 1)