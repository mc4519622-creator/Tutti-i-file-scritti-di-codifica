
import random as rnd
import numpy as np


def compareTo(valore, treshold):
    if valore > treshold:
        return 1
    elif valore < treshold:
        return -1
    else:
        return 0

def constructTreeFromList(lista):
    accStructure = []
    path = []
    for idxVal in range(0,len(lista)-2):
        accStructure.append( ( lista[idxVal + 1], lista[idxVal], lista[idxVal + 2]   ) )
        comp = compareTo ( lista[idxVal+ 1], lista[idxVal+ 2] )
        if comp == 1:
            path.append( (lista[idxVal + 2 ],lista[idxVal + 1] ) )
        else:
            path.append( ( lista[idxVal], lista[idxVal]+1 ) )
        #return lista[1], lista[0], lista[2]
    return accStructure, path

k, x = constructTreeFromList([1,2,3,4,8,7])
print(k)
print(x)



def meanaGL():
    return np.mean([21,26,20,26,30])
print(meanaGL())

def meanaNC():
    return np.mean([44,16,49,52,29])
print(meanaNC()) 

def ratio(mean0,mean1):
    return mean0 / mean1
print(ratio(meanaGL(),meanaNC()))
def numberOfCars():
    accNumberMachine = []
    for x in range(0,100):
        accNumberMachine.append( rnd.randint(0,50))
    return accNumberMachine
accNC = numberOfCars()

def numberOfTime(num_of_cars, ratio_):
    accSemaphoreLightGreen = []
    for car in num_of_cars:
        accSemaphoreLightGreen.append( ratio_ * car * 1.0)
    return accSemaphoreLightGreen
accSem = numberOfTime(numberOfCars(),ratio(meanaGL(), meanaNC()))

#DEF CORRELAZIONE aGL > aNC
def defineYESNO():
    defClassify = []
    defClassifiedYes = []
    defClassifiedNo = []
    for idx in range(len(accNC)):
        if(accNC[idx] > accSem[idx]):
            defClassify.append(True)
            defClassifiedYes.append(1)
        if(accNC[idx] <= accSem[idx]):
            defClassifiedNo.append(1)
            defClassify.append(False)
    return defClassify, sum(defClassifiedYes), sum(defClassifiedNo)
accClassify, defClassifiedY, defClassifiedN = defineYESNO()
print(defClassifiedY)
print(defClassifiedN)

header =  ['No','aHC','aGL','aTR','aDT','aTD','Answer']
dataset = [ [1 , 44, 21, 'A', 'Md', 'W',True], 
            [2, 16, 26, 'A', 'A', 'W' , False ],
            [3,  49, 20, 'S', 'A' , 'W', True],
            [4, 52, 26, 'A', 'M' , 'W', False]
           ,[5, 29, 30, 'A', 'M', 'W' , False]]
defC = []
defCYes = []
defCNo = []
for idx in range(0,len(dataset)):
    
    if(dataset[idx][1] > dataset[idx][2]):
        defC.append(True)
        print('True Val')
        print(idx)
        defCYes.append(1)
    if(dataset[idx][1] <= dataset[idx][2]):
        defCNo.append(1)
        print('False Val')
        print(idx)
        defC.append(False)
print(sum(defCYes), sum(defCNo))


with open("datasetaccNCaccSEM.csv", "w") as file:
    file.write('No.,aNC,aGL,Answer \n')
    for idx in range(len(accSem)):
        file.write(str(idx))
        file.write(',')
        file.write(str(round(accNC[idx],2)))
        file.write(',')
        file.write(str(round(accSem[idx], 2)))
        file.write(',')
        file.write(str(accClassify[idx]))
        file.write('\n')




#quando c'è piu' traffico, assumendo che passi un auto/quanto di tempo del dataset
## se tale indice di traffico mostra che vi sono piu' macchine della durata del
##semaforo, allora classifica come verde, altrimenti, classifica come rosso##

