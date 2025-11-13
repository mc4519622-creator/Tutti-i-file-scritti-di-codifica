4def elenco_Test(edge, test):
    if(test[edge]):
        return True
    else:
        return False
       
def Test(edges, test):
    elenco_Test = []
    for idx in range(len(edges)):
        x,y = edges[idx]
    elenco_Test.append  (  ((x,y),test[ (x,y )]) ):
    return elenco_Test
       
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
print(x)def equals(computation_1, computation_2):
    for idx in range(0,1000):
        if(computation_1[idx] != computation_2[idx]):
            return -1
        else:
            return 1
       
def visita(Nodes,Edges, Test):
    visitati = []
    for edge in Edges:
        x,y = edge
        visitati.append(x)
        visitati.append(y)
    return set(visitati)