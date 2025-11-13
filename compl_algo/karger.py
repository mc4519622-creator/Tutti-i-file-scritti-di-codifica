# -*- coding: utf-8 -*-
"""
Created on Tue Sep  2 12:36:09 2025

@author: marco
"""

def V(x):
    return x
def E(u,v):
    return u,v
visited = set()
def visita(listaEdges):
    for el in listaEdges:
        u,v = el
        visited.append(u)
        visited.append(v)
    return visited
def brokeConnection(listaEdges):
    toSave = set()
    for k in listaEdges:
        u,v = k
        for x in listaEdges:
            p,q = x
            if u == p or u == q:
                toSave.add(v)
            if v == p or p == q:
                toSave.add(u)
    return toSave
                
def createSuperPosto(x, listaVertex):
    listaEdges = set()
    for k in listaVertex:
        listaEdges.add((x,k))
    return listaEdges


def createSuperPostoFold(xs):
    j = []
    for k in xs:
        j.append(createSuperPosto(k, xs))
    return j

createSuperPostoFold([1,2,3,4])

def getTaglio(xs):
    return min(xs), max(xs) # ho seguito il consiglio del prof. Paolo Boldi
#Il sig Paola Boldi ha svelato che i numeri nei nodi sono sempre visitabili
#come ordinati o ordinabili