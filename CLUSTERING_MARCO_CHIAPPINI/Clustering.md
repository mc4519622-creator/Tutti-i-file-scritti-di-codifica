Clustering

l'Agente : cosa può fare nell'ambiente, cosa può sapere dall'ambiente,

&nbsp;		   quali sono le conseguenze sull'ambiente del suo comportamento?

&nbsp;		   cosa deve sapere per adattarsi all'ambiente in maniera ottima.

&nbsp;		   

Clustering and Reinforcement Learning

In a setting of Reinforcement Learning, an agent act a policy, that is constructed trough the Exchange with the enviroment of reward signals. He receive a quantitative stimulus, that also can be evaluated and become qualitative information. Often the response is 0/1, or Yes/*No. The agent can look into the enviroments and ask themself if there are in the enviroment entities with an high degree os similarity. If these similarity exists, we can group into the same category the items with high degree of similarity and choice a prototip a member or a entity that represent the group.*



*The clustering is the groupi*



Clustering : raggruppamento di oggetti, situazioni,elementi, funzioni

in gruppi omogenei tra di loro e rispettivamente disomogenei nella loro relazione tra diversi.

&nbsp;

Prototipo : elemento più rappresentativo del clustering per riassumere il tipo di 

raggruppamento. Può essere utilizzato nella clusterizzazione per omogenità



Statisticamente vengono formulate ipotesi sui dati, le quali possono essere validate e non convalidate.



Il clustering non è un processo esogeno e non richiede feedback dall'ambiente.



Ridondanza : presenta di oggetti con gli stessi valori : clusters diversi hanno effetti diversi sulla ridondanza dei dati



Dato uno spazio di dominio ad alta dimensionalità, si può creare un sottoinsieme di feature, detto spazio

delle feature, il quale sia rappresentativo del fenomeno.



Il problema della Total quality : vincolo di perfezione , senza difetti del prodotto in cosruzione.

Type object critical. Il clustering tramite tecniche di conputer vision può rilevare i difetti, o tramite esperienza

statistica e di misurazione delle feature, vedere l'aderenza allo standard di perfezione.

&nbsp;

Per spiegare la differenza tra feature ad effetto locale a quello di effetto globale prendiamo il seguente esempio:

Feature locali : significatività, riconoscibilità, presenza di corners.

Mentre la feature globale può essere l'illuminazione generata dal sole, la sua gradazione e l'assenza/presenza di questa.



Per il clustering è opportuno definire una opportuna funzione di dissimilarità.

Essa può essere una funzione distanza adeguato allo spazio ed al campo algebrico.. basata come dominio sullo

spazio delle feature. A seconda della scelta di funzione distanza, cambieranno i risultati,

persino sugli stessi pattern in ingresso



Scelta delle feature:

&nbsp;	1) Problema di feature Selection : effettuato attraverso il Boosting.

&nbsp;	Statisticamente verifico la assenza di correlazione tra la feature ed il risultato ottenuto, in tal caso

&nbsp;	rimuovo le feature che non hanno correlazione con l'outcome.

&nbsp;	

&nbsp;	2) Come valutare la similarità della feature

&nbsp;	La distanza euclidea è appropiata nel caso in cui tutte le feature siano proporzionate le une con le altre.

&nbsp;	Ossia queste devono essere scalate attraverso ad esempio la normalizzazione.La distanza è sinonimo di

&nbsp;	dissimiralità. Tale memorizzazione si basa sul valore {Min e Max} := x - min(x) / max - min

&nbsp;	

&nbsp;	Alcune funzioni notevoli di dissimilarità

&nbsp;		

&nbsp;	Mahalanobis : dist(x,y) = (x\_k - y\_k \* s^-1(x\_k - y\_k) S : matrice di covarianza

&nbsp;	Euclidea    : dist(x,y) =  Math.Sqrt ( Sum ( x\_k - y\_k ) ^2)^1/2 caso particolare p = 2

&nbsp;	Minkowsky   : dist(x,y) = (Sum(x\_k-y\_k)^p)^1/p caso generale con p 

&nbsp;		per p --> + infinity dist(x,y) -> max(x,y)

&nbsp;		

&nbsp;		

NB: Per effettuare il clustering l'agente non ha bisogno di interagire con l'ambiente, non ha bisogno

di feedback, ma successivamente la conoscenza prodotta andrà ad interagire nell'ambiente. Si dovrà attivare

n sistema di learning che agisca strutturalmente e verifichi le misure e le prestazioni dell'algoritmo di clustering



Fasi del clustering:

-Data Sample / Pattern |> Feature selection |> Feature |> Clustering algorithm selection or design

|> produzione Clustering <|>Clustering Validation <|> Result interpretation ==> KNOWLEDGE



Il ciclo di vita del processo di clustering può essere a doppia direzione. In tal senso vi è il continuous learning

e conituazione di raffinamento.



Domande da porsi:

I Cluster ottenuti sono significativi?

Il Clustering ha operato con successo?

in che modo i dati si distribuiscono rispetto ad i cluster.

Ricerca Cluster, validazione del cluster, speculazione di conoscenza consolidata in diversi passi iterativi, che siano

robusti.



Problemi

il clustering non è di per sè un problema ben posto. Vi sono diversi gradi di libertà da fissare su come

effettuare un cluster.

1\) Rappresentazione dei pattern

2\) Calcolo delle Feature

3\) Definizione misura di prossimità attraverso le feature

4\) Tipo di algoritmo di clustering(Gerarchico o partizionale)

5\) Validazione dell'output ==> Testing



Quanti clusters?



Soluzione teorica : AKaike, 1974, Vrieze 2012, 

Soluzione empirica )fritzke 1996, Marsland 2002

&nbsp;	

I Tipi di clustering sono:

\- Gerarchico e partizionato 

Gerarchico INPUT DATI --> Agglomerazione

E' consigliato quando si dovrebbe generare una gerarchia

Si usa la struttura dati ad albero.

Ricorsivamente si costruisce l'albero

Init :

&nbsp;	K punti scelti

&nbsp;		Per ogni K si cerca il più vicino punto J, assegnando K-> J

&nbsp;	Dopo aver valutato i punti si confrontano i clusters : Per ogni cluster X Calcolo

&nbsp;		Per ogni cluster L, si cerca il cluster più simile	a X. 

&nbsp;		Si assegna al cluter X il cluster L

&nbsp;	Criteri di convergenza: la struttura gerarchica è completa



Il clustering gerarchico è robusto alla inizializzazione, questo vuol dire che le sue performance

non sono connesse alle prestazioni.

&nbsp;	

Metodi: Split e Merge

&nbsp;	

Partizionamento : Si può usare come stima la massima omogeneità

Hard Clustering : k-means, quad-tree-decomposition

Soft Clustering : mappe di Kohen

Algoritmi statistici



Clustering agglomerativo:

il continuo ricorso alla ricorsione rende computazionalmente molto elevato il costo della operazione di split

Il clustering agglomeriativo è bottom-up, mentre il clustering gerarchico + top-down.



Il problema diventa : quando è significativa la soluzione finale?



Operazione Merging nel clustering:

1\) Viene definita la funzione di dissimilarità 

&nbsp;	Prima sui punti, poi sui clusters.

&nbsp;	

1.1) Complete Linkage : Scelta di valore massimo nella distanza tra clusters

1.2) single linkage   : Scelta del valor minimo di dissimilarità tra cluster interno

1.3) Complete linkage : scelta del valore massimo della differenza tra due diversi Clusters

&nbsp;						rappresentati dal loro centro(baricentro)(media)(mediana)(Centroidi e punti) --> Prototipo

1.4) Calcolo del Total Square Mean Error, varianza pari a 0 all'interno del centroide per tutti i punti

&nbsp;		Varianza in classe e tra classi (Anova)



&nbsp;	cp

&nbsp;O	considerate O(n^2)

&nbsp;sensitivity to outliers ( inferenza robusta)

&nbsp;

Clustering partitivo :

&nbsp;Si vuole rappresentare i dati con i prototipi che 

&nbsp;appartengono al medesimo spazio di feature.

&nbsp;La pertizione tra feature genera lo spazio di Voronoi

&nbsp;

&nbsp;Gli Algoritmi piu' intuitivi : quad-tree definition

&nbsp;quadro, cubo, ipercubo. Creo un albero di quad:

&nbsp;elementi quadrati. per divisioni successive.

&nbsp;Non tutti i quad devono essere per forza divisi.

&nbsp;L'obiettivo è quello di partire da un 

&nbsp;Inizializzazione,

&nbsp;Suddivisione dello spazio di feature nei dati

&nbsp;al fine di ottenere il massimo di similarità 

&nbsp;	la similarità maggiore sono quelli che andrebbero suddivisi.

&nbsp;	i quad con valor medio di colore

&nbsp;

&nbsp;K-Means in cui lo schema ha un certo funzionamento

&nbsp;1. A ciascun dato assegno un centroide,calcolando la

&nbsp;distanza tra i prototipi ed i dati.

&nbsp;I prototipi si spostano in modo tale da ottimizzare

&nbsp;la distanza.

&nbsp;

&nbsp;Funzionamento Algoritmo:

&nbsp;- (Inizializzazione dei centroidi)

&nbsp;- (Assegnamento)Identificazione k partizioni, usando k-centroidi

&nbsp;- Euristiche o in modo casuale dove assegno i centroidi

&nbsp;- (Aggiornamento) Prendo dato in ingresso e lo assegna al cluster più vicino.

&nbsp;- Il centroide viene ricalcolato ad ogni ingresso nel suo cluster

&nbsp;		- I Protipi si sono spostati significativamente?

&nbsp;			Si/No ( convergenza ) e termine addestramento.

&nbsp;		

Formalizzazione

Siano N i pattern di ingresso {x\_j}

Siano C\_k prototipi che vogliamo diventino i centrodi

dei cluster x\_;		

X\_j e C\_k € |R^n

Proprietà : i cluster coprono lo spazio delle feature.

&nbsp;			i cluster sono disgiunti

&nbsp;			Funzione Obiettivo: sum(sum((|x\_j.k - C\_k)))^2

Problemi : cattiva inizializzazione.

Idea: il centroide potrebbe essere generato

calcolando la media su tutti i punti?



Soft-clustering 

i centroidi vengono spostati e non posizionati.

Spostamento iterativo

Gli spostamenti vengono ridotti via via che l'apprendimento procede assumendo la loro posizione finale.



Competitive Learning:

1\) Definisco ogni cluster con il suo prototipo

2\) Guardo un unico dato che induce un aggiornamento

di tutti i prototipi, attraverso Reti ANN e modello del neurone.

Nel soft clustering ci si chiede come spostare i prototipi.

&nbsp;	Ci sono diversi attori:

&nbsp;		Lo spostamento dipende dalla distanza

&nbsp;		e funzione lamb.

&nbsp;			E' una funzione di vicinato.

&nbsp;				Tanto più il prototipo è vicino al dato, tanto più lo spostamento sarà piu' grande

&nbsp;				E' tipicamente una funzione esponenziale decrescente, la cui velocità di decrescita, dipende da sigma

&nbsp;				Un campo recettivo cha sia sensibile tra differenze di posizioni dati e prototipi

&nbsp;				E' una funzione gaussiana.

&nbsp;				Lambd. delimita i diversi tipi di algoritmo competitivo.

&nbsp;				Come il k-means il dato viene associato ad una partizione dello spazio che viene create

&nbsp;				in soft- mode alla partizione più

&nbsp;				

&nbsp;				Learning rate, decrescita

&nbsp;				funzione vicinato nel tempo esponenziale decrescente

&nbsp;				Neural gas

1:13

