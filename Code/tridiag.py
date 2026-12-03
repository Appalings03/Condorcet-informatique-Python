# -*- coding: utf-8 -*-

import numpy as np

def tridiag(a,b,c,z):
    """Solving Ay=z with A being triadiagonal
        main-diagonal is "a" ; sub-diagonal is "b" ; upper-diagonal is "c" 
        The solution y is provided as a 1D numpy array"""
    N=z.size
    y=np.zeros(N)
    cstar=np.zeros(N)
    astar=np.zeros(N)
    astar[0]=a[0]
    cstar[0]=c[0]/a[0]
    y[0]=z[0]/astar[0]
    for k in range(1,N):
        astar[k]=a[k]-b[k]*cstar[k-1]
        cstar[k]=c[k]/astar[k]
        y[k]=(z[k]-b[k]*y[k-1])/astar[k]
    for k in range(N-2,-1,-1):
        y[k]=y[k]-cstar[k]*y[k+1]
    return y