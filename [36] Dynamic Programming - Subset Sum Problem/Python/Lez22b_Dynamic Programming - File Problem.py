# -*- coding: utf-8 -*-
"""
LEZIONE 22b - PROGRAMMAZIONE DINAMICA - MEMOIZZAZIONE con il PROBLEMA FILE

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

Memoizzazione con il problema FILE -------------------------------------------
-- Origini -------------------------------
Il problema FILE (dati n file di dimensioni s1, s2, ..., sn e un disco di
capacita' C, trovare un sottoinsieme dei file che possa essere memorizzato sul
disco e che massimizzi lo spazio usato) e' un caso particolare del problema
dello zaino (knapsack), in cui il valore di ogni oggetto coincide con il suo
peso (problema della somma di sottoinsieme, o subset sum).
Il problema dello zaino e' noto da oltre un secolo (Mathews, 1897, sulla
partizione di numeri). I primi algoritmi risalgono agli anni '50 (Dantzig e
Bellman, quest'ultimo con la Programmazione Dinamica). Nel 1972 Karp ne
include una versione decisionale tra i 21 problemi NP-completi; nel 1975
Ibarra e Kim ne danno il primo schema di approssimazione.
-- Algoritmo di Ricerca Esaustiva --------
Non si conoscono algoritmi efficienti (polinomiali nella dimensione
dell'input) per questo problema: i migliori si basano su una ricerca
esaustiva. Per ogni file ci sono due possibilita': scegliere il file (se c'e'
spazio per memorizzarlo) o non sceglierlo. Si definisce
    FILE(k, d) = massimo spazio occupabile con i primi k file su un disco di
                 capacita' d
    FILE(0, d) = 0
    FILE(k, d) = FILE(k-1, d) se S[k] > d
    FILE(k, d) = max{FILE(k-1, d), S[k] + FILE(k-1, d-S[k])}  altrimenti
Il difetto e' che la stessa coppia (k, d) viene calcolata piu' volte da rami
diversi della ricorsione. Per n = 6, C = 10 e file di dimensioni 1, 5, 3, 4,
2, 2 le chiamate sono 97, ma i sotto-problemi distinti (k, d) sono solo 41.
> Complessita' Temporale T(n)
    T(n) = 2T(n-1) + Θ(1) = Θ(2^n)    nel caso peggiore (tutti i file entrano)
    T(n) = T(n-1) + Θ(1) = Θ(n)       nel caso migliore (nessun file entra)
> Complessita' Spaziale S(n)
    S(n) = Θ(n)
    Lo spazio e' quello della pila delle chiamate.
-- Algoritmo con Memoizzazione -----------
Si salva in una tabella T[0...n, 0...C] (inizializzata a -1) il valore di
FILE(k, d) la prima volta che lo si calcola, e prima di ogni chiamata
ricorsiva si controlla T[k, d]: se il valore e' gia' presente lo si legge,
senza chiamare la ricorsione. 
Ogni cella viene calcolata una sola volta e ogni chiamata costa Θ(1) al netto 
delle chiamate ricorsive. La complessita' temporale e' T(n)= Θ(nC) (la sola 
inizializzazione della tabella costa gia' Θ(nC)) e la complessita' spaziale 
e' Θ(nC), ovvero lo spazio occupato dalla tabella stessa.
Nell'esempio le celle calcolate sono 41 su 77 e le invocazioni scendono da 97
a 55: la memoizzazione, procedendo dall'alto, calcola solo cio' che serve.
Attenzione pero'! Se C e' molto grande (ad esempio C > 2^n) la versione 
memoizzata fa peggio della ricerca esaustiva. 
Con n = 100.000 file e C = 1.000.000 (1 TB in MB) si ha invece nC = 10^11 
contro almeno 2^1000 operazioni.
-- Algoritmo Iterativo -------------------
Eliminando la ricorsione si riempie la tabella per righe, dal basso.
T[i, c] e' il massimo spazio usabile dai primi i file su un disco di capacita' 
c, con le seguenti caratteristiche:
    T[0, c] = 0 e per ogni i >= 1:
    T[i, c] = T[i-1, c] se S[i] > c
    T[i, c] = max{T[i-1, c], S[i] + T[i-1, c-S[i]]} altrimenti
> Complessita' Temporale T(n)
    T(n) = Θ(nC)
    La soluzione e' in T[n, C]. Il tempo e' Θ(nC) e, a differenza della
    memoizzazione, si calcolano tutte le (n+1)(C+1) celle. 
> Complessita' Spaziale S(n)
    S(n) = Θ(nC)
    se serve solo il valore (non la soluzione) bastano due righe: S = Θ(C).
-- Ricostruzione della Soluzione ---------
La tabella puo' essere usata anche per ritrovare i file scelti, percorrendola
all'indietro da T[n, C]: se T[i, c] > T[i-1, c] il file i appartiene alla
soluzione e si passa a c - S[i]; altrimenti il file i non e' scelto.

Di seguito, vediamo la formulazione degli algoritmi per il problema FILE:
	• Ricerca Esaustiva FILE in T(n)=O(2^n), S(n)=O(n)
	• Ricorsivo con Memoizzazione memFILE in T(n,C)=Θ(nC), S(n,C)=Θ(nC)
	• Iterativo iterFILE in T(n,C)=Θ(nC), S(n,C)=Θ(nC) (Θ(C) per il valore)
	• Ricostruzione della soluzione in T(n)=O(n) (dopo la tabella)

Nota: la memoizzazione procede dall'alto (si parte da FILE(n, C) e si
calcolano solo i sotto-problemi che servono); l'algoritmo iterativo procede dal
basso (si calcolano tutti i sotto-problemi, dal piu' piccolo al piu' grande).
"""


" ALGORITMI *****************************************************************"

# Librerie --------------------------------------------------------------------
import time

# Classi di utilita' ----------------------------------------------------------

# Object

class File:

    # Costruttore
    def __init__(self, name, size_MB):
        self.name = name
        self.size_MB = size_MB

    # Definizione criterio di ordinamento per strutture dati ordinabili
    # Metodi equivalenti a compareTo(...)
    # Si ordina per dimensione crescente e, a parita' di dimensione, per nome
    def __lt__(self, altro):
        if not isinstance(altro, File):
            return NotImplemented
        return (self.size_MB, self.name) < (altro.size_MB, altro.name)

    def __le__(self, altro):
        if not isinstance(altro, File):
            return NotImplemented
        return (self.size_MB, self.name) <= (altro.size_MB, altro.name)

    def __gt__(self, altro):
        if not isinstance(altro, File):
            return NotImplemented
        return (self.size_MB, self.name) > (altro.size_MB, altro.name)

    def __ge__(self, altro):
        if not isinstance(altro, File):
            return NotImplemented
        return (self.size_MB, self.name) >= (altro.size_MB, altro.name)

    # Definizione criterio di uguaglianza per ricerca in strutture dati
    # Metodo equivalente a equals(...)
    def __eq__(self, altro):
        if not isinstance(altro, File):
            return NotImplemented
        return (self.name == altro.name and
                self.size_MB == altro.size_MB)

    # Necessario per usare File in set e come chiavi di dizionari: va definito
    # insieme a __eq__ e coerente con esso
    def __hash__(self):
        return hash((self.name, self.size_MB))

    # Conversione istanza di classe in stringa
    # Metodo equivalente a ToString()
    def __str__(self):
        return f"{self.name}_({self.size_MB} MB)"

# Metodi di Utilita -----------------------------------------------------------

# Caricamento valori da file di testo

def loadValuesFromFile(filePath):
    files = []
    with open(filePath, encoding="utf-8") as f:
        for numRiga, riga in enumerate(f, start=1):
            riga = riga.strip()
            if not riga:
                continue
            name, size = riga.rsplit(":", 1) 
            valore, unita = size.split()
            files.append(File(name.strip(), int(valore)))
    return files



# ========== ALGORITMO con MEMOIZZAZIONE del Problema del FILE ================


# ALGORITMO RICORSIVO STANDARD in Ω(n), O(2^n)
# ----------------------------------------------------------------------------
'''
L'algoritmo ricorsivo classico basato sulla Tecnica del Divide Et Impera.
L'algoritmo risolve il problema ma in modo molto inefficiente in quanto esegue
tutti i sotto-problemi molteplici volte nonostante siano identici.
'''

# Versione 01 - Ritorna solo Massimo Spazio Occupato (Versione Dispense) ------

def __file_Recursion_01(S,k,d):                               # R(k)
    if k == 0: return 0                                       # Θ(1)     (D)
    max = __file_Recursion_01(S, k-1, d)                      # R(k-1)   (E)
    if S[k-1]<=d:                                             # Θ(1)     (F)
        m = S[k-1]+__file_Recursion_01(S, k-1, d-S[k-1])      # R(k-1)
        if m > max:                                           # Θ(1)
            max = m
    return max                                                # Θ(1)     (G)

def file_Recursion_01(S,C):                                   # T(n)     (A)
    n = len(S)                                                # Θ(1)     (B) 
    return __file_Recursion_01(S,n,C)                         # R(n)     (C)

# Complessita' Temporale: T(n) = Θ(1) + R(n) = Ω(n), O(2ⁿ)
#                         T(n) = Θ(1) + Θ(n) = Ω(n)        CASO MIGLIORE (*)
#                         T(n) = Θ(1) + Θ(2ⁿ) = O(2ⁿ)      CASO PEGGIORE (**)
#                         R(k) = R(k-1)   + Θ(1) = Θ(k)    se S[k] > d 
#                         R(k) = 2*R(k-1) + Θ(1) = Θ(2^k)  se S[k] <= d 
# Complessita' Spaziale:  S(n) = Θ(n)
# (*):  Caso i cui tutti i file hanno dimensione S[k]>d. Quindi nessun file
#       viene inserito e viene eseguito solo uno dei due rami della ricorsione.
# (**): Caso in cui tutti i file vengono inseriti in quanto S[k]<=d per ciascun
#       file. Vengono eseguiti sempre entrambi i due rami della ricorsione.
        
# Commenti
# (A): Si crea una funzione di facciata che chiama la funzione ricorsiva 
#      vera e propria dopo aver calcolato il numero di files contenuti nel
#      vettore S e passandolo come input insieme ad S e C (capacita' del disco)
# (B): Calcolo del numero di files contenuti nel vettore S (Θ(n) in teoria,
#      Θ(1) in python).
# (C): Chiamata della funzione interna/privata ricorsiva
# (D): CASO BASE: Quando il numero di files e' nullo, siamo in un caso
#      sufficientemente piccolo da poter essere risolto in modo immediato -
#      ovvero spazio occupato su disco = 0
# (E): PASSO RICORSIVO I: Il problema viene sempre diviso ricorsivamente in due
#      rami. Uno in cui si esclude il file corrente e uno in cui lo si include.
#      Questo e' il primo caso e chiamiamo ricorsivamente la funzione sui
#      restanti k-1 senza ovviamente ridurre la capacita' del disco d.
# (F): PASSO RICORSIVO II: Se e solo se la dimensione del file corrente e'
#      minore/uguale della capacita' residua sul disco d (ovvero e' possibile
#      inserirlo) procediamo con il secondo ramo della ricorsione nel quale
#      andiamo ad aggiornare lo spazio occupato sul disco come somma della
#      dimensione del file S[k] + il massimo spazio occupabile dai restanti
#      k-1 file all'interno dello spazio d-S[k] che resta libero sul disco.
#      Quest'ultimo si calcola con la seconda chiamata ricorsiva.
#      Se il massimo spazio occupato seguendo questo 2o ramo ricorsivo e'
#      maggiore di quello occupato seguendo il 1o ramo ricorsivo, si aggiorna
#      il valore del parametro max.
# (G): La funzione restituisce il valore del massimo spazio occupato.


# Versione 02 - Ritorna anche indici files selezionati (Versione Modificata) --

def __file_Recursion_02(S,k,d):                               # R(k)
    if k == 0: return 0, None                                 # Θ(1)     (D)
    best, sol = __file_Recursion_02(S, k-1, d)                # R(k-1)   (E)
    if S[k-1]<=d:                                             # Θ(1)     (F)
        v, s = __file_Recursion_02(S, k-1, d-S[k-1])          # R(k-1)
        if S[k-1]+v > best:                                   # Θ(1)
            best, sol = S[k-1]+v, (k-1, s)                    # Θ(1)
    return best, sol                                          # Θ(1)     (G)

def file_Recursion_02(S,C):                                   # T(n)     (A)
    best, sol = __file_Recursion_02(S,len(S),C)               # R(n)     (B)
    solIndices = []                                           # Θ(1)
    while sol is not None:                                    # Θ(n)     (C)
        solIndices.append(sol[0])                             # Θ(1)
        sol = sol[1]                                          # Θ(1)
    solIndices.reverse()                                      # Θ(n)     (H)
    return best, solIndices                                   # Θ(1)


# Complessita' Temporale: T(n) = R(n) + Θ(n) = Ω(n), O(2ⁿ)
#                         T(n) = Θ(n) + Θ(n) = Θ(n)        CASO MIGLIORE (*)
#                         T(n) = Θ(2ⁿ) + Θ(n) = Θ(2ⁿ)      CASO PEGGIORE (**)
#                         R(k) = R(k-1)   + Θ(1) = Θ(k)    se S[k] > d
#                         R(k) = 2*R(k-1) + Θ(1) = Θ(2^k)  se S[k] <= d
# Complessita' Spaziale:  S(n) = Θ(n)                      CASO MIGLIORE (*)
#                         S(n) = O(n²)                     CASO PEGGIORE (**)
# (*):  Caso in cui tutti i file hanno dimensione S[k]>d. Quindi nessun file
#       viene inserito, la soluzione e' vuota e viene eseguito solo uno dei due
#       rami della ricorsione. Lo spazio e' solo quello della pila delle
#       chiamate (profondita' n+1).
# (**): Caso in cui tutti i file vengono inseriti in quanto S[k]<=d per ciascun
#       file. Vengono eseguiti sempre entrambi i rami della ricorsione. Lo
#       spazio, oltre alla pila, comprende le liste concatenate trattenute da
#       ciascuna chiamata attiva, ognuna di al piu' k coppie: O(n²) in totale.
#       Con liste normali copiate ad ogni aggiunta anche il tempo salirebbe
#       a O(n*2ⁿ).

# Commenti
# Nota: nella slide S e' indicizzato da 1; in python S[k-1] = S[k] della slide.
# (A): Funzione di facciata: chiama la funzione ricorsiva, che restituisce
#      valore e soluzione, e poi trasforma la soluzione in una lista di indici.
# (B): Chiamata della funzione interna/privata ricorsiva sui primi n file e
#      sulla capacita' C: restituisce la coppia (valore, catena delle scelte).
# (C): Si percorre la catena di coppie (indice, resto) dalla testa fino a None,
#      copiando gli indici dei file scelti nella lista: al piu' n iterazioni.
# (D): CASO BASE: Quando il numero di files e' nullo il valore e' 0 e la
#      soluzione e' vuota (None).
# (E): PASSO RICORSIVO I: Si esclude il file corrente (indice k-1) e si
#      chiama la funzione sui restanti k-1 file senza ridurre la capacita' d.
#      Si ottengono il valore best e la soluzione sol di questo ramo.
# (F): PASSO RICORSIVO II: Se e solo se il file corrente entra (S[k-1] <= d) si
#      calcola il secondo ramo (valore v e soluzione s con capacita' d-S[k-1]).
#      Se S[k-1]+v e' maggiore di best, il file va incluso: si aggiorna best e
#      la nuova soluzione e' la coppia (k-1, s), cioe' l'indice k-1 messo in
#      testa alla catena s. A parita' di valore si preferisce non includerlo.
# (G): Si restituisce la coppia (valore, soluzione) del sotto-problema.
# (H): Gli indici sono stati raccolti dall'ultimo file al primo: li si ordina
#      invertendo la lista.


# RICOSTRUZIONE della SOLUZIONE in Θ(n)
# ----------------------------------------------------------------------------
''' 
La tabella di memoizzazione non e' utile solo per costruire e calcolare la
soluzione del problema in modo piu' efficiente della tecnica Divide Et Impera
standard.
Essa e' anche utilissima per recuperare velocemente la soluzione trovata senza
doverla ricalcolare ogni volta.
Ripercorrendo la tabella dalla cella in basso a dx verso la cella in alto a sx,
e' possibile ricostruire la soluzione (selezione di file che massimizzano lo
spazio occupato nel disco) in tempo Θ(n) dove n e' il numero di files totali.
''' 

# Funzione Iterativa  ---------------------------------------------------------

def file_RebuildSolution_DP(S,T):                           # T(n,C)
    solution = []                                           # Θ(1)        (A)                   
    n = len(T)-1                                            # Θ(1)        (B)
    c = len(T[0])-1                                         # Θ(1) 
    for i in range(n,0,-1):                                 # n*Θ(1)+Θ(1) (C) 
        if T[i][c]>T[i-1][c]:                               # Θ(1) 
            solution.append(i-1)                            # Θ(1) 
            c -= S[i-1]                                     # Θ(1) 
    solution.reverse()                                      # Θ(n)        (D) 
    return solution                                         # Θ(1)        (E)
    
# Complessita' Temporale: T(n,C) = Θ(1) + Θ(n) = Θ(n)  CASO MIGLIORE/PEGGIORE
# Complessita' Spaziale:  S(n,C) = O(n) (*)    
# (*): L'unica nuova struttura dati viene creata all'interno dell'algoritmo e'
#      la lista contenente i files inseriti nel disco che puo' avere massima
#      dimensione pari al numero totale di files.

# Commenti
# (A): Si inizializza la lista contenente i files selezionati dalla soluzione
#      contenuta e memorizzata nella tabella di memoizzazione.
#      Non conoscendo a priori il numero dei files, conviene utilizzare una
#      lista come struttura dati in modo da risparmiare la memoria che dovrebbe
#      essere allocata per un vettore - ovvero n = numero totale dei files
# (B): Dalle dimensioni della tabella si ricostruisce il numero totale dei
#      file n e il valore della capacita' del disco c.
#      Essi si ricavano sottraendo un'unita' a entrambe le corrispondenti
#      dimensioni della tabella in quanto esse includono il valore di partenza
#      nullo - k=0 e c=0.s
# (C): Si scorrono le righe della tabella dall'ultima (i = n) alla prima
#      (i = 1), confrontando ogni riga con quella immediatamente sopra.
#      Se T[i][c] > T[i-1][c], il file i viene scelto nella soluzione: se ne
#      aggiunge l'indice alla lista e se ne scala la dimensione dalla
#      capacita' c del disco.
#      Se invece i due valori sono uguali, il file non e' stato scelto e si
#      sale direttamente alla riga sopra.
#      IMPORTANTE!: la riga i della tabella considera i primi i file, con i da
#      n a 1 (range(n,0,-1) esclude lo 0), mentre S ha n elementi con indici da
#      0 a n-1: il file i della tabella e' quindi S[i-1]. Per questo si usano
#      S[i-1] e l'indice i-1 (valori da n-1 a 0), mentre alla tabella si accede
#      con i e i-1 (righe da 0 a n). Con S[i], per i = n, si avrebbe index out
#      of range.
# (D): Si inverte la lista degli indici in quanto essi sono ordinati dall'
#      ultimo al primo.
# (E): Si restituisce la lista degli indici dei files selezionati e inseriti 
#      nel disco sulla base della soluzione memorizzata all'interno della 
#      tabella di memoizzazione.


# ALGORITMO RICORSIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nC)
# ----------------------------------------------------------------------------
''' 
L'algoritmo ricorsivo di Programmazione Dinamica (con Memoizzazione) segue
lo stesso sviluppo dell'algoritmo ricorsivo classico ma utilizza una struttura
dati di supporto (una tabella/matrice nel caso del Problema del File) in cui 
salvare via via le soluzioni parziali calcolate. 
Ogni volta che una nuova chiamata ricorsiva deve essere lanciata, il programma 
controlla se la sua soluzione e' gia' stata calcolata e, se si, non la lancia 
ritornando direttamente il risultato gia'memorizzato. 
Questo stratagemma consente di ridurre la complessita' temporale dell'algoritmo 
in maniera spaventosa.
'''
   
# Funzione Ricorsiva DP ------------------------------------------------------

def __file_Recursion_DP(S,T,k,d):                                 # R(k)
    if T[k][d] == -1:                                             # Θ(1)  (E)
        if k == 0: T[k][d]=0                                      # Θ(1)
        else:                                                     # Θ(1)  (F)
            max = __file_Recursion_DP(S,T,k-1,d)                  # R(k-1) 
            if S[k-1]<=d:                                         # Θ(1)
                m = S[k-1]+__file_Recursion_DP(S,T,k-1,d-S[k-1])  # R(k-1)
                if m > max: max = m                               # Θ(1)
            T[k][d]=max                                           # Θ(1)  (G)
    return T[k][d]                                                # Θ(1)  (H)

def file_Recursion_DP(S,C):                                   # T(n)     (A)
    n = len(S)                                                # Θ(1)     (B) 
    T = [[-1] * (C+1) for _ in range(n+1)]                    # Θ(nC)    (C)
    best = __file_Recursion_DP(S,T,n,C)                       # R(n)     (D)
    return best, file_RebuildSolution_DP(S,T)                 # Θ(n)
    

# Complessita' Temporale: T(n) = Θ(1)+Θ(nC)+O(nC)+Θ(n) = Θ(nC)
#                         R(k) = R(k-1)   + Θ(1)  = Θ(nC)     se S[k] > d  (*)
#                         R(k) = 2*R(k-1) + Θ(1)  = Θ(nC)     se S[k] <= d (**)
# Complessita' Spaziale:  S(n) = Θ(n) + Θ(nC) (***)
# (*):  Caso i cui tutti i file hanno dimensione S[k]>d. Quindi nessun file
#       viene inserito e viene eseguito solo uno dei due rami della ricorsione.
# (**): Caso in cui tutti i file vengono inseriti in quanto S[k]<=d per ciascun
#       file. Vengono eseguiti sempre entrambi i due rami della ricorsione.
# (***):Spazio per la pila delle chiamate ricorsive Θ(n) + Spazio per la
#       tabella di memoizzazione Θ(nC)
        
# Commenti
# (A): Si crea una funzione di facciata che chiama la funzione ricorsiva 
#      vera e propria dopo aver calcolato il numero di files contenuti nel
#      vettore S ed aver inizializzato la tabella/matrice di memoizzazione
#      di dimensione T(n)=nC.
#      n, S, T e C(capacita' del disco) vengono passati in input alla funzione
#      ricorsiva interna/privata.
# (B): Calcolo del numero di files contenuti nel vettore S (Θ(n) in teoria,
#      Θ(1) in python).
# (C): Inizializzazione della tabella/matrice di memoizzazione con costo Θ(nC).
#      Il numero di righe e colonne della tabella e' rispettivamente n+1 e C+1
#      in quanto entrambe includono lo 0 come valore di partenza.
# (D): Nelle dispense del corso l'unico output della funzione e' il massimo
#      spazio occupato. Nei testi di riferimento la procedura che riempie la 
#      tabella la restituisce e una procedura separata ricostruisce la 
#      soluzione, senza esporla all'utente.
#      Qui facciamo lo stesso: la funzione pubblica restituisce valore e
#      ricostruzione, ricavata dalla tabella di memoizzazione, con costo Θ(n)
#      contro il Θ(nC) della tabella.
# (E): CASO BASE: Se il risultato per k,d non e' ancora stato calcolato (ovvero
#      la tabella ha valore -1 nella cella T[k,d]) e non ce' nessun file da
#      aggiungere, lo spazio occupato e' 0 e salviamo il valore in T[k,d].
# (F): PASSO RICORSIVI: Se il risultato k,d non e' ancora stato calcolato e
#      k!=0, procediamo con i passi ricorsivi.
#      Il problema viene sempre diviso ricorsivamente in due rami. 
#      Uno in cui si esclude il file corrente e uno in cui lo si include.
#      Questo e' il primo caso e chiamiamo ricorsivamente la funzione sui
#      restanti k-1 senza ovviamente ridurre la capacita' del disco d.
#      Se e solo se la dimensione del file corrente e'
#      minore della capacita' residua sul disco d (ovvero e' possibile
#      inserirlo) procediamo con il secondo ramo della ricorsione nel quale
#      andiamo ad aggiornare lo spazio occupato sul disco come somma della
#      dimensione del file S[k-1] + il massimo spazio occupabile dai restanti
#      k-1 file all'interno dello spazio d-S[k-1] che resta libero sul disco.
#      Quest'ultimo si calcola con la seconda chiamata ricorsiva.
#      Se il massimo spazio occupato seguendo questo 2o ramo ricorsivo e'
#      maggiore di quello occupato seguendo il 1o ramo ricorsivo, si aggiorna
#      il valore del parametro max.
#      IMPORTANTE! Il motivo per cui scriviamo S[k-1] invece di S[k] e' dovuto
#      al fatto che il parametro n che passiamo in input alla funzione e' il
#      numero di file (es. 100). Dato che il vettore S parte con indice 0, l'
#      indice del suo n-esimo file e' S[n-1] non S[n]. Analogamente, lo spazio
#      occupato dal k-esimo file e' S[k-1], non S[k] !!
# (G): Si salva il valore di spazio massimo occupato all'interno della tabella
#      di memoizzazione cosi' da poterlo recuperare.
# (H): La funzione restituisce il valore del massimo spazio occupato
#      immagazzinato in T[k,d]


# ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nC)
# ----------------------------------------------------------------------------
''' 
L'algoritmo iterativo di Programmazione Dinamica (con Memoizzazione), al
contrario dell'algoritmo ricorsivo, risolve il problema dal basso verso l'alto
- ovvero risolve prima i sotto-problemi piu' piccoli e poi i piu' grandi.
I sottoproblemi vengono risolti sfruttando direttamente i valori gia' calcolati
e immagazzinati nella tabella/matrice di memoizzazione.
Dato che ogni valore di T[i,c] e' calcolato in funzione di T[i-1,c], S[i] e
T[i-1,c-S[i]], basta scorrere iterativamente le varie caselle del vettore S e 
della tabella T per calcolare i valori successivi T[i,c] e, quindi, la
soluzione finale.
'''
        
# Funzione Iterativa DP Bottom-Up ---------------------------------------------

def file_Iteration_DP(S,C):                                     # T(n,C)
    n = len(S)                                                  # Θ(1)   (A)
    T = [[0] * (C+1) for _ in range(n+1)]                       # Θ(nC)  (B)
    for c in range(0,C+1):                                      # (C+1)*Θ(1)(C)
        T[0][c]=0                                               # Θ(1)
    for i in range(1,n+1):                                      # n*Θ(1) (D)
        for c in range(0,C+1):                                  # (C+1)*Θ(1)
            T[i][c]=T[i-1][c]                                   # Θ(1)
            if S[i-1]<=c and T[i][c]<S[i-1]+T[i-1][c-S[i-1]]:   # Θ(1)
                T[i][c]=S[i-1]+T[i-1][c-S[i-1]]                 # Θ(1)
    return T[n][C], file_RebuildSolution_DP(S,T)                # Θ(n)   (E)
    
 
# Complessita' Temporale: T(n,C) = Θ(1)+Θ(nC)+Θ(C)+Θ(nC)+Θ(n) = Θ(nC)
#                         CASO MIGLIORE/PEGGIORE (i cicli non dipendono dai
#                         valori delle dimensioni dei file)
# Complessita' Spaziale:  S(n,C) = Θ(nC) (*)
# (*): Si necessita solo dello spazio per la tabella di memoizzazione, che ha
#      (n+1)(C+1) celle. Se serve solo il valore e non la soluzione, bastano
#      due righe della tabella: S(n,C) = Θ(C).

# Commenti
# Nota: nella slide S e' indicizzato da 1; in python S[i-1] = S[i] della slide.
# (A): Si calcola il numero n dei file contenuti in S (Θ(1) in python).
# (B): Si crea la tabella/matrice di memoizzazione T di dimensioni
#      (n+1)x(C+1): le righe i = 0...n corrispondono ai primi i file e le
#      colonne c = 0...C alla capacita' del disco. Inizialmente e' tutta a 0.
# (C): Si riempie la riga 0 della tabella con zeri: rappresenta il caso base,
#      ovvero numero di file = 0 e quindi spazio occupato = 0 per ogni c.
# (D): Si scorre la tabella riga per riga (i = 1...n) e colonna per colonna
#      (c = 0...C). In ogni cella T[i,c] si pone prima T[i-1,c] (il file i non
#      e' scelto); poi, se il file i entra nel disco (S[i] <= c) e scegliendolo
#      si migliora il valore, cioe' S[i] + T[i-1,c-S[i]] > T[i,c], si aggiorna
#      la cella con S[i] + T[i-1,c-S[i]] (il file i e' scelto).
# (E): Nelle dispense del corso l'unico output della funzione e' il massimo 
#      spazio occupabile dagli n file sul disco di capacita' C e tale valore
#      coincide con T[n][C].
#      In questa istanza, ritorniamo in aggiunta anche la ricostruzione della
#      soluzione facendo uso di file_RebuildSolution_DP chiamandola
#      internamente alla funzione di facciata.
#      Nei testi di riferimento, infatti, la procedura che riempie la 
#      tabella la restituisce e una procedura separata ricostruisce la 
#      soluzione, senza esporla all'utente.
#      Qui facciamo lo stesso: la funzione pubblica restituisce valore e
#      ricostruzione, ricavata dalla tabella di memoizzazione, con costo Θ(n)
#      contro il Θ(nC) della tabella.

    
    
    

" ESEMPI ********************************************************************"

"""
ESEMPIO 01
Si consideri una lista di 100 file ciascuno caratterizzato da un nome e una
dimensione in MB. Dobbiamo salvarli su un disco di capacita' C=1TB.
Si determini la selezione di file ottima che consenta di massimizzare lo spazio
occupato sul disco utilizzando gli algoritmo visti (vedi sotto) e confrontando
i tempi di esecuzione.
    - ALGORITMO RICORSIVO STANDARD in Ω(n), O(2^n)
    - ALGORITMO RICORSIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nC)
    - ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nC)
    - RICOSTRUZIONE della SOLUZIONE in Θ(n)
    
Nota: la lista ha una sola selezione ottima, di 42 file, che riempie il disco
esattamente (1.000.000 MB). La ricorsione standard e' esponenziale e su 100
file non terminerebbe: gira solo sui primi limFilesNum = 20 file (spazio
massimo non confrontabile).

Nota sui tempi DP: entrambe sono Θ(nC), ma la ricorsiva (dall'alto) calcola
solo le celle raggiunte (circa il 36% qui), mentre l'iterativa (dal basso) le
calcola tutte ma costa meno per cella (nessuna chiamata di funzione). Vince la
prima se le celle raggiunte sono poche: dipende dall'istanza e dalla macchina.
"""

# Lettura dei Files da file di testo esterno
files = loadValuesFromFile("totalfileslist.txt")
discCapacityMB = 1000000 # 1TB
limFilesNum = 20
# Costruzione Lista dimensioni files
fileSizesMB = [file.size_MB for file in files]
# Algortimo Ricorsivo Standard[Ω(n), O(2^n))]
t00i = time.perf_counter()  
fp00 = file_Recursion_01(fileSizesMB[:limFilesNum], discCapacityMB)
deltat00 = time.perf_counter() - t00i
bestSpace00 = fp00
# Algoritmo Ricorsivo di Programmazione Dinamica con Memoizzazione [Θ(nC)]
# con Ricostruzione della Soluzione Inclusa
t01i = time.perf_counter()  
fp01 = file_Recursion_DP(fileSizesMB, discCapacityMB)
deltat01 = time.perf_counter() - t01i
bestSpace01 = fp01[0]
bestFiles01 = [files[i] for i in fp01[1]]
# Algoritmo Iterativo di Programmazione Dinamica con Memoizzazione [Θ(nC)]
# con Ricostruzione della Soluzione Inclusa
t02i = time.perf_counter()  
fp02 = file_Iteration_DP(fileSizesMB, discCapacityMB)
deltat02 = time.perf_counter() - t02i
bestSpace02 = fp02[0]
bestFiles02 = [files[i] for i in fp02[1]]


print(
"\n---------------------------------------------------------------------\n"
"Programmazione Dinamica - Problema del File:\n"
"Esempio - Selezione ottima di files per riempimento massimo del disco\n"
"------------------------------------------------\n"
"-> Algortimo Ricorsivo Standard[Ω(n), O(2^n))]\n"
" - Numero Files: " + str(limFilesNum) + "\n"
" - Capacita' Disco [GB]': " + str(discCapacityMB/1000) + "\n"
" - Spazio Massimo [MB]: " + str(bestSpace00) + "\n" +
" - Tempo di Esecuzione: " + str(round(deltat00,4)) + " s\n" 
"------------------------------------------------\n"
"-> Algoritmo Ricorsivo di Programmazione Dinamica [Θ(nC)]\n"
" - Numero Files: " + str(len(files)) + "\n"
" - Capacita' Disco [GB]': " + str(discCapacityMB/1000) + "\n"
" - Spazio Massimo [MB]: " + str(bestSpace01) + "\n" +
" - Files Selezionati:\n   "+"\n   ".join(str(f) for f in bestFiles01)+"\n"+
" - Tempo di Esecuzione: " + str(round(deltat01,4)) + " s\n" 
"------------------------------------------------\n"
"-> Algoritmo Iterativo di Programmazione Dinamica [Θ(nC)]\n"
" - Numero Files: " + str(len(files)) + "\n"
" - Capacita' Disco [GB]': " + str(discCapacityMB/1000) + "\n"
" - Spazio Massimo [MB]: " + str(bestSpace02) + "\n" +
" - Files Selezionati:\n   "+"\n   ".join(str(f) for f in bestFiles02)+"\n"+
" - Tempo di Esecuzione: " + str(round(deltat02,4)) + " s\n" 
"------------------------------------------------\n" 
)


