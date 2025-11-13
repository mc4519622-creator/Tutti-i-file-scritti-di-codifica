# -*- coding: utf-8 -*-
"""
Created on Tue Sep  2 15:20:20 2025

@author: marco
"""

import random as rnd

def mazzo_create(mazzo = [] ,n=11,m=5):
    for x in range(1,n):
        for k in range(1,m):
            mazzo.append((x))
    return mazzo

mazzo1 = mazzo_create()

mazzo2 = mazzo_create()

def terminaGioco(mazzo):
    if mazzo:
        return False
    else:
        return True

def pescaCarta(mazzo):
    if mazzo:
        carta = mazzo.pop(0)
        return carta
    else:
        return 0
    #return mazzo[rnd.randint(0, len(mazzo) - 1)]

def sottraiCarte(mazzo,n):
    return mazzo[0:n]

def getCards(mazzo1, mazzo2):
    iteration = 20
    while iteration  > 0: 
        Carta_uno = pescaCarta(mazzo1)
        Carta_due = pescaCarta(mazzo2)
        if Carta_uno == 0 or Carta_due == 0:
            return 'Gioco Finito'
        print(Carta_uno)
        print(Carta_due)
        if Carta_uno == 1 or Carta_uno == 2 or Carta_uno == 3:
            print('Carta pescata')
            mazzo1.append(sottraiCarte(mazzo2,Carta_uno))
        
        if Carta_due == 1 or Carta_due == 2 or Carta_due == 3:
            print('Carta pescata')
            mazzo2.append(sottraiCarte(mazzo1,Carta_due))



        iteration = iteration - 1