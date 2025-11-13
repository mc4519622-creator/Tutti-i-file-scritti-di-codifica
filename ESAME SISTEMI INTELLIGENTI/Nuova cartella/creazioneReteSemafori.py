def Creazione_rete_di_semafori(listaSemafori):
    cols = []
    for elemento in listaSemafori:
        (x,y, col) = elemento
        cols.insert(x,col)
        cols.insert(y,col)
    return cols   
len(Creazione_rete_di_semafori([(1,2,color(1)),
                            (2,3, color(2)),
                           (3,4, color(0))])