# -*- coding: utf-8 -*-
"""
LEZIONE 23 - PROGRAMMAZIONE DINAMICA - MEMOIZZAZIONE con il PROBLEMA del RESTO

Programmazione Dinamica -------------------------------------------------------

La Programmazione Dinamica e' una tecnica essenzialmente simile al Divide Et
Impera, con in piu' l'accortezza di risolvere ogni sotto-problema UNA VOLTA
SOLTANTO. Quando i sotto-problemi di un problema tendono a ripetersi (o
addirittura ad essere uguali), il Divide Et Impera risolve piu' volte lo
stesso sotto-problema, svolgendo lavoro inutile.
L'idea di base e' calcolare la soluzione ai distinti sotto-problemi una volta
soltanto e memorizzarla in una tabella, in modo da poterla riutilizzare nel
seguito se occorre. Si risolve cosi' un problema P partendo dalle soluzioni
dei problemi piu' piccoli dello stesso tipo, usate per risolvere problemi via
via piu' grandi fino ad arrivare al problema originale P.

Memoizzazione con il problema del RESTO ---------------------------------------

-- Origini -------------------------------
Il problema del resto (in inglese change-making problem, o coin change
problem) e' il seguente: dati n tagli di banconote (o monete) di valore
V[1], V[2], ..., V[n], ciascuno disponibile in quantita' illimitata, e un
resto R, trovare il minimo numero di banconote la cui somma e' esattamente R.
Si assume V[1] = 1: il CoinValue unitario esiste sempre, quindi il resto si puo'
sempre dare (con R banconote da 1).
La strategia greedy (prendere sempre la banconota piu' grande che entra nel
resto residuo) e' ottima per alcuni sistemi monetari, come quello dell'euro,
ma non in generale: con V = {1, 4, 5} e R = 8 il greedy da' 5+1+1+1 (4
banconote) mentre l'ottimo e' 4+4 (2 banconote); con R = 12 il greedy da'
5+5+1+1 (4 banconote) mentre l'ottimo e' 4+4+4 (3 banconote).
Il problema e' studiato con la Programmazione Dinamica da Wright (1975).

-- Algoritmo di Ricerca Esaustiva --------
Per ogni CoinValue ci sono due possibilita': non usarlo (si passa ai tagli
precedenti) oppure usarne una banconota (se entra nel resto) e riconsiderare
lo stesso CoinValue con il resto diminuito, perche' ne servono anche piu' di una.
Si definisce
    RESTO(k, r) = minimo numero di banconote, scelte tra i primi k tagli, la
                  cui somma e' r
    RESTO(k, 0) = 0
    RESTO(1, r) = r    (si usano solo banconote da 1)
    RESTO(k, r) = RESTO(k-1, r) se V[k] > r
    RESTO(k, r) = min{RESTO(k-1, r), 1 + RESTO(k, r-V[k])}  altrimenti
Il difetto e' che la stessa coppia (k, r) viene calcolata piu' volte da rami
diversi della ricorsione. Per V = {1, 2, 5, 10, 20, 50, 100, 200} (i tagli
dell'euro in centesimi) le chiamate crescono in modo esplosivo con R, mentre
i sotto-problemi distinti (k, r) restano pochi:
        R        chiamate    sotto-problemi distinti    celle tabella
      100           9.274                        244              808
      300         949.862                        731            2.408
      500      12.655.724                      1.218            4.008
    1.000     644.552.421                      2.436            8.008
> Complessita' Temporale T(n,R)
    T(n,R) = Θ(n)  nel caso migliore (R > 0 e nessun CoinValue entra, se non V[1])
    T(n,R) = O(2^(n+R)) nel caso peggiore: ogni chiamata ne genera al piu'
             due, ognuna riduce k oppure r di almeno 1, quindi la profondita'
             e' al piu' n+R e le chiamate al piu' 2^(n+R).
> Complessita' Spaziale S(n,R)
    S(n,R) = O(n+R)
    Lo spazio e' quello della pila delle chiamate.
    
-- Algoritmo con Memoizzazione -----------
Si salva in una tabella M[1...n, 0...R] (inizializzata a -1) il valore di
RESTO(k, r) la prima volta che lo si calcola, e prima di ogni chiamata
ricorsiva si controlla M[k, r]: se il valore e' gia' presente lo si legge,
senza chiamare la ricorsione.
Ogni cella viene calcolata una sola volta e ogni chiamata costa Θ(1) al netto
delle chiamate ricorsive. La complessita' temporale e' T(n,R) = Θ(nR) (la sola
inizializzazione della tabella costa gia' Θ(nR)) e la complessita' spaziale
e' Θ(nR), ovvero lo spazio occupato dalla tabella stessa.
Per i tagli dell'euro e R = 100 le celle calcolate sono 244 su 808 e le
invocazioni scendono da 9.274 a 278: la memoizzazione, procedendo dall'alto,
calcola solo cio' che serve.
Attenzione! L'algoritmo e' pseudo-polinomiale: Θ(nR) e' polinomiale nel
VALORE di R, ma esponenziale nel numero di bit usati per scriverlo. Con R =
10^9 la tabella avrebbe miliardi di celle.

-- Algoritmo Iterativo -------------------
Eliminando la ricorsione si riempie la tabella per righe, dal basso.
M[k, r] e' il minimo numero di banconote dei primi k tagli per il resto r:
    M[1, r] = r e per ogni k >= 2:
    M[k, r] = M[k-1, r] se V[k] > r
    M[k, r] = min{M[k-1, r], 1 + M[k, r-V[k]]} altrimenti
Si osservi che M[k, r] dipende da M[k, r-V[k]], cioe' dalla STESSA riga, a
sinistra (nello zaino, invece, dipenderebbe dalla riga sopra): basta
scorrere le colonne da sinistra a destra.
> Complessita' Temporale T(n,R)
    T(n,R) = Θ(nR)
    La soluzione e' in M[n, R]. Il tempo e' Θ(nR) e, a differenza della
    memoizzazione, si calcolano tutte le n(R+1) celle.
> Complessita' Spaziale S(n,R)
    S(n,R) = Θ(nR)
    se serve solo il valore (non la soluzione) basta un solo vettore di R+1
    celle, aggiornato sul posto per ogni CoinValue: S = Θ(R).
    
-- Ricostruzione della Soluzione ---------
La tabella puo' essere usata anche per ritrovare le banconote scelte,
percorrendola all'indietro da M[n, R].
Se M[k, r] = M[k-1, r] il CoinValue k non serve e si sale alla riga sopra; 
altrimenti si usa una banconota da V[k] e si passa a r - V[k], restando sulla 
stessa riga. Arrivati alla riga 1 si usano r banconote da 1.

-- Riduzione a un Grafo e BFS ------------
Il resto e' anche un problema di cammini minimi. Si considera il grafo con i
nodi 0, 1, ..., R e un arco da u a u + V[k] per ogni CoinValue k (se u + V[k]
<= R). Un cammino da 0 a R e' un modo di dare il resto R, e il suo numero di
archi e' il numero di banconote: il minimo numero di banconote e' la distanza
di R da 0, che si calcola con una visita in ampiezza (BFS) in O(nR).
La BFS ha lo stesso tempo della tabella ma lo spazio e' solo Θ(R) (distanze
e predecessori dei R+1 nodi), perche' gli archi non si memorizzano: si
generano al volo.

Di seguito, vediamo la formulazione degli algoritmi per il problema del RESTO:
	• Ricerca Esaustiva RESTO in T(n,R)=O(2^(n+R)), S(n,R)=O(n+R)
	• Ricorsivo con Memoizzazione memRESTO in T(n,R)=Θ(nR), S(n,R)=Θ(nR)
	• Iterativo iterRESTO in T(n,R)=Θ(nR), S(n,R)=Θ(nR) (Θ(R) per il valore)
	• Ricostruzione della soluzione in T(n,R)=O(n+R) (dopo la tabella)
	• Riduzione a grafo e BFS in T(n,R)=O(nR), S(n,R)=Θ(R)
	• Greedy (non ottimo in generale) in T(n,R)=O(n+m) dopo l'ordinamento

Nota: la memoizzazione procede dall'alto (si parte da RESTO(n, R) e si
calcolano solo i sotto-problemi che servono); l'algoritmo iterativo procede dal
basso (si calcolano tutti i sotto-problemi, dal piu' piccolo al piu' grande).
Nota sugli indici: nelle slide i tagli sono indicizzati da 1 e k e' il numero
di tagli considerati; in python i tagli sono V[0], ..., V[n-1] e si usa
l'indice i = k-1 dell'ultimo CoinValue considerato. Quindi V[i] = V[k] della
slide e la riga i della tabella M corrisponde alla riga k = i+1 della slide.
"""


" ALGORITMI *****************************************************************"

# Librerie --------------------------------------------------------------------
import sys
import time
from collections import deque

# Infinito: il valore di un resto che non si puo' dare ------------------------
INF = float("inf")

# Classi di utilita' ----------------------------------------------------------

# Object

class CoinValue:

    # Costruttore
    def __init__(self, name, value_cent):
        self.name = name
        self.value_cent = value_cent

    # Definizione criterio di ordinamento per strutture dati ordinabili
    # Metodi equivalenti a compareTo(...)
    # Si ordina per valore crescente e, a parita' di valore, per nome
    def __lt__(self, altro):
        if not isinstance(altro, CoinValue):
            return NotImplemented
        return (self.value_cent, self.name) < (altro.value_cent, altro.name)

    def __le__(self, altro):
        if not isinstance(altro, CoinValue):
            return NotImplemented
        return (self.value_cent, self.name) <= (altro.value_cent, altro.name)

    def __gt__(self, altro):
        if not isinstance(altro, CoinValue):
            return NotImplemented
        return (self.value_cent, self.name) > (altro.value_cent, altro.name)

    def __ge__(self, altro):
        if not isinstance(altro, CoinValue):
            return NotImplemented
        return (self.value_cent, self.name) >= (altro.value_cent, altro.name)

    # Definizione criterio di uguaglianza per ricerca in strutture dati
    # Metodo equivalente a equals(...)
    def __eq__(self, altro):
        if not isinstance(altro, CoinValue):
            return NotImplemented
        return (self.name == altro.name and
                self.value_cent == altro.value_cent)

    # Necessario per usare CoinValue in set e come chiavi di dizionari: va definito
    # insieme a __eq__ e coerente con esso
    def __hash__(self):
        return hash((self.name, self.value_cent))

    # Conversione istanza di classe in stringa
    # Metodo equivalente a ToString()
    def __str__(self):
        return f"{self.name}_({self.value_cent} cent)"

# Metodi di Utilita -----------------------------------------------------------

# Caricamento tagli da file di testo
# Ogni riga ha il formato "nome: valore unita'" (es. "Moneta da 1 euro: 100 cent")

def loadValuesFromFile(filePath):
    coinValues = []
    with open(filePath, encoding="utf-8") as f:
        for numRiga, riga in enumerate(f, start=1):
            riga = riga.strip()
            if not riga:
                continue
            name, value = riga.rsplit(":", 1)
            value, unit = value.split()
            coinValues.append(CoinValue(name.strip(), int(value)))
    return coinValues

# Controllo dei dati in ingresso: il primo CoinValue deve valere 1 (vedi docstring)

def checkValues(V):
    if len(V) == 0 or V[0] != 1:
        raise ValueError("Il primo CoinValue V[0] deve valere 1 (e V non vuoto)")

# Raggruppa gli indici dei tagli scelti: ritorna le coppie (indice, quante volte)

def groupSolution(solution):
    counts = {}
    for i in solution:
        counts[i] = counts.get(i, 0) + 1
    return sorted(counts.items(), reverse=True)



# ========== ALGORITMO con MEMOIZZAZIONE del Problema del RESTO ================


# ALGORITMO RICORSIVO STANDARD in Ω(n), O(2^(n+R))
# ----------------------------------------------------------------------------
'''
L'algoritmo ricorsivo classico basato sulla Tecnica del Divide Et Impera.
L'algoritmo risolve il problema ma in modo molto inefficiente in quanto esegue
tutti i sotto-problemi molteplici volte nonostante siano identici.
'''

# Versione 01 - Ritorna solo Minimo Numero di Banconote (Versione Dispense) ---

def __resto_Recursion_01(V,i,r):                              # R(i,r)
    if r == 0: return 0                                       # Θ(1)     (D)
    if i == 0: return r                                       # Θ(1)     (E)
    best = __resto_Recursion_01(V, i-1, r)                    # R(i-1,r) (F)
    if V[i]<=r:                                               # Θ(1)     (G)
        m = 1+__resto_Recursion_01(V, i, r-V[i])              # R(i,r-V[i])
        if m < best:                                          # Θ(1)
            best = m
    return best                                               # Θ(1)     (H)

def resto_Recursion_01(V,R):                                  # T(n,R)   (A)
    checkValues(V)                                            # Θ(1)
    n = len(V)                                                # Θ(1)     (B)
    sys.setrecursionlimit(max(sys.getrecursionlimit(), n+R+100))  # Θ(1) (C)
    return __resto_Recursion_01(V,n-1,R)                      # R(n-1,R) (I)

# Complessita' Temporale: T(n,R) = Θ(1) + R(n-1,R) = Ω(n), O(2^(n+R))
#                         T(n,R) = Θ(n)        CASO MIGLIORE (*)
#                         T(n,R) = O(2^(n+R))  CASO PEGGIORE (**)
#                         R(i,r) = R(i-1,r) + Θ(1) = Θ(i)  se V[i] > r
#                         R(i,r) = R(i-1,r) + R(i,r-V[i]) + Θ(1)  altrimenti
# Complessita' Spaziale:  S(n,R) = O(n+R)
# (*):  Caso in cui R > 0 e tutti i tagli, tranne V[0] = 1, sono maggiori di r.
#       Viene eseguito solo il ramo "CoinValue non usato" fino alla riga 0, poi
#       si risponde r: n chiamate in tutto.
# (**): Ogni chiamata genera al piu' due chiamate e ognuna riduce i oppure r di
#       almeno 1, quindi la profondita' della ricorsione e' al piu' n+R e il
#       numero di chiamate al piu' 2^(n+R). Con V = {1, 4, 5} e R = 12 sono
#       16 chiamate; con i tagli dell'euro e R = 1000 sono piu' di 644
#       milioni (vedi docstring).

# Commenti
# Nota: nella slide V e' indicizzato da 1; qui i = k-1, quindi V[i] = V[k].
# (A): Si crea una funzione di facciata che chiama la funzione ricorsiva
#      vera e propria dopo aver controllato i dati e calcolato il numero di
#      tagli contenuti nel vettore V e passando l'indice n-1 dell'ultimo CoinValue
#      come input insieme a V ed R (resto da dare).
# (B): Calcolo del numero di tagli contenuti nel vettore V (Θ(n) in teoria,
#      Θ(1) in python).
# (C): La profondita' della ricorsione puo' arrivare a n+R chiamate, piu' del
#      limite predefinito di python (1000): lo si alza se necessario.
# (D): CASO BASE I: Quando il resto e' nullo non serve alcuna banconota.
# (E): CASO BASE II: Quando resta solo il CoinValue V[0] = 1 si usano r banconote
#      da 1. E' qui che serve l'ipotesi V[0] = 1: il resto si puo' sempre dare.
# (F): PASSO RICORSIVO I: Il problema viene sempre diviso ricorsivamente in due
#      rami. Uno in cui non si usa il CoinValue corrente e uno in cui lo si usa.
#      Questo e' il primo caso e chiamiamo ricorsivamente la funzione sui
#      restanti tagli 0...i-1 senza ovviamente ridurre il resto r.
# (G): PASSO RICORSIVO II: Se e solo se il CoinValue corrente e' minore/uguale del
#      resto residuo r (ovvero la banconota entra) procediamo con il secondo
#      ramo della ricorsione, nel quale si usa una banconota da V[i] e si
#      risolve il resto r-V[i].
#      IMPORTANTE! Nel secondo ramo l'indice i NON diminuisce: il CoinValue i
#      e' ancora disponibile perche' ne servono anche piu' banconote. E' questa
#      la differenza principale con il problema dello zaino/FILE, in cui
#      ogni oggetto si usa al piu' una volta e si passa sempre a k-1.
#      Se il numero di banconote seguendo questo 2o ramo (1 + il minimo per il
#      resto r-V[i]) e' minore di quello del 1o ramo, si aggiorna best.
# (H): La funzione restituisce il minimo numero di banconote.
# (I): Si parte dall'ultimo CoinValue, indice n-1, e dal resto R.


# Versione 02 - Ritorna anche indici dei tagli usati (Versione Modificata) ----

def __resto_Recursion_02(V,i,r):                              # R(i,r)
    if r == 0: return 0, None                                 # Θ(1)     (D)
    if i == 0: return r, (0, r, None)                         # Θ(1)     (E)
    best, sol = __resto_Recursion_02(V, i-1, r)               # R(i-1,r) (F)
    if V[i]<=r:                                               # Θ(1)     (G)
        v, s = __resto_Recursion_02(V, i, r-V[i])             # R(i,r-V[i])
        if 1+v < best:                                        # Θ(1)
            best, sol = 1+v, (i, 1, s)                        # Θ(1)
    return best, sol                                          # Θ(1)     (H)

def resto_Recursion_02(V,R):                                  # T(n,R)   (A)
    checkValues(V)                                            # Θ(1)
    n = len(V)                                                # Θ(1)
    sys.setrecursionlimit(max(sys.getrecursionlimit(), n+R+100))  # Θ(1)
    best, sol = __resto_Recursion_02(V,n-1,R)                 # R(n-1,R) (B)
    solIndices = []                                           # Θ(1)
    while sol is not None:                                    # Θ(m)     (C)
        solIndices.extend([sol[0]] * sol[1])                  # Θ(sol[1])
        sol = sol[2]                                          # Θ(1)
    solIndices.reverse()                                      # Θ(m)     (J)
    return best, solIndices                                   # Θ(1)


# Complessita' Temporale: T(n,R) = R(n-1,R) + Θ(m) = Ω(n), O(2^(n+R))
#                         (m = numero di banconote della soluzione, m <= R)
#                         R(i,r) come nella Versione 01
# Complessita' Spaziale:  S(n,R) = O((n+R)R)
# (*):  Oltre alla pila (profondita' al piu' n+R) ogni chiamata attiva trattiene
#       al piu' due catene di al piu' R+1 nodi, quindi O((n+R)R) e' un limite
#       superiore: le catene condividono le code, percio' in pratica lo spazio
#       e' molto minore. Con liste normali copiate ad ogni aggiunta anche il
#       tempo salirebbe.

# Commenti
# Nota: nella slide V e' indicizzato da 1; qui i = k-1, quindi V[i] = V[k].
# (A): Funzione di facciata: chiama la funzione ricorsiva, che restituisce
#      valore e soluzione, e poi trasforma la soluzione in una lista di indici.
# (B): Chiamata della funzione interna/privata ricorsiva su tutti i tagli e sul
#      resto R: restituisce la coppia (valore, catena delle scelte).
# (C): Si percorre la catena di nodi (indice, quante volte, resto) dalla testa
#      fino a None, copiando gli indici dei tagli usati nella lista.
# (D): CASO BASE I: Quando il resto e' nullo il valore e' 0 e la soluzione e'
#      vuota (None).
# (E): CASO BASE II: Con il solo CoinValue V[0] = 1 servono r banconote da 1: la
#      soluzione e' un unico nodo (0, r, None), cioe' "r volte il CoinValue 0",
#      cosi' il caso base costa Θ(1) invece di Θ(r).
# (F): PASSO RICORSIVO I: Non si usa il CoinValue corrente (indice i) e si
#      chiama la funzione sui tagli 0...i-1 con lo stesso resto r.
#      Si ottengono il valore best e la soluzione sol di questo ramo.
# (G): PASSO RICORSIVO II: Se e solo se la banconota entra (V[i] <= r) si
#      calcola il secondo ramo (valore v e soluzione s con resto r-V[i], senza
#      diminuire i). Se 1+v e' minore di best, il CoinValue va usato: si aggiorna
#      best e la nuova soluzione e' il nodo (i, 1, s), cioe' una banconota da
#      V[i] messa in testa alla catena s. A parita' di valore si preferisce
#      non usarlo.
# (H): Si restituisce la coppia (valore, soluzione) del sotto-problema.
# (J): Gli indici sono stati raccolti dal CoinValue piu' grande al piu' piccolo:
#      li si ordina invertendo la lista.


# RICOSTRUZIONE della SOLUZIONE in O(n+R)
# ----------------------------------------------------------------------------
'''
La tabella di memoizzazione non e' utile solo per calcolare il valore della
soluzione in modo piu' efficiente della tecnica Divide Et Impera standard.
Essa e' anche utilissima per recuperare velocemente le banconote scelte senza
doverle ricalcolare ogni volta.
Ripercorrendo la tabella dalla cella in basso a dx verso il bordo sinistro o la
prima riga, e' possibile ricostruire la soluzione in tempo O(n+R).
'''

# Funzione Iterativa  ---------------------------------------------------------

def resto_RebuildSolution_DP(V,M):                          # T(n,R)
    solution = []                                           # Θ(1)        (A)
    i = len(M)-1                                            # Θ(1)        (B)
    r = len(M[0])-1                                         # Θ(1)
    while r > 0:                                            # O(n+R)      (C)
        if i == 0:                                          # Θ(1)
            solution.extend([0] * r)                        # Θ(r)        (D)
            r = 0                                           # Θ(1)
        elif M[i][r] == M[i-1][r]:                          # Θ(1)
            i -= 1                                          # Θ(1)        (E)
        else:                                               # Θ(1)
            solution.append(i)                              # Θ(1)        (F)
            r -= V[i]                                       # Θ(1)
    solution.reverse()                                      # Θ(m)        (G)
    return solution                                         # Θ(1)        (H)

# Complessita' Temporale: T(n,R) = O(n+R)   CASO PEGGIORE
#                         T(n,R) = Θ(1)     CASO MIGLIORE (R = 0)
#                         Ogni iterazione sale di una riga (al piu' n-1 volte)
#                         oppure usa una banconota (al piu' m <= R volte); la
#                         riga 0 chiude la risalita con le r banconote da 1.
# Complessita' Spaziale:  S(n,R) = O(R) (*)
# (*): L'unica nuova struttura dati creata all'interno dell'algoritmo e' la
#      lista delle banconote usate, che puo' avere al piu' R elementi (tutte
#      da 1).

# Commenti
# (A): Si inizializza la lista contenente gli indici dei tagli usati, uno per
#      ogni banconota (un CoinValue compare tante volte quante banconote se ne
#      usano).
# (B): Dalle dimensioni della tabella si ricostruiscono l'indice i dell'ultimo
#      CoinValue (n-1) e il resto R: la tabella ha n righe e R+1 colonne, quella
#      di r = 0 compresa.
# (C): Si parte dalla cella M[n-1][R] e ci si sposta finche' il resto da dare
#      e' positivo.
# (D): Alla riga 0 (solo tagli da 1) servono r banconote da 1: si aggiungono
#      tutte insieme e la risalita termina.
# (E): Se M[i][r] = M[i-1][r] il CoinValue i non e' servito e si sale alla riga
#      sopra senza cambiare il resto.
# (F): Altrimenti (M[i][r] < M[i-1][r]) il CoinValue i e' stato usato: si
#      aggiunge l'indice alla lista e si toglie V[i] dal resto, RESTANDO sulla
#      stessa riga perche' lo stesso CoinValue puo' servire ancora.
# (G): Si inverte la lista degli indici in quanto essi sono ordinati dal
#      CoinValue piu' grande al piu' piccolo.
# (H): Si restituisce la lista degli indici dei tagli usati sulla base della
#      soluzione memorizzata all'interno della tabella di memoizzazione.


# ALGORITMO RICORSIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nR)
# ----------------------------------------------------------------------------
'''
L'algoritmo ricorsivo di Programmazione Dinamica (con Memoizzazione) segue
lo stesso sviluppo dell'algoritmo ricorsivo classico ma utilizza una struttura
dati di supporto (una tabella/matrice nel caso del Problema del Resto) in cui
salvare via via le soluzioni parziali calcolate.
Ogni volta che una nuova chiamata ricorsiva deve essere lanciata, il programma
controlla se la sua soluzione e' gia' stata calcolata e, se si, non la lancia
ritornando direttamente il risultato gia' memorizzato.
Questo stratagemma consente di ridurre la complessita' temporale dell'algoritmo
in maniera spaventosa.
'''

# Funzione Ricorsiva DP ------------------------------------------------------

def __resto_Recursion_DP(V,M,i,r):                            # R(i,r)
    if M[i][r] == -1:                                         # Θ(1)  (E)
        if r == 0: M[i][r] = 0                                # Θ(1)
        elif i == 0: M[i][r] = r                              # Θ(1)  (F)
        else:                                                 # Θ(1)  (G)
            best = __resto_Recursion_DP(V,M,i-1,r)            # R(i-1,r)
            if V[i]<=r:                                       # Θ(1)
                m = 1+__resto_Recursion_DP(V,M,i,r-V[i])      # R(i,r-V[i])
                if m < best: best = m                         # Θ(1)
            M[i][r]=best                                      # Θ(1)  (H)
    return M[i][r]                                            # Θ(1)  (I)

def resto_Recursion_DP(V,R):                                  # T(n,R)   (A)
    checkValues(V)                                            # Θ(1)
    n = len(V)                                                # Θ(1)     (B)
    sys.setrecursionlimit(max(sys.getrecursionlimit(), n+R+100))  # Θ(1) (C)
    M = [[-1] * (R+1) for _ in range(n)]                      # Θ(nR)    (D)
    best = __resto_Recursion_DP(V,M,n-1,R)                    # R(n-1,R)
    return best, resto_RebuildSolution_DP(V,M)                # O(n+R)   (J)


# Complessita' Temporale: T(n,R) = Θ(1)+Θ(nR)+O(nR)+O(n+R) = Θ(nR)
#                         R(i,r) = R(i-1,r) + Θ(1) = Θ(nR)  se V[i] > r  (*)
#                         R(i,r) = R(i-1,r) + R(i,r-V[i]) + Θ(1) = Θ(nR)
#                                                           se V[i] <= r (**)
# Complessita' Spaziale:  S(n,R) = O(n+R) + Θ(nR) = Θ(nR) (***)
# (*):  Caso in cui tutti i tagli (tranne V[0]) sono maggiori di r. Viene
#       eseguito solo il ramo "CoinValue non usato".
# (**): Caso in cui le banconote entrano: si eseguono entrambi i rami, ma ogni
#       cella (i,r) viene calcolata UNA SOLA VOLTA, per cui il numero di
#       celle calcolate e' al piu' n(R+1) e ogni cella costa Θ(1).
# (***):Spazio per la pila delle chiamate ricorsive O(n+R) + Spazio per la
#       tabella di memoizzazione Θ(nR).

# Commenti
# (A): Si crea una funzione di facciata che chiama la funzione ricorsiva
#      vera e propria dopo aver controllato i dati, calcolato il numero di
#      tagli contenuti nel vettore V ed aver inizializzato la tabella/matrice
#      di memoizzazione di dimensione nR.
#      V, M e R (resto da dare) vengono passati in input alla funzione
#      ricorsiva interna/privata insieme all'indice n-1 dell'ultimo CoinValue.
# (B): Calcolo del numero di tagli contenuti nel vettore V (Θ(n) in teoria,
#      Θ(1) in python).
# (C): La pila puo' arrivare a n+R chiamate (piu' del limite predefinito di
#      python, 1000): lo si alza. Per R molto grandi serve la versione
#      iterativa, che non ha questo limite.
# (D): Inizializzazione della tabella/matrice di memoizzazione con costo Θ(nR).
#      Il numero di righe e' n (una per CoinValue, dal CoinValue V[0] a V[n-1]) e
#      quello di colonne e' R+1, in quanto include lo 0 come resto di partenza.
# (E): Se il risultato per i,r non e' ancora stato calcolato (ovvero la tabella
#      ha valore -1 nella cella M[i][r]) si procede, altrimenti si salta
#      direttamente alla restituzione del valore memorizzato.
#      CASO BASE I: Se il resto r e' nullo non serve alcuna banconota e
#      salviamo 0 in M[i][r].
# (F): CASO BASE II: Se e' disponibile solo il CoinValue V[0] = 1, servono r
#      banconote da 1: salviamo r in M[i][r].
# (G): PASSI RICORSIVI: Se il risultato i,r non e' ancora stato calcolato e
#      non siamo in un caso base, procediamo con i passi ricorsivi.
#      Il problema viene sempre diviso ricorsivamente in due rami.
#      Uno in cui non si usa il CoinValue corrente e uno in cui lo si usa.
#      Questo e' il primo caso e chiamiamo ricorsivamente la funzione sui
#      restanti tagli 0...i-1 senza ridurre il resto r.
#      Se e solo se il CoinValue corrente e' minore/uguale del resto r (ovvero la
#      banconota entra) procediamo con il secondo ramo, nel quale si usa una
#      banconota da V[i] e si calcola il minimo numero di banconote per il
#      resto r-V[i] con GLI STESSI tagli 0...i (l'indice i non diminuisce).
#      Se 1 + questo valore e' minore di quello del primo ramo, si aggiorna best.
# (H): Si salva il minimo numero di banconote all'interno della tabella cosi' da
#      poterlo recuperare.
# (I): La funzione restituisce il valore memorizzato in M[i][r].
# (J): Nelle dispense del corso l'unico output della funzione e' il minimo
#      numero di banconote. Nei testi di riferimento la procedura che riempie
#      la tabella la restituisce e una procedura separata ricostruisce la
#      soluzione, senza esporla all'utente.
#      Qui facciamo lo stesso: la funzione pubblica restituisce valore e
#      ricostruzione, ricavata dalla tabella di memoizzazione, con costo
#      O(n+R) contro il Θ(nR) della tabella.


# ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nR)
# ----------------------------------------------------------------------------
'''
L'algoritmo iterativo di Programmazione Dinamica (con Memoizzazione), al
contrario dell'algoritmo ricorsivo, risolve il problema dal basso verso l'alto
- ovvero risolve prima i sotto-problemi piu' piccoli e poi i piu' grandi.
I sottoproblemi vengono risolti sfruttando direttamente i valori gia' calcolati
e immagazzinati nella tabella/matrice di memoizzazione.
Dato che ogni valore di M[i,r] e' calcolato in funzione di M[i-1,r], V[i] e
M[i,r-V[i]], basta scorrere iterativamente le varie caselle del vettore V e
della tabella M (colonne da sinistra a destra) per calcolare i valori successivi
M[i,r] e, quindi, la soluzione finale.
'''

# Funzione Iterativa DP Bottom-Up ---------------------------------------------

def resto_Iteration_DP(V,R):                                    # T(n,R)
    checkValues(V)                                              # Θ(1)
    n = len(V)                                                  # Θ(1)   (A)
    M = [[0] * (R+1) for _ in range(n)]                         # Θ(nR)  (B)
    for r in range(0,R+1):                                      # (R+1)*Θ(1)(C)
        M[0][r]=r                                               # Θ(1)
    for i in range(1,n):                                        # n*Θ(1) (D)
        for r in range(0,R+1):                                  # (R+1)*Θ(1)
            M[i][r]=M[i-1][r]                                   # Θ(1)
            if V[i]<=r and 1+M[i][r-V[i]]<M[i][r]:              # Θ(1)
                M[i][r]=1+M[i][r-V[i]]                          # Θ(1)
    return M[n-1][R], resto_RebuildSolution_DP(V,M)             # O(n+R) (E)


# Complessita' Temporale: T(n,R) = Θ(1)+Θ(nR)+Θ(R)+Θ(nR)+O(n+R) = Θ(nR)
#                         CASO MIGLIORE/PEGGIORE (i cicli non dipendono dai
#                         valori dei tagli)
# Complessita' Spaziale:  S(n,R) = Θ(nR) (*)
# (*): Si necessita solo dello spazio per la tabella di memoizzazione, che ha
#      n(R+1) celle. Se serve solo il valore e non la soluzione basta un solo
#      vettore di R+1 celle: vedi resto_Iteration_DP_Vector, S(n,R) = Θ(R).

# Commenti
# (A): Si calcola il numero n dei tagli contenuti in V (Θ(1) in python).
# (B): Si crea la tabella/matrice di memoizzazione M di dimensioni n x (R+1):
#      le righe i = 0...n-1 corrispondono ai primi i+1 tagli e le colonne
#      r = 0...R al resto da dare. Inizialmente e' tutta a 0.
# (C): Si riempie la riga 0 della tabella con M[0][r] = r: rappresenta il caso
#      base, ovvero un solo CoinValue, quello da 1, e quindi r banconote.
# (D): Si scorre la tabella riga per riga (i = 1...n-1) e colonna per colonna
#      (r = 0...R). In ogni cella M[i,r] si pone prima M[i-1,r] (il CoinValue i
#      non e' usato); poi, se la banconota entra (V[i] <= r) e usarla migliora
#      il valore, cioe' 1 + M[i,r-V[i]] < M[i,r], si aggiorna la cella con
#      1 + M[i,r-V[i]] (il CoinValue i e' usato).
#      Si osservi che M[i,r-V[i]] sta nella STESSA riga, piu' a sinistra, ed e'
#      gia' calcolata perche' le colonne si scorrono da sinistra a destra.
# (E): Nelle dispense del corso l'unico output della funzione e' il minimo
#      numero di banconote e tale valore coincide con M[n-1][R].
#      In questa istanza, ritorniamo in aggiunta anche la ricostruzione della
#      soluzione facendo uso di resto_RebuildSolution_DP chiamandola
#      internamente alla funzione di facciata, come per la versione ricorsiva.


# Versione con un solo vettore - ritorna solo il valore -----------------------

def resto_Iteration_DP_Vector(V,R):                             # T(n,R)
    checkValues(V)                                              # Θ(1)
    best = list(range(R+1))                                     # Θ(R)   (A)
    for i in range(1,len(V)):                                   # n*Θ(1)
        for r in range(V[i],R+1):                               # R*Θ(1)
            if 1+best[r-V[i]] < best[r]:                        # Θ(1)
                best[r] = 1+best[r-V[i]]                        # Θ(1)
    return best[R]                                              # Θ(1)

# Complessita' Temporale: T(n,R) = Θ(nR)
# Complessita' Spaziale:  S(n,R) = Θ(R)
# (A): best[r] vale prima il minimo con il solo CoinValue V[0] = 1, cioe' r. Per
#      ogni CoinValue i il vettore si aggiorna SUL POSTO da sinistra a destra:
#      best[r-V[i]] e' gia' il valore della riga i, quindi basta un solo
#      vettore. Non si puo' ricostruire la soluzione, perche' le righe
#      precedenti sono state sovrascritte.


# ALGORITMO di RIDUZIONE a GRAFO con VISITA in AMPIEZZA (BFS) in O(nR)
# ----------------------------------------------------------------------------
'''
Si considera il grafo con nodi 0, 1, ..., R e un arco da u a u+V[i] per ogni
CoinValue i (se u+V[i] <= R). Ogni cammino da 0 a R e' un modo di dare il resto R
e il numero dei suoi archi e' il numero di banconote. Il minimo numero di
banconote e' quindi la distanza di R da 0, che la BFS calcola.
'''

def resto_BFS(V,R):                                             # T(n,R)
    checkValues(V)                                              # Θ(1)
    dist = [-1] * (R+1)                                         # Θ(R)   (A)
    pred = [-1] * (R+1)                                         # Θ(R)
    dist[0] = 0                                                 # Θ(1)
    queue = deque([0])                                          # Θ(1)
    while queue and dist[R] == -1:                              # O(R)   (B)
        u = queue.popleft()                                     # Θ(1)
        for i in range(len(V)):                                 # n*Θ(1) (C)
            w = u+V[i]                                          # Θ(1)
            if w <= R and dist[w] == -1:                        # Θ(1)
                dist[w] = dist[u]+1                             # Θ(1)
                pred[w] = i                                     # Θ(1)
                queue.append(w)                                 # Θ(1)
    solution = []                                               # Θ(1)
    u = R                                                       # Θ(1)
    while u > 0:                                                # Θ(m)   (D)
        solution.append(pred[u])                                # Θ(1)
        u -= V[pred[u]]                                         # Θ(1)
    solution.sort()                                             # O(m log m)
    return dist[R], solution                                    # Θ(1)

# Complessita' Temporale: T(n,R) = O(nR)    CASO PEGGIORE
#                         T(n,R) = Θ(1)     CASO MIGLIORE (R = 0)
# Complessita' Spaziale:  S(n,R) = Θ(R)
#                         (distanze, predecessori e coda dei R+1 nodi: gli
#                         archi non si memorizzano, si generano al volo)
# Commenti
# (A): dist[u] e' il numero di banconote per il resto u (-1 se non ancora
#      raggiunto) e pred[u] l'indice dell'ultimo CoinValue usato per arrivarci.
# (B): Ogni nodo entra nella coda al piu' una volta. Ci si ferma appena si
#      raggiunge R: la BFS visita i nodi in ordine di distanza, quindi la
#      distanza di R e' gia' quella minima.
# (C): Si generano gli n archi uscenti da u: Θ(n) per nodo, O(nR) in totale.
# (D): Si risale da R a 0 seguendo i predecessori: un passo per banconota.
#      Gli indici si ordinano per confrontarli con quelli degli altri algoritmi.


# ALGORITMO GREEDY (NON ottimo in generale) in O(n+m)
# ----------------------------------------------------------------------------
'''
Si prende sempre la banconota piu' grande che entra nel resto residuo. Ottimo
per alcuni sistemi monetari (come l'euro) ma non in generale. Richiede V
ordinato in modo crescente, con V[0] = 1.
'''

def resto_Greedy(V,R):                                          # T(n,R)
    checkValues(V)                                              # Θ(1)
    solution = []                                               # Θ(1)
    r = R                                                       # Θ(1)
    for i in range(len(V)-1,-1,-1):                             # n*Θ(1)
        q = r // V[i]                                           # Θ(1)
        if q > 0:                                               # Θ(1)
            solution.extend([i] * q)                            # Θ(q)
            r -= q*V[i]                                         # Θ(1)
    solution.reverse()                                          # Θ(m)
    return len(solution), solution                              # Θ(1)

# Complessita' Temporale: T(n,R) = Θ(n+m)  con m numero di banconote usate
# Complessita' Spaziale:  S(n,R) = O(m)


" ESEMPI ********************************************************************"

"""
ESEMPIO 01
Si consideri il sistema monetario dell'euro, con 8 tagli (da 1 centesimo a 2
euro) caricati da file di testo, e un resto di 4987 centesimi (49,87 euro).
Si determini il minimo numero di banconote (monete) e quali sono, utilizzando
gli algoritmi visti (vedi sotto) e confrontando i tempi di esecuzione.
    - ALGORITMO RICORSIVO STANDARD in Ω(n), O(2^(n+R))
    - ALGORITMO RICORSIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nR)
    - ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nR)
    - RIDUZIONE a GRAFO e BFS in O(nR)
    - RICOSTRUZIONE della SOLUZIONE in O(n+R)

Nota: la ricorsione standard e' esponenziale e su un resto di 4987 non
terminerebbe: gira solo su un resto di limResto = 300 centesimi (949.862
chiamate), il cui risultato non e' confrontabile con quello degli altri.
"""

# Lettura dei tagli da file di testo esterno
coinValuesData = loadValuesFromFile("coin_values.txt")
change = 4987            # 49,87 euro, in centesimi
limChange = 300
# Costruzione Lista valori dei tagli
coinValues = [CoinValue.value_cent for CoinValue in coinValuesData]
# Algoritmo Ricorsivo Standard [Ω(n), O(2^(n+R))]
t00i = time.perf_counter()
fp00 = resto_Recursion_01(coinValues, limChange)
deltat00 = time.perf_counter() - t00i
bestCount00 = fp00
# Algoritmo Ricorsivo di Programmazione Dinamica con Memoizzazione [Θ(nR)]
# con Ricostruzione della Soluzione Inclusa
t01i = time.perf_counter()
fp01 = resto_Recursion_DP(coinValues, change)
deltat01 = time.perf_counter() - t01i
bestCount01 = fp01[0]
bestCoinVals01 = groupSolution(fp01[1])
# Algoritmo Iterativo di Programmazione Dinamica con Memoizzazione [Θ(nR)]
# con Ricostruzione della Soluzione Inclusa
t02i = time.perf_counter()
fp02 = resto_Iteration_DP(coinValues, change)
deltat02 = time.perf_counter() - t02i
bestCount02 = fp02[0]
bestCoinVals02 = groupSolution(fp02[1])
# Riduzione a Grafo e BFS [O(nR)]
t03i = time.perf_counter()
fp03 = resto_BFS(coinValues, change)
deltat03 = time.perf_counter() - t03i
bestCount03 = fp03[0]
bestCoinVals03 = groupSolution(fp03[1])


print(
"\n---------------------------------------------------------------------\n"
"Programmazione Dinamica - Problema del Resto:\n"
"Esempio - Minimo numero di banconote per il resto con i tagli dell'euro\n"
"------------------------------------------------\n"
"-> Algoritmo Ricorsivo Standard [Ω(n), O(2^(n+R))]\n"
" - Numero Tagli: " + str(len(coinValues)) + "\n"
" - Resto [cent]: " + str(limChange) + "\n"
" - Minimo Numero di Banconote: " + str(bestCount00) + "\n" +
" - Tempo di Esecuzione: " + str(round(deltat00,4)) + " s\n"
"------------------------------------------------\n"
"-> Algoritmo Ricorsivo di Programmazione Dinamica [Θ(nR)]\n"
" - Numero Tagli: " + str(len(coinValues)) + "\n"
" - Resto [cent]: " + str(change) + "\n"
" - Minimo Numero di Banconote: " + str(bestCount01) + "\n" +
" - Tagli Usati:\n   "+"\n   ".join(str(q)+" x "+str(coinValues[i]) 
                                    for i,q in bestCoinVals01)+"\n"+
" - Tempo di Esecuzione: " + str(round(deltat01,4)) + " s\n"
"------------------------------------------------\n"
"-> Algoritmo Iterativo di Programmazione Dinamica [Θ(nR)]\n"
" - Numero Tagli: " + str(len(coinValues)) + "\n"
" - Resto [cent]: " + str(change) + "\n"
" - Minimo Numero di Banconote: " + str(bestCount02) + "\n" +
" - Tagli Usati:\n   "+"\n   ".join(str(q)+" x "+str(coinValues[i]) 
                                    for i,q in bestCoinVals02)+"\n"+
" - Tempo di Esecuzione: " + str(round(deltat02,4)) + " s\n"
"------------------------------------------------\n"
"-> Riduzione a Grafo e BFS [O(nR), spazio Θ(R)]\n"
" - Numero Tagli: " + str(len(coinValues)) + "\n"
" - Resto [cent]: " + str(change) + "\n"
" - Minimo Numero di Banconote: " + str(bestCount03) + "\n" +
" - Tagli Usati:\n   "+"\n   ".join(str(q)+" x "+str(coinValues[i]) 
                                    for i,q in bestCoinVals03)+"\n"+
" - Tempo di Esecuzione: " + str(round(deltat03,4)) + " s\n"
"------------------------------------------------\n"
)


"""
ESEMPIO 02
Si consideri il sistema monetario con tagli V = {1, 4, 5} e un resto R = 12
(l'istanza delle slide). Si confrontino il Greedy, che prende sempre la
banconota piu' grande, e gli algoritmi di Programmazione Dinamica.
    - ALGORITMO GREEDY in O(n+m), NON ottimo in generale
    - ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA in Θ(nR)
    - ALGORITMO con UN SOLO VETTORE (solo il valore) in Θ(nR), spazio Θ(R)

Nota: il greedy da' 5+5+1+1 (4 banconote), mentre l'ottimo e' 4+4+4 (3
banconote). Con i tagli dell'euro, invece, il greedy e' sempre ottimo.
"""

V02 = [1, 4, 5]
resto02 = 12
fg = resto_Greedy(V02, resto02)
fd = resto_Iteration_DP(V02, resto02)
fv = resto_Iteration_DP_Vector(V02, resto02)

print(
"\n---------------------------------------------------------------------\n"
"Programmazione Dinamica - Problema del Resto:\n"
"Esempio - Tagli V = " + str(V02) + ", resto R = " + str(resto02) + "\n"
"------------------------------------------------\n"
"-> Greedy [O(n+m), non ottimo]\n"
" - Numero di Banconote: " + str(fg[0]) + "\n"
" - Banconote Usate: " + " + ".join(str(V02[i]) for i in reversed(fg[1])) + "\n"
"------------------------------------------------\n"
"-> Algoritmo Iterativo di Programmazione Dinamica [Θ(nR)]\n"
" - Numero di Banconote: " + str(fd[0]) + "\n"
" - Banconote Usate: " + " + ".join(str(V02[i]) for i in reversed(fd[1])) + "\n"
"------------------------------------------------\n"
"-> Un solo vettore [Θ(nR), spazio Θ(R), solo il valore]\n"
" - Numero di Banconote: " + str(fv) + "\n"
"------------------------------------------------\n"
)
