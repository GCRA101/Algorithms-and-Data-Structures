# -*- coding: utf-8 -*-
"""
LEZIONE 22b - PROGRAMMAZIONE DINAMICA - PROBLEMA dello ZAINO 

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

Memoizzazione con il problema dello ZAINO ------------------------------------
-- Origini -------------------------------
Il problema dello zaino (knapsack) 0/1 (dati n oggetti di pesi p[1], ..., p[n]
e valori v[1], ..., v[n] e uno zaino di capacita' C, trovare un sottoinsieme di
oggetti di peso totale al piu' C e di valore totale massimo) e' il problema di
cui il problema FILE e' un caso particolare: basta porre v[i] = p[i] (problema
della somma di sottoinsieme, o subset sum).
Il problema e' noto da oltre un secolo (Mathews, 1897, sulla partizione di
numeri). Dantzig (1957) lo descrive con un escursionista che non vuole portare
piu' di 70 libbre. Nel 1972 Karp ne include una versione decisionale tra i 21
problemi NP-completi; nel 1975 Ibarra e Kim ne danno il primo schema di
approssimazione.
-- Algoritmo di Ricerca Esaustiva --------
Non si conoscono algoritmi polinomiali nella dimensione dell'input (il problema
e' NP-difficile in senso debole): i migliori si basano su una ricerca
esaustiva. Per ogni oggetto ci sono due possibilita': inserirlo (se entra nello
zaino) o scartarlo. Si definisce
    ZAINO(k, c) = massimo valore ottenibile con i primi k oggetti e uno zaino
                  di capacita' c
    ZAINO(0, c) = 0
    ZAINO(k, c) = ZAINO(k-1, c) se p[k] > c
    ZAINO(k, c) = max{ZAINO(k-1, c), v[k] + ZAINO(k-1, c-p[k])}  altrimenti
Il difetto e' che la stessa coppia (k, c) viene calcolata piu' volte da rami
diversi della ricorsione. Per n = 5, C = 11, pesi 1, 4, 5, 5, 7 e valori
1, 6, 18, 22, 28 le chiamate sono 37, ma i sotto-problemi distinti (k, c) sono
solo 27. L'ottimo e' 41, con gli oggetti 1, 3 e 4 (peso 11).
> Complessita' Temporale T(n)
    T(n) = 2T(n-1) + Θ(1) = Θ(2^n)    nel caso peggiore (tutti gli oggetti
                                       entrano)
    T(n) = T(n-1) + Θ(1) = Θ(n)       nel caso migliore (nessun oggetto entra)
> Complessita' Spaziale S(n)
    S(n) = Θ(n)
    Lo spazio e' quello della pila delle chiamate.
-- Algoritmo con Memoizzazione -----------
Si salva in una tabella T[0...n, 0...C] (inizializzata a -1) il valore di
ZAINO(k, c) la prima volta che lo si calcola, e prima di ogni chiamata
ricorsiva si controlla T[k, c]: se il valore e' gia' presente lo si legge,
senza chiamare la ricorsione.
Ogni cella viene calcolata una sola volta e ogni chiamata costa Θ(1) al netto
delle chiamate ricorsive. La complessita' temporale e' T(n)= Θ(nC) (la sola
inizializzazione della tabella costa gia' Θ(nC)) e la complessita' spaziale
e' Θ(nC), ovvero lo spazio occupato dalla tabella stessa.
Nell'esempio le celle calcolate sono 27 su 72 e le invocazioni scendono da 37
a 31: la memoizzazione, procedendo dall'alto, calcola solo cio' che serve.
Attenzione pero'! L'algoritmo e' pseudo-polinomiale: Θ(nC) e' polinomiale nel
VALORE di C, ma esponenziale nel numero di bit per scriverlo. Se C e' molto
grande (ad esempio C > 2^n) la versione memoizzata fa peggio della ricerca
esaustiva. Con n = 100 oggetti e C = 1.000.000 si ha invece nC = 10^8 contro
almeno 2^100, circa 10^30, operazioni.
-- Algoritmo Iterativo -------------------
Eliminando la ricorsione si riempie la tabella per righe, dal basso.
T[i, c] e' il massimo valore ottenibile con i primi i oggetti e uno zaino di
capacita' c, con le seguenti caratteristiche:
    T[0, c] = 0 e per ogni i >= 1:
    T[i, c] = T[i-1, c] se p[i] > c
    T[i, c] = max{T[i-1, c], v[i] + T[i-1, c-p[i]]} altrimenti
Si osservi che T[i, c] dipende dalla riga SOPRA (i-1), con la cella c-p[i] a
sinistra: nel problema del resto, invece, dipende dalla stessa riga.
> Complessita' Temporale T(n)
    T(n) = Θ(nC)
    La soluzione e' in T[n, C]. Il tempo e' Θ(nC) e, a differenza della
    memoizzazione, si calcolano tutte le (n+1)(C+1) celle.
> Complessita' Spaziale S(n)
    S(n) = Θ(nC)
    se serve solo il valore (non la soluzione) bastano due righe (o un solo
    vettore, scandito da destra a sinistra): S = Θ(C).
-- Ricostruzione della Soluzione ---------
La tabella puo' essere usata anche per ritrovare gli oggetti scelti,
percorrendola all'indietro da T[n, C]: se T[i, c] > T[i-1, c] l'oggetto i
appartiene alla soluzione e si passa a c - p[i]; altrimenti l'oggetto i non e'
scelto. Nell'esempio: scelti 4, 3 e 1 (T[5, 11] = T[4, 11]: l'oggetto 5 no).
-- Riduzione a un Grafo (DAG) ------------
Anche lo zaino e' un problema di cammini. Si considera il DAG con i nodi (i, c)
(i oggetti considerati, peso usato c), un arco (i, c) -> (i+1, c) di valore 0
(oggetto scartato), un arco (i, c) -> (i+1, c+p[i+1]) di valore v[i+1] se
c + p[i+1] <= C (oggetto inserito) e un pozzo z, raggiunto da ogni (n, c) con
valore 0. Ogni cammino da (0, 0) a z e' un sottoinsieme ammissibile e il suo
peso e' il suo valore: si cerca il cammino di peso massimo, che in un DAG si
calcola in Θ(n+m) = Θ(nC). Il tempo e lo spazio sono quelli della tabella.
 
Di seguito, vediamo la formulazione degli algoritmi per il problema ZAINO:
	• Ricerca Esaustiva ZAINO in T(n)=O(2^n), S(n)=O(n)
	• Ricorsivo con Memoizzazione memZAINO in T(n,C)=Θ(nC), S=Θ(nC)
	• Iterativo iterZAINO in T(n,C)=Θ(nC), S(n,C)=Θ(nC) (Θ(C): solo valore)
	• Ricostruzione della soluzione in T(n)=O(n) (dopo la tabella)
	• Riduzione a grafo (DAG) in T(n,C)=Θ(nC), S(n,C)=Θ(nC)
 
Nota: la memoizzazione procede dall'alto (si parte da ZAINO(n, C) e si
calcolano solo i sotto-problemi che servono); l'algoritmo iterativo procede dal
basso (si calcolano tutti i sotto-problemi, dal piu' piccolo al piu' grande).
"""


" ALGORITMI *****************************************************************"

# Librerie --------------------------------------------------------------------
import time
import math

# Classi di utilita' ----------------------------------------------------------

# Object

class Object:

    # Costruttore
    def __init__(self, item, value, weight):
        self.item = item
        self.value = value
        self.weight = weight

    # Definizione criterio di ordinamento per strutture dati ordinabili
    # Metodi equivalenti a compareTo(...)
    # Si ordina per dimensione crescente e, a parita' di dimensione, per nome
    def __lt__(self, other):
        if not isinstance(other, Object):
            return NotImplemented
        return (self.value, self.weight, self.item) < \
            (other.value, other.weight, other.item)

    def __le__(self, other):
        if not isinstance(other, Object):
            return NotImplemented
        return (self.value, self.weight, self.item) <= \
            (other.value, other.weight, other.item)

    def __gt__(self, other):
        if not isinstance(other, Object):
            return NotImplemented
        return (self.value, self.weight, self.item) > \
            (other.value, other.weight, other.item)

    def __ge__(self, other):
        if not isinstance(other, Object):
            return NotImplemented
        return (self.value, self.weight, self.item) >= \
            (other.value, other.weight, other.item)

    # Definizione criterio di uguaglianza per ricerca in strutture dati
    # Metodo equivalente a equals(...)
    def __eq__(self, other):
        if not isinstance(other, Object):
            return NotImplemented
        return (self.item == other.item and self.value == other.value and
                self.weight == other.weight)

    # Necessario per usare Object in set e come chiavi di dizionari: va definito
    # insieme a __eq__ e coerente con esso
    def __hash__(self):
        return hash((self.item, self.value, self.weight))

    # Conversione istanza di classe in stringa
    # Metodo equivalente a ToString()
    def __str__(self):
        return f"{self.item}_(v={self.value}, w={self.weight})"

# Metodi di Utilita -----------------------------------------------------------

# Caricamento valori da file di testo

def loadObjectsFromFile(filePath):
    objects = []
    with open(filePath, encoding="utf-8") as f:
        for numRiga, riga in enumerate(f, start=1):
            riga = riga.strip()
            if not riga:
                continue
            try:
                name, value, weight = riga.rsplit(",", 2)
                value = int(value.strip().lstrip("£"))
                weight = int(weight.strip().lower().replace("kg", ""))
            except ValueError:
                raise ValueError(f"Riga {numRiga} non valida: {riga!r} "
                                 f"(formato atteso: 'Umbrella, £35, 6kg')")
            objects.append(Object(name.strip(), value, weight))
    return objects



# ========= ALGORITMO con MEMOIZZAZIONE del Problema dello ZAINO ==============


# ALGORITMO RICORSIVO STANDARD in Ω(n), O(2^n)
# ----------------------------------------------------------------------------
'''
L'algoritmo ricorsivo classico basato sulla Tecnica del Divide Et Impera.
L'algoritmo risolve il problema ma in modo molto inefficiente in quanto esegue
tutti i sotto-problemi molteplici volte nonostante siano identici.
'''

# Versione 01 - Ritorna solo Massimo Valore Raggiunto (Versione Dispense) ------

def __knapsack_Recursion_01(k,weights,values,c):              # R(k)
    if k == 0: return 0                                       # Θ(1)     (D)
    max = __knapsack_Recursion_01(k-1,weights,values,c)       # R(k-1)   (E)
    if weights[k-1]<=c:                                       # Θ(1)     (F)
        m = values[k-1]+__knapsack_Recursion_01(k-1,weights,
            values,c-weights[k-1])                            # R(k-1)
        if m > max:                                           # Θ(1)
            max = m                                           # Θ(1)
    return max                                                # Θ(1)     (G)

def knapsack_Recursion_01(objs,C):                            # T(n)     (A)
    n = len(objs)                                             # Θ(1)     (B) 
    weights =[obj.weight for obj in objs]                     # Θ(n)
    values =[obj.value for obj in objs]                       # Θ(n)
    return __knapsack_Recursion_01(n,weights,values,C)        # R(n)     (C)

# Complessita' Temporale: T(n) = Θ(1) + R(n) = Ω(n), O(2ⁿ)
#                         T(n) = Θ(1) + Θ(n) = Ω(n)        CASO MIGLIORE (*)
#                         T(n) = Θ(1) + Θ(2ⁿ) = O(2ⁿ)      CASO PEGGIORE (**)
#                         R(k) = R(k-1)   + Θ(1) = Θ(k)    se weights[k] > c 
#                         R(k) = 2*R(k-1) + Θ(1) = Θ(2^k)  se weights[k] <= c 
# Complessita' Spaziale:  S(n) = Θ(n)
# (*):  Caso i cui tutti gli oggetti hanno peso weights[k]>c. Quindi nessun 
#       oggetto viene inserito e viene eseguito solo uno dei due rami della 
#       ricorsione.
# (**): Caso in cui tutti gli oggetti vengono inseriti in quanto weights[k]<=c 
#       per ciascun oggetto. 
#       Vengono eseguiti sempre entrambi i due rami della ricorsione.
        
# Commenti
# (A): Si crea una funzione di facciata che chiama la funzione ricorsiva 
#      vera e propria dopo aver calcolato il numero di oggetti contenuti nel
#      vettore obs e passandolo come input insieme a weights (vettore dei pesi
#      degli oggetti), values (vettore dei valori degli oggetti) e C (capacita' 
#      di peso dello zaino.
# (B): Calcolo del numero di oggetti contenuti nel vettore objs (Θ(n) in teoria,
#      Θ(1) in python).
#      Costruzione dei vettori weights e values contenenti rispettivamente i
#      pesi e i valori di tutti gli n oggetti.
# (C): Chiamata della funzione interna/privata ricorsiva
# (D): CASO BASE: Quando il numero di oggetti e' nullo, siamo in un caso
#      sufficientemente piccolo da poter essere risolto in modo immediato -
#      ovvero valore inserito nello zaino = 0.
# (E): PASSO RICORSIVO I: Il problema viene sempre diviso ricorsivamente in due
#      rami. Uno in cui si esclude l'oggetto corrente e uno in cui si include.
#      Questo e' il primo caso e chiamiamo ricorsivamente la funzione sui
#      restanti k-1 senza ovviamente ridurre la capacita' di peso dello zaino.
# (F): PASSO RICORSIVO II: Se e solo se il peso dell'oggetto corrente e'
#      minore/uguale della capacita' residua c dello zaino (ovvero e' possibile
#      inserirlo) procediamo con il secondo ramo della ricorsione nel quale
#      andiamo ad aggiornare il valore contenuto nello zaino come somma della
#      valore dell'oggetto + il massimo valore ottenibile dai restanti
#      k-1 oggetti all'interno del peso c-weights[k] che resta libero.
#      Quest'ultimo si calcola con la seconda chiamata ricorsiva.
#      Se il massimo valore ottenuto seguendo questo 2o ramo ricorsivo e'
#      maggiore di quello ottenuto seguendo il 1o ramo ricorsivo, si aggiorna
#      il valore del parametro max.
# (G): La funzione restituisce il valore del massimo spazio occupato.


# Versione 02 - Ritorna anche indici oggetti selezionati (Versione Modificata)

def __knapsack_Recursion_02(k,weights,values,c):              # R(k)
    if k == 0: return 0, []                                   # Θ(1)     (D)
    best, sol = __knapsack_Recursion_02(k-1,weights,values,c) # R(k-1)   (E)
    if weights[k-1]<=c:                                       # Θ(1)     (F)
        v, s = __knapsack_Recursion_02(k-1,weights,
               values,c-weights[k-1])                         # R(k-1)
        if values[k-1]+v > best:                              # Θ(1)
            s.append(k-1)                                     # Θ(1)
            best, sol = values[k-1]+v, s                      # Θ(1)
    return best, sol                                          # Θ(1)     (G)

def knapsack_Recursion_02(objs,C):                            # T(n)     (A)
    n = len(objs)                                             # Θ(1)     (B) 
    weights =[obj.weight for obj in objs]                     # Θ(n)
    values =[obj.value for obj in objs]                       # Θ(n)
    return __knapsack_Recursion_02(n,weights,values,C)        # R(n)     (C)


# Complessita' Temporale: T(n) = R(n) + Θ(n) = Ω(n), O(2ⁿ)
#                         T(n) = Θ(n) + Θ(n) = Θ(n)        CASO MIGLIORE (*)
#                         T(n) = Θ(2ⁿ) + Θ(n) = Θ(2ⁿ)      CASO PEGGIORE (**)
#                         R(k) = R(k-1)   + Θ(1) = Θ(k)    se S[k] > d
#                         R(k) = 2*R(k-1) + Θ(1) = Θ(2^k)  se S[k] <= d
# Complessita' Spaziale:  S(n) = Ω(n)                      CASO MIGLIORE (*)
#                         S(n) = O(n²)                     CASO PEGGIORE (**)
# (*):  Caso in cui tutti gli oggetti hanno peso weights[k]>c. Quindi nessun
#       oggetto viene inserito, la soluzione e' vuota e viene eseguito solo uno 
#       dei due rami della ricorsione. Lo spazio e' solo quello della pila 
#       delle chiamate (profondita' n+1).
# (**): Caso in cui tutti gli oggetti vengono inseriti in quanto weights[k]<=c 
#       per ciascun oggetto. Vengono eseguiti sempre entrambi i rami della 
#       ricorsione. Lo spazio, oltre alla pila, comprende il vettore contenente
#       gli indici degli oggetti selezionati/inseriti nello zaino.

# Commenti
# Nota: nella slide S e' indicizzato da 1; in python weights[k-1] = weights[k] 
#       della slide.
# (A): Funzione di facciata: chiama la funzione ricorsiva, che restituisce
#      valore e soluzione.
# (B): Si calcola il numero totale degli oggetti, e si immagazzinano i loro
#      corrispondenti pesi e valori nei vettori weights e values.
# (C): Chiamata della funzione interna/privata ricorsiva sui primi n oggetti e
#      sulla capacita' C: restituisce la coppia (valore, lista indici scelti).
# (D): CASO BASE: Quando il numero di oggetti e' nullo il valore e' 0 e la
#      soluzione e' vuota: array vuoto.
# (E): PASSO RICORSIVO I: Si esclude l'oggetto corrente (indice k-1) e si
#      chiama la funzione sui restanti k-1 oggetti senza ridurre la capacita' c
#      Si ottengono il valore best e la soluzione sol di questo ramo.
# (F): PASSO RICORSIVO II: Se e solo se l'oggetto corrente entra 
#      (weights[k-1] <= c) si calcola il secondo ramo (valore v e indice dell'
#      oggetto per cui la capacita' di peso dello zaino diviene c-weights[k-1]
#      Se il valore values[k-1]+v e' maggiore di best, l'oggetto va incluso: 
#      si aggiorna best e si aggiunge l'indice dell'oggetto corrispondente alla 
#      lista/vettore s.
# (G): Si restituisce la coppia (valore, vettore indici) del sotto-problema.


# RICOSTRUZIONE della SOLUZIONE in Θ(n)
# ----------------------------------------------------------------------------
''' 
La tabella di memoizzazione non e' utile solo per costruire e calcolare la
soluzione del problema in modo piu' efficiente della tecnica Divide Et Impera
standard.
Essa e' anche utilissima per recuperare velocemente la soluzione trovata senza
doverla ricalcolare ogni volta.
Ripercorrendo la tabella dalla cella in basso a dx verso la cella in alto a sx,
e' possibile ricostruire la soluzione (selezione di oggetti che massimizzano il
valore totale contenuto nello zaino con peso totale <= alla capacita') 
in tempo Θ(n) dove n e' il numero di oggetti totale.
''' 

# Funzione Iterativa  ---------------------------------------------------------

def knapsack_RebuildSolution_DP(weights,T):                 # T(n,C)
    solution = []                                           # Θ(1)        (A)                   
    n = len(T)-1                                            # Θ(1)        (B)
    c = len(T[0])-1                                         # Θ(1) 
    for i in range(n,0,-1):                                 # n*Θ(1)+Θ(1) (C) 
        if T[i][c]>T[i-1][c]:                               # Θ(1) 
            solution.append(i-1)                            # Θ(1) 
            c -= weights[i-1]                               # Θ(1) 
    solution.reverse()                                      # Θ(n)        (D) 
    return solution                                         # Θ(1)        (E)
    
# Complessita' Temporale: T(n,C) = Θ(1) + Θ(n) = Θ(n)  CASO MIGLIORE/PEGGIORE
# Complessita' Spaziale:  S(n,C) = Ω(1), O(n) (*)    
# (*): L'unica nuova struttura dati viene creata all'interno dell'algoritmo e'
#      la lista contenente gli indici degli oggetti inseriti nello zaino e che 
#      puo' avere massima dimensione pari al numero totale degli oggetti (caso
#      peggiore) e minima dimensione pari a 0 (caso migliore).

# Commenti
# (A): Si inizializza la lista contenente gli indici degli oggetti selezionati 
#      dalla soluzione contenuta e memorizzata nella tabella di memoizzazione.
#      Non conoscendo a priori il numero degli oggetti, conviene utilizzare una
#      lista come struttura dati in modo da risparmiare la memoria che dovrebbe
#      essere allocata per un vettore - ovvero n = numero totale degli oggetti
# (B): Dalle dimensioni della tabella si ricostruisce il numero totale degli
#      oggetti n e il valore del peso massimo accettabile c per lo zaino.
#      Essi si ricavano sottraendo un'unita' a entrambe le corrispondenti
#      dimensioni della tabella in quanto esse includono il valore di partenza
#      nullo - i = 0 e c = 0.
# (C): Si scorrono le righe della tabella dall'ultima (i = n) alla prima
#      (i = 1), confrontando ogni riga con quella immediatamente sopra.
#      Se T[i][c] > T[i-1][c], l'oggetto i viene scelto nella soluzione: se ne
#      aggiunge l'indice alla lista e se ne scala il peso dalla
#      capacita' c dello zaino.
#      Se invece i due valori sono uguali, l'oggetto non e' stato scelto e si
#      sale direttamente alla riga sopra.
#      IMPORTANTE!: la riga i della tabella considera i primi i oggetti, con i 
#      da n a 1 (range(n,0,-1) esclude lo 0), mentre weights ha n elementi con 
#      indici da 0 a n-1: l'oggetto i della tabella e' quindi weights[i-1]. 
#      Per questo si usano weights[i-1] e l'indice i-1 (valori da n-1 a 0), 
#      mentre alla tabella si accede con i e i-1 (righe da 0 a n). 
#      Con weights[i], per i = n, si avrebbe index out of range.
# (D): Si inverte la lista degli indici in quanto essi sono ordinati dall'
#      ultimo al primo.
# (E): Si restituisce la lista degli indici degli oggetti inseriti nello zaino
#      sulla base della soluzione memorizzata all'interno della tabella di 
#      memoizzazione.


# ALGORITMO RICORSIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nC)
# ----------------------------------------------------------------------------
''' 
L'algoritmo ricorsivo di Programmazione Dinamica (con Memoizzazione) segue
lo stesso sviluppo dell'algoritmo ricorsivo classico ma utilizza una struttura
dati di supporto (una tabella/matrice nel caso del Problema dello Zaino) in cui 
salvare via via le soluzioni parziali calcolate. 
Ogni volta che una nuova chiamata ricorsiva deve essere lanciata, il programma 
controlla se la sua soluzione e' gia' stata calcolata e, se si, non la lancia 
ritornando direttamente il risultato gia'memorizzato. 
Questo stratagemma consente di ridurre la complessita' temporale dell'algoritmo 
in maniera spaventosa.
'''
   
# Funzione Ricorsiva DP ------------------------------------------------------

def __knapsack_Recursion_DP(T,k,weights,values,c):                # R(k)
    if T[k][c] == -1:                                             # Θ(1)  (E)
        if k == 0: T[k][c]=0                                      # Θ(1)
        else:                                                     # Θ(1)  (F)
            max = __knapsack_Recursion_DP(T,k-1,weights,values,c) # R(k-1) 
            if weights[k-1]<=c:                                   # Θ(1)
                m = values[k-1]+ __knapsack_Recursion_DP(T,k-1,
                    weights, values, c-weights[k-1])              # R(k-1)
                if m > max: max = m                               # Θ(1)
            T[k][c]=max                                           # Θ(1)  (G)
    return T[k][c]                                                # Θ(1)  (H)

def knapsack_Recursion_DP(objs,C):                                # T(n)  (A)
    n = len(objs)                                                 # Θ(1)  (B) 
    weights =[obj.weight for obj in objs]                         # Θ(n)
    values =[obj.value for obj in objs]                           # Θ(n)
    T = [[-1] * (C+1) for _ in range(n+1)]                        # Θ(nC) (C)
    best = __knapsack_Recursion_DP(T,n,weights,values,C)          # R(n)  (D)
    return best, knapsack_RebuildSolution_DP(weights,T)           # Θ(n)
    

# Complessita' Temporale: T(n) = Θ(1)+Θ(nC)+O(nC)+Θ(n) = Θ(nC)
#                         R(k) = R(k-1)   + Θ(1)  = Θ(nC) se weights[k]>c  (*)
#                         R(k) = 2*R(k-1) + Θ(1)  = Θ(nC) se weights[k]<=c (**)
# Complessita' Spaziale:  S(n) = Θ(n) + Θ(nC) (***)
# (*):  Caso i cui tutti gli oggetti hanno peso weights[k]>c. Quindi nessun
#       oggetto viene inserito e viene eseguito solo uno dei due rami della 
#       ricorsione.
# (**): Caso in cui tutti gli oggetti vengono inseriti in quanto weights[k]<=c 
#       per ciascun oggetto. 
#       Vengono eseguiti sempre entrambi i due rami della ricorsione.
# (***):Spazio per la pila delle chiamate ricorsive Θ(n) + Spazio per la
#       tabella di memoizzazione Θ(nC)
        
# Commenti
# (A): Si crea una funzione di facciata che chiama la funzione ricorsiva 
#      vera e propria dopo aver calcolato il numero di oggetti contenuti nel
#      vettore objs ed aver inizializzato la tabella/matrice di memoizzazione
#      di dimensione T(n)=nC.
#      n, weights, values, T e C(capacita' dello zaino) vengono passati in 
#      input alla funzione ricorsiva interna/privata.
# (B): Calcolo del numero di oggetti contenuti in objs (Θ(n) in teoria,
#      Θ(1) in python) e costruzione vettori contenenti i loro pesi e valori
#      corrispondenti.
# (C): Inizializzazione della tabella/matrice di memoizzazione con costo Θ(nC).
#      Il numero di righe e colonne della tabella e' rispettivamente n+1 e C+1
#      in quanto entrambe includono lo 0 come valore di partenza.
# (D): Nelle dispense del corso l'unico output della funzione e' il massimo
#      valore raggiunto. Nei testi di riferimento la procedura che riempie la 
#      tabella la restituisce e una procedura separata ricostruisce la 
#      soluzione, senza esporla all'utente.
#      Qui facciamo lo stesso: la funzione pubblica restituisce valore e
#      ricostruzione, ricavata dalla tabella di memoizzazione, con costo Θ(n)
#      contro il Θ(nC) della tabella.
# (E): CASO BASE: Se il risultato per k,c non e' ancora stato calcolato (ovvero
#      la tabella ha valore -1 nella cella T[k,d]) e non ce' nessun oggetto da
#      aggiungere, il valore aggiunto e' 0 e salviamo il valore in T[k,d].
# (F): PASSI RICORSIVI: Se il risultato k,c non e' ancora stato calcolato e
#      k!=0, procediamo con i passi ricorsivi.
#      Il problema viene sempre diviso ricorsivamente in due rami. 
#      Uno in cui si esclude l'oggetto corrente e uno in cui lo si include.
#      Questo e' il primo caso e chiamiamo ricorsivamente la funzione sui
#      restanti k-1 senza ovviamente ridurre la capacita' dello zaino.
#      Se e solo se il peso dell'oggetto corrente e'
#      minore della capacita' residua dello zaino (ovvero e' possibile
#      inserirlo) procediamo con il secondo ramo della ricorsione nel quale
#      andiamo ad aggiornare il valore contenuto nello zaino come somma del
#      valore dell'oggetto values[k-1] + il max valore cumulato dai restanti
#      k-1 oggetti all'interno della capacita' residua c-weights[k-1].
#      Quest'ultimo si calcola con la seconda chiamata ricorsiva.
#      Se il massimo valore ottenuto seguendo questo 2o ramo ricorsivo e'
#      maggiore di quello ottenuto seguendo il 1o ramo ricorsivo, si aggiorna
#      il valore del parametro max.
#      IMPORTANTE! Il motivo per cui scriviamo values[k-1] invece di values[k] 
#      e' dovuto al fatto che il parametro n che passiamo in input alla 
#      funzione e' il numero di oggetti (es. 100). Dato che il vettore values
#      parte con indice 0, l'indice del suo n-esimo oggetto e' values[n-1] non 
#      values[n]. Analogamente, il peso aggiunto dal k-esimo oggetto e' 
#      weights[k-1], non weights[k] !!
# (G): Si salva il valore massimo contenuto nello zaino dentro nella tabella
#      di memoizzazione cosi' da poterlo recuperare.
# (H): La funzione restituisce il valore del massimo valore nello zaino
#      immagazzinato in T[k,c]


# ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nC)
# ----------------------------------------------------------------------------
''' 
L'algoritmo iterativo di Programmazione Dinamica (con Memoizzazione), al
contrario dell'algoritmo ricorsivo, risolve il problema dal basso verso l'alto
- ovvero risolve prima i sotto-problemi piu' piccoli e poi i piu' grandi.
I sottoproblemi vengono risolti sfruttando direttamente i valori gia' calcolati
e immagazzinati nella tabella/matrice di memoizzazione.
Dato che ogni valore di T[i,c] e' calcolato in funzione di T[i-1,c], values[i] 
e T[i-1,c-weights[i]], basta scorrere iterativamente le varie caselle del 
vettore values e della tabella T per calcolare i valori successivi T[i,c] e, 
quindi, la soluzione finale.
'''
        
# Funzione Iterativa DP Bottom-Up ---------------------------------------------

def knapsack_Iteration_DP(objs,C):                              # T(n,C)
    n = len(objs)                                               # Θ(1)   (A)
    weights =[obj.weight for obj in objs]                       # Θ(n)
    values =[obj.value for obj in objs]                         # Θ(n)    
    T = [[0] * (C+1) for _ in range(n+1)]                       # Θ(nC)  (B)
    for c in range(0,C+1):                                      # (C+1)*Θ(1)(C)
        T[0][c]=0                                               # Θ(1)
    for i in range(1,n+1):                                      # n*Θ(1) (D)
        for c in range(0,C+1):                                  # (C+1)*Θ(1)
            T[i][c]=T[i-1][c]                                   # Θ(1)
            if weights[i-1]<=c and \
                T[i][c]<values[i-1]+T[i-1][c-weights[i-1]]:     # Θ(1)
                    T[i][c]=values[i-1]+T[i-1][c-weights[i-1]]  # Θ(1)
    return T[n][C], knapsack_RebuildSolution_DP(weights,T)      # Θ(n)   (E)
    
 
# Complessita' Temporale: T(n,C) = Θ(1)+Θ(nC)+Θ(C)+Θ(nC)+Θ(n) = Θ(nC)
#                         CASO MIGLIORE/PEGGIORE (i cicli non dipendono dai
#                         valori dei pesi e dei valori degli oggetti)
# Complessita' Spaziale:  S(n,C) = Θ(nC) (*)
# (*): Si necessita solo dello spazio per la tabella di memoizzazione, che ha
#      (n+1)(C+1) celle. Se serve solo il valore e non la soluzione, bastano
#      due righe della tabella: S(n,C) = Θ(C).

# Commenti
# (A): Si calcola il numero n degli oggetti contenuti in objs (Θ(1) in python)
#      e si costruiscono i vettori weights e values contenenti i loro pesi e
#      valori corrispondenti.
# (B): Si crea la tabella/matrice di memoizzazione T di dimensioni
#      (n+1)x(C+1): le righe i = 0...n corrispondono ai primi i oggetti e le
#      colonne c = 0...C alla capacita' dello zaino. Inizialmente e' tutta a 0.
# (C): Si riempie la riga 0 della tabella con zeri: rappresenta il caso base,
#      ovvero numero di oggetti = 0 e quindi valore aggiunto = 0 per ogni c.
# (D): Si scorre la tabella riga per riga (i = 1...n) e colonna per colonna
#      (c = 0...C). In ogni cella T[i,c] si pone prima T[i-1,c] (oggetto i non
#      e' scelto); poi, se l'oggetto i entra nello zaino (weights[i-1] <= c) e 
#      scegliendolo si migliora il valore, cioe' values[i-1]+T[i-1,c-weights[i]] 
#      > T[i,c], si aggiorna la cella con values[i] + T[i-1,c-weights[i-1]] 
#      (l'oggetto i e' scelto).
#      IMPORTANTE!: nel codice si scrive [i-1], perché le liste partono da 0 !
# (E): Nelle dispense del corso l'unico output della funzione e' il massimo 
#      valore aggiunto dagli n oggetti nello zaino di capacita' C e tale valore
#      coincide con T[n][C].
#      In questa istanza, ritorniamo in aggiunta anche la ricostruzione della
#      soluzione facendo uso di knapsack_RebuildSolution_DP chiamandola
#      internamente alla funzione di facciata.
#      Nei testi di riferimento, infatti, la procedura che riempie la 
#      tabella la restituisce e una procedura separata ricostruisce la 
#      soluzione, senza esporla all'utente.
#      Qui facciamo lo stesso: la funzione pubblica restituisce valore e
#      ricostruzione, ricavata dalla tabella di memoizzazione, con costo Θ(n)
#      contro il Θ(nC) della tabella.


# RAPPRESENTAZIONE TRAMITE GRAFI in Θ(nC)
# ----------------------------------------------------------------------------
''' 
Il problema dello zaino puo' essere ricondotto a un problema su grafi: in
particolare un problema di ricerca del cammino massimo su un DAG (Directed 
Acyclic Graph).
La ricerca del cammino massimo su un grafo e' un problema difficile in generale
e che richiede l'utilizzo di un algoritmo di approssimazione.
Quando, pero', il grafo e' un DAG, tale problema puo' essere risolto in forma
esatta proprio tramite la programmazione dinamica.
Tale metodo prevede i seguenti passi risolutivi:
    1) Costruzione del grafo DAG che rappresenta il problema
        - Ogni nodo corrisponde alla configurazione (i,c) dove i e' l'indice di
          uno degli n oggetti e c e' il peso inserito all'interno dello zaino.
          Ogni possibile combinazione di i e c deve essere rappresentata da 1
          nodo. Gli archi che connettono i nodi rappresentano il cambiamento di
          stato che si ottiene nell'aggiungere allo zaino l'oggetto di indice
          i+1 dove (i,c)->(i+1,c+pi) rappresentano i due nodi alle estremita'
          dell'arco. L'arco ha peso vi+1 che e' il valore dell'oggetto i+1.
          Infine si aggiunge nel grafo un nodo pozzo z che rappresenta la fine
          del cammino e in cui si connettono tutti i nodi (n,c) con un arco di
          peso = 0. Infatti, se tutti gli n oggetti sono inseriti nello zaino,
          non e' piu' possibile accrescere il valore contenuto in esso.
    2) Ricerca del Cammino di Peso Massimo nel grafo DAG
        - I nodi facenti parte del cammino di peso massimo rappresentano tutti
          i cambi di stato dello zaino in termini di oggetti aggiunti e
          modifica sequenziale del peso contenuto in esso e che consentono di
          ottenere la massima somma di valori dati dai pesi degli archi.
'''

# Classi di utilita' ----------------------------------------------------------

class GraphNode:
    
    def __init__(self, i, c, w):
        self.i = i
        self.c = c
        self.w = w

    # Definizione criterio di ordinamento per strutture dati ordinabili
    # Metodi equivalenti a compareTo(...)
    # Si ordina per dimensione crescente e, a parita' di dimensione, per nome
    def __lt__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        if self.i < other.i:
            return True
        elif self.i == other.i and self.c < other.c:
            return True
        else:
            return False
        
    def __le__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        if self.i < other.i:
            return True
        elif self.i == other.i and self.c <= other.c:
            return True
        else:
            return False

    def __gt__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        if self.i > other.i:
            return True
        elif self.i == other.i and self.c > other.c:
            return True
        else:
            return False
        
    def __ge__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        if self.i > other.i:
            return True
        elif self.i == other.i and self.c >= other.c:
            return True
        else:
            return False

    # Definizione criterio di uguaglianza per ricerca in strutture dati
    # Metodo equivalente a equals(...)
    def __eq__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        return self.i == other.i and self.c == other.c

    # Necessario per usare GraphNode in set e come chiavi di dizionari: 
    # va definito insieme a __eq__ e coerente con esso
    def __hash__(self):
        return hash((self.i, self.c))

    # Conversione istanza di classe in stringa
    # Metodo equivalente a ToString()
    def __str__(self):
        return f"({self.i}, {self.c})_w={self.w}"

        
# Costruzione Lista di Adiacenza del Grafo DAG --------------------------------

def buildDAGAdjList(objs, C):                            # T(n,m)          (A)
    n = len(objs)                                        # Θ(n)            (B)
    w = [obj.weight for obj in objs]                     # Θ(n)
    v = [obj.value for obj in objs]                      # Θ(n)
    adjList = {}                                         # Θ(1)            (C)
    z = GraphNode(math.inf, math.inf, 0)                 # Θ(1)            (D)
    for i in range(0,n+1):                               # (n+1)*Θ(1)+Θ(1) (E)
        for c in range(0,C+1):                           # (C+1)*Θ(1)+Θ(1)
            i_c = GraphNode(i,c,0)                       # Θ(1)
            if i<n:                                      # Θ(1)            (F)
                i_c1 = GraphNode(i+1,c,0)                # Θ(1)
                adjList[i_c]=[(i_c1,0)]                  # Θ(1)
                if c+w[i]<=C:                            # Θ(1)
                    i_c2 = GraphNode(i+1, c+w[i],0)      # Θ(1)
                    adjList[i_c].append((i_c2,v[i]))     # Θ(1)
            else:                                        # Θ(1)
                adjList[i_c]=[(z,0)]                     # Θ(1)
    adjList[z] = []                                      # Θ(1)            (G)
    return adjList                                       # Θ(1)            (H)

# Complessita' Temporale: T(n,m) = Θ(nC) - CASO PEGGIORE/MIGLIORE
# Complessita' Spaziale:  S(n,C) = Θ(nC) - CASO PEGGIORE/MIGLIORE

# Commenti
# (A): Funzione per la creazione della lista di adiacenza che rappresenta il
#      Grafo Diretto Aciclico (DAG) usato per modellare il Problema dello Zaino
# (B): Si calcola il numero degli oggetti disponibili. In teoria il costo di 
#      tale operazione e' Θ(n), ma in Python e' Θ(1).
#      Si costruiscono inoltre i vettori dei pesi e dei valori degli oggetti
#      estraendoli da essi.
# (C): Si inizializza la lista di adiacenza con una struttura dati di tipo
#      Hash Table (Dizionario).
# (D): Si crea il Nodo Pozzo Z fondamentale per la costruzione del grafo che
#      usiamo per modellare il problema dello zaino.
# (E): Dato che ogni nodo modella lo stato <i,c>, usiamo un doppio loop su i e
#      c per creare tutti i possibili nodi <i,c> che faranno parte del grafo.
# (F): Se i=n, vuol dire che non ci sono piu' oggetti da poter aggiungere allo
#      zaino e quindi lo stato successivo del sistema non puo' altro che essere
#      il termine del cammino rappresentato, appunto, dal nodo pozzo Z.
#      Se, invece, i<n, vuol dire che ci sono ancora oggetti da poter inserire
#      e in qualsiasi stato ci troviamo, abbiamo due opzioni: scartare 
#      l'iesimo oggetto (quindi spostarci nello stato <i+1,c>) oppure inserire
#      l'iesimo oggetto e spostarci nello stato <i+1,c+pi>.
# (G): Dato che il nodo Pozzo Z non ha archi uscenti, esso non verrebbe
#      aggiunto dal doppio-for-loop come chiave della lista di adiacenza in 
#      quanto corrisponde a una lista di vicini vuoti.
#      Da letteratura di scienza degli algoritmi, la lista di adiacenza di un
#      grafo deve, pero', contenere tutti i nodi come chiavi....anche quelli
#      che non hanno archi uscenti e solo archi entranti. Questo ci aiutera'
#      anche nella costruzione della lista di adiacenza inversa.
# (H): Completata la costruzione della lista di adiacenza, la si restituisce
#      come output finale dell'algoritmo.


# Inversione Lista di Adiacenza del Grafo DAG ---------------------------------

def reverseDAGAdjList(adjList):                           # T(n,C)         (A)
    adjListT = {key: [] for key in adjList}               # Θ(n)           (B)
    for key in adjList:                                   # n*Θ(1)+Θ(1)    (C)
        for value in adjList[key]:                        # k*Θ(1)+Θ(1)
            adjListT[value[0]].append((key,value[1]))     # Θ(1)
    return adjListT                                       # Θ(1)           (D)

# Complessita' Temporale: T(n,m) = Θ(n+m) = Θ(nC) - CASO PEGGIORE/MIGLIORE
# Complessita' Spaziale:  S(n,C) = Θ(n+m) = Θ(nC) - CASO PEGGIORE/MIGLIORE            

# Commenti
# (A): Funzione per l'inversione della lista di adiacenza che rappresenta il
#      grafo DAG. Mentre nella lista di adiacenza, ciascun nodo e' associato
#      alla lista di nodi che ricevono archi diretti da esso...nella lista di
#      adiacenza inversa, ciascun nodo e' associato alla lista di nodi da cui
#      riceve un arco diretto in ingresso.
# (B): Si inizializza la lista di adiacenza inversa come una struttura dati di
#      tipo Hash Table (Dizionario) con una chiave per ciascun nodo/chiave
#      della lista di adiacenza e lista vuota associata a ciascuna.
# (C): Per ciascuna chiave (nodo) della lista di adiacenza, si estrae ciascuno
#      dei nodi vicini contenuti nella sotto-lista corrispondente e, nella
#      lista di adiacenza inversa, si aggiunge alla lista associata a tale
#      nodo il nodo chiave della lista di adiacenza originaria, insieme al
#      valore dell'arco, cosi' da invertire la struttura di essa.
#      Non serve creare la chiave: esiste gia' (vedi (B)).
# (D): Si restituisce la lista di adiacenza inversa come output dell'algoritmo.


# Cammino Massimo su Grafo DAG ------------------------------------------------
                     
def knapsack_Graph_DAG(objects, C):                       # T(n,C)         (A)
    adjList = buildDAGAdjList(objects, C)                 # Θ(nC)          (B)
    adjListT = reverseDAGAdjList(adjList)                 # Θ(nC)          (C)
    P = {key:None for key in adjListT}                    # Θ(n)           (D)
    T = {key:(-1)*math.inf for key in adjListT}           # Θ(n)           (E)
    root = GraphNode(0,0,0)                               # Θ(1)           (F)
    T[root]=0                                             # Θ(1)
    P[root]=root                                          # Θ(1)
    for node in adjListT:                                 # nΘ(1)+Θ(1)     (G)
        for (neighbour,value) in adjListT[node]:          # k*Θ(1)+Θ(1)    (H)
            if T[neighbour] + value > T[node]:            # Θ(1)
                T[node] = T[neighbour] + value            # Θ(1)
                P[node] = neighbour                       # Θ(1)
    return T, P                                           # Θ(1)           (I)

# Complessita' Temporale: T(n,C) = Θ(nC)+Θ(n+m)=Θ(nC) - CASO PEGGIORE/MIGLIORE
# Complessita' Spaziale:  S(n,C) = Θ(nC)+Θ(n) = Θ(nC) - CASO PEGGIORE/MIGLIORE      

# Commenti
# (A): Funzione per la soluzione del Problema dello Zaino tramite utilizzo
#      della Programmazione Dinamica su Grafi.
#      Ovvero l'Algoritmo risolve il problema tramite programmazione dinamica
#      la ricerca del cammino massimo sul Grafo Diretto Aciclico che e' usato
#      per rappresentare il problema computazionale.
# (B): Crea la lista di adiacenza del DAG che modellizza il problema.
# (C): Inverti la lista di adiacenza del DAG per consentire l'utilizzo dell'
#      algoritmo di programmazione dinamica.
# (D): Inizializza il vettore dei padri (rappresentato tramite Hash Table) che
#      serve per immagazzinare il cammino massimo trovato sul grafo.
# (E): Inizializza il vettore di memoizzazione utilizzato per eseguire l'
#      algoritmo di programmazione dinamica (anch'esso rappresentato tramite
#      Hash Table).
# (F): Si inseriscono in T e P il valore e il nodo corrispondenti alla radice
#      del grafo. Dato che sappiamo la radice del grafo essere GraphNode(0,0,0)
#      la instanziamo direttamente senza recuperararla dalle liste di adiacenza
# (G): Si scorre tutta la lista di adiacenza inversa costruendo T e P passo
#      passo.
# (H): Per ciascun nodo si scorrono i suoi predecessori (neighbour, value),
#      dove value e' il valore dell'arco da neighbour al nodo corrente. Se
#      il valore che si ottiene arrivando al nodo da neighbour, ovvero
#      T[neighbour] + value, e' maggiore del valore registrato al momento in
#      T[node], lo si aggiorna...come si aggiorna il vettore dei padri.
#      Questo in sostanza consente di selezionare lungo il cammino solo i
#      nodi che massimizzano il valore totale del cammino stesso.
#      La radice (node = root) viene visitata ma il for loop non viene mai
#      eseguito, perche' nella lista inversa la lista dei suoi predecessori
#      e' vuota (nessun arco entra in essa): T[root] = 0 e P[root] = root
#      impostati prima del ciclo restano quindi invariati.
# (I): Restituisci il vettore di memoizzazione contenente la somma dei valori
#      e il vettore dei padri contenente il cammino massimo trovato.
    
# Ricostruzione Soluzione da Vettore dei Padri e Vettore di Memoizzazione -----

def knapsack_RebuildSolution_Graph(T, P):              # T(n)       (A)
    solution = []                                      # Θ(1)       (B) 
    node = P[GraphNode(math.inf, math.inf, 0)]         # Θ(1)
    Tmax =  T[GraphNode(math.inf, math.inf, 0)]        # Θ(1)
    while P[node] != node:                             # O(n)       (C)
        parent = P[node]                               # Θ(1)
        if T[node] > T[parent]:                        # Θ(1)
            solution.append(node.i-1)                  # Θ(1)
        node = parent                                  # Θ(1)
    solution.reverse()                                 # O(n)       (D)
    return Tmax, solution                              # Θ(1)       (E)

# Complessita' Temporale: T(n,C) = Ω(1), O(n) - CASO PEGGIORE/MIGLIORE
# Complessita' Spaziale:  S(n,C) = Ω(1), O(n) - CASO PEGGIORE/MIGLIORE     

# Commenti
# (A): Funzione che prende in input i vettori (hash tables) di memoizzazione
#      e dei padri e restituisce la lista contenente la sequenza dei nodi
#      appartenenti al cammino massimo trovato nel DAG.
# (B): Si inizializza la lista contenente i nodi della soluzione e si estrae
#      il nodo padre del nodo Pozzo Z dal vettore dei padri. Si salva poi il
#      valore totale del cammino massimo in Tmax
# (C): Si risale il nodo dei padri fino ad arrivare alla radice (ovvero il
#      nodo avente padre = a se' medesimo). Se il valore associato al nodo
#      e' maggiore di quello associato a suo padre, cio' significa che l'oggetto
#      contenuto nel nodo e' stato aggiunto allo zaino nel cammino di valore
#      massimo e quindi fa parte della soluzione.
# (D): Si inverte la lista delle soluzioni in modo che sia ordinata dal primo
#      all'ultimo oggetto effettivamente inseriti nello zaino.
# (E): Come output dell'algoritmo, si restituisce la lista contenente gli
#      oggetti selezionati e il valore del cammino massimo.
    
    

" ESEMPI ********************************************************************"
 
"""
ESEMPIO 01
Si consideri una lista di 30 oggetti, ciascuno caratterizzato da un nome, un
valore in sterline (£) e un peso in kg. Dobbiamo scegliere quali mettere in uno
zaino che regge al massimo C = 15 kg.
Si determini la selezione di oggetti ottima che consenta di massimizzare il
valore totale contenuto nello zaino utilizzando gli algoritmi visti (vedi
sotto) e confrontando i tempi di esecuzione.
    - ALGORITMO RICORSIVO STANDARD in Ω(n), O(2^n)
    - ALGORITMO RICORSIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nC)
    - ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nC)
    - RICOSTRUZIONE della SOLUZIONE in Θ(n)
    - RAPPRESENTAZIONE tramite GRAFI con RICERCA CAMMINO MAX su DAG in Θ(nC) 
 

La lista ha una sola selezione ottima, di 12 oggetti su 30, che riempie
lo zaino esattamente (15 kg) e vale 2265 £. 

Performance della Ricorsione Standard
La ricorsione standard e' esponenziale: su tutti i 30 oggetti fa 129.246.971 
chiamate (circa 8 s). 
Si limita quindi il numero massimo di oggetti per la ricorsione standard
a limObjNum = 30.

Performance della Programmazione Dinamica
Con C = 15 kg la tabella ha solo 31x16 = 496 celle e i tempi
sono trascurabili (frazioni di millisecondo). La ricorsiva (dall'alto) calcola
solo le celle raggiunte (392 su 496, circa il 79%), l'iterativa (dal basso) le
calcola tutte. La differenza conta solo con C molto grandi.
"""
 
# Lettura degli Oggetti da file di testo esterno
objs = loadObjectsFromFile("knapsack_objects.txt")
capacityKg = 15
limObjNum = 24
# Algortimo Ricorsivo Standard[Ω(n), O(2^n))]
t00i = time.perf_counter()
fp00 = knapsack_Recursion_01(objs[:limObjNum], capacityKg)
deltat00 = time.perf_counter() - t00i
bestValue00 = fp00
# Algoritmo Ricorsivo di Programmazione Dinamica con Memoizzazione [Θ(nC)]
# con Ricostruzione della Soluzione Inclusa
t01i = time.perf_counter()
fp01 = knapsack_Recursion_DP(objs, capacityKg)
deltat01 = time.perf_counter() - t01i
bestValue01 = fp01[0]
bestObjs01 = [objs[i] for i in fp01[1]]
# Algoritmo Iterativo di Programmazione Dinamica con Memoizzazione [Θ(nC)]
# con Ricostruzione della Soluzione Inclusa
t02i = time.perf_counter()
fp02 = knapsack_Iteration_DP(objs, capacityKg)
deltat02 = time.perf_counter() - t02i
bestValue02 = fp02[0]
bestObjs02 = [objs[i] for i in fp02[1]]
# Algoritmo di Ricerca del Cammino Massimo su Grafo DAG [Θ(nC)]
t03i = time.perf_counter()
tp = knapsack_Graph_DAG(objs, capacityKg)
fp03 = knapsack_RebuildSolution_Graph(tp[0], tp[1])
deltat03 = time.perf_counter() - t03i
bestValue03 = fp03[0]
bestObjs03 = [objs[i] for i in fp03[1]]
 
 
print(
"\n---------------------------------------------------------------------\n"
"Programmazione Dinamica - Problema dello Zaino:\n"
"Esempio - Selezione ottima di oggetti per il massimo valore nello zaino\n"
"------------------------------------------------\n"
"-> Algortimo Ricorsivo Standard[Ω(n), O(2^n))]\n"
" - Numero Oggetti: " + str(limObjNum) + "\n"
" - Capacita' Zaino [kg]: " + str(capacityKg) + "\n"
" - Valore Massimo [£]: " + str(bestValue00) + "\n" +
" - Tempo di Esecuzione: " + str(round(deltat00,4)) + " s\n"
"------------------------------------------------\n"
"-> Algoritmo Ricorsivo di Programmazione Dinamica [Θ(nC)]\n"
" - Numero Oggetti: " + str(len(objs)) + "\n"
" - Capacita' Zaino [kg]: " + str(capacityKg) + "\n"
" - Valore Massimo [£]: " + str(bestValue01) + "\n" +
" - Peso Totale [kg]: " + str(sum(o.weight for o in bestObjs01)) + "\n" +
" - Oggetti Selezionati (" + str(len(bestObjs01)) + "):\n   "+
                            "\n   ".join(str(o) for o in bestObjs01)+"\n"+
" - Tempo di Esecuzione: " + str(round(deltat01,4)) + " s\n"
"------------------------------------------------\n"
"-> Algoritmo Iterativo di Programmazione Dinamica [Θ(nC)]\n"
" - Numero Oggetti: " + str(len(objs)) + "\n"
" - Capacita' Zaino [kg]: " + str(capacityKg) + "\n"
" - Valore Massimo [£]: " + str(bestValue02) + "\n" +
" - Peso Totale [kg]: " + str(sum(o.weight for o in bestObjs02)) + "\n" +
" - Oggetti Selezionati (" + str(len(bestObjs02)) + "):\n   "+
                            "\n   ".join(str(o) for o in bestObjs02)+"\n"+
" - Tempo di Esecuzione: " + str(round(deltat02,4)) + " s\n"
"------------------------------------------------\n"
"-> Algoritmo di Ricerca del Cammino Massimo su Grafo DAG [Θ(nC)]\n"
" - Numero Oggetti: " + str(len(objs)) + "\n"
" - Capacita' Zaino [kg]: " + str(capacityKg) + "\n"
" - Valore Massimo [£]: " + str(bestValue03) + "\n" +
" - Peso Totale [kg]: " + str(sum(o.weight for o in bestObjs03)) + "\n" +
" - Oggetti Selezionati (" + str(len(bestObjs03)) + "):\n   "+
                            "\n   ".join(str(o) for o in bestObjs03)+"\n"+
" - Tempo di Esecuzione: " + str(round(deltat03,4)) + " s\n"
"------------------------------------------------\n"
)
