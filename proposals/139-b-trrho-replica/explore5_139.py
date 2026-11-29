import numpy as np
exec(open('explore4_139.py').read().split('M = 300')[0])
for M in [300, 1200]:
    w = weights(M, 1.0)
    for s in [5.0, 10.0, 20.0]:
        f = np.array([np.exp(-s*sector(w, w, l)).sum() for l in range(0, M)])
        ff = np.concatenate([f[:0:-1], f]); ls = np.arange(-(M-1), M)
        for N in [2]:
            val = (ff*((ls % N == 0) - 1.0/N)).sum()
            print(M, s, N, 'orb rel trace %.4f pred %.4f' % (val, (N*N-1)/(12*N)), ' f0..3', np.round(f[:4],3), ' f[M/2]=%.2e'%f[M//2])
