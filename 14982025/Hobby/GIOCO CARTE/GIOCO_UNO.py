# -*- coding: utf-8 -*-
"""
Created on Wed Sep  3 08:51:00 2025

@author: marco
"""
import math as mth
import random as rnd

GIOCO:
    DISPOSIZIONE MAZZI
    PESCA CARTA IN CIMA NEL TUO TURNO
    CONFRONTA CON CARTA IN VTAVOLO
    PRENDI SE PUOI
    SPOSTA CARTA NEL MAZZO ADEGUATO



def mazzoUno():
    color = []
    idc = 1
    for idx in range(1,10):
        color.append((idc, 'BlUE'))
        color.append((idc,'VERDE'))
        color.append((idc,'ROSSO'))
        color.append((idc,'GIALLO'))
        idc = idc + 1
    idc = 1
    for idx in range(1,10):
       color.append((idc, 'BlUE'))
       color.append((idc,'VERDE'))
       color.append((idc,'ROSSO'))
       color.append((idc,'GIALLO'))
       idc = idc + 1
    color.append((0,'BLUE'))
    color.append((0,'VERDE'))
    color.append((0,'ROSSO'))
    color.append((0,'ROSSO'))
    return color

mazzo = mazzoUno()
mazzo2 = scambiAleatori(mazzoUno())
print(len(mazzo2))
def pescaCarta():
    return rnd.randint(1,10), mapCartaColor(rnd.randint(0,3))

def mazzoTOPCarta():
    return rnd.randint(1, 10), mapCartaColor(rnd.randint(0,3))

def cartaInMazzo(mazzo,carta):
    if carta in mazzoUno:
        return carta
    else:
        return -1

def mapCartaColor(x):
    if(x == 0):
        return'BLUE'
    if(x == 1):
        return'VERDE'
    if(x == 2):
        return'ROSSO'
    if(x == 3):
        return 'GIALLO'
print(pescaCarta())

def Confronta(carta1,carta2,mazzo1,mazzo2, turnoGiocatore):
    x,y = carta1
    k,j = carta2
    if turnoGiocatore == 0:
        if x == k:
            mazzo1.append(carta2)
            print(' X == K giocatore 1')
        if y == j:
            print(' Y == J giocatore 2')
            mazzo1.append(carta2)
    else:
        if x == k:
            print('X == K giocatore 2')
            mazzo2.append(carta1)
        if y == j:
            print('Y == J Giocatore1')
            mazzo2.append(carta1)
    print(len(mazzo1))
    print(len(mazzo2))
    return mazzo1,mazzo2


def prendiSeLecito():
    pass
def AggiungiCartaAlMazzo():
    pass