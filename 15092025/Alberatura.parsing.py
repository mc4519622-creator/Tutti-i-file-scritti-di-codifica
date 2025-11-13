# -*- coding: utf-8 -*-
"""
Created on Sun Sep 14 08:13:56 2025

@author: marco
"""
subTree6 = {'aRH': [{False : True},{True: False}] }
subTree5 = {'Agl' : [{'Sufficient': False}, {'Insufficient' : subTree6}, {'Excessive' :[ False , {'Necessary' : False} ] } ]}
subTree4 = {"aTD" : [ {"Holiday" : True},{'Week' : subTree5}, {'Weekend': False }  ]}
subTree3 = {'aDT': [{'Afternoon' : False}, {'Midday': True},{"Morning" : subTree4} , {'Night': False}, {'Early Morning' : False} ]}
subTree2 = {'aNC' : [False, {"A Few": False}, {"a lot": True}, {'Some': subTree3}]}
                                            
subTree1 = [{"Street": False},{"Avenue" : subTree2}]
root =[{'aTR': subTree1}] 


header =  ['No','aHC','aGL','aTR','aDT','aTD','Answer']
dataset = [ [1 , 44, 21, 'A', 'Md', 'W',True], #Numero auto aNC A lot ==> True 
            [2, 16, 26, 'A', 'A', 'W' , False ], #Numero auto Some ==> aDT = Afternoon = False
            [3,  49, 20, 'S', 'A' , 'W', True], #Numero auto a lot ==> True
            [4, 52, 26, 'A', 'M' , 'W', False] # numero auto a lot ==> True
           ,[5, 29, 30, 'A', 'M', 'W' , False]] # numero auto == Some ==> aDT = Afternoon = False


subTree6 = {'aRH': [{False : True},{True: False}] }
# %%
subTree5 = {'Agl' : [{'Sufficient': False}, {'Insufficient' : subTree6}, {'Excessive' :[ False , {'Necessary' : False} ] } ]}

subTree4 = {"aTD" : [ {"Holiday" : True},{'Week' : subTree5}, {'Weekend': False }  ]}
subTree3 = {'aDT': [{'Afternoon' : False}, {'Midday': True},{"Morning" : subTree4} , {'Night': False}, {'Early Morning' : False} ]}
subTree2 = {'aNC' : [False, {"A Few": False}, {"a lot": True}, {'Some': subTree3}]}
                                            
subTree1 = [{"Street": False},{"Avenue" : subTree2}]
root =[{'aTR': subTree1}] 

import sys

street = input("Inserisci Street o Avenue")
street2 = input('Inserisci num auto')
street3 = input("Inserisci aDT")
street4 = input("Inserisci aTD")
street5 = input('Inserisci Green light')

dataset.append([6,street2,street5,street3,street4])