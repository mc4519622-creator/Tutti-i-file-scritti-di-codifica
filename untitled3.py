# -*- coding: utf-8 -*-
"""
Created on Mon Aug 18 11:02:38 2025

@author: marco
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv('C:\\Users\\marco\\Desktop\\datasetaccNCaccSEM.csv')
df.head()

#dummarization 
[round(np.mean(df['aNC'])), round( np.std ( df['aNC'] ) ), round( np.var(  df['aNC']) )]
[round(np.mean(df['aGL'])), round( np.std ( df['aGL'] ) ), round( np.var(  df['aGL']) )]

plt.hist(df['aNC'])
plt.boxplot(df['aGL'])
plt.scatter(df['aNC'],df['aGL'])
plt.show()

def linearRegression():
    alpha = (df.aGL[1]/ df.aNC[1])
    alpha_2 = (df.aGL[99]/ df.aNC[99])
    alpha_mean = (alpha + alpha_2) /2
    beta = df.aGL[0]
    return alpha, alpha_mean, alpha_2, beta

def MSE():
    

print(linearRegression())