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

root                    

Fase Decisionale

#No., aNC, aGL, aTR, aDT, AtD, aHP, ANS
       # 44:30 OR MORE,21,'A','Md','W', Yes, YES
       # A LOT ==> v             gvvvvvvvvv