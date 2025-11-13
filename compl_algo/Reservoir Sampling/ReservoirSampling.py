# -*- coding: utf-8 -*-
"""
Created on Fri Sep  5 09:07:58 2025

@author: marco
"""
import random as rnd
n = 1000

k = 500

def init_(n):
    x = []
    for idx in range(0,n):
        x.append(rnd.randint(0,1000))
         #x.append(1)
    return x

x =init_(n)
#Algoritmo Reservoir Sampling
def Reservoir_Sampling(x, n):
    R = []
    for t in range(0,n):
        if t <= k:
            R.append(x[t])
            #R.append(0)
        else:
            randIndex = rnd.randint(0,len(x))
            R.insert(randIndex, x[t])
            
    return R 

ls_lanci_ = Reservoir_Sampling(x, n)           



import csv
with open('ReservoirSampling.csv', mode='a', newline='', encoding='utf-8')as file:
    writer = csv.writer(file)
    writer.writerow(ls_lanci_)
    print('success')