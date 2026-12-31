# -*- coding: utf-8 -*-
"""
LEZIONE 25 - PROGRAMMAZIONE DINAMICA - Algoritmo di Bellman-Ford
 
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
 
Programmazione Dinamica per RICERCA CAMMINO MINIMO in GRAFI con PESI NEGATIVI -
-- Origini ------------------------------------------
Il problema della ricerca del cammino minimo in un grafo puo' essere risolto
con diversi algoritmi di cui i principali vengono elencati qui di seguito.
- Dijkstra
- A*
- Bellman-Ford
- DAG Shortest Path
- Floyd-Warshall
- Johnson
L'algoritmo di Bellman-Ford e' logicamente il completamento dell'algoritmo di
Dijkstra ma storicamente i due algoritmi sono stati sostanzialmente sviluppati
in contemporanea. Bellman-Ford fu sviluppato a cavallo del 1955 e del 1958
mentre Dijkstra nel 1956.
 
-- Algoritmo Greedy di Dijkstra -----------
L'algoritmo di Dijkstra e' la soluzione ideale (insieme all'algoritmo A*) per
la ricerca del cammino minimo in un grafo avente pesi NON NEGATIVI.
E' un algoritmo di tipo Greedy, cosa che lo rende veloce, ma ha il limite di
non riuscire a gestire il problema con archi di peso negativo....cosa che,
invece, e' garantita dall'algoritmo di Bellman-Ford.
 
-- Algoritmo di Programmazione Dinamica di Bellman-Ford -----------------------
L'algoritmo di Bellman-Ford e' un algoritmo iterativo di programmazione 
dinamica in quanto si serve di una tabella di memoizzazione, compilata
iterativamente riga per riga, per la costruzione della soluzione del
problema.
La tabella di memoizzazione e' infatti utilizzata come strumento per
memorizzare i pesi dei cammini da un nodo sorgente a ciascun nodo del grafo in 
ciascun passo iterativo che viene eseguito per aggiornare i pesi dei cammini
fino a raggiungere la soluzione corretta tramite convergenza.
In altre parole, la presenza di archi di peso negativo non consente di
calcolare il peso corretto dei cammini con una sola passata attraverso i nodi
del grafo.
Il peso corretto dei cammini si raggiunge iterativamente eseguendo n-1 passate
di tutti i nodi del grafo.
L'algoritmo perde validita' nel caso in cui ci fossero nel grafo cicli negativi
raggiungibili dal nodo di partenza s. Questi rendono impossibile raggiungere la
convergenza...infatti continuando ad iterare l'algoritmo all'infinito
troveremmo sempre la necessita' di aggiornare i pesi dei cammini senza mai una
fine. Per controllare nel modo piu' rapido possibile se sono presenti cicli
negativi, basta quindi eseguire giusto una singola iterazione aggiuntiva dopo 
l'ultima (n-1) e controllare se si verifica il problema.
All'iterazione n-esima (dove n e' il numero dei nodi), se il grafo non
presenta cicli negativi raggiungibili dalla sorgente s, il peso dei vari
cammini non cambia rispetto alla iterazione precedente: ovvero abbiamo
raggiunto la convergenza (al piu' alla iterazione n-1).
Se, al contrario, sono presenti cicli negativi, anche all'iterazione n-esima
otterremo dei pesi dei cammini diversi da quelli dell'iterazione precedente.
Non solo, la presenza di cicli negativi impedisce di raggiungere alcuna
convergenza per il semplice fatto che continuando a percorrerli si ottengono
cammini di peso sempre minore senza alcun limite inferiore (loop infinito, se
le iterazioni non fossero limitate).
L'algoritmo di Bellman-Ford e' comunque sia limitato a considerare massimo n-1
iterazioni (n, per il controllo dei cicli negativi) senza il rischio di finire
in un loop infinito come da teoria.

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



# ====================== ALGORITMO di BELLMAN-FORD ============================


# ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nm)
# ----------------------------------------------------------------------------
''' 
L'algoritmo iterativo di Programmazione Dinamica (con Memoizzazione), al
contrario dell'algoritmo ricorsivo, risolve il problema dal basso verso l'alto
- ovvero risolve prima i sotto-problemi piu' piccoli e poi i piu' grandi.
I sottoproblemi vengono risolti sfruttando direttamente i valori gia' calcolati
e immagazzinati nella tabella/matrice di memoizzazione.
Dato che ogni valore di M[k,v] e' calcolato in funzione di M[k-1,v] e c[x,v], 
basta  scorrere iterativamente le caselle della tabella M e della lista di
adiacenza inversa (da cui si ricava il peso dell'arco c[x,v]) per calcolare i 
valori successivi M[k,v] e,quindi, la soluzione finale.
'''

# Inversione Lista di Adiacenza del Grafo -------------------------------------

def reverseAdjList(adjList):                              # T(n,m)         (A)
    adjListT = {key: [] for key in adjList}               # Θ(n)           (B)
    for key in adjList:                                   # n*Θ(1)+Θ(1)    (C)
        for (neighbour, weight) in adjList[key]:          # k*Θ(1)+Θ(1)
            adjListT[neighbour].append((key,weight))      # Θ(1)
    return adjListT                                       # Θ(1)           (D)

# Complessita' Temporale: T(n,m) = Θ(n+m) - CASO PEGGIORE/MIGLIORE
# Complessita' Spaziale:  S(n,m) = Θ(n+m) - CASO PEGGIORE/MIGLIORE            

# Commenti
# (A): Funzione per l'inversione della lista di adiacenza che rappresenta il
#      grafo diretto. Mentre nella lista di adiacenza, ciascun nodo e' associato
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

# Versione Finale con output Costo Min + Cammino Min + Test Cicli Negativi ----

def bellmanFordShortestPath(G, s):                        # T(n,m)        (A)
    n = len(G)                                            # Θ(n)          (B)
    nodes = G.keys()                                      # Θ(n)          (C)
    P = {node:None for node in nodes}                     # Θ(n)          (D)
    adjListT = reverseAdjList(G)                          # Θ(n+m)        (E)
    M = {k:{node: -1 for node in nodes} 
             for k in range(0,n+1)}                       # Θ(n^2)        (F)
    for v in nodes: M[0][v] = math.inf                    # Θ(n)          (G)
    M[0][s] = 0                                           # Θ(1)          (H)
    P[s] = s                                              # Θ(1)          (I)
    for k in range(1,n+1):                                # Θ(n-1)+Θ(1)   (J)
        for v in nodes:                                   # n*Θ(1)+Θ(1)   (K)
            M[k][v] = M[k-1][v]                           # Θ(1)
            for x,c in adjListT[v]:                       # k*Θ(1)+Θ(1)   
                if M[k-1][x]+c < M[k][v]:                 # Θ(1)
                    if k == n:                            # Θ(1)
                        return None, None                 # Θ(1)
                    M[k][v] = M[k-1][x]+c                 # Θ(1)
                    P[v] = x                              # Θ(1)
    return M[n], P                                        # Θ(1)          (L)

# Complessita' Temporale: T(n,m)= Θ(n^2)+Θ(nm) = Θ(n(n+m)) (*)
# Complessita' Spaziale:  S(n,m)= 3*Θ(n)+Θ(n+m)+Θ(n^2) = Θ(n^2)
#
# Il costo Θ(n(n+m)) e' nella sua forma piu' generica.
# Infatti, se m>=n-1, ovvero il grafo e' connesso/denso, Θ(n(n+m)) equivale a
# Θ(n*n+n*m)=Θ(n*m).
                
# Commenti
# (A): Algoritmo di Bellman-Ford per la ricerca del cammino minimo in un grafo.
#      La funzione prende in input il Grafo, rappresentato tramite lista di
#      adiacenza e il nodo di partenza da cui calcolare i cammini minimi verso
#      tutti gli altri nodi del grafo.
# (B): Si calcola il numero dei nodi nel grafo (numero di chiavi della lista
#      di adiacenza). In teoria costo lineare ma in python ha costo unitario.
# (C): Si estraggono i nodi del grafo dalla lista di adiacenza in una lista
#      apposita. Questo rende piu' leggibile lo scorrimento dei nodi nella
#      scrittura del peso dei cammini nella tabella di memoizzazione.
# (D): Si inizializza il vettore dei padri sotto forma di hash table con chiavi
#      coincidenti con i nodi estratti dal grafo. Il vettore dei padri viene
#      usato per immagazzinare il cammino minimo calcolato dall'algoritmo.
# (E): Si inverte la lista di adiacenza cosi che a ciascun nodo venga associata
#      la lista dei nodi vicini aventi archi entranti in esso (non uscenti da
#      esso).
# (F): Si costruisce la tabella di memoizzazione M avente tante colonne quanti
#      i nodi del grafo e tante righe quanto il numero di iterazioni da
#      eseguire per il rilassamento del peso dei cammini.
# (G): Si assegna il valore infinito a tutte le celle M[0][v]. Ovvero, si salva
#      nella matrice un peso di cammino infinito per tutti quei cammini dal
#      nodo s di partenza al nodo v di arrivo aventi lunghezza = 0. Questi non
#      sono cammini possibili perche' e' sempre necessario almeno un arco.
# (H): Il peso del cammino di lunghezza 0 da s ad s e' ovviamente 0.
# (I): Si assegna come padre del nodo radice dell'albero di visita se' medesimo
# (J): Si scorrono tutte le righe della matrice M. Ovvero si svolgono una dopo
#      l'altra tutte le iterazioni che ricalcolano il peso dei cammini fino a
#      convergenza. Si esegue anche un'iterazione aggiuntiva alla fine per
#      il controllo della presenza di cicli negativi che invaliderebbero l'
#      algoritmo di Bellman-Ford. Per questo si itera da 0 a n+1 escluso!
# (K): Data la k-esima iterazione, si scorrono tutti i nodi del grafo e per
#      ciascuno si procede come segue:
#        - Si assegna inizialmente come peso di cammino a partire da s, il
#          valore calcolato all'iterazione precedente M[k-1][v].
#        - Si scorrono tutti i nodi x adiacenti ad esso (secondo la lista di 
#          adiacenza inversa) e se il peso del cammino da s ad x calcolato
#          all'iterazione precedente + il peso dell'arco (x,v) e' minore del
#          peso M[k][v], si aggiorna M[k][v] con tale valore minore.
#          Si aggiorna anche il vettore dei padri assegnando come padre di v
#          il nodo x che minimizza il peso del cammino che da s porta a v
#          tramite x.
#          Sostanzialmente si aggiorna il peso del cammino minimo da s a v
#          sulla base dei valori calcolati all'iterazione precedente.
#        - Se nell'ennesima iterazione (ultima e aggiuntiva rispetto all'
#          algoritmo base) si trova che, per almeno un nodo v, e' ancora
#          necessario aggiornare il peso minimo del cammino che porta ad esso
#          cio' significa che la convergenza non viene raggiunta e cio' indica
#          la presenza di cicli negativi all'interno del grafo. A causa della
#          loro presenza, in realta', la convergenza non puo' mai essere
#          raggiunta e l'algoritmo di Bellman-Ford perde validita'.
#          Questo perche', infatti, il cammino minimo non esiste per tale grafo
#          e l'algoritmo si interrompe prima per conto proprio.
# (L): Si restituisce come output l'ennesima riga della matrice M (ovvero la
#      hash table che ad ogni nodo fa corrispondere il peso del cammino minimo
#      da s ad esso) e il vettore dei padri (ovvero la hash table che ad ogni
#      nodo associa il nodo predecessore secondo il cammino minimo a partire da
#      s). L'ennesima riga di M ha gli stessi valori della riga n-1 - infatti
#      se si e' giunti fino a qui, vuol dire che non ci sono cicli negativi.


# Versione Ottimizzata --------------------------------------------------------

def bellmanFordShortestPath_Optimized(G, s):              # T(n,m)
    n = len(G)                                            # Θ(n)
    nodes = G.keys()                                      # Θ(n)
    P = {node:None for node in nodes}                     # Θ(n)
    adjListT = reverseAdjList(G)                          # Θ(n+m)
    M = {k:{node: -1 for node in nodes} 
             for k in range(0,2)}                         # 2*Θ(n)        (A)
    for v in nodes: M[0][v] = math.inf                    # Θ(n)
    M[0][s] = 0                                           # Θ(1)
    P[s] = s                                              # Θ(1)
    for k in range(1,n+1):                                # Θ(n-1)+Θ(1)
        rowModified = False                               # Θ(1)          (B)
        for v in nodes:                                   # n*Θ(1)+Θ(1)
            M[1][v] = M[0][v]                             # Θ(1)          (A)
            for x,c in adjListT[v]:                       # k*Θ(1)+Θ(1)   
                if M[0][x]+c < M[1][v]:                   # Θ(1)
                    rowModified = True                    # Θ(1)          (B)
                    if k == n:                            # Θ(1)
                        return None, None                 # Θ(1)
                    M[1][v] = M[0][x]+c                   # Θ(1)
                    P[v] = x                              # Θ(1)
        if rowModified == False:                          # Θ(1)          (B)
            break                                         # Θ(1) 
        M[0], M[1] = M[1], M[0]                           # Θ(1)          (C)
    return M[1], P                                        # Θ(1)

# Complessita' Temporale: T(n,m)= Θ(n)+Θ(n(n+m)) = Θ(n(n+m)) (*)
# Complessita' Spaziale:  S(n,m)= 3*Θ(n)+Θ(n+m)+2*Θ(n) = Θ(n+m)
                
# Commenti
# (A): La prima ottimizzazione consiste nell'utilizzare, anziche' una matrice
#      di dimensioni nxn, un vettore di dimensioni 2xn.
#      Infatti, la creazione della matrice nxn di memoizzazione ha una
#      complessita' sia temporale che spaziale pari a Θ(n^2) ma tale dimensione
#      non e' strettamente necessaria in realta'.
#      Infatti, basta utilizzare solo due righe della matrice che vanno 
#      aggiornate ad ogni iterazione e corrispondono a k e k-1.
#      Cio' consente di ridurre il costo computazionale spaziale complessivo 
#      dell'algoritmo come segue: S(n,m) = Θ(n^2) -> Θ(n+m).
#      Per quanto riguarda il costo computazionale temporale, invece, rimane 
#      identico: si eseguono n iterazioni in cui si eseguono n+m operazioni per
#      ciascuna.
# (B): La seconda ottimizzazione consiste nel terminare l'iterazione non appena
#      si incontri una riga k in cui i costi di tutti i cammini minimi sono
#      identici a quelli calcolati all'iterazione precedente. Sostanzialmente
#      si termina l'algoritmo non appena si raggiunge la convergenza invece di
#      aspettare fino all'iterazione massima n.
#      Questo stratagemma puo' ridurre il costo computazionale dell'algoritmo
#      in modo notevole pur non modificando l'asintotico.
# (C): Avendo solo due righe in M, bisogna assicurarsi che, prima di passare 
#      all'iterazione successiva, si faccia diventare la nuova riga di questa
#      iterazione la riga precedente di quella successiva.


# Test Presenza Cicli Negativi ------------------------------------------------

def containsNegativeCycles(G):                              # T(n,m)
    nodes = G.keys()                                        # Θ(n)
    x = object()                                            # Θ(1)        (A) 
    G[x] = [(node,0) for node in nodes]                     # Θ(n)
    m, p = bellmanFordShortestPath_Optimized(G, x)          # Θ(n(n+m))   (B)
    if m is None:                                           # Θ(1)        (C)
        return True                                         # Θ(1) 
    return False                                            # Θ(1) 

# Complessita' Temporale: T(n,m)= Θ(n)+Θ(n(n+m)) = Θ(n(n+m))
# Complessita' Spaziale:  S(n,m)= Θ(n)+Θ(n+m) = Θ(n+m)

# Commenti
# (A): Si crea un oggetto sentinella che possa essere inserito in qualsiasi
#      grafo contenente qualsiasi tipo di oggetto.
#      Nella lista di adiacenza del grafo si aggiunge una chiave per il nodo
#      x a cui si associa la lista di tutti i nodi del grafo con archi di peso
#      nullo.
# (B): Si esegue l'algoritmo di Bellman-Ford su tale grafo modificato.
# (C): Se l'algoritmo di Bellman-Ford ritorna None, vuol dire che esiste un
#      ciclo negativo raggiungibile dalla radice x. Dato che la radice x 
#      raggiunge tutti i nodi del grafo originale, qualsiasi ciclo negativo
#      presente in esso e' anche raggiungibile da x. In tal modo, se
#      l'algoritmo di Bellman-Ford non trova nessun ciclo negativo, cio'
#      significa che nel grafo originale non esiste nessun ciclo negativo!