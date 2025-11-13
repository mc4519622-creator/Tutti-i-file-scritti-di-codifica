# -*- coding: utf-8 -*-
"""
Created on Thu Sep  4 09:45:52 2025

@author: marco
"""
import random as rnd         #includi libreria numerica random
#karger:
def karger_base(Edges):     # definisco signature metodo
    for idx in range(0,len(Edges)): # per ogni indice della lista dei vertici:
        while(len(Edges) > 2):          #mentre la lista contiene almeno 2 elemento
                                            # ripeti
            try:                                # inserisci blocco try per 
        #                                       gestione eccezioni
                Edges.pop(rnd.randint(0,len(Edges))) #rimuovi un elemento 
                                        #casuale dalla lista dei vertici
            except:
                pass
    return Edges # restituisci insieme archi aggiornato

karger_base([(1,2),(3,4),(5,6),(6,7)])

#contraction operation


def createSuperPosto(x, listaVertex): # crea un posto (vertice) x collegato
                                    # a tutti gli altri vertici
    listaEdges = set()           
    for k in listaVertex:
        listaEdges.add((x,k))
    return listaEdges


def contraction(u,v, Edges): # CONTRAZIONE:  usando kargerbase partiziona l'insieme
    z = len(Edges)                # sia z un numero che rappresenta la lunghezza della lista
    for edge in Edges:          #cicla sui vertici
        k,j = edge# #spacchetta la tupla
        if(k == u or k == v  or j == u or j == v ):
            edges_two = karger_base(Edges) #applica karger base
    return edges_two

def addVertexFromEdges(w, Edges): # crea elementi per superposto
    listaVertex_ = set() #inizializza variabile contenitore
    for edge in Edges: # per ogbi lato tra tutti
        x,y = edge # spacchetta in vertici
        listaVertex_.add(x) # aggiungi al contenitore vertex1
        listaVertex_.add(y) # aggiungi al contenitore vertex2
    return createSuperPosto(w, listaVertex_) # crea suoerposto vertice, edges


contraction(1,2,[(3,4),(1,2),(3,6)])
addVertexFromEdges(3, [(3,4),(1,2)])