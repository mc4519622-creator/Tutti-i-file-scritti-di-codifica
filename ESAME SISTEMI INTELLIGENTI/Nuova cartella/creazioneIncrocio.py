
def color(idx):
    if idx == 0:
        return 'Rosso'
    if idx == 1:
        return 'Verde'
    if idx == 2:
        return 'Arancio'
def test_(x,y, funct):
    return funct(x,y)

def createWeight(x,y):
    return rnd.randint(0, x), rnd.randint(0,y)

def creazioneIncrocio(edges,test, times):
    incrocioLS = []
    tests =[]
    listEvaluated = []
    idx = -1
    for edge in edges:
        idx = idx + 1
        (x,y) = edge
        w_x, w_y = createWeight(x,y)
        testVal = test_(w_x,w_y,test)
        if(testVal):
            listEvaluated.append( ( (x , y ), color(1), testVal, times[idx] ) )
            listEvaluated.append( ( (x , y ), color(2), testVal, times[idx] ) )
            listEvaluated.append( ( (x , y ), color(0), testVal, times[idx] ) )
        else:
            listEvaluated.append( ( (x, y), color(0), testVal, times[idx] ) )                         
        tests.append(testVal)
    return listEvaluated
x = creazioneIncrocio([(1,2), (2,3), (3,4),(4,5)], comp, [1,2,3,4])
xpub