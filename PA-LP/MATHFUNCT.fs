// For more information see https://aka.ms/fsharp-console-apps
printfn "Hello from F#"

let rec filterList pred ls =
    match ls with
    |[] -> []
    |x::xs when pred x -> filterList xs
    |x::xs -> filterList x :: xs

let rec mapList funct ls =
    match ls with
    |[] -> []
    |x::xs -> funct x :: mapList funct xs

let mean lista =
    List.sum lista / List.length lista * 1.0

let rec std lista mu n =
    match lista with
    |[] -> 0.0
    |x::xs -> x - mu / ( n - 1 ) + std xs mu n

let variance lista mu n = ( std lista mu n ) * (std lista mu n) * 1.0

let rec entropy lista prob =
    match lista with
    |[] -> 0.0
    |x::xs -> prob x + entropy xs prob

let sampling key lista = List.item key lista

let rec fattoriale n =
    match n with
    |0 -> 1
    |k -> k * fattoriale k - 1

let rec fibonacci n =
    match n with
    |0 -> 0
    |1 -> 1
    |n -> fibonacci n - 1 + fibonacci n - 2

let rec lineaRetta alpha beta lista =
    match lista with
    |[] -> 0.0
    |x::xs -> alpha * x + beta + lineaRetta alpha beta xs

let rec parabola alpha beta comm lista =
    match lista with
    |[] -> 0.O
    |x::xs -> alpha * x * x + beta * x + comm + parabola alpha beta comm xs

let absoluteValue n = if n < 0 then -1 * n else n

let sign n = if n < 0 then -1 else if n = 0 then 0 else 1

let derivata f x h = f x + h - f x / h * 1.0

let rec sum lista =
    match lista with
    |[] -> 0
    |x::xs -> x + sum xs

let Finite-DeterministicHorizon 
(s,a, r_end, r(s,a)) =
List.average|>
List.sum    |>
r(s[t],a[t])|>
( + )       |>
r_end(s(t)) |>
[0;5;10]

let infinite-horizon =
List.average
1.0 / |>
List.sum |>
r_t(s[t], a[t])


