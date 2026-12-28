# 309 review journal r1
- start: PRE pin appH bbe1824d/1754872 OK. read proposal-r1.md, notes.md.
- verify default reproduced 46/46 CTRL 8/8 (identical to pack). Independent gk309.py (scratchpad, Helmert basis, own G reduction): q=0 NEG N=19 E=10 (-2.38e-10, dps40=dps70), N=23 E=7 k(1,.5) -1.37e-9, N=21 E=30 k(1.2,.8) -5.9e-11; q!=0 sampled all positive.
- Math (a)(b)(c)(d)(e) re-derived by hand: OK. Minor: interlacing text omits rightmost interval/degree count; asymptotic 1/(4pi^2|p|^2) needs kappa=1.
- generator rerun identical output, 47 FIRED 0 DEAD; selftest PASS; independent splice INS a30dafd6/8406 POST 41eef76f/1763278; CERT PASS 0 overfull 698pp; appH/bib re-hash PRE.
- Gaussian-J tooth also fails at q!=0 (N=11,13,15). Anisotropic Green asymptotic: payload 1/(4pi^2|p|^2) off by factor for kappa!=1 (finding).
- offdef 38/38 6/6 identical. scanall 31 4 0.9 50: q=0 -3.85e-9, all q!=0 pos. Truncation test: q=0 negativity disappears when data restricted away from antipode (N=19 cut1; N=31 cut7; N=25 cut3) but persists for small cuts at N=23,25,31 -> finite-volume character, minor scope note.
- findings: M1 kappa asymptotic; m1 interlacing degree/right interval; m2 "fixed coupling"; m3 antipode note (ledger). verdict AWRR 0/1.
