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

df = pd.read_csv("C:\\Users\\marco\\Desktop\\GIOCO CARTE\\TabellaCarte2708Morning.csv")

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





