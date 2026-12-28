# 306 working notes (researcher, r1)
- PRE appH 29a4deab.../1737225 confirmed at start.
- Key idea A (positive): partial transpose Theta_T on the (X1,X2) Fock factor, in the real structure K X1 K = X1, K X2 K = -X2
  (number basis). Linear isometric involution of HS fluctuations, commutes with dagger, anticommutes with J_2, ad_1,
  commutes with J_1,J_3,J_4, ad_2,ad_3,ad_4. Symbol: f -> f(x1,-x2,x3,x4). NOT an algebra (anti)automorphism -> outside L6516 class.
  Gaussian (Euclidean, definite) measure RP for positive half 1_(0,inf)(J_2). OS reconstruction from matrix data.
- Key idea B (no-go for H3 literally): Ad e^{i pi Q_a} o dagger acts on Hermitian fluctuations as pi-rotation (det +1).
  Gaussian form B(S f,f) with S det -1 on the slice coordinates -> S-odd test functions give negative value. Fails
  for half-spaces {x1>a} and {x2>0}. General: any det+1 point map fails; L6516 class all det +1 -> none RP.
- Key idea C (quartic): Theta_T maps star_Theta to star_{P Theta P}; commutator-square norm invariant iff P Theta P = +-Theta
  (leading order (k Theta l)^2 identity). Impossible for det -1 in 4D. Bounded no-go for point-map reflections.
- verify_306.py: ALL PASS default + offdef (D5 needed sharp x1 support; Gaussian-x1 bumps leak across edge)
- payload r1 built: INS 0818ae1c/9360, POST b378add3/1746585; next cert
- proposal-r1.md written; line refs fixed (L6576 matrix-algebra statement)
- r2: F1 three replacements verbatim (checked: S_2 metric g^{-1}=diag(t1^2,t1^2,t2^2,t2^2), restriction to Pi = G^{-1}); F2 pack fixed 83/75, D1 1.67e-5..2.54e-3, PSD by construction; F3 batched pointer recorded. INS 7ecc5858/9551, POST decfa75a/1746776, CERT PASS 0 overfull.
