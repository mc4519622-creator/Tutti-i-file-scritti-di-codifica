# -*- coding: utf-8 -*-
"""
Created on Mon Sep  8 09:40:52 2025

@author: marco
"""
import pandas as pd

df = pd.read_csv('C:\\Users\\marco\\Desktop\\SISTEMI INTELLIGENTI\\FlussoAuto - Sheet1.csv')
#Flusso Red Green Yellow o similari già creato
def Flusso(numAuto,greenLight):
    w = numAuto
    flusso = []
    if(greenLight > numAuto):
        while(greenLight and w):
            w = w - 1
            greenLight = greenLight - 1
            flusso.append((w, greenLight))
    else:
        return [numAuto - greenLight]
    return flusso

def accumulaCoda():
    pass
def serviVerde():
    pass

def liberaincrocio():
    pass

def effettuaPassaggio(semaforo, timeRed, timeYellow, timeGreen):
    if semaforo == 0:
        idx = 0
        while(idx < timeRed):
            accumulaCoda()
            idx = idx + 1
        return 1
    if semaforo == 1:
        idx_ = 0
        while(idx_ < timeGreen):
            serviVerde()
            idx_ = idx_ + 1
        return 2
    if semaforo == 2:
       idx__ = 0
       while(idx__ < timeYellow)
           idx__ = idx + 1
           liberaIncrocio()
        return 0