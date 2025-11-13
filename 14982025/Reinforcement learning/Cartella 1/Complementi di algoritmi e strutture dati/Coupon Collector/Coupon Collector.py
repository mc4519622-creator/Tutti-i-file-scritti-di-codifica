# -*- coding: utf-8 -*-
"""
Created on Fri Sep  5 08:50:43 2025

@author: marco
"""

def prob(n):
    P = []
    for i in range(0,n):
        P.append(1.0/ n)
    return P
prob(3)

def cicla(n):
    lista = []
    for idx in range(0,n):
        lista.append(prob(idx))
    return lista
    
ls_lanci_ = cicla(1000)


import csv
with open('CouponCollector.csv', mode='a', newline='', encoding='utf-8')as file:
    writer = csv.writer(file)
    writer.writerow(ls_lanci_)
    print('success')