# -*- coding: utf-8 -*-
"""
Created on Fri Aug 29 08:22:32 2025

@author: marco
"""
import random as rnd
def getCarte(mazzo, k):
    if (k == 1): chiediCarta(1,mazzo)
    if (k == 2): chiediCarta(2,mazzo)
    if (k == 3): chiediCarta(3,mazzo)
    if (k > 3) : posaCartsNelMazzo(carta(k), mazzo)
    
def mazzo():
    cons = []
    mazzoScartiG1 = []
    mazzoScartiG2 = []
    carteG1 = 0
    carteG2 = 0
    for idx in range(4,11):
        for kdx in range(0,4):
            cons.append(idx)
            k = rnd.randint(0,1)
            if k == 0 and carteG1 <= 20:
                mazzoScartiG1.append(idx)
                carteG1 = carteG1 + 1
            if k == 1 and carteG2 <= 20:
                mazzoScartiG2.append(idx)
                carteG2 = carteG2 + 1
            
    return cons, mazzoScartiG1, mazzoScartiG2

c,msg1,msg2 = mazzo()

print('msg1')
print(msg1)
print('________')
print('msg2')
print(msg2)
print('_________________________')
def mazzo123():
    cons = []
    mazzoG1 = []
    mazzoG2 = []
    for idx in range(1,4):
        for kdx in range(0,4):
            cons.append(idx)
            k = rnd.randint(0,1)
            if k == 0:
                mazzoG1.append(idx)
            else:
                mazzoG2.append(idx)
    return cons, mazzoG1,mazzoG2
C , mG1, mG2 = mazzo123()
print('mG1')
print(mG1)
print('mG2')
print(mG2)

def isToken():
    if rnd.randint(0, 1) :
        return rnd.randint(1, 3)
    else:
        return -1
    
isToken()
msg1
mG1

def scelta(msg1,mG1,idx):
    if isToken() and len(mG1) > 0:
        return mG1[idx]
    else: 
        if len(msg1) > 0:
            return msg1[idx]   