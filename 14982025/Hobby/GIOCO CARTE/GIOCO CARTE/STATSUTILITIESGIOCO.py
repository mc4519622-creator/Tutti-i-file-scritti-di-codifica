# -*- coding: utf-8 -*-
"""
Created on Tue Aug 26 08:11:50 2025

@author: marco
"""

import numpy as np
import random as rnd
import pandas as pd
import math as mth
import matplotlib as plt

df = pd.read_csv("C:\\Users\\marco\\Desktop\\GIOCO CARTE\\TabellaCarte2708-FIXED.csv")

def statisticsCarteAVG(x):
    Carte_G1_AVG, Carte_G2_AVG =np.mean(x['Carte_G1']),np.mean(x['Carte_G2'])
def statisticsCarteSTD(x):
    Carte_G1_STD, Carte_G2_STD = np.std(x['Carte_G1']). np.std(x['Carte_G2'])
    
def statisticsOroAVG(x):
    ORI_G1_AVG, ORI_G2_AVG = np.mean(x['ORI_G1']), np.mean(ORI_G2)
def statisticsOroSTD(x):
    ORI_G1_STD, ORI_G2_STD = np.std(x['ORI_G1']), np.std(ORI_G2)

def statisticsPrimieraAVG(x):
    PRIM_G1_AVG, PRIM_G2_AVG = np.mean(x['Primiera_G1']), np.mean(x['Primiera_G2'])
def statisticsPrimieraSTD(x):
    PRIM_G1_STD, PRIM_G2_STD = np.std(x['Primiera_G1']), np.std(x['Primiera_G2'])
def statisticsSetteBelloAVG(x):
    SetteBello_G1_AVG, SetteBello_G2_AVG = np.mean(x['SetteBello_G1']), np.mean(x['SetteBello_G2'])
def statisticsSetteBelloSTD(x):
    SetteBello_G1_AVG, SetteBello_G2_AVG = np.std(x['SetteBello_G1']), np.std(x['SetteBello_G2'])

def reBelloAVG(x):
    ReBello_G1_AVG, ReBello_G2_AVG = np.mean(x['ReBello_G1']), np.mean(x['ReBello_G2'])
def reBelloSTD(x):
    ReBello_G1_STD, ReBello_G2_STD = np.std(x['ReBello_G1']), np.std(x['ReBello_G2'])

def scopeAVG(x):
    SCOPE_G1_AVG, SCOPE_G2_AVG = np.mean(x['Scope_G1']), np.mean(x['Scope_G2'])
def scopeSTD(x):
    SCOPE_G1_STD, SCOPE_G2_STD = np.std(x['Scope_G1']), np.std(x['Scope_G2'])

def punteggioAVG(X):
    PUNTI_G1_AVG, PUNTI_G2_AVG = np.mean(x['PUNTI_G1']), np.mean(x['PUNTI_G2'])    
def punteggioSTD(X):
    PUNTI_G1_STD, PUNTI_G2_STD = np.std(x['PUNTI_G1']), np.std(x['PUNTI_G2'])


max_PUNTI_G1 = max(df['PUNTI_G1'])
max_PUNTI_G2 = max(df['PUNTI_G2'])

print('Punteggio max G1')
print(max_PUNTI_G1)
print('Punteggio max G2')
print(max_PUNTI_G2)  




def traduciSeme(val):
    if(val == 0): return 'Cuori'
    if(val == 1): return 'Quadri'
    if(val == 2): return 'Fiori'
    if(val == 3): return 'Picche'
    
def assegnaCarte():
    counter = []
    for x in range(1,11):
        for idx in range(0,4):
            counter.append( (x, traduciSeme(idx), False ) )
    return counter


#	Carte_G1	Carte_G2	ORI_G1	ORI_G2	Primiera_G1	Primeria_G2	SetteBello_G1
#	SetteBello_G2	ReBello_G1	ReBello_G2	
#   Scope_G1	Scope_G2	PUNTI_G1	PUNTI_G2	Mazzo

def confronto(x,y):
    return x > y,
def confrontoMore(x,y):
    return x < y
def confrontoEq(x,y):
    return x == y
carteConfronto = confronto(df['Carte_G1'], df['Carte_G2'])
print('G1 Ha vinto')
print(sum(sum(carteConfronto)))
print('G2 Ha vinto o pareggiato')
carteConfrontoMore = confrontoMore(df['Carte_G1'], df['Carte_G2'])
print(sum(carteConfrontoMore))

carteConfrontoEq = confrontoEq(df['Carte_G1'], df['Carte_G2'])
print(sum(carteConfrontoEq))

def compareTo(x,y):
    if x < y :
        return -1
    if y > x :
        return 1
    if y == x:
        return 0
print('***********************************************')
confrontoOri = confronto(df['ORI_G1'], df['ORI_G2'])
print('Ori G1 > Ori G2')
print(sum(sum((confrontoOri))))
confrontoMoreOri = confrontoMore(df['ORI_G1'], df['ORI_G2'])
print('Ori G1 < Ori G2')
print(sum(confrontoMoreOri))
confrontoEqOri = confrontoEq(df['ORI_G1'], df['ORI_G2'])
print('Ori G1 == Ori G2')
print(sum(confrontoEqOri))

print('********************************')

confrontoPrimiera = confronto(df['Primiera_G1'], df['Primiera_G2'])
print('Primiera G1 > Primiera G2')
print(sum(sum((confrontoPrimiera))))
confrontoMorePrimiera = confrontoMore(df['Primiera_G1'], df['Primiera_G2'])
print('Primiera G1 < Primiera G2')
print(sum(confrontoMorePrimiera))
confrontoEqPrimiera = confrontoEq(df['Primiera_G1'], df['Primiera_G2'])
print('Primiera G1 == Primiera G2')
print(sum(confrontoEqPrimiera))




