# -*- coding: utf-8 -*-
"""
Created on Mon Sep  8 10:28:45 2025

@author: marco
"""

import pandas as pd
import numpy as np
df = pd.read_csv('C:\\Users\\marco\\Desktop\\SISTEMI INTELLIGENTI\\FlussoAuto - Sheet1.csv')
#Flusso Red Green Yellow o similari già creato
listaAuto = df['aNC']
listaColoreVerde = df['gL']

