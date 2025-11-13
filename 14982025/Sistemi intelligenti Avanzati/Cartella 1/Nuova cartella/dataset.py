aNC = [rnd.randint(0,35) for x in range(0,100000)]
aGL = [car * 1.0 for car in aNC]
aRL = [rnd.randint(10,60) for x in range(0,100000)]
aYL = [rnd.randint(10,25) for x in range(0,100000)]
# observed_sperimentally 0.64
aGL_2 =[val * 0.64 for val in aGL]
#meanaNC = np.mean(aNC)
#meanaGL = np.mean(aGL_2)
#ratio_ =ratio(meanaNC,meanaGL)
X =[x for x in range(0,100000)] #indexes
aVE =[rnd.randint(30,70) for x in range(0,100000)]
# velocity
##################################
aNS = [comp(aNC[x],aGL_2[x]) and aVE[x] > 50 for x in range(0,100000)]
#aNS###############################
lsAVE = [aVE[idx] > 50 for idx in range(0,100000)]
codaAlSemaforo = [rnd.randint(0,25)   for x in range(0,100000)]
edges = [( rnd.randint(0,500), rnd.randint(0,500)  ) for x in range(0,100000)]
Veichles = [ x for x in range(0,100000) ]
Citizens = [rnd.randint(0,15) for k in range(0,100000)  ]

s