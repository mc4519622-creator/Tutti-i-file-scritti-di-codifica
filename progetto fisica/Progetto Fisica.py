# -*- coding: utf-8 -*-
"""
Created on Thu Sep  4 08:00:33 2025

@author: marco
"""

def f(x):
    return x**2
# API Integrale : Function, [a,b] 


def integrale(f, a , b):
    sumIntegral = 0
    for x in range(a,b+1):
        sumIntegral = sumIntegral + f(x)
    return sumIntegral
print(integrale(f,1,3))

def differenziale(f,x, x0):
    return f(x - x0) - f(x0)/ (x - x0)

print(differenziale(f,2,1))

def gradiente(f,x_,h):
    grad = []
    for x in x_:
        grad.append(differenziale(f, x, x0))
    return grad

def findMinimum(f,x,x0):
    for idx in range(x,x0):
        if(differenziale(f,idx,x0)) == 0.0:
            return idx
    print (differenziale(f, x, x0))

print(findMinimum(f, 2,1))
    

def s(t): integrale(v(t))
def s_(v0, t, a):
    return v0 * t * 1/2* a * t**2

def s_iterativo(v0,t,a):
    spost = []
    for tempo in range(0,10):
        spost.append(s_(v0, tempo, a ))
    return spost


def v(t): integrale(a(t))
def v_(t): differenziale(s)/differenziale(t)


def Force(a, m):
    return a * m

def Force(v, m):
    return m *differenziale(v(t)) * differenziale(differenziale(t)) 
