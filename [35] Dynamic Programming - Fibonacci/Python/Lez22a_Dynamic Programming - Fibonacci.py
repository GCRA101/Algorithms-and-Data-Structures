# -*- coding: utf-8 -*-
"""
LEZIONE 22a - PROGRAMMAZIONE DINAMICA - MEMOIZZAZIONE con FIBONACCI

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

Memoizzazione con Fibonacci ---------------------------------------------------
-- Origini -------------------------------
La sequenza dei numeri di Fibonacci (f0 = f1 = 1 e f_i = f_(i-1) + f_(i-2) per
ogni i >= 2, cioe' 1, 1, 2, 3, 5, 8, 13, 21, ...) compare nel "Liber Abaci"
(1202) di Leonardo Pisano, detto Fibonacci, con il problema della
riproduzione dei conigli. Nota: il corso usa la convenzione f0 = f1 = 1; la
convenzione piu' diffusa ha f0 = 0 e f1 = 1.
La Memoizzazione prende il nome dal latino "memorandum" ('da ricordare'):
il termine e' attribuito a Donald Michie (1968), che introdusse le "funzioni
memo", funzioni che ricordano i risultati gia' calcolati. L'idea di salvare
in una tabella le soluzioni dei sotto-problemi e' invece alla base della
Programmazione Dinamica di Bellman (anni '50), che riempie la tabella dal
basso.
-- Algoritmo Ricorsivo Standard ----------
E' il primo algoritmo che viene in mente: sfrutta la definizione stessa di
numero di Fibonacci con la tecnica del Divide Et Impera:
    FIB(n) = 1                       se n <= 1
    FIB(n) = FIB(n-1) + FIB(n-2)     altrimenti
Il difetto e' che FIB viene chiamato piu' volte sullo stesso input: ad
esempio FIB(5) richiama FIB(3) due volte, FIB(2) tre volte e FIB(1) cinque
volte (15 chiamate in tutto, di cui solo 6 su input distinti).
Il tempo di calcolo segue la ricorrenza:
    T(n) = T(n-1) + T(n-2) + O(1) >= 2T(n-2) + O(1)  =>  T(n) = Ω(2^(n/2))
Piu' precisamente le chiamate sono 2*f_n - 1 = Θ(phi^n), con phi ~ 1,618:
2.692.537 per n = 30 e oltre 40 miliardi per n = 50.
-- Algoritmo con Memoizzazione -----------
Si salva in un vettore F[0...n] (inizializzato a 0) ogni FIB(i) la prima volta
che lo si calcola, e prima di ogni chiamata ricorsiva si controlla F[n]: se il
valore e' gia' presente lo si legge, senza ricorrere. Si risparmia tempo di
calcolo al costo di un piccolo aumento di occupazione di memoria.
Ogni F[i], con 2 <= i <= n, viene calcolato una sola volta (n-1 celle) e le
invocazioni totali sono 2n-1: il tempo e' O(n) e lo spazio O(n) (vettore F
piu' pila delle chiamate ricorsive).
-- Algoritmo Iterativo -------------------
Eliminando la ricorsione si riempie il vettore F da sinistra a destra,
calcolando ogni F[i] a partire da F[i-1] e F[i-2]: il tempo e' O(n).
Poiche' servono sempre solo gli ultimi due valori, lo spazio si riduce da
O(n) a O(1).
Di seguito, vediamo la formulazione degli algoritmi per il calcolo dei numeri
di Fibonacci:
	• Algoritmo Ricorsivo Standard FIB in T(n)=Ω(2^(n/2)), S(n)=O(n)
	• Algoritmo Ricorsivo con Memoizzazione memFIB in T(n)=O(n), S(n)=O(n)
	• Algoritmo Iterativo iterFIB in T(n)=O(n), S(n)=O(n)
Nota: la memoizzazione procede dall'alto (si parte da FIB(n) e si calcolano
solo i sotto-problemi che servono); l'algoritmo iterativo procede dal basso (si
calcolano tutti i sotto-problemi, dal piu' piccolo al piu' grande).
"""


" ALGORITMI *****************************************************************"

# Librerie --------------------------------------------------------------------
import time


# =============== ALGORITMO con MEMOIZZAZIONE di FIBONACCI ====================


# ALGORITMO RICORSIVO STANDARD in Θ(2^(n/2))
# ----------------------------------------------------------------------------
'''
L'algoritmo ricorsivo classico basato sulla Tecnica del Divide Et Impera.
L'algoritmo risolve il problema ma in modo molto inefficiente in quanto esegue
tutti i sotto-problemi molteplici volte nonostante siano identici.
'''

def fibonacci_Recursion(n):                                  # T(n)
    if n<=1: return 1                                        # Θ(1)     (A)
    a = fibonacci_Recursion(n-1)                             # T(n-1)   (B)
    b = fibonacci_Recursion(n-2)                             # T(n-2)
    return a+b                                               # Θ(1)     (C)


# Costo Computazionale: T(n) = T(n-1) + T(n-2) + Θ(1)
#                       T(n) >= 2*T(n-2) + Θ(1)
#                       T(n) = Ω(2^(n/2))
        
# Commenti
# (A): CASO BASE: f(0)=f(1)=1
# (B): PASSI RICORSIVI: Si chiama la funzione ricorsivamente sui due valori
#      della sequenza di fibonacci che precedono il valore corrente.
# (C): Si restituisce la somma dei due valori.


# ALGORITMO RICORSIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(n)
# ----------------------------------------------------------------------------
''' 
L'algoritmo ricorsivo di Programmazione Dinamica (con Memoizzazione) segue
lo stesso sviluppo dell'algoritmo ricorsivo classico ma utilizza una struttura
dati di supporto (un vettore nel caso di Fibonacci) in cui salvare via via le
soluzioni parziali calcolate. Ogni volta che una nuova chiamata ricorsiva deve
essere lanciata, il programma controlla se la sua soluzione e' gia' stata
calcolata e, se si, non la lancia ritornando direttamente il risultato gia'
memorizzato. Questo stratagemma consente di ridurre la complessita' temporale
dell'algoritmo in maniera spaventosa.
'''
        
# Funzione Ricorsiva DP ------------------------------------------------------

def __fibonacci_Recursion_DP(n,F):                            # S(n)  
    if n<=1: return 1                                         # Θ(1)     (C)
    if F[n]==0:                                               # Θ(1)     (D)
        a = __fibonacci_Recursion_DP(n-1,F)                   # S(n-1)     
        b = __fibonacci_Recursion_DP(n-2,F)                   # S(n-2)    
        F[n] = a+b                                            # Θ(1)     
    return F[n]                                               # Θ(1)     (E)

def fibonacci_Recursion_DP(n):                                # T(n)
    F=[0]*(n+1)                                               # Θ(n)     (A)
    return __fibonacci_Recursion_DP(n,F)                      # S(n)     (B)
    
 
# Costo Computazionale: T(n) = Θ(n) + S(n) = 2*Θ(n) = Θ(n)
#                       S(n) = S(n-1) + S(n-2) + Θ(1) = Θ(n) (*)
#                       (*): Costo lineare grazie alla Memoizzazione

# Commenti
# (A): Si inizializza il vettore di memoizzazione con dimensione n e contenente
#      solo zeri.
# (B): Si effettua la prima chiamata ricorsiva alla sotto-funzione ricorsiva di
#      fibonacci. Necessario per poter usare il vettore di memoizzazione
#      attraverso l'intero processo ricorsivo.
# (C): CASO BASE: f(0)=f(1)=1
# (D): Se l'ennesimo numero di fibonacci F[n] non e' ancora stato calcolato,
#      lo si calcola come da prassi con le due chiamate ricorsive su n-1 e n-2
#      e salvando il risultato nel vettore.
# (E): Se, invece, l'ennesimo numero di fibonacci F[n] e' gia' stato calcolato
#      lo si restituisce direttamente in output.


# ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(n)
# ----------------------------------------------------------------------------
''' 
L'algoritmo iterativo di Programmazione Dinamica (con Memoizzazione), al
contrario dell'algoritmo ricorsivo, risolve il problema dal basso verso l'alto
- ovvero risolve prima i sotto-problemi piu' piccoli e poi i piu' grandi.
I sottoproblemi vengono risolti sfruttando direttamente i valori gia' calcolati
e immagazzinati nel vettore di memoizzazione.
Dato che ogni valore di fibonacci e' calcolato in funzione dei due precedenti,
basta trattenere solo questi in memoria con un vettore F di dimensione =2 che
viene di volta in volta aggiornato.
'''
        
# Funzione Iterativa DP Bottom-Up ---------------------------------------------

def fibonacci_Iteration_DP(n):                                # T(n)
    F=[0]*2                                                   # Θ(1)      (A)
    F[0]=1                                                    # Θ(1)      (B)
    F[1]=1                                                    # Θ(1)
    for i in range(2, n+1):                                   # Θ(n)+Θ(1) (C)
        temp = F[1]                                           # Θ(1)
        F[1] = F[1]+F[0]                                      # Θ(1)
        F[0] = temp                                           # Θ(1)
    return F[1]                                               # Θ(1)      (D)
    
 
# Costo Computazionale: T(n) = Θ(n) + Θ(1) = Θ(n)
#                       S(n) = Θ(1)

# Commenti
# (A): Si inizializza il vettore di memoizzazione con dimensione 2 e contenente
#      solo zeri.
# (B): Si inizializzano, nel vettore di memoizzazione, i primi due valori della 
#      sequenza di fibonacci f(0)=f(1)=1.
# (C): Si itera per ciascuno degli n valori della sequenza di fibonacci, si 
#      calcola il valore corrispondente sulla base dei due valori precedenti
#      immagazzinati nel vettore di lunghezza 2 e lo si aggiorna per
#      l'iterazione successiva.
# (D): Conclusa l'iterazione, si restituisce l'ultimo valore memorizzato.


" ESEMPI ********************************************************************"

"""
ESEMPIO 01
Si calcolino i numeri di fibonacci usando tutti e tre gli approcci visti:
algoritmo ricorsivo standard in Ω(2^(n/2)), algoritmo ricorsivo DP con
memoizzazione in Θ(n) e algoritmo iterativo DP con memoizzazione in Θ(n).
Si valuti e si confronti il tempo di esecuzione di ciascuno.
"""

# Lettura Valori da file di testo esterno ed Estrazione di un sotto-gruppo
n01, n02, n03 = 5, 20, 35
# Algoritmo Ricorsivo Standard [Ω(2^(n/2))]
t011i = time.perf_counter()
fib011 = fibonacci_Recursion(n01)
deltat011 = time.perf_counter() - t011i
# Algoritmo Ricorsivo DP con Memoizzazione [Θ(n)]
t012i = time.perf_counter()
fib012 = fibonacci_Recursion_DP(n01)
deltat012 = time.perf_counter() - t012i
# Algoritmo Iterativo DP (Bottom-Up) con Memoizzazione [Θ(n)]
t013i = time.perf_counter()
fib013 = fibonacci_Iteration_DP(n01)
deltat013 = time.perf_counter() - t013i

# Algoritmo Ricorsivo Standard [Ω(2^(n/2))]
t021i = time.perf_counter()
fib021 = fibonacci_Recursion(n02)
deltat021 = time.perf_counter() - t021i
# Algoritmo Ricorsivo DP con Memoizzazione [Θ(n)]
t022i = time.perf_counter()
fib022 = fibonacci_Recursion_DP(n02)
deltat022 = time.perf_counter() - t022i
# Algoritmo Iterativo DP (Bottom-Up) con Memoizzazione [Θ(n)]
t023i = time.perf_counter()
fib023 = fibonacci_Iteration_DP(n02)
deltat023 = time.perf_counter() - t023i

# Algoritmo Ricorsivo Standard [Ω(2^(n/2))]
t031i = time.perf_counter()
fib031 = fibonacci_Recursion(n03)
deltat031 = time.perf_counter() - t031i
# Algoritmo Ricorsivo DP con Memoizzazione [Θ(n)]
t032i = time.perf_counter()
fib032 = fibonacci_Recursion_DP(n03)
deltat032 = time.perf_counter() - t032i
# Algoritmo Iterativo DP (Bottom-Up) con Memoizzazione [Θ(n)]
t033i = time.perf_counter()
fib033 = fibonacci_Iteration_DP(n03)
deltat033 = time.perf_counter() - t033i

print(
    "\n---------------------------------------------------------------------\n"
    "Programmazione Dinamica - Numeri di Fibonacci:\n"
    "Ricorsione Standard vs Memoizzazione vs Iterativo\n"
    "------------------------------------------------\n"
    "n = " + str(n01) + "\n"
    "-> Algoritmo Ricorsivo Standard [Ω(2^(n/2))]:\n"
    " - FIB(n): " + str(fib011) + "\n"
    " - Tempo di Esecuzione: " + str(round(deltat011*1000,4)) + " ms\n"
    "-> Algoritmo Ricorsivo DP con Memoizzazione [Θ(n)]:\n"
    " - FIB(n): " + str(fib012) + "\n"
    " - Tempo di Esecuzione: " + str(round(deltat012*1000,4)) + " ms\n"
    "-> Algoritmo Iterativo DP (Bottom-Up) con Memoizzazione [Θ(n)]:\n"
    " - FIB(n): " + str(fib013) + "\n"
    " - Tempo di Esecuzione: " + str(round(deltat013*1000,4)) + " ms\n"
    "------------------------------------------------\n"
    "n = " + str(n02) + "\n"
    "-> Algoritmo Ricorsivo Standard [Ω(2^(n/2))]:\n"
    " - FIB(n): " + str(fib021) + "\n"
    " - Tempo di Esecuzione: " + str(round(deltat021*1000,4)) + " ms\n"
    "-> Algoritmo Ricorsivo DP con Memoizzazione [Θ(n)]:\n"
    " - FIB(n): " + str(fib022) + "\n"
    " - Tempo di Esecuzione: " + str(round(deltat022*1000,4)) + " ms\n"
    "-> Algoritmo Iterativo DP (Bottom-Up) con Memoizzazione [Θ(n)]:\n"
    " - FIB(n): " + str(fib023) + "\n"
    " - Tempo di Esecuzione: " + str(round(deltat023*1000,4)) + " ms\n"
    "------------------------------------------------\n"
    "n = " + str(n03) + "\n"
    "-> Algoritmo Ricorsivo Standard [Ω(2^(n/2))]:\n"
    " - FIB(n): " + str(fib031) + "\n"
    " - Tempo di Esecuzione: " + str(round(deltat031*1000,4)) + " ms\n"
    "-> Algoritmo Ricorsivo DP con Memoizzazione [Θ(n)]:\n"
    " - FIB(n): " + str(fib032) + "\n"
    " - Tempo di Esecuzione: " + str(round(deltat032*1000,4)) + " ms\n"
    "-> Algoritmo Iterativo DP (Bottom-Up) con Memoizzazione [Θ(n)]:\n"
    " - FIB(n): " + str(fib033) + "\n"
    " - Tempo di Esecuzione: " + str(round(deltat033*1000,4)) + " ms\n"
    "------------------------------------------------\n"
)


