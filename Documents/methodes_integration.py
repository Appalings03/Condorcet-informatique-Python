#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import numpy as np

def integrale_pointmilieu(f,a,b,N):
    h=(b-a)/N
    x=np.linspace(a+h/2,b-h/2,N)
    y=f(x)
    I=h*sum(y)
    return I

def integrale_trapeze(f,a,b,N):
    x=np.linspace(a,b,N+1)
    h=x[1]-x[0]
    y=f(x)
    I=h*(sum(y)-y[0]/2-y[-1]/2)
    return I

def integrale_simpson(f,a,b,N):
    try:
        assert N%2==0
    except:
        print('Le parametre N doit etre pair')
        return
    x=np.linspace(a,b,N+1)
    h=x[1]-x[0]
    y=f(x)
    S_P=sum(y[1:N+1:2])
    S_I=sum(y[2:N-1:2])
    I=h/3*(y[0]+4*S_P+2*S_I+y[-1])
    return I
