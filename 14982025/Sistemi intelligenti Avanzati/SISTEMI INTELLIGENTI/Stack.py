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
        return -1
    return val
def push(lista, el):
	lista.insert(len(lista) + 1, el)
	return lista
