# -*- coding: utf-8 -*-
"""
Created on Sun Sep 28 07:33:52 2025

@author: marco
"""

class Semaphore:
    def __init__(self,idx, numAuto, greenLight):
        self.idx = idx
        self.numbAuto = numAuto
        self.greenLight = greenLight
       
    def setNumbAuto(self,numbAuto):
        self.numbAuto = numbAuto
    def setGreenLight(self, greenLight):
        self.greenLight = greenLight
    def countDown(self, numbAuto, greenLight):
        for idk in range(0,self.greenLight):
            while(numbAuto > 0):
                numbAuto = numbAuto - 1
        return f"{self.numbAuto} says {self.greenLight}"
# Creating objects
semaphore = Semaphore(5, 10, 15)
semaphore.countDown(6, 3)
# Accessing attributes and methods
print(semaphore.numbAuto) # Output: Buddy