#FILE _ X PYTHON CODE


listaaGL = [21,26,20,26,30] # ESTRATTO DA DATASET COLONNA aGL
#Green Light Duration
listaaNC = [44,16,49,52,29] # ESTRATTO DA DATASET COLONNA aNC
#Number of cars
def meanaGL():
    return np.mean(listaaGL)
print('Media Green Light')
print(meanaGL())

def meanaNC():
    return np.mean(listaaNC)

print('Media Numero Auto')
print(meanaNC()) 
# rapporto tra quantita'
def ratio(mean0,mean1):
    return mean0 / mean1 * 1.0
# compare two variables
def comp(x,y):
    return x > y 