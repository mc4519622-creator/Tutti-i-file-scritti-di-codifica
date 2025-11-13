def compareTo(valore, treshold):
    if valore > treshold:
        return 1
    elif valore < treshold:
        return -1
    else:
        return 0

def constructTreeFromList(lista):
    accStructure = []
    path = []
    for idxVal in range(0,len(lista)-2):
        accStructure.append( ( lista[idxVal + 1], lista[idxVal], lista[idxVal + 2]   ) )
        comp = compareTo ( lista[idxVal+ 1], lista[idxVal+ 2] )
        if comp == 1:
            path.append( (lista[idxVal + 2 ],lista[idxVal + 1] ) )
        else:
            path.append( ( lista[idxVal], lista[idxVal]+1 ) )
        #return lista[1], lista[0], lista[2]
    return accStructure, path

k, x = constructTreeFromList([1,2,3,4,8,7])
print(k)
print(x)