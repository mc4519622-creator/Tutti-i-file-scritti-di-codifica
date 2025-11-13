# -*- coding: utf-8 -*-
"""
Created on Thu Sep  4 09:21:56 2025

@author: marco
"""
import random as rnd
def karger_base(V, E): # INPUT MULTIGRAFO G = (V,E) |V| >= 2 O(|E|)
    
    while(len(V) > 2):
        for edge in E:
            x,y = E
            V.remove(x)
            V.remove(y)
    return E 

def operation_contraction(): # G = (V,E) := g \ {u,v} z = new vertex
    G = remove({u,v})
    
    for (w, u) || (w, v) in edge
        Edge.add(w, z)
        Edge.add(w, z)
    Remove(Vertex{u,v})