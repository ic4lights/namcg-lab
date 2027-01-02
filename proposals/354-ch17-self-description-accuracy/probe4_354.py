"""Proposal 354 probe 4.

(1) Every pass-5 finding whose HEADING names ch17, so the package covers the
    whole 'ch17 self-description' routing-queue item and not just two findings.
(2) The four enumeration claims at ch17 L802-L807 checked against the
    appendices they name, because the F-13 fix scopes the universal to them.
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
out = []


def emit(s=""):
    out.append(s)
    print(s)


def rd(rel):
    with open(os.path.join(ROOT, rel.replace("/", os.sep)), "rb") as f:
        return f.read().decode("utf-8", errors="replace")


emit("=" * 70)
emit("(1) pass-5 finding headings that name ch17")
emit("=" * 70)
p5 = rd("scratch/scan-3a/pass-5.md").split("\n")
for i, l in enumerate(p5, 1):
    if re.match(r"^###\s+F-\d+", l) and "ch17" in l:
        emit("  pass-5 L%-5d %s" % (i, l.strip()[:150]))
emit()
emit("--- verify-pass5-major claim headings ---")
vp = rd("scratch/scan-3a/verify-pass5-major.md").split("\n")
for i, l in enumerate(vp, 1):
    if re.match(r"^##\s", l):
        emit("  verify L%-5d %s" % (i, l.strip()[:130]))

emit()
emit("=" * 70)
emit("(2) ch17 L802-L807 enumeration vs the appendices it names")
emit("=" * 70)
emit("ch17 L802-L803 claims: Appendix A records the Seeley--DeWitt algorithm")
emit("                       at the working thickness used in Chapter 8.")
a = rd("chapters/appA-seeley-dewitt.tex").split("\r\n")
for i in (1, 4, 5):
    emit("  appA L%d: %s" % (i, a[i - 1]))
emit("  appA sections mentioning 'thickness':")
for i, l in enumerate(a, 1):
    if "thickness" in l.lower() and i < 60:
        emit("      L%-5d %s" % (i, l.strip()[:110]))

emit()
emit("ch17 L804-L805 claims: Appendix B records the replica formula and the")
emit("                       modular Hamiltonian at the thickness used in Ch. 6.")
b = rd("chapters/appB-modular.tex").split("\r\n")
for i in (1, 4, 5):
    emit("  appB L%d: %s" % (i, b[i - 1]))
emit("  appB sections mentioning 'replica' or 'thickness':")
for i, l in enumerate(b, 1):
    if ("replica" in l.lower() or "thickness" in l.lower()) and i < 130:
        emit("      L%-5d %s" % (i, l.strip()[:110]))

emit()
emit("ch17 L805-L806 claims: Appendix C records the Verlet laboratory and the")
emit("                       energy identity used in Chapter 15.")
c = rd("chapters/appC-integrator.tex").split("\r\n")
for i in (1, 4, 5, 6):
    emit("  appC L%d: %s" % (i, c[i - 1]))

emit()
emit("ch17 L807-L808 claims: Appendix D records the SPARC ranking of nu_sqrt")
emit("                       against the RAR, simple MOND, and baryons-only.")
d = rd("chapters/appD-empirical.tex").split("\r\n")
for i in (1,):
    emit("  appD L%d: %s" % (i, d[i - 1]))
for i, l in enumerate(d, 1):
    if re.search(r"MOND|baryon|ranking|RAR", l, re.I):
        emit("      L%-5d %s" % (i, l.strip()[:115]))

emit()
emit("=" * 70)
emit("(3) appD: is there ANY assumption/conjecture/new-physics content?")
emit("=" * 70)
rx = re.compile(r"assum|conjectur|hypothes|postulat|ansatz|new physical|introduc\w*\s+a\s+new", re.I)
for i, l in enumerate(d, 1):
    if rx.search(l):
        emit("  appD L%-5d %s" % (i, l.strip()[:118]))
emit("  (end of appD scan; appD has %d lines)" % len(d))

emit()
emit("=" * 70)
emit("(4) ch17 L809-L811 norm sentence: is it scoped or unscoped?")
emit("=" * 70)
c17 = rd("chapters/ch17-agenda.tex").split("\r\n")
for i in range(808, 812):
    emit("  ch17 L%d: %s" % (i, c17[i - 1]))
emit("  NOTE: L809-L811 say 'If an appendix appears to do so' -- generic,")
emit("        not restricted to A-D. The F-13 fix leaves them untouched.")

with open(os.path.join(os.path.dirname(__file__), "probe4_354.out"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")