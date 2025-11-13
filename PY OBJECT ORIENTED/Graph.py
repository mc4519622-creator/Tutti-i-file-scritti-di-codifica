# -*- coding: utf-8 -*-
"""
Created on Sun Sep 28 07:50:13 2025

@author: marco
"""
import math as mth
import random as rnd
class Graph:
    def __init__(self,V,M):
        self.V = V # INSIEME DI VERTICI
        self.M = M # INSIEME MARCATURE
    def addGreenLight(self, M):
        self.M = M
    def addVertex(self, Vertex):
        self.V.add(Vertex)
    def getVertex(self):
        return self.V
    def getM(self):
        return self.M
    def evalM(self):
       while(self.M > 0): 
           self.M = self.M - 1 
           print('Vertex ' + str(self.V) + '    Green Light Remained: ' + str(self.M) )
           self.addGreenLight(self.M)
    def functionMap(self):
       #REGOLA UNO 20/35 , 30, 45
        if (self.M < 20 and self.M > 0): #[1,20]
            self.C = 0
        if (self.M > 20 and self.M < 35): #[20,35]
            self.C = 1
        if (self.M >= 35 and self.M < 45): #45
            self.C = 2
        if(self.M > 45):
            self.C = 3
        print(self.Category)
gList = [ Graph(idx, rnd.randint(20, 50)) for idx in range(0,100000)]           
for g in gList:
   g.evalM()
