# -*- coding: utf-8 -*-
"""
Created on Fri Sep  5 14:04:24 2025

@author: marco
"""

def weightInitialization(k, w= [], T = 50):
    for i in range(0,k):
        for t in range(0,T):
            w.append((i,t,1))
    return w

