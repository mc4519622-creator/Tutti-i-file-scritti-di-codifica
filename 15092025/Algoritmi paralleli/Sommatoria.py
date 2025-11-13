# -*- coding: utf-8 -*-
"""
Created on Wed Sep 17 08:45:34 2025

@author: marco
"""
La professoressa vuole sapere che è possibile partizionare
il problema , sincronizzando l''accesso alla memoria del vettore su cui
effettuare la operazione di sommatoria. Vuole altresi far notare che
presumibilmente il costo della computazione dovrebbe scendere dal costo
sequenziale usando più macchine in parallelo.

         
for j in range(1, log(n)):
    for k in range(1, n / 2**j):
        x[2**j * k] = x[2**j * k] + x[2**j * k - 2 ** (j - 1)]        

 

   
Ho computato la versione dell'algoritmo di qui sopra

Esempio base n == 2
log2_(n) = 1
_____
j = 1, k = 1 ==> x[2] = x[2] + x[1] 

Esempio con n == 4
log_2(n) = 2

Generazione indici : 
    j = 1,2
        k = 1,2
        
x[2] = x[2] + x[1]
x[4] = x[4] + x[3]
x[4] = x[4] + x[2]

[1,2,3,4]
x[2] = 2 + 1
x[4] = 4 + 3
x[4] = x[4] + x[2] = 7 + 3 = 10


esempio con n = 1
x[2] = x[2] + x[2-1]

esempio con n = 4
j = 1,2
k = 2,1
x[2] = x[2] + x[1]
x[4] = X[4] + X[3]
x[4] = x[4] + x[2]

#Sembra che il numero n indichi l'upper bound dell
#array in cui verrà memorizzato il risultato