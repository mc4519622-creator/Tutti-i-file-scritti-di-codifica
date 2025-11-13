import random as rnd
# print(fromListToSet(fromTreeToList(fromListToTree([1,2,3,4,5,6]))))
# creo una mappa che associ ad ogni numero intero un valore casuale
#lista = [rnd.randint(0, 100)/100 for idx in range(0,2**16)]
#sum(lista)/ 2**15
#Tutto ordinato da Borghese
def funExp(p):
    lista = [rnd.randint(0, 100)/100 for idx in range(0,2**p)]
    somma = sum(lista) / 2**(p-1.0)
    errore = 1 - somma
    somma = 1 - errore
    return somma - errore
# errore nell'ordine dei millesimi, è trascurabile visto la ampia
# area intervallare, se si vuole ottenere esattamente 1
#Il sottoscritto ha influenzato lo sviluppo dei calcoli matematici
#attraverso l'inserimento della gestione del overflow basata
# sul conteggio a quanti dei numeri massimi esprimibili.
# se si può esprimere i numeri attraverso i quanti, allora
#diventano di dominio della fisica quantistica,ossia inoltre
# sapendo che tutto è un onda ( come da teo 1.0), ogni numero
# può essere accostato ad un onda, con certa ampiezza, fase e periodo
import math as mth
idx == mth.cos(mth.pi/2)*idx


funExp(16)
