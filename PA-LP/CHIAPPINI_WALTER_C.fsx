

let rec bubblesort lista =
    match lista with
    |[] -> []
    |x::xs -> match xs with
              |[] -> []
              |k :: ks when k < x -> k :: x ::  (bubblesort xs)
              |k :: ks when k >= x -> x :: k :: (bubblesort xs)
bubblesort [-50;-1;20;10]

// Cazzola Walter dice che il valore -1 è equo al valore Nil, in quanto ha la funzione
//di essere un segnaposto e favorire l'inizializzazione e computo di evaluation che necessitano
// di una sorta di elemento neutro
Set.ofList (bubblesort [-50;-1;20;10])

//Set è la classe riferita al conceintto e alla struttura dati Insieme. Essa non prevede ripetizioni e ha appasoti metodi come interfaccia.
//Tali metodi possono essere la aggiunta di un valore, l'intersezione con un altro insieme, la uninione con un altro insieme e la
//costruzione a partire da una struttura dati, come ad esempio la lista. Un caso particolare di insieme è il multi-set il quale ammette
//ripetizioni dello stesso valore, con conteggio di frequenza assoluta nella chiave dell'insieme.

let rec insesrtionsort lista =
    match lista with
    |[] -> []
    |[x] ->[x]
    |x::xs -> match xs with
              |[] -> []
              |k :: ks when k > x -> x:: k :: insesrtionsort xs
              |k :: ks when k < x -> k :: x :: insesrtionsort xs

Set.ofList (bubblesort [-50;-100;2;1])

let rec map pred lista =
    match lista with
    |[] -> []
    |x::xs -> pred x :: map pred xs

map (fun x -> x + 1) [0;1;2]

map (fun x -> x + 1) ( map ( fun x -> x + 2 ) [1;2;3] )

// con questo esempio si mostra la composizione di chiamate della funzione map attraverso una composizione di funzioni
// la composizione è permessa in quanto la funzione map resituisce una lista che è compatibile per un suo
//# recomputo sulla precedente computazione. Questo non è sempre ovvio, è un caso particolare ossia Che funzione composta
//e funzione componente siano tra loro componibili
// fondamentalmente g ( f ( x ) ), g è l'outer function, f è la linner function g |> f |> x
let x = [1;2;3]
let g x = x *2
let f x = X + 1

g |>
f|>
x
















LanguagePrimitives\














