# -*- coding: utf-8 -*-
"""
Created on Mon Sep 15 09:53:53 2025

@author: marco
"""

import random as rnd


def fromListToTree(lista):
    ls = []
    for idx in range(1, len(lista)-1):
        ls.append((lista[idx - 1], lista[idx], lista[idx + 1]))
    return ls

# print(fromListToTree([1,2,3,4,5,6]))


def fromTreeToList(tree, lista=[]):
    for idx in range(0, len(tree)):
        x, y, z = tree[idx]
        lista.append(x)
        lista.append(y)
        lista.append(z)
    return lista


def fromListToSet(lista):
    return set(lista)

