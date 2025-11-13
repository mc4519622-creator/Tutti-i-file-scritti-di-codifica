# -*- coding: utf-8 -*-
"""
Created on Fri Sep  5 07:18:02 2025

@author: marco
"""
import random as rnd


lista_ = init_lista(100)
n = 100
m = k / 2


def init_lista(n):
    lista_ = []
    for idx in range(0,n):
        lista_.append(rnd.randint(0,1))
    return lista_

def estrattoreVonNeumann(lanci,n):
    ls_lanci = []
    for idx in range(0,1000):
        for x in range(0,n):
            if lanci[2*x - 1] != lanci[2*x]:
                if lanci[2*x - 1] == 1:
                    ls_lanci.append('Testa')
                else:
                    ls_lanci.append('Croce')
    return ls_lanci
ls_lanci_ = estrattoreVonNeumann(lista_, 50)
import csv
with open('EstrattoreVonNeuman.csv', mode='a', newline='', encoding='utf-8')as file:
    writer = csv.writer(file)
    writer.writerow(ls_lanci_)
    print('success')