# -*- coding: utf-8 -*-
"""
Created on Sun Sep  7 13:49:04 2025
Numero di Automobili: { 0-2 :Pochissime , 3-15 ; Poche , 16-30  :Molte, >= 30 : Moltissime}
Semaforo Verde : { 20-25 :Corto, 26-30 : Medio      31-35 Lungo, >=36 : lunghissimo

@author: marco
"""
import pandas as pd

data =pd.read_csv("C:\\Users\\marco\\Desktop\\15092025\\aNC_SIMULATED.csv")

listaNc = data['16']


def categoryEL(element):
    if element in range(0,2):
        return 0, 'Poco'
    if element in range(3,15):
        return 1, 'Medio'
    if element in range (16,30):
        return 2, 'Molto'
    if element in range(30,150):
        return 3, 'Moltissimo'
    
listGL = [21,26,20,26,30]

def categoryGL(element):
    if element in range(20,25):
        return 0, 'Poco'
    if element in range(26,30):
        return 1, 'Medio'
    if element in range (30,35):
        return 2, 'Molto'
    if element in range(36,150):
        return 3, 'MoltissimIo'


def categoryNc(lista, lista_c = [] ):
    for el in lista:
        lista_c.append(categoryEL(el))
    return lista_c


def categoryGL_(lista, lista_c = [] ):
    for el in lista:
        lista_c.append(categoryGL(el))
    return lista_c

listaNcCategory = categoryNc(listaNc)

listaGlCategory =categoryGL_(listGL)

print('Lista Categorie dati dataset numero auto')
print( listaNcCategory)

# eFFETTUA CATEGORIZZAZIONE DI LISTA AUTO E Green light

