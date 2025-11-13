def elenco_Test(edge, test):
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
    
def tresholdsToCategory(table, key, test):
    table.insert(key, test)
    return table[key]
def constructTreeFromList(lista):
    acc = []
    path = []
    for idxVal in range(0,len(lista)):
        
         # put here computation 
        accStructure.append(idxVal, ( lista[idxVal + 1], lista[idxVal], lista[idxVal + 2]  )
        comp = compareTo ( lista[idxVal+ 1], treshold[idxVal+ 2])
        if comp == 1:
            path.append(idxVal, lista[idxVal + 1 ],lista[idxVal + 2])
        else:
            path.append(idxVal, lista[idxVal + 1], lista[idxVal])
        #return lista[1], lista[0], lista[2]
            #lista root, sx, dx
    return accStructure, path
def equals(computation_1, computation_2):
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