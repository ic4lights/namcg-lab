# JOURNAL 209 r1

start r1 2026-12-13
PRE pin verified live: 5beb9bdcf2bf702770f1c8e5c2b6580f761b236e 1248591 B; DIGEST CURRENT
read: digest; appH L1-20, L146-176, L1323-1340, L1669-1760, L1788-1995 (items 202-208 + Missing step); ch17 L640-690; review-208-r1; review-206-r2 L60-110; ledger 208; frontier pointers; scout 2(a)
plan: spatial endomorphisms sigma_Z(V)=Z(V(x)1_m)Z*+(1-ZZ*); covariant L form; S3 = -(1/g^2) sum w Tr(X J(a)); S3 lemma (traceless) -> weighted compression = RX+c; S2 single-label positivity + Cauchy-Schwarz -> block structure; brackets -> beta=b, bR in Aut cap O(w), m=1; esa intertwining + irreducibility -> onto; implementer U_{alpha,n} O -> W D0 = D0 -> sigma automorphism; plane-splitting non-factorized S4-preserving example killed by S2/S3 via trace of bracket
verify209_r1: V7 sympy generic solve dropped the identity branch (unreliable) -> replaced by ad-eigenvalue reduction + structured solve; off-default (5,3,7) caught a block-index bug in check V5b (kron inner index), fixed; now PASS 200/200 at (6,2,209),(5,3,7),(8,2,31),(4,4,99)
payload iterations: long-inline guard fired (3 bodies > 90 B) -> CS bound moved into aligned display, commutator split; cert probes adjusted for hyphen/ligature PDF text; final SRC f4fb617d 12500 B, INS 561549ff 12564 B 63 CRLF, POST eefe0b30 1261155 B; baseline PRE 547 pp, POST 551 pp, 0 overfull, 0 undefined, closer 26->27; make/test_pins/cert PASS
proposal-r1.md written (latex block byte-identical to payload_src_r1.tex, checked); template removed
