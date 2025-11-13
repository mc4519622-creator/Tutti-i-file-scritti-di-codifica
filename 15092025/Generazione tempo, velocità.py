# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import numpy as np
import random as rnd
def timeArray(x):
    return x / 100
# definisc in centesimi il tempo
time = [timeArray(x) for x in range(1,100)] # generato vettore temporale
def v_():
    v = []
    v.append(rnd.randint(15,50))
    for idx in range(0,len(time)):
        v.append(v[idx] + rnd.randint(0, 5) - rnd.randint(0, 5) % 50 )
    return v

velocities = v_()

def simulation(TimeArray =[], VelocityArray = []):
    for idx in range(0,1000):
        TimeArray.append(time)
        VelocityArray.append( v_() )
    return TimeArray, VelocityArray
time, vel = simulation() #[0.01,..,0,99]
vel  #NB SONO 1000 RECORD AVENTI CIASCUNO 100 ELEMENTI DI VELOCITà

#print('Velocity \n')
#print(v)
#print('Tempo \n')
#print(s)