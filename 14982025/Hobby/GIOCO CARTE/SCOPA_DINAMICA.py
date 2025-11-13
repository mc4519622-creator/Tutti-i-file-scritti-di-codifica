# -*- coding: utf-8 -*-
"""
Created on Tue Sep  2 07:22:54 2025

@author: marco
"""
import random as rnd
cols = 'Carte_G1	Carte_G2	ORI_G1	ORI_G2	Primiera_G1	Primiera_G2	SetteBello_G1	SetteBello_G2	ReBello_G1	ReBello_G2	Scope_G1	Scope_G2	PUNTI_G1	PUNTI_G2'

def carte():
    return rnd.randint(10, 30)
def ori():
    return rnd.randint(2, 8)
def number7():
    return rnd.randint(0, 4)
def number6():
    return rnd.randint(0, 4)
def number7Bello():
    return rnd.randint(0, 1)
def numberReBello():
    return rnd.randint(0, 1)
funct__ = []
    
funct = [carte(),ori(),number7(),number7Bello(),numberReBello()]

countG1 = 0
countG2 = 0

if funct[0] > 20:
   funct__.insert(0,1)
   funct__.insert(1,0)
   countG1 = countG1 + 1
else:
   funct__.insert(1, 1)
   funct__.insert(0, 0)
   countG2 = countG2 + 1
    
if funct[1] > 5:
   funct__.insert(2,1)
   funct__.insert(3,0)
   countG1 = countG1 + 1
else:
   funct__.insert(3, 1)
   funct__.insert(2, 0)
   countG2 = countG2 + 1
    
if funct[2] > 2:
   funct__.insert(4,1)
   funct__.insert(5, 0)
   countG1 = countG1 + 1
else: # primiera
    funct__.insert(5,1)
    funct__.insert(4, 0)
    countG2 = countG2 + 1
        
if funct[3] > 0:
   funct__.insert(6, 1)
   funct__.insert(7, 0)
   countG1 = countG1 + 1
else:
   funct__.insert(7,1)
   funct__.insert(6, 0)
   countG2 = countG2 + 1

if funct[4] > 0:
   funct__.insert(8, 1)
   funct__.insert(9, 0)
   countG1 = countG1 + 1
else:
   funct__.insert(9,1)
   funct__.insert(8, 0)
   countG2 = countG2 + 1
   
print(funct__)
funct__.insert(10, countG1)
funct__.insert(11, countG2)

import csv

# Dati da scrivere nel file CSV
data = [funct__]


# Nome del file CSV
file_name = "PARTITE_SIMULAZIONE_TUTTI_PUNTI.csv"

try:
    # Apri il file in modalità scrittura
    with open(file_name, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        # Scrivi i dati nel file
        writer.writerows(data)

    print(f"File CSV '{file_name}' scritto con successo!")
except Exception as e:
    print(f"Errore durante la scrittura del file CSV: {e}")
