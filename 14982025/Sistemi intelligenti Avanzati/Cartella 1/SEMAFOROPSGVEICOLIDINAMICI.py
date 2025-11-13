# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import numpy as np
import random as rnd #importazione librerie di utilità
def timeArray(x):   # definisci il tempo in centesimi di progresso
    return x / 100

time = [timeArray(x) for x in range(1,100)] 
def v_():  
    v = [] 
    v.append(rnd.randint(15,50))
    for idx in range(0,len(time)):
        v.append(v[idx] + rnd.randint(0, 5) - rnd.randint(0, 5) % 50 )
    return v

velocities = v_()

def S(v,t):
    return v/t

Space = [v_()[idx] / idx for idx in range(1,100)]

def simulationSpace(TimeArray =[], VelocityArray = [], spaceArray= [] ):
    for idx in range(0,1000):
        TimeArray.append(time)
        VelocityArray.append( v_() )
        spaceArray.append([v_()[idx] / idx for idx in range(1,100)])
    return TimeArray, VelocityArray,spaceArray
TimeArray, VelocityArray,spaceArray = simulationSpace()
simulationSpace()
def tresholdSpike(Space,treshold):
    if(Space > treshold):
        return 1
    else:
        return 0
k = sum(Space)


tresholdSpike(k, np.mean(k))




