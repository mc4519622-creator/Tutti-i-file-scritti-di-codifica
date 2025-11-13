# -*- coding: utf-8 -*-
"""
Created on Thu Sep  4 07:43:57 2025

@author: marco
"""

def microKernel(): #definisce l'entità costitutiva
    pass

def init(): # avviamento del sistema
    pass

def launchShell(): # crea primo processo 
    pass
def fork(process): # duplica i processi
    pass
def execve(processForked): # assegna codice eseguibile al processo
                            # per terminare la duplicazione
    pass
def process(): # lancio del processo
    pass
def syscall(): # chiamata al kernel per ottenere risorsa
    pass
def schedulingProcess(): #  gestione servizio CPU e Kernel in maniera ordinata
                        # ai processi
    pass
def getResource(syscall): # ottieni la risorsa oggetto della syscall
    pass
def memoryCache(): # accesso alla memoria cache con hit sopra il 99,97
    pass
def MemoryPages(): #tabella delle pagine
    pass
def addressPage():# pagina di indirizzamento
    pass
def concurrence(): # gestione della concorrenza
    def lock():    # creazione istruzione atomica con processore dedicato
        pass
    def zemaphores(): # gestione task in concorrenza
        pass
    def safeProcedureSaveFromDeadlock()s: #for deadklock # procedura di restore
        pass
    pass    #gestisci interamente la concorrenza
def device():
    #inrerfaccia con driver
    pass
def exception():
    #gestione tramite lookip table delle eccezioni sollevate dai processi
    pass

