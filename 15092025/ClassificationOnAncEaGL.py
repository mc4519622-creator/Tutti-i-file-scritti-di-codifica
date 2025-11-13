
import pandas as pd
import numpy as np
import random as rnd
df = pd.read_csv("C:\\Users\\marco\\Desktop\\15092025\\FlussoAuto.csv")
#Flusso Red Green Yellow o similari già creato
listaAuto = df['aNC']
listaColoreVerde = df['gL']


def meanaGL(listaColoreVerde):
    return np.mean(listaColoreVerde)
print("Media colore verde" + str(meanaGL(listaColoreVerde)))

def meanaNC(listaAuto):
    return np.mean(listaAuto)
print("Media Auto" + str(meanaNC(listaAuto))) 

def ratio(mean0,mean1):
    return mean0 / mean1 * 1.0
    
print(ratio(meanaGL(listaColoreVerde),meanaNC(listaAuto)))
def numberOfCars():
    accNumberMachine = []
    for x in range(0,100):
        accNumberMachine.append( rnd.randint(0,50))
    return accNumberMachine
   
accNC = numberOfCars() #acc Number Machine

def numberOfTime(num_of_cars, ratio_):
    accSemaphoreLightGreen = []
    for car in num_of_cars:
        accSemaphoreLightGreen.append( ratio_ * car * 1.0)
    return accSemaphoreLightGreen
accSem = numberOfTime(numberOfCars(),ratio(meanaGL(listaColoreVerde), meanaNC(listaAuto)))

#DEF CORRELAZIONE aGL < aNC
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
        if(accSem[idx] < 20):
            defClassifiedNo.append(1)
            defClassify.append(False)
    return defClassify, sum(defClassifiedYes), sum(defClassifiedNo)
accClassify, defClassifiedY, defClassifiedN = defineYESNO()


#Classificatore secondoo soglia

##############################################################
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
        defCYes.append(1)
    if(dataset[idx][1] <= dataset[idx][2]):
        defCNo.append(1)
        defC.append(False)
print('Classificati yes'+ str(sum(defCYes)))
print ('Classificati no' + str(sum(defCNo)))




with open("FlussoClassificazioneAutoaNCmoreGL.csv", "w") as file:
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