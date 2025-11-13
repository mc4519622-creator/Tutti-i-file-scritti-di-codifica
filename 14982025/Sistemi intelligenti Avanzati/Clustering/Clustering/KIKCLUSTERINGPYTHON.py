# -*- coding: utf-8 -*-
"""
Created on Mon Aug 25 18:06:04 2025

@author: marco
"""
import math as mth

def sigma(x,y):
    pass

def kikCluster(v,index):
    if(mth.abs(v[index]) == 0):
        return None
    if(mth.abs(v[index]) == 0):
        return (v[index],index)
    pigreco = []
    C = [[]]
    pigreco[index], u,a,index = v[index]
    
    C[index].append( pigreco[index])
    C[index].append( (sigma(pigreco[index],u),1) )
    kikCluster(v[index].remove(C[index]), index + 1)