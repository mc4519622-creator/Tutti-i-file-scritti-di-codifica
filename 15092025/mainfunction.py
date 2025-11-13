# -*- coding: utf-8 -*-
"""
Created on Mon Sep  8 09:40:52 2025

@author: marco
"""
import pandas as pd

df = pd.read_csv('C:\\Users\\marco\\Desktop\\15092025\\FlussoAuto.csv')
#Flusso Red Green Yellow o similari già creato


def Flusso(numAuto,greenLight):
    w = numAuto
    flusso = []
    while(greenLight and w):
        w = w - 1
        greenLight = greenLight - 1
        flusso.append((w, greenLight))
    return flusso

print(Flusso(15,10))

def iterationFlusso(lsAuto,lsgreenLight):
    df['aNC'], df['gL']
    insert = []
    for idx in range(0, len(lsAuto)):
        insert.append (Flusso(int(df['aNC'][idx]), int(df['gL'][idx])))
    return insert
lista_iterata = iterationFlusso(df['aNC'], df['gL'])
print(len(df))

# L'ALGORITMO TOGLIE ESATTAMENTE N NUMERI INTERI IN N PASSI A PARTIRE DAL
# LEGATO ALLA NUMEROSITà DI AUTO : SECONDO LUPERTO QUESTA è LA MAIN FUNCTION
# DEL SEMAFORO INTELLIGENTE
# Nel caso che le auto siano pià


#Secondo Massimo Luperto il semaforo intelligente deve essere sempre verde
#e quindi servire quando viene impegnato ogni volta la macchina che lo impegna

import csv
# Writing to a CSV file
with open('outPutMainFunction.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(df)

print("Data written successfully!")
