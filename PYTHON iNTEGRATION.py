import numpy as np
import pandas as pd
import random as rnd

def meanaGL():
    return np.mean([21,26,20,26,30])
print('Media green light dataset paper')
print(meanaGL())

def meanaNC():
    return np.mean([44,16,49,52,29])
print(' Media numero Auto dataset paper')
print(meanaNC()) 

def ratio(mean0,mean1):
    return mean0 / mean1 * 1.0

def comp(x,y):
    return x > y 




def color(idx):
    if idx == 0:
        return 'Rosso'
    if idx == 1:
        return 'Verde'
    if idx == 2:
        return 'Arancio'
def test_(x,y, funct):
    return funct(x,y)

def createWeight(x,y):
    return rnd.randint(0, x), rnd.randint(0,y)

def creazioneIncrocio(edges,test, times):
    incrocioLS = []
    tests =[]
    listEvaluated = []
    idx = -1
    for edge in edges:
        idx = idx + 1
        (x,y) = edge
        w_x, w_y = createWeight(x,y)
        testVal = test_(w_x,w_y,test)
        if(testVal):
            listEvaluated.append( ( (x , y ), color(1), times[idx] ) )
            listEvaluated.append( ( (x , y ), color(2), times[idx] ) )
            listEvaluated.append( ( (x , y ), color(0), times[idx] ) )
        else:
            listEvaluated.append( ( (x, y), color(0),  times[idx] ) )                         
        tests.append(testVal)
    return listEvaluated
#x = creazioneIncrocio([(1,2), (3,2), (5,7),(4,3)], comp, [1,2,3,4])
#x


def Creazione_rete_di_semafori(listaSemafori):
    cols = []
    for elemento in listaSemafori:
        (x,y, col) = elemento
        cols.insert(x,col)
        cols.insert(y,col)
    return cols   
cols_ = Creazione_rete_di_semafori([(1,2,color(1)),(2,3, color(2)),(3,4, color(0))])
cols_

# i falsi positivi sono quelli che hanno false e hanno verde come colore o hanno true ed hanno rosso come colore


#Il classificatore definisce in maniera molto piu'
#occorrente il True del semaforo, in quanto,
#il timer è impostato sulla relazione
#tra numero macchine e relativa
#durata del traffico. 

# visita tutti i vertici attraverso i lati
def flusso(edges):
    edgesN = []
    for idx in range(len(edges)):
        x,y = edges[idx]
        edgesN.append( (edges[idx],'Visited') )
        idx = idx + 1
    return edgesN

