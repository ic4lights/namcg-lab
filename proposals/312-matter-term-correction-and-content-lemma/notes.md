# 312 notes (researcher, round 1)

- Inputs read: 311 review-r1.md (full), proposal-r1.md (full), sme-consult-r1.md (full), probe_311_content.py/.out, notes.md.
- PRE hashes (re-hashed 2026-12-28): appH 99bd293b43734dbf8b7f8dcf63206918473fe5f7 / 1764521 (= pin);
  ch02 57a64d7e105cf50ea91aa762fb194bd0847c0b22 / 23776; bib 6a035774a5b604ba35f4a6c2404a026abdbab0d7 / 46513.
- All three files CRLF in working tree (index LF).
- "bosonic" occurrences tied to eq:Smatrix: appH 6065 ("The displayed action is bosonic."), 7888, 8035, 8195, 9367; ch02 502-505.
- IKKT1997 already in bib (line 102) -> no bib edit.
- Anchor "\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:" count 1, line 3293; preceded by item-221 paragraph (3252-3291).
- Normalisation (appH 9279): H_i = (-Box)(x)1 + Sigma_i^{ab}(x)Z_ab summed over ordered pairs; vector Sigma = minus generator; spinor minus 1/4[G^a,G^b]. tr(S12 S12): vector -2, spinor -s/4. c2 = -2 + s/8.
- Derivation: delta^2 (1/2 sum w Tr ln) = 1/2 sum w (Tr R d2H - Tr R dH R dH); single-Sigma terms vanish (tr Sigma=0);
  Sigma-Sigma: sum_{abcd} c2(dd-dd) Tr[R K_ab R K_cd] = 2 c2 sum_{ab} = 4 c2 sum_{a<b}; times -1/2 -> -2 c2 T2. (F1 confirmed.)
- T2 = sum_{a<b} Tr[R K R K], K anti-Hermitian, R>0 -> T2 = -sum ||R^{1/2} K R^{1/2}||^2 <= 0, zero iff all ad dF_ab = 0 iff dF central.
- c2 for count-balanced D=3,4,6 (s=2,4,8): -7/4, -3/2, -1 (an earlier mental value -7/8 was wrong; sympy L4 is authoritative).
- verify_312_lemma.out: 53 PASS, ALL PASS (teeth: old -1/2 c2 fails rel 0.75; non-central bg fails).
- IKKT1997 Sec 3.2 (3.14),(3.17),(3.18),(3.51) read in scratchpad p1/ikkt.txt; arXiv record fetched (NPB 498 467-491, DOI 10.1016/S0550-3213(97)00290-3).
- Decisions: apply 6065/9367 (referent is eq:Smatrix in Presentation-A Poisson-limit paragraphs); drop 311 stationarity clause; exactness upgrade taken.
- make_payload_r1.out: GENERATOR OK; appH POST 8869d13d.../1769625; ch02 POST 283a0183.../23859; bib unchanged.
- cert_r1.out: CERT PASS, 0 overfull, 0 undefined, 700 pages, probes 1/1.
- proposal-r1.md written.
