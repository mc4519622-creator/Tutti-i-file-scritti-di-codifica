# -*- coding: utf-8 -*-
"""
Created on Sun Sep  7 21:10:11 2025

@author: marco
"""
lista =[1,2,3]

def top(lista):
    try:
        return lista[0]
    except:
        return -1
	
def pop(lista):
    try:
        val = lista.pop(0)
    except:
        return -1 # lista vuotas
    return val
def push(lista, el):
	lista.insert(len(lista) + 1, el)
	return lista

#Struttura dati: TOP : Elemento in testa, pop leggi e rimuovi elemento in testa
#push : appendi in coda l'elemento

#esempio:
print( 'Elemento in testa' + str(top(lista)))#1
#inserisci in coda
print(push(lista,4)) # [1,2,3,4]
print(pop(lista)) # 1
print(pop(lista))  #2

#Esempio per semaforo : crea una coda di auto e lunghezza di green light
lista = [(44,21),(16,26), (49,20), (52,26), (29,30)]

print( 'Elemento in testa' + str(top(lista)))#1
#inserisci in coda
print(push(lista,(29,30))) # lista = [(44,21),(16,26), (49,20), (52,26), (29,30)]
print(pop(lista)) # 1 44,21
print(pop(lista))  #2 lista (16,26)
print(pop(lista))
print(pop(lista))
print(pop(lista))
print(pop(lista))
top(lista) # la lista è vuota, sono stati serviti tutti i valori
