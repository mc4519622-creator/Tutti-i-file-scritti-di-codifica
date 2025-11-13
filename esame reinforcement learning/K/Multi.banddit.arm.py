# -*- coding: utf-8 -*-
"""
Created on Sun Aug 24 08:23:00 2025

@author: marco chiappini n-bandit
"""
import random as rnd
import numpy as np

dateset_columns=['idx','choice','times']

# get result
x = rnd.randint(0,500000)       #Generazione upperbound limit

print(x)


plays = [] #vittoria, perdita  collectosr 
for idx in range(0,x):          # ciclo su 0, upperbound
    plays.append(rnd.randint(0, 1)) #aggiungo vittoria/perditas

def choice(x):  #scelta vittoria / perdita con treshold
    return rnd.randint(0, x) > x *0.5# su ogni postazione

def predictiveClassification(n):
    return [1.0 / 1.0 + np.exp(-1.0* n) for n in range(0,x)] # regressione logistica



listaPredicted = predictiveClassification(x)

def discretize(boolVal):
    if boolVal == True :
        return 1
    else:
        return 0


def times(x):
    return x, rnd.randint(0, x)
X = [times(k) * discretize(choice(k)) for k in range(0,x)]


def calculateNumPlayer(n):
    return rnd.randint(0, x)
def turnoTransition(turn, n):
    return turn + 1 % n

def play(sizePlayer, dimensionData):
    pass
locked = []
def lock(player,resource):
    locked[resource] = player
    return locked
def unlock(resource):
    locked[resource] = -1
    return locked
def reader(n,player):
    return choice(rnd.randint(0, x))

punteggio = 0


def meanPunteggio(punteggio):
    return np.mean(punteggio)

def reward(n, punteggio):
    if choice(n) ==  True:
        punteggio = punteggio + 1
    return punteggio

def giveReward():
    return rnd.random()

point = 0
def prob():
    return rnd.random()
stat = []

def MSF(States,Action,prob,stateStart, stateEnd, threshold, point):
    
    for act in Action:
        for stat in States:
            threshold = rnd.random()
            if(prob() > threshold):
                point = point + giveReward
            if(stat == stateEnd):
                print('Il programma termina')
                return point
            if(stat == stateStart):
                point = 0
    return -1            
            
def nextVertex(V, index):
    index = index + 1
    return V[index] 

