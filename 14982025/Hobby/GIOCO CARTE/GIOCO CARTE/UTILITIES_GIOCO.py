# -*- coding: utf-8 -*-
"""
Created on Tue Aug 26 09:30:29 2025

@author: marco
"""

# -*- coding: utf-8 -*-
"""
Created on Tue Aug 26 08:17:21 2025

@author: marco
"""

import numpy as np
import random as rnd
import pandas as pd
import math as mth
import matplotlib as plt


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


def confronto(x,y):
    return x > y

def confrontoLess(x,y):
    return x < y

def confrontoGeneral(lista,lista2):
    counterTotal = 0
    counterG1 = 0
    counterG2 = 0
    pareggiG1G2 = 0
    for idx in range(len(lista)):
        if(confronto(lista[idx], lista2[idx])):
            counterG1 = counterG1 + 1
        else:
            if(confrontoLess(lista[idx], lista2[idx])):
                counterG2 = counterG2 + 1
            else:
                pareggiG1G2 = pareggiG1G2 + 1
    return counterG1,counterG2,pareggiG1G2    

def occurrence(lista):
    return [(lista[x], 1 ) for x in range(len(lista))]

def hasMazzo(lista, idx):
    if lista['Mazzo'][idx] == 'G1':
        return 0
    if lista['Mazzo'][idx] == 'G2':
        return 1
    return -1


def isInList(lista, k):
    trovato = -1
    for idx in range(len(lista)):
        if lista[idx] == k:
            return True
    return False

def choiceGetting(lista,k):
    while( ( isInList(lista,k))):
        k = rnd.randint(0,40)
    return k

choiceGetting([0,1,2,3], 3)

def isInListAdd(lista, k):
    lista.append(k)
    return lista
def isInListPOP(lista):
    return lista.pop()

def operazione(K,J,MazzoK,MazzoJ):
    pass


def checkEquality(X,J):
    numK, semeK,_ = X
    numJ, semeJ,_ = J
    if numK == numJ:
        print('Equals')
    return 1

def gioco(lista, mazzoK=[], mazzoJ=[], turno = 0):
    equals = []
    while(len(lista) > 0):
        turno = turno + 1 % 2
        K = isInListPOP(lista)
        turno = turno + 1 % 2
        J = isInListPOP(lista)
        #rint(K)
        #rint(J)
        checkEquality(K, J)
        equals.append(checkEquality(K,J))
        #operazione(K,J,mazzoK,mazzoJ)
    return mazzoJ, mazzoK

gioco(assegnaCarte())


def randomize(listaCarta,mazzoK=[],mazzoJ=[]):
    ottenuti = set()
    idx = 0
    while(idx <= 40):
        turno = 0
        print(turno)
        K = listaCarta[rnd.randint(0,39)]
        if(K not in ottenuti):
            ottenuti.add(K)
            mazzoK.append(K)
        turno = 1
        print(turno)
        J = listaCarta[rnd.randint(0,39)]
        print(K)
        print(J)
        if(J not in ottenuti):
            ottenuti.add(J)
            mazzoJ.append(J)
        idx = idx + 1
        print(idx)
    return mazzoK, mazzoJ

X,Z = randomize(assegnaCarte())

len(Z)
