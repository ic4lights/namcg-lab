"""Proposal 354 probe: appendix labels, ch17 line widths, pending-proposal overlap."""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CH = os.path.join(ROOT, "chapters")


def lines_of(name):
    with open(os.path.join(CH, name), "rb") as f:
        return f.read().decode("utf-8").split("\r\n")


out = []
def emit(s=""):
    out.append(s)
    print(s)


emit("=== appA-appE, appL: first 8 lines, labels and chapter titles ===")
for fn in ["appA-seeley-dewitt.tex", "appB-modular.tex", "appC-integrator.tex",
           "appD-empirical.tex", "appE-rar-bridge.tex", "appL-coupling.tex"]:
    ls = lines_of(fn)
    for i, l in enumerate(ls[:8], 1):
        if "\\label" in l or "\\chapter" in l:
            emit("  %-28s L%d: %s" % (fn, i, l.strip()[:110]))

emit()
emit("=== ch17 line-length profile ===")
ls = lines_of("ch17-agenda.tex")
L = [len(x) for x in ls]
emit("  n=%d  max=%d  mean=%.1f  lines>72=%d  longest5=%s"
     % (len(L), max(L), sum(L) / len(L), sum(1 for x in L if x > 72), sorted(L)[-5:]))

emit()
emit("=== ch17 L571-L590 verbatim with char counts ===")
for i in range(571, 591):
    emit("  L%d [%3d]: %s" % (i, len(ls[i - 1]), ls[i - 1]))

emit()
emit("=== ch17 L799-L811 verbatim with char counts ===")
for i in range(799, 812):
    emit("  L%d [%3d]: %s" % (i, len(ls[i - 1]), ls[i - 1]))

emit()
emit("=== appE L1-L12 (self-scoping) ===")
lsE = lines_of("appE-rar-bridge.tex")
for i in range(1, 13):
    emit("  appE L%d: %s" % (i, lsE[i - 1]))

emit()
emit("=== pending proposal folders: do they touch ch17 / c_star / sqrt-mod? ===")
P = os.path.join(ROOT, "proposals")
for d in sorted(os.listdir(P)):
    if not d[:3].isdigit() or int(d[:3]) < 350:
        continue
    p = os.path.join(P, d)
    if not os.path.isdir(p):
        continue
    fs = sorted(os.listdir(p))
    emit("  %s: %s" % (d, fs))
    for f in fs:
        if not f.endswith(".md"):
            continue
        with open(os.path.join(p, f), encoding="utf-8", errors="replace") as fh:
            tt = fh.read()
        for pat in ["ch17", "c_\\star", "sqrt-mod", "None of the appendices",
                    "F-24", "F-13"]:
            if pat in tt:
                emit("      %s contains %r" % (f, pat))

emit()
emit("=== label uniqueness: sec:ch17-bridge, app:rar-bridge, ass:sqrt-mod ===")
alltex = []
for dirpath, dirnames, filenames in os.walk(CH):
    for fn in filenames:
        if fn.endswith(".tex"):
            alltex.append(os.path.join(dirpath, fn))
for lab in ["sec:ch17-bridge", "app:rar-bridge", "ass:sqrt-mod", "eq:nu-target",
            "sec:status-H", "thm:mT"]:
    defs = []
    uses = 0
    for p in alltex:
        with open(p, "rb") as fh:
            t = fh.read().decode("utf-8")
        for i, l in enumerate(t.split("\r\n"), 1):
            if "\\label{%s}" % lab in l:
                defs.append("%s L%d" % (os.path.basename(p), i))
            uses += len(re.findall(r"\\(?:ref|eqref|autoref|pageref)\{%s\}" % re.escape(lab), l))
    emit("  %-18s defined %d time(s): %s ; used %d time(s)" % (lab, len(defs), defs, uses))

with open(os.path.join(os.path.dirname(__file__), "probe_354.out"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")