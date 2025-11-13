# -*- coding: utf-8 -*-
"""
Created on Tue Aug 26 14:56:05 2025

@author: marco
"""
import random as rnd
#Esercizio proposto da Emmanuel Esposito : effettuare una scelta tra un miliardo

def choice(n=10, idx = 0, g=1000000000, scelta = []):

    while(idx < n):
        scelta.append(rnd.randint(0,g))
        idx = idx + 1
    return scelta
#print(choice())

#Eserizio proposto da Alfio Ferrara : scrivere l'algoritmo del bubblesort

def bubble_sort(lista):
    for idx in range(0,len(lista)):
        for jdx in range(0,len(lista)):
            if(lista[idx] < lista[jdx]):
                swap = lista[jdx]
                lista[jdx] = lista[idx]
                lista[idx] = swap
                
    return lista

print(bubble_sort([5,6,7,1,0]))