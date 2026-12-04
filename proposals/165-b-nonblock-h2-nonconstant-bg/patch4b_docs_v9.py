# patch4b_docs_v9.py -- completes patch4 for proposal-r1.md only (TARGET.md was
# already corrected by patch4 before its failed run; patch4 left as the failed
# draft for audit). Same content rules as patch4: V9 closed form (b F, pretest2/3)
# and P2 polynomial verbatim.
import io
import os

d = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(d, "proposal-r1.md")
s = io.open(p, encoding="utf-8", newline="\n").read()
assert "patch4 applied" not in s


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, "count %d for %r" % (s.count(a), a[:80])
    s = s.replace(a, b)


rep(r"Schouten component is \(N_{134}(\Theta(t))=2x^2Q'(r^2)/(bF^2)\,t+O(t^2)\neq0\) (verified),",
    r"Schouten component is \(N_{134}(\Theta(t))=2x^2Q'(r^2)/(bF)\,t+O(t^2)\neq0\) (verified),")
rep(r"\(2x^2Q'(r^2)/(bF^2)\) (V9a, profile-pinned; probe_165_path.py general profiles), so",
    r"\(2x^2Q'(r^2)/(bF)\) (V9a: profile identity \(2x_2Q_p'(0)/(B_pF_p)\) and general")
rep(r"\(\Theta(t)\) is not Poisson at \(t\neq0\). \(J_1=",
    r"Subs-atom identity, both exact; pretest2/3), so \(\Theta(t)\) is not Poisson at \(t\neq0\). \(J_1=")
rep('[F^2(1+tQ(0))^6\\)-type poly\\(]\\neq0\\) at \\(t\\neq0\\) (probe P2), so "exactly',
    "[F^2(1+4tQ(0)+6t^2Q(0)^2+4t^3Q(0)^3+t^4Q(0)^4)\\)]\\neq0\\) at \\(t\\neq0\\) (probe P2,")
rep("the path; background Poisson; constant-\\(Q\\) path Poisson; \\(N_{134}=2x^2Q'/(bF^2)\\)",
    "the path; background Poisson; constant-\\(Q\\) path Poisson; \\(N_{134}=2x^2Q'/(bF)\\)")
rep(r"\(N_{134}=2x^2Q'/(bF^2)\) at first order, nonzero)",
    r"\(N_{134}=2x^2Q'/(bF)\) closed form pinned (pretest2/3), nonzero)")

s += '<!-- patch4 applied: V9 closed form (b F); P2 polynomial verbatim -->\n'
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("PATCH4B APPLIED to proposal-r1.md")
