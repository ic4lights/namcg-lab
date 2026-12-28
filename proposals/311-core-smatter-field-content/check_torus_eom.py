"""311 check: the Hermitian clock/shift fuzzy-torus background used in probe_311.py is not a
stationary point of the quartic term (eom residual sum_b [X_b,[X_b,X_a]] != 0) and its
commutators are not central. Prints relative residual and the non-central part of [X1,X3]."""
import numpy as np
from probe_311 import torus_bg
for N in (3, 5, 7, 9, 15):
    X = torus_bg(N)[:4]
    res = max(np.linalg.norm(sum(Xb@(Xb@Xa-Xa@Xb)-(Xb@Xa-Xa@Xb)@Xb for Xb in X))/np.linalg.norm(Xa) for Xa in X)
    C = X[0]@X[2]-X[2]@X[0]; nc = np.linalg.norm(C - np.trace(C)/N*np.eye(N))/np.sqrt(N)
    print(f"N={N:2d}: max_a |sum_b [X_b,[X_b,X_a]]|/|X_a| = {res:.4e}   non-central |[X1,X3]|/sqrt(N) = {nc:.4e}")
