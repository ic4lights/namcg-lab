# Core-aspect register (working artifact, 147; live bytes 2026-11-30)

Derived from live sources: ch03 sha1 97f4fd9c3ea6 (38011 B), appH sha1 d442e4e23f46 (971672 B),
ch17 sha1 1a5fb39b47ff, ch06 fa2221221e0c, ch04 d97143034e45, ch16 81b2f23ed40d, ch18 f529a3690c92.
Scope: the aspects that the 147 package touches or relies on. This is NOT a full-manuscript register.
The keyword sweep in scan-S1.txt locates the uses; the reads are listed in proposal-r1.md, Source reading.
Prior register: proposals/127-n-dict-kinetic-sign/core-aspect-register.md (items 1-10, still valid; item 1 is extended here).

Columns: locus | what it states | users | effect of 147 | emergence class

1. ass:dictionary hypothesis clause (ch03 L347-349).
   Text: "In a condensate phase in which the matrices X^mu are, to leading order, commutative
   coordinates x^mu I plus fluctuations, there exists a slowly varying field Phi ...".
   Users: 52 dictionary references in 8 files (scan-S1: appH 22, ch17 10, ch03 7, ch16 7, ch06 4, ch07 1, ch18 1).
   FLAG: INCONSISTENT READINGS. The strict reading is that the leading-order operators lie in a commutative
   algebra. Under it the dictionary is empty for Theta != 0 (N1, proposal-r1). The semiclassical reading is
   commutative only in the limit Theta -> 0 (X = Q(x) with a quantization map).
   - Semiclassical reading used by: ch03 rem:ch3-moyal-check L399-402 ("verifies the coordinate-background
     kinematic identity"); ch03 exercise L880-885; ch04 L228-229 ("After a commutative manifold has been
     introduced", with Theta still present); appH L119-121 ("first higher-derivative correction of
     eq:dictionary in this class"); appH L1951 ("x^mu I + Theta A" as Weyl symbols; "eq:dictionary ... an
     identity at dictionary order").
   - Strict/class-separating reading used by: appH L162 ("not of the commutative form of ass:dictionary"),
     L174 ("or the commutative condensate of ass:dictionary"), L208 ("reaches the constant-Theta class ...,
     not the commutative condensate"); ch06 L128-131 (Presentation-A algebra from spectral projections of
     X^mu "whose eigenvalues lie in D", which presupposes jointly commuting X^mu).
   Effect of 147 (if approved): adopts the semiclassical reading (E1 + E2). E3-E5 re-word the three appH
   sentences. ch06 L128-131 is flagged and not edited.
   Emergence class: emergence-critical. The manifold of the reading is built from one-point data of states,
   not input geometry.
2. eq:dictionary (ch03 L351-357) and eq:dict-again (ch17 L384-388). The map itself is unchanged.
3. def:matrix-coords (ch03 L99-115): Theta may be an operator. 147 consumes it: a noncentral Theta is admitted.
   Emergence-preserving.
4. ch17 Problem A (L376-394): derivation must specify "the Hilbert space, Weyl map, continuum limit, and error
   at each order in Theta". 147 consumes it: the appH E6 paragraph lists these data for the coordinate part
   on the rank-4 point. Unchanged.
5. ch17 sec:ch17-done item 1 (L704-706): "derived, or the chains ... re-derived without invoking it. Renaming
   the same map does not meet this item." Unchanged. 147 claims no part of it.
6. ch17 gating (L671-676): B and F are DERIVED only after A. Unchanged.
7. appH sec:status-A Ledger label (L15-20) and Missing step (L210-217). Unchanged.
   FLAG: SCOPE DISCREPANCY (report only). The appH title and Missing step are "matrix-to-modular map"
   (identification with H_D or the mutual-information functional). The ch17 Problem A target and
   sec:ch17-done item 1 are the commutator dictionary. The Missing step names "[X,Phi]" as an alternative
   object, so the two are linked but not identical. No change is proposed.
8. appH 142/143/145 paragraphs (L146-208): exact rank-4 A_{4,12} data. Consumed. E3-E5 re-word three sentences.
9. appH L1951 commutator-type lift: the left action of eq:Dmu-Phi is incompatible with any commutator lift
   (constant Theta). Consumed and unchanged. It bounds what the reading can deliver for the connection.
10. appH 061 bounded obstruction (L3538-3575): Presentation-A data supply no manifold M of the replica, no
    boundary, no region factorization. Preserved conditionally: the one-point manifold of the reading is not
    identified with M (E2 states this). Gatekeeper must test the wording.
11. appH L708 and L743 (141 and 146 scope sentences): "The wedge is a region of the chart of the Poisson limit,
    which uses ass:dictionary". These remain correct under the reading. Not stale.
12. ch06 sec:ch6-modular L125-131: FLAG at-risk, pre-existing. Spectral projections of noncommuting X^mu do not
    jointly define "eigenvalues in D". This holds already for constant Theta (cf. 061 exit (i)). Not edited.
13. ass:aux-metric, ass:lorentzian, ass:emergent-op, eq:g-from-e: untouched. The hard invariant holds.
14. ch03 L337-341 ("construct, from the spectra of X, a commutative manifold"): minor drift. The reading takes the
    manifold from one-point data of states, not from spectra. Not edited; noted for the author.
