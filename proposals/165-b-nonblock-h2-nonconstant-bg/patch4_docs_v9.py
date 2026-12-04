# patch4_docs_v9.py -- correction pass on proposal-r1.md and TARGET.md (audit trail).
# (1) V9 closed form: pretest2/3 prove N_134 = 2 x2 Q'(r2)/(b F) (F to the FIRST
#     power; the F^2 power was a mis-transcribed probe note; both target forms were
#     tested: F^1 simplify==0, F^2 != 0). Fix all F^2 formula occurrences.
# (2) P2 exact t-dependence: replace my vague "(1+tQ(0))^6-type poly" with the probe's
#     verbatim polynomial (recorded from the probe print).
# Run: python -I proposals/165-b-nonblock-h2-nonconstant-bg/patch4_docs_v9.py
import io
import os

d = os.path.dirname(os.path.abspath(__file__))


def load(name):
    return io.open(os.path.join(d, name), encoding="utf-8", newline="\n").read()


def save(name, s):
    io.open(os.path.join(d, name), "w", encoding="utf-8", newline="\n").write(s)


def rep(s, a, b, n=1):
    assert s.count(a) == n, "count %d for %r" % (s.count(a), a[:80])
    return s.replace(a, b)


tg = load("TARGET.md")
assert "patch4 applied" not in tg
tg = rep(tg, r"Schouten component \(N_{134}(\Theta(t))=2x^2Q'(r^2)/(bF^2)\,t+O(t^2)\) (verified; probe),",
         r"Schouten component \(N_{134}(\Theta(t))=2x^2Q'(r^2)/(bF)\,t+O(t^2)\) (verified; probe,")
tg = rep(tg, "so \\(\\Theta(t)\\) leaves the Poisson locus at \\(t\\neq0\\) and \\(J_1\\) is the first variation",
         "V9 closed forms pinned via pretest2/3) so \\(\\Theta(t)\\) leaves the Poisson locus at\n"
         "\\(t\\neq0\\) and \\(J_1\\) is the first variation")
tg += "\n<!-- patch4 applied: V9 closed form (b F); P2 polynomial verbatim -->\n"
save("TARGET.md", tg)

pr = load("proposal-r1.md")
pr = rep(pr, r"Schouten component is \(N_{134}(\Theta(t))=2x^2Q'(r^2)/(bF^2)\,t+O(t^2)\neq0\) (verified),",
         r"Schouten component is \(N_{134}(\Theta(t))=2x^2Q'(r^2)/(bF)\,t+O(t^2)\neq0\) (verified),")
pr = rep(pr, r"\(2x^2Q'(r^2)/(bF^2)\) (V9a, profile-pinned; probe_165_path.py general profiles), so",
         r"\(2x^2Q'(r^2)/(bF)\) (V9a: profile identity \(2x_2Q_p'(0)/(B_pF_p)\) and general")
pr = rep(pr, r"\(\Theta(t)\) is not Poisson at \(t\neq0\). \(J_1=",
         r"Subs-atom identity, both exact; pretest2/3), so \(\Theta(t)\) is not Poisson at \(t\neq0\). \(J_1=")
pr = rep(pr, r"[F^2(1+tQ(0))^6\)-type poly\(]\neq0\) at \(t\neq0\) (probe P2), so \"exactly",
         r"[F^2(1+4tQ(0)+6t^2Q(0)^2+4t^3Q(0)^3+t^4Q(0)^4)\)]\neq0\) at \(t\neq0\) (probe P2,")
pr = rep(pr, "the path; background Poisson; constant-\\(Q\\) path Poisson; \\(N_{134}=2x^2Q'/(bF^2)\\)",
         "the path; background Poisson; constant-\\(Q\\) path Poisson; \\(N_{134}=2x^2Q'/(bF)\\)")
pr = rep(pr, r"\(N_{134}=2x^2Q'/(bF^2)\) at first order, nonzero)",
         r"\(N_{134}=2x^2Q'/(bF)\) closed form pinned (pretest2/3), nonzero)")
pr += "<!-- patch4 applied: V9 closed form (b F); P2 polynomial verbatim -->\n"
save("proposal-r1.md", pr)
print("PATCH4 DOCS APPLIED")
