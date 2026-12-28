# -*- coding: utf-8 -*-
"""
LEZIONE 24a - PROGRAMMAZIONE DINAMICA - PROBLEMA del MASSIMO SOTTOVETTORE
 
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
 
Programmazione Dinamica con il problema del MASSIMO SOTTOVETTORE -------------
-- Origini ------------------------------------------
Il problema del massimo sottovettore (maximum subarray problem) consiste in,
dato un vettore A di n interi, trovare un sottovettore (una sequenza di valori
consecutivi) la cui somma sia massima. Gli interi devono essere
sia positivi sia negativi: se fossero tutti >= 0 la soluzione sarebbe l'intero
vettore, se fossero tutti negativi il solo elemento maggiore (problema banale).
Ad esempio, dato A = [2, 0, -2, 1, -3, 1, 0, 4, -2, 3, -1, 2, -2, 2, -5, 1],
n = 16. Il sottovettore migliore va dalla posizione 6 alla 12 e vale
1+0+4-2+3-1+2 = 7.
Il problema nasce nel 1977 con Grenander, come modello semplificato per
stimare schemi in immagini digitali. Shamos ne trova una soluzione Divide Et
Impera in O(nlogn); Kadane quasi in contemporanea, ne trova una lineare.
La storia e' raccontata da Bentley in Programming Pearls (1984).
-- Algoritmi Esaustivo e Divide Et Impera -----------
I sottovettori sono n(n+1)/2. 
Provarli tutti e sommare gli elementi di ciascuno costa T(n) = O(n^3). 
Mantenere la somma parziale mentre si allunga il sottovettore costa T(n)=O(n^2). 
Il Divide Et Impera assicura costo T(n) = O(n log n).
La Programmazione Dinamica consente di arrivare a T(n) = Θ(n).

-- Algoritmo di Programmazione Dinamica ---------------------------------------
-- [1]. Algoritmo con Tabella -----------------
Si definiscono gli n sotto-problemi (slide 4):
    T[i] = massima somma dei sottovettori di A che terminano nella posizione i
Il sottovettore migliore deve terminare in qualche posizione, quindi la
soluzione e' max T[i], con i = 1...n. Si calcola cosi':
    T[1] = A[1]
    T[i] = max{A[i], A[i] + T[i-1]}   per i > 1
Infatti il sottovettore di valore massimo che termina in i e' di due tipi:
    - il solo elemento A[i] (si "riparte": conviene se T[i-1] < 0)
    - un sottovettore piu' lungo, di valore A[i] + S, dove S e' la massima
      somma di un sottovettore che termina in i-1, cioe' S = T[i-1] (si
      "estende")
Nell'esempio: T = [2, 2, 0, 1, -2, 1, 1, 5, 3, 6, 5, 7, 5, 7, 2, 3], max = 7.
Attenzione! A differenza di zaino e resto qui NON ci sono sotto-problemi
ripetuti: T[i] dipende solo da T[i-1], quindi anche la ricorsione chiama se
stessa una sola volta. Il vantaggio rispetto al Divide Et Impera non viene
dalla memoizzazione ma dalla scelta dei sotto-problemi (i sottovettori che
terminano in i).
-- [1].1 Pseudocodice e Costo Computazionale ---
Si riempie T da sinistra a destra tenendo il massimo trovato:
    T[0] <- A[0]; max <- A[0]
    FOR i = 1 TO n DO T[i] <- max{A[i], A[i] + T[i-1]}
                      IF (T[i] > max) THEN max <- T[i]
> Complessita' Temporale T(n)
    T(n) = Θ(n)    Il ciclo fa n-1 iterazioni, ognuna costa Θ(1).
> Complessita' Spaziale S(n)
    S(n) = Θ(n)    Lo spazio e' quello della tabella T.
-- [2]. Algoritmo con Due Variabili -----------
Per calcolare T[i] serve solo T[i-1]: la tabella si puo' evitare e basta
l'ultimo valore calcolato (slide 6): m <- max{A[i], A[i] + m} a ogni passo.
> Complessita' Temporale T(n)  =  Θ(n)
> Complessita' Spaziale S(n)   =  Θ(1)    (le variabili m e max)
L'algoritmo e' ottimale sia in tempo sia in spazio: bisogna comunque leggere
tutti gli n elementi, quindi Ω(n) e' un limite inferiore.
-- [3]. Ricostruzione della Soluzione ---------
Si registra b, l'ultimo indice che ha portato ad aggiornare max (confronto con
> stretto): e' l'estremo destro del sottovettore (slide 7). L'estremo sinistro
si trova partendo da m = A[b], a = b e spostandosi a sinistra, finche' m < max:
    WHILE m < max DO  a <- a-1;  m <- m + A[a]
Nell'esempio b = 12 e a si ferma a 6 (m = 2, 1, 4, 2, 6, 6, 7): (a,b) = (6,12).
Tempo Θ(n) e spazio Θ(1). T[14] = 7 vale quanto max: i sottovettori ottimi
sono due, [6..12] e [6..14]; con > resta b = 12 e si restituisce il primo.
-- [4]. Riduzione a un Grafo (DAG) ------------
Si considera il DAG G_A con i nodi 0, 1, ..., n, n+1, un arco 0 -> i di peso 0
(inizio in i), un arco i -> i+1 di peso A[i] e un arco i -> n+1 di peso 0
(fine). Ogni cammino da 0 a n+1 e' un sottovettore e il suo peso e' la somma:
si cerca il cammino di peso massimo, che in un DAG costa O(N+m), dove N = n+2
sono i nodi e m = 3n gli archi: T(n) = Θ(n). Costruire G_A costa Θ(n) e
occupa Θ(n) spazio. Nell'esempio il cammino 0,6,7,...,13,17 pesa 7. Il DAG
ammette anche il cammino 0 -> i -> n+1 di peso 0 (sottovettore vuoto).
 
Di seguito, vediamo la formulazione degli algoritmi per il problema del
MASSIMO SOTTOVETTORE:
	• Algoritmo DP con Tabella in T(n)=Θ(n), S(n)=Θ(n)
	• Algoritmo DP con 2 Variabili in T(n)=Θ(n), S(n)=Θ(1)
	• Ricostruzione (a, b, max) in T(n)=Θ(n), S(n)=Θ(1)
	• Riduzione a grafo (DAG) in T(n)=Θ(n), S(n)=Θ(n)
    
"""


" ALGORITMI *****************************************************************"

# Librerie --------------------------------------------------------------------
import time
import math

# Classi di utilita' ----------------------------------------------------------

# Object

class Object:

    # Costruttore
    def __init__(self, item, value):
        self.item = item
        self.value = value

    # Definizione criterio di ordinamento per strutture dati ordinabili
    # Metodi equivalenti a compareTo(...)
    # Si ordina per dimensione crescente e, a parita' di dimensione, per nome
    def __lt__(self, other):
        if not isinstance(other, Object):
            return NotImplemented
        return (self.value, self.item) < (other.value,  other.item)

    def __le__(self, other):
        if not isinstance(other, Object):
            return NotImplemented
        return (self.value, self.item) <= (other.value, other.item)

    def __gt__(self, other):
        if not isinstance(other, Object):
            return NotImplemented
        return (self.value, self.item) > (other.value, other.item)

    def __ge__(self, other):
        if not isinstance(other, Object):
            return NotImplemented
        return (self.value, self.item) >= (other.value, other.item)

    # Definizione criterio di uguaglianza per ricerca in strutture dati
    # Metodo equivalente a equals(...)
    def __eq__(self, other):
        if not isinstance(other, Object):
            return NotImplemented
        return (self.item == other.item and self.value == other.value)

    # Necessario per usare Object in set e come chiavi di dizionari: va definito
    # insieme a __eq__ e coerente con esso
    def __hash__(self):
        return hash((self.item, self.value))

    # Conversione istanza di classe in stringa
    # Metodo equivalente a ToString()
    def __str__(self):
        return f"{self.item}_v={self.value}"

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
                name, value = riga.rsplit(",", 1)
                value = int(value.strip().lstrip("£"))
            except ValueError:
                raise ValueError(f"Riga {numRiga} non valida: {riga!r} "
                                 f"(formato atteso: 'Umbrella, £35')")
            objects.append(Object(name.strip(), value))
    return objects



# ==== ALGORITMO con MEMOIZZAZIONE del Problema del MASSIMO SOTTOVETTORE ======


# ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(n)
# ----------------------------------------------------------------------------
''' 
L'algoritmo iterativo di Programmazione Dinamica (con Memoizzazione), al
contrario dell'algoritmo ricorsivo, risolve il problema dal basso verso l'alto
- ovvero risolve prima i sotto-problemi piu' piccoli e poi i piu' grandi.
I sottoproblemi vengono risolti sfruttando direttamente i valori gia' calcolati
e immagazzinati nella tabella/matrice di memoizzazione.
Dato che ogni valore di T[i] e' calcolato in funzione di T[i-1] e A[i], basta 
scorrere iterativamente le varie caselle del vettore A e della tabella T per 
calcolare i valori successivi T[i] e, quindi, la soluzione finale.
'''

# Versione 01 - Usa Tabella e Ritorna solo Massimo Valore Raggiunto -----------

def maxSubarray_Iteration_DP01(A):                       # T(n)
    n = len(A)                                           # Θ(1)         (A)
    T = [-1]*n                                           # Θ(n)
    T[0]=A[0]                                            # Θ(1)         (B)
    maxSum = A[0]                                        # Θ(1)
    for i in range(1,n):                                 # (n-1)*Θ(1)   (C)
        T[i]=max(A[i], A[i]+T[i-1])                      # Θ(1)
        if T[i]>maxSum:                                  # Θ(1)
            maxSum = T[i]                                # Θ(1)
    return maxSum                                        # Θ(1)         (D)

# Complessita' Temporale: T(n) = Θ(n)  CASO MIGLIORE/PEGGIORE
# Complessita' Spaziale:  S(n) = Θ(n)  CASO MIGLIORE/PEGGIORE

# Commenti
# (A): Si calcola il numero di valori contenuti all'interno del vettore A in
#      input. In teoria il costo sarebbe Θ(n) ma in python e' solo Θ(1).
#      Si inizializza inoltre il vettore di memoizzazione T che deve avere la
#      stessa lunghezza di A e deve contenere in ciascuna cella la somma
#      massima di qualunque sottovettore di A che termina in quella stessa
#      cella corrispondente.
# (B): La somma massima del sottovettore di A che termina nella sua prima cella
#      A[0], corrisponde con il valore contenuto nella cella A[0] stessa.
# (C): Si scorrono tutte le restanti celle del vettore A. Per ciascuna cella
#      A[i], la massima somma di qualsivoglia sottovettore che termina in A[i]
#      e' data dal massimo tra il valore massimo calcolato alla cella precedent
#      T[i-1] + il valore della cella stessa A[i]...oppure A[i] soltanto.
#      Se T[i] e' maggiore della somma massima trovata fino a quel punto, si
#      aggiorna il valore della variabile maxSum.
# (D): Costruito il vettore di memoizzazione T e trovato il valore di somma
#      massima lungo l'intero vettore, si ritorna come output maxSum.
 
   
# Versione 02 - Usa 2 Variabili e Ritorna solo Massimo Valore Raggiunto -------

def maxSubarray_Iteration_DP02(A):                       # T(n)
    n = len(A)                                           # Θ(1)         (A)
    m = A[0]                                             # Θ(1)         (B)
    maxSum = A[0]                                        # Θ(1)
    for i in range(1,n):                                 # (n-1)*Θ(1)   (C)
        m=max(A[i], A[i]+m)                              # Θ(1)
        if m>maxSum:                                     # Θ(1)
            maxSum = m                                   # Θ(1)
    return maxSum                                        # Θ(1)         (D)

# Complessita' Temporale: T(n) = Θ(n)  CASO MIGLIORE/PEGGIORE
# Complessita' Spaziale:  S(n) = Θ(1)  CASO MIGLIORE/PEGGIORE O*)
#
# (*): Il Costo Computazionale Spaziale dell'algoritmo e' dato solo dallo
#      spazio occupato da m e maxSum. Uno spazio di memoria indipendente da n.

# Commenti
# (A): Si calcola il numero di valori contenuti all'interno del vettore A in
#      input. In teoria il costo sarebbe Θ(n) ma in python e' solo Θ(1).
#      Si inizializza inoltre la variabile m che deve essere assegnata via via
#      con il valore della somma massima di qualsivoglia sottovettore di A che
#      termini in A[i] all'i-esima iterazione.
# (B): La somma massima del sottovettore di A che termina nella sua prima cella
#      A[0], corrisponde con il valore contenuto nella cella A[0] stessa.
# (C): Si scorrono tutte le restanti celle del vettore A. Per ciascuna cella
#      A[i], la massima somma di qualsivoglia sottovettore che termina in A[i]
#      e' data dal massimo tra il valore massimo calcolato alla cella precedent
#      e contenuto in m + il valore della cella stessa A[i]...oppure solo A[i].
#      Se m e' maggiore della somma massima trovata fino a quel punto, si
#      aggiorna il valore della variabile maxSum.
# (D): Si ritorna come output maxSum.    


# Versione 03 - Usa 2 Variabili e Ritorna Max Valore + Sottovettore -----------

def maxSubarray_Iteration_DP03(A):                       # T(n)
    n = len(A)                                           # Θ(1)         (A)
    m = A[0]                                             # Θ(1)         (B)
    maxSum = A[0]                                        # Θ(1)
    i_end = 0                                            # Θ(1)         (C)
    for i in range(1,n):                                 # (n-1)*Θ(1)   (D)
        m=max(A[i], A[i]+m)                              # Θ(1)
        if m>maxSum:                                     # Θ(1)
            maxSum = m                                   # Θ(1)
            i_end = i                                    # Θ(1)
    m = A[i_end]                                         # Θ(1)         (E)
    i_start = i_end                                      # Θ(1)
    while m < maxSum:                                    # Ω(1), O(n)   (F)
        i_start -= 1                                     # Θ(1)
        m += A[i_start]                                  # Θ(1)
    return i_start, i_end, maxSum                        # Θ(1)         (G)

# Complessita' Temporale: T(n) = Θ(n)  CASO MIGLIORE/PEGGIORE
# Complessita' Spaziale:  S(n) = Θ(1)  CASO MIGLIORE/PEGGIORE O*)
#
# (*): Il Costo Computazionale Spaziale dell'algoritmo e' dato solo dallo
#      spazio occupato da m, maxSum, i_start e i_end. 
#      Uno spazio di memoria indipendente da n.

# Commenti
# (A): Si calcola il numero di valori contenuti all'interno del vettore A in
#      input. In teoria il costo sarebbe Θ(n) ma in python e' solo Θ(1).
#      Si inizializza inoltre la variabile m che deve essere assegnata via via
#      con il valore della somma massima di qualsivoglia sottovettore di A che
#      termini in A[i] all'i-esima iterazione.
# (B): La somma massima del sottovettore di A che termina nella sua prima cella
#      A[0], corrisponde con il valore contenuto nella cella A[0] stessa.
# (C): Si inizializza l'ultimo indice del sottovettore massimo a 0.
#      All fine dell'algoritmo, questo indice sara' l'indice finale del sotto
#      vettore massimo. Da questo, sara' possibile trovare l'indice iniziale
#      semplicemente ripercorrendo il vettore a ritroso a partire da esso fino
#      a che la somma di tutte le celle incontrate nel percorso non eguaglia il
#      valore di maxSum.
# (D): Si scorrono tutte le restanti celle del vettore A. Per ciascuna cella
#      A[i], la massima somma di qualsivoglia sottovettore che termina in A[i]
#      e' data dal massimo tra il valore massimo calcolato alla cella precedent
#      e contenuto in m + il valore della cella stessa A[i]...oppure solo A[i].
#      Se m e' maggiore della somma massima trovata fino a quel punto, si
#      aggiorna il valore della variabile maxSum e si aggiorna l'indice finale
#      i_end.
# (E): Si inizia il processo di ricostruzione della soluzione - ovvero trovare
#      il valore di i_start. Per fare questo inizializziamo m = A[i_end] e
#      i_start = i_end.
# (F): Fino a che m < maxSum, si scorre il vettore A all'indietro a partire da
#      A[i_end] e ad ogni passo si decrementa i_start di 1 e si incrementa m
#      del valore di A[i].
# (G): Si ritorna come output maxSum insieme agli indici i_start e i_end che 
#      identificano il sotto-vettore massimo all'interno di A.    



# RAPPRESENTAZIONE TRAMITE GRAFI in Θ(nC)
# ----------------------------------------------------------------------------
''' 
Il problema del sottovettore massimo puo' essere ricondotto a un problema su 
grafi: in particolare un problema di ricerca del cammino massimo su un DAG 
(Directed Acyclic Graph).
La ricerca del cammino massimo su un grafo e' un problema difficile in generale
e che richiede l'utilizzo di un algoritmo di approssimazione.
Quando, pero', il grafo e' un DAG, tale problema puo' essere risolto in forma
esatta proprio tramite la programmazione dinamica.
Tale metodo prevede i seguenti passi risolutivi:
    1) Costruzione del grafo DAG che rappresenta il problema
        - Ogni nodo corrisponde a un indice i da 0 a n+1.
          Gli archi che connettono i nodi i->i+1 rappresentano il cambiamento 
          di stato che si ottiene nell'aggiungere al sottovettore la cella A[i]
          L'arco ha peso A[i] che e' il valore contenuto nella cella A[i].
          Infine si aggiunge nel grafo un nodo pozzo n+1 che rappresenta la fine
          del cammino e in cui si connettono tutti i nodi del grafo con un arco 
          di peso = 0.
          Da ogni nodo partono solo due archi. Uno di peso A[i] diretto nel
          nodo successivo i+1 (rappresenta lo scenario in cui passo a
          considerare la cella successiva per la costruzione del sottovettore
          massimo) e uno di peso 0 diretto nel nodo pozzo n+1 (rappresenta lo
          scenario in cui ci si ferma in questo nodo come ultimo nodo del
          sottovettore).
    2) Ricerca del Cammino di Peso Massimo nel grafo DAG
        - I nodi facenti parte del cammino di peso massimo rappresentano tutti
          i cambi di stato dello zaino in termini di oggetti aggiunti e
          modifica sequenziale del peso contenuto in esso e che consentono di
          ottenere la massima somma di valori dati dai pesi degli archi.
'''

# Classi di utilita' ----------------------------------------------------------

class GraphNode:
    
    def __init__(self, i):
        self.i = i

    # Definizione criterio di ordinamento per strutture dati ordinabili
    # Metodi equivalenti a compareTo(...)
    # Si ordina per dimensione crescente e, a parita' di dimensione, per nome
    def __lt__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        if self.i < other.i:
            return True
        else:
            return False
        
    def __le__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        if self.i <= other.i:
            return True
        else:
            return False

    def __gt__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        if self.i > other.i:
            return True
        else:
            return False
        
    def __ge__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        if self.i >= other.i:
            return True
        else:
            return False

    # Definizione criterio di uguaglianza per ricerca in strutture dati
    # Metodo equivalente a equals(...)
    def __eq__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        return self.i == other.i

    # Necessario per usare GraphNode in set e come chiavi di dizionari: 
    # va definito insieme a __eq__ e coerente con esso
    def __hash__(self):
        return hash((self.i))

    # Conversione istanza di classe in stringa
    # Metodo equivalente a ToString()
    def __str__(self):
        return f"({self.i})"

        
# Costruzione Lista di Adiacenza del Grafo DAG --------------------------------

def buildDAGAdjList(A):                                       # T(n,m)     (A)
    n = len(A)                                                # Θ(n)       (B)
    adjList = {}                                              # Θ(1)       (C)
    o = GraphNode(0)                                          # Θ(1)
    z = GraphNode(n+1)                                        # Θ(1)       (D)
    graphNodes = [o]                                          # Θ(1)
    for i in range(1,n+1):                                    # n*Θ(1)+Θ(1)
        graphNodes.append(GraphNode(i))                       # Θ(1)
    graphNodes.append(z)                                      # Θ(1)
    for i in range(0,n+2):                                    # (n+1)*Θ(1) (E)
        if i == 0:                                            # Θ(1)
            adjList[o]=[]                                     # Θ(1)
        elif i != n+1:                                        # Θ(1)
            adjList[o].append((graphNodes[i],0))              # Θ(1)
            adjList[graphNodes[i]]=[(graphNodes[i+1],A[i-1])] # Θ(1)
            adjList[graphNodes[i]].append((z,0))              # Θ(1)
        else:
            break                                             # Θ(1)
    adjList[z] = []                                           # Θ(1)       (F)
    return adjList                                            # Θ(1)       (G)

# Complessita' Temporale: T(n,m) = Θ(n) - CASO PEGGIORE/MIGLIORE
# Complessita' Spaziale:  S(n,C) = Θ(n) - CASO PEGGIORE/MIGLIORE

# Commenti
# (A): Funzione per la creazione della lista di adiacenza che rappresenta il
#      Grafo Diretto Aciclico (DAG) usato per modellare il Problema del
#      Massimo Sottovettore.
# (B): Si calcola il numero di elementi contenuti nel vettore A. In teoria il
#      costo di tale operazione e' Θ(n), ma in Python e' Θ(1).
# (C): Si inizializza la lista di adiacenza con una struttura dati di tipo
#      Hash Table (Dizionario).
# (D): Si creano la radice o = GraphNode(0), che rappresenta l'inizio del
#      sottovettore, e il Nodo Pozzo z = GraphNode(n+1), che rappresenta la
#      fine. Si costruisce poi la lista graphNodes, in cui graphNodes[i] e' il
#      nodo i, con la radice in posizione 0 e il pozzo in posizione n+1: i
#      nodi da 1 a n corrispondono alle celle di A.
# (E): Si scorrono i nodi da 0 a n+1.
#      Per i = 0 si crea la chiave della radice con lista vuota: i suoi archi
#      si aggiungeranno uno alla volta nel ciclo.
#      Per ogni nodo i da 1 a n si aggiunge alla radice un arco di peso 0
#      verso i (scegliere questo arco vuol dire far cominciare il
#      sottovettore in A[i]) e si creano i due archi uscenti da i: uno di
#      peso A[i-1] verso il nodo i+1 (si include nel sottovettore la cella
#      A[i] della slide, A[i-1] in Python, e si prosegue) e uno di peso 0
#      verso il pozzo (il sottovettore finisce prima di A[i], cioe' nel nodo i
#      precedente). Per i = n il nodo i+1 e' il pozzo stesso: tra n e il
#      pozzo ci sono quindi due archi paralleli, di peso A[n-1] e 0.
#      Per i = n+1 non c'e' nulla da fare e il ciclo si ferma.
#      Ogni cammino dalla radice al pozzo corrisponde a un sottovettore e il
#      suo peso, la somma degli archi, e' la somma dei suoi elementi.
# (F): Dato che il nodo Pozzo z non ha archi uscenti, il ciclo non lo
#      inserirebbe come chiave della lista di adiacenza. Da letteratura di
#      scienza degli algoritmi, pero', la lista di adiacenza di un grafo deve
#      contenere tutti i nodi come chiavi....anche quelli che non hanno archi
#      uscenti. Lo si inserisce quindi con lista vuota. Questo ci aiutera'
#      anche nella costruzione della lista di adiacenza inversa.
# (G): Completata la costruzione della lista di adiacenza, la si restituisce
#      come output finale dell'algoritmo.


# Inversione Lista di Adiacenza del Grafo DAG ---------------------------------

def reverseDAGAdjList(adjList):                           # T(n,C)         (A)
    adjListT = {key: [] for key in adjList}               # Θ(n)           (B)
    for key in adjList:                                   # n*Θ(1)+Θ(1)    (C)
        for value in adjList[key]:                        # k*Θ(1)+Θ(1)
            adjListT[value[0]].append((key,value[1]))     # Θ(1)
    return adjListT                                       # Θ(1)           (D)

# Complessita' Temporale: T(n,m) = Θ(n+m) = Θ(n) - CASO PEGGIORE/MIGLIORE
# Complessita' Spaziale:  S(n,C) = Θ(n+m) = Θ(n) - CASO PEGGIORE/MIGLIORE            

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
                     
def maxSubarray_Graph_DAG(A):                             # T(n)           (A)
    adjList = buildDAGAdjList(A)                          # Θ(n)           (B)
    adjListT = reverseDAGAdjList(adjList)                 # Θ(nC)          (C)
    P = {key:None for key in adjListT}                    # Θ(n)           (D)
    T = {key:(-1)*math.inf for key in adjListT}           # Θ(n)           (E)
    root = GraphNode(0)                                   # Θ(1)           (F)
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
# (A): Funzione per la soluzione del Problema del Sottovettore Massimo tramite 
#      utilizzo della Programmazione Dinamica su Grafi.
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
#      del grafo. Dato che sappiamo la radice del grafo essere GraphNode(0)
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

def maxSubarray_RebuildSolution_Graph(T, P):                  # T(n)       (A)
    z = GraphNode(len(P)-1)                                   # Θ(1)       (B)
    Tmax = T[z]                                               # Θ(1)
    node = P[z]                                               # Θ(1)
    if node.i == z.i-1 and T[z] > T[node]:                    # Θ(1)       (C)
        i_end = node.i-1                                      # Θ(1)
    else:                                                     # Θ(1)
        i_end = node.i-2                                      # Θ(1)
    while P[node] != GraphNode(0):                            # O(n)       (D)
        node = P[node]                                        # Θ(1)
    i_start = node.i-1                                        # Θ(1)       (E)
    solution = list(range(i_start, i_end+1))                  # Θ(m)       (F)
    return Tmax, solution                                     # Θ(1)       (G)

# Complessita' Temporale: T(n) = Ω(1), O(n)   (si percorre il sottovettore)
# Complessita' Spaziale:  S(n) = Ω(1), O(n)   (la lista solution)

# (A): Funzione che prende in input i vettori (hash tables) di memoizzazione
#      T e dei padri P e restituisce il valore del cammino massimo e la lista
#      degli indici delle celle di A che formano il sottovettore massimo.
# (B): Le tabelle hanno una chiave per ogni nodo, da 0 a n+1: il Pozzo e'
#      il nodo len(P)-1. Si estrae il suo padre, ultimo nodo del cammino,
#      e si salva il valore del cammino massimo in Tmax.
# (C): Tra il nodo n e il pozzo ci sono due archi, di peso A[n] e 0, ma P
#      salva solo il nodo n. Se T[z] > T[n] si e' usato l'arco di peso A[n]:
#      il sottovettore finisce nella cella n. Altrimenti finisce nella cella
#      precedente al nodo padre (indice padre.i-2 in python).
# (D): Si risale dai padri fino al primo nodo dopo la radice, il cui padre
#      e' la radice: e' il nodo in cui il sottovettore comincia. Non si
#      guardano i valori: i nodi del percorso sono le celle del sottovettore,
#      anche quelle con valore zero o negativo.
# (E): Il nodo i corrisponde alla cella A[i-1] in python: l'indice iniziale
#      e' node.i-1.
# (F): Il sottovettore e' formato da tutte le celle da i_start a i_end.
# (G): Si restituiscono il valore del cammino massimo e la lista degli indici.
    
    

" ESEMPI ********************************************************************"
 
"""
ESEMPIO 01
Si consideri l'andamento di 60 giorni di un piccolo negozio, ciascuno
caratterizzato da un nome (Day 1, Day 2, ...) e da un guadagno netto in
sterline (£) rispetto al punto di pareggio, positivo o negativo. Dobbiamo
trovare il periodo di giorni consecutivi con il massimo guadagno complessivo.
Si determini il periodo ottimo utilizzando gli algoritmi visti (vedi sotto) e
confrontando i tempi di esecuzione.
    - ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA con TABELLA in Θ(n)
    - ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA con 2 VARIABILI in Θ(n)
    - ALGORITMO con 2 VARIABILI e RICOSTRUZIONE della SOLUZIONE in Θ(n)
    - RAPPRESENTAZIONE tramite GRAFI con RICERCA CAMMINO MAX su DAG in Θ(n)
 
Il periodo ottimo e' unico: va dal giorno 23 al giorno 34 (12 giorni) e vale
438 £. Comprende anche un giorno in perdita (Day 27, -15 £), perche' i giorni
vicini lo compensano. C'e' una seconda fase positiva (giorni 47-51, 107 £) che
non conviene aggiungere: i 12 giorni di perdita in mezzo costano troppo. La
somma di tutti i 60 giorni vale solo 160 £: il vettore intero non e' la
soluzione.
 
Performance
Con n = 60 i tempi sono trascurabili (frazioni di millisecondo). Per vedere
come crescono i costi si veda l'ESEMPIO 02.
"""
 
# Lettura dei Giorni da file di testo esterno
days = loadObjectsFromFile("max_subarray_values.txt")
# Costruzione Lista dei guadagni giornalieri
A = [day.value for day in days]
# Algoritmo Iterativo di Programmazione Dinamica con Tabella [Θ(n)]
t00i = time.perf_counter()
fp00 = maxSubarray_Iteration_DP01(A)
deltat00 = time.perf_counter() - t00i
bestValue00 = fp00
# Algoritmo Iterativo di Programmazione Dinamica con 2 Variabili [Θ(n)]
t01i = time.perf_counter()
fp01 = maxSubarray_Iteration_DP02(A)
deltat01 = time.perf_counter() - t01i
bestValue01 = fp01
# Algoritmo Iterativo di PD con 2 Variabili e Ricostruzione della Soluzione
t02i = time.perf_counter()
fp02 = maxSubarray_Iteration_DP03(A)
deltat02 = time.perf_counter() - t02i
iStart02, iEnd02, bestValue02 = fp02
bestDays02 = days[iStart02:iEnd02+1]
# Algoritmo di Ricerca del Cammino Massimo su Grafo DAG [Θ(n)]
t03i = time.perf_counter()
tp = maxSubarray_Graph_DAG(A)
fp03 = maxSubarray_RebuildSolution_Graph(tp[0], tp[1])
deltat03 = time.perf_counter() - t03i
bestValue03 = fp03[0]
bestDays03 = [days[i] for i in fp03[1]]
 
 
print(
"\n---------------------------------------------------------------------\n"
"Programmazione Dinamica - Problema del Massimo Sottovettore:\n"
"Esempio - Periodo di giorni consecutivi con il massimo guadagno\n"
"------------------------------------------------\n"
"-> Algoritmo Iterativo di Programmazione Dinamica con Tabella [Θ(n)]\n"
" - Numero Giorni: " + str(len(A)) + "\n"
" - Guadagno Massimo [£]: " + str(bestValue00) + "\n" +
" - Tempo di Esecuzione: " + "{:.6f}".format(deltat00) + " s\n"
"------------------------------------------------\n"
"-> Algoritmo Iterativo di Programmazione Dinamica con 2 Variabili [Θ(n)]\n"
" - Numero Giorni: " + str(len(A)) + "\n"
" - Guadagno Massimo [£]: " + str(bestValue01) + "\n" +
" - Tempo di Esecuzione: " + "{:.6f}".format(deltat01) + " s\n"
"------------------------------------------------\n"
"-> Algoritmo con 2 Variabili e Ricostruzione della Soluzione [Θ(n)]\n"
" - Numero Giorni: " + str(len(A)) + "\n"
" - Guadagno Massimo [£]: " + str(bestValue02) + "\n" +
" - Periodo: " + bestDays02[0].item + " - " + bestDays02[-1].item + " (" + 
str(len(bestDays02)) + " giorni)\n" +
" - Giorni Selezionati:\n   "+"\n   ".join(str(d) for d in bestDays02)+"\n"+
" - Tempo di Esecuzione: " + "{:.6f}".format(deltat02) + " s\n"
"------------------------------------------------\n"
"-> Algoritmo di Ricerca del Cammino Massimo su Grafo DAG [Θ(n)]\n"
" - Numero Giorni: " + str(len(A)) + "\n"
" - Guadagno Massimo [£]: " + str(bestValue03) + "\n" +
" - Periodo: " + bestDays03[0].item + " - " + bestDays03[-1].item + " (" + 
str(len(bestDays03)) + " giorni)\n" +
" - Giorni Selezionati:\n   "+"\n   ".join(str(d) for d in bestDays03)+"\n"+
" - Tempo di Esecuzione: " + "{:.6f}".format(deltat03) + " s\n"
"------------------------------------------------\n"
)
 
 
"""
ESEMPIO 02
Si consideri un vettore di 100.000 interi casuali compresi tra -50 e +50
(seme fisso, per ripetibilita'). Si confrontino i tempi dei quattro algoritmi:
hanno tutti complessita' Θ(n), ma costanti molto diverse. La tabella usa Θ(n)
spazio e le 2 variabili Θ(1); il grafo costruisce un oggetto per ciascuno degli
n+2 nodi e memorizza 3n archi in dizionari e liste: costa Θ(n) ma molto di piu'
in pratica: sul mio computer circa 35 volte il tempo della tabella e circa
90 MB di memoria al picco, contro i circa 4 MB della tabella e quasi nulla
delle 2 variabili.
"""
 
import random
random.seed(7)
bigA = [random.randint(-50, 50) for _ in range(100000)]
t10i = time.perf_counter()
bigValue00 = maxSubarray_Iteration_DP01(bigA)
deltat10 = time.perf_counter() - t10i
t11i = time.perf_counter()
bigValue01 = maxSubarray_Iteration_DP02(bigA)
deltat11 = time.perf_counter() - t11i
t12i = time.perf_counter()
bigStart02, bigEnd02, bigValue02 = maxSubarray_Iteration_DP03(bigA)
deltat12 = time.perf_counter() - t12i
t13i = time.perf_counter()
bigTp = maxSubarray_Graph_DAG(bigA)
bigValue03, bigSol03 = maxSubarray_RebuildSolution_Graph(bigTp[0], bigTp[1])
deltat13 = time.perf_counter() - t13i
 
 
print(
"\n---------------------------------------------------------------------\n"
"Programmazione Dinamica - Problema del Massimo Sottovettore:\n"
"Esempio - Confronto dei tempi su un vettore di " + str(len(bigA)) +" interi\n"
"------------------------------------------------\n"
"-> Tabella [Θ(n), S Θ(n)]:        valore " + str(bigValue00) + " - " + 
str(round(deltat10,4)) + " s\n"
"-> 2 Variabili [Θ(n), S Θ(1)]:    valore " + str(bigValue01) + " - " + 
str(round(deltat11,4)) + " s\n"
"-> 2 Variabili + Ricostruzione:   valore " + str(bigValue02) + " - " + 
str(round(deltat12,4)) + " s\n"
"   (posizioni " + str(bigStart02) + " - " + str(bigEnd02) + ")\n"
"-> Grafo DAG [Θ(n), S Θ(n)]:      valore " + str(bigValue03) + " - " + 
str(round(deltat13,4)) + " s\n"
"   (posizioni " + str(bigSol03[0]) + " - " + str(bigSol03[-1]) + ")\n"
"------------------------------------------------\n"
)