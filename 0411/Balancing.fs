// For more information see https://aka.ms/fsharp-console-apps
printfn "Hello from F#"
printfn "FoldBack %d", List.foldBack (fun x acc -> x - acc) [1;2;3] 0
// Funzione (Elemento lista, accumulatore) : definizione dichiarativa
// Altri input Lista e caso base(accumulatore)
// Fold e Foldback sono identiche se veicolano una operazione commutativa



List.fold(fun acc x -> x - acc) 0 []
let random = System.Random()
let rec T_Set n =
    match n with
    |0 -> []
    |k -> random.Next(1,n) :: T_Set( k - 1)
let T_Set_Object = T_Set 1000
let T_Set_Ordered = List.sort T_Set_Object

let rec M_Set n = 
    match n with
    |0 -> []
    |k -> random.Next(1,n) ::M_Set (k - 1)

let Set1 n = Seq.initInfinite( fun x -> x)
let Set2 n = Seq.initInfinite(fun x -> x)
let rec Edges n =
    match n with
    |0-> []
    |k -> (random.Next(1,n), random.Next(1,n)) :: Edges(k-1)
let toSet [(x,y)] = Set.ofList [(x,y)]
let toSet_ n = toSet (Edges n)

let M_Set_Object = M_Set 1000
let M_Set_Ordered = List.sort(M_Set_Object)

let rec resourceConsumption c=
    match c with
    |0 -> 0
    |k -> 1 + resourceConsumption (c - 1)
let initialize T = List.head T
initialize T_Set_Ordered


