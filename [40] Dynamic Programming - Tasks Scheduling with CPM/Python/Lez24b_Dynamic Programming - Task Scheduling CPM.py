# -*- coding: utf-8 -*-
"""
LEZIONE 24b - PROGRAMMAZIONE DINAMICA - Pianificazione di Attivita' (CPM)
 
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
 
Programmazione Dinamica per PIANIFICAZIONE ATTIVITA' con CPM ------------------
-- Origini ------------------------------------------
Il CPM (Critical Path Method) e' uno degli algoritmi fondamentali della
pianificazione e ottimizzazione delle attivita'.
Nasce nell'ingegneria industriale, si basa sulla teoria dei grafi e continua ad
essere utilizzato oggi anche in Intelligenza Artificiale.
Il CPM viene sviluppato tra il 1956 e il 1957 da due importanti aziende
americane (DuPont e Remington Rand UNIVAC) con l'obiettivo di risolvere un
problema concreto: Come organizzare centinaia di attivita' interdipendenti,
minimizzando il tempo complessivo necessario per completare un progetto.
Il metodo venno pubblicato nel 1959.
Ancora oggi il CPM rimane uno strumento fondamentale nella gestione dei
progetti in molteplici settori (Costruzioni, Ingegneria, Industria...).
-- Limiti -------------------------------------------
Il CPM tradizionale considera come vincoli la durata e le dipendenze fra
attivita' ma non considera l'assegnazione di risorse limitate: due attivita'
teoricamente parallele potrebbero richiedere le stesse risorse.
La versione del problema che tiene conto anche di limiti alle risorse 
disponibili e' il RCPSP (Resource-Constrained Project Scheduling Problem) ed e'
un problema computazionalmente difficile.
L'algoritmo CPM resta la base di algoritmi molto piu' sofisticati che si sono
sviluppati mano a mano seguendo la sequenza seguente:
 1) CPM: calcolo del percorso critico su DAG.
 2) PERT: introduzione dell'incertezza nelle durate.
 3) RCPSP: introduzione dei vincoli sulle risorse.
 4) Constraint Programming: ricerca di soluzioni ammissibili e ottimali.
 5) Machine Learning: previsione delle durate.
 6) Reinforcement Learning: decisioni dinamiche di scheduling.
 
-- Algoritmo CPM -----------------------------------
L'algoritmo CPM e' sostanzialmente un algoritmo di ricerca del cammino massimo
su un grafo diretto aciclico (DAG) tramite l'utilizzo della tecnica di 
Programmazione Dinamica.
Sia data una lista di attivita' ciascuna di durata ti e sia data una lista di
dipendenze, ovvero coppie di attivita' (i,j) che definiscono un vincolo 
sequenziale tale per cui l'attivita' i deve essere eseguita prima dell'attivita
j. Non vengono dati tempi/orari di inizio/fine attivita'.
L'obiettivo dell'algoritmo e' determinare la sequenza ottimale delle diverse
attivita', rispettando i loro vincoli di durata e di dipendenza, al fine di
minimizzare il tempo di completamento complessivo.
L'algoritmo sfrutta la teoria dei grafi e la programmazione dinamica seguendo
i seguenti passi:
 1) Costruzione del Grafo Diretto Aciclico DAG in cui i nodi sono le attivita'
    e gli archi sono le dipendenze date con peso uguale al tempo di durata ti
    del nodo iniziale dell'arco (attivita' iniziale).
 2) Si aggiunge un nodo di partenza vuoto connesso a tutti i nodi del grafo
    tramite archi diretti uscenti da esso ed aventi peso nullo. 
    Il nodo di partenza non rappresenta un'attivita' ed e' proprio per questo 
    motivo che gli archi uscenti da esso hanno peso = 0 (non ha alcun tempo di 
    durata associato).
    Questo nodo e' necessario per consentire all'algoritmo di ricerca del
    cammino massimo in un DAG di poter iniziare il cammino a partire da
    qualsiasi nodo/attivita'. Questo e' fondamentale per poter essere sicuri di
    trovare davvero il cammino di peso massimo.
 3) Si aggiunge un nodo di fine (detto Pozzo) connesso a tutti i nodi del grafo
    tramite archi diretti entranti in esso di peso pari al tempo di durata di
    ciascuna attivita' rappresentata dal nodo corrispondente.
    Questo nodo e' necessario per consentire all'algoritmo di ricerca del
    cammino massimo in un DAG di poter terminare il cammino tenendo conto del
    tempo di esecuzione dell'ultima attivita' considerata nella sequenza.
 4) Si esegue la ricerca del cammino di peso massimo facendo uso della tecnica
    di programmazione dinamica.

Perche' Cammino Massimo e non Minimo ---------------
Il cammino minimo dalla sorgente al pozzo non risolve il problema: poiche' la
sorgente e il pozzo sono collegati a tutte le attivita', il cammino
sorgente -> i -> pozzo pesa solo ti, e il minimo sarebbe semplicemente la
durata dell'attivita' piu' breve. Si ignorerebbero cosi' le altre attivita' e
i vincoli di dipendenza, mentre il progetto richiede di eseguirle TUTTE.

Ogni cammino dalla sorgente al pozzo e' invece una catena di attivita' da
eseguire una dopo l'altra, quindi il progetto non puo' durare meno della sua
lunghezza. Questo vale per tutti i cammini, in particolare per il piu' lungo
(cammino critico). Tale durata e' anche raggiungibile, avviando ogni attivita'
j al tempo T[j]. Il cammino massimo da' quindi la durata MINIMA del progetto.
Tutte le attivita' vengono eseguite, anche quelle fuori dal cammino critico,
in parallelo quando le dipendenze lo consentono.

"""


" ALGORITMI *****************************************************************"

# Librerie --------------------------------------------------------------------
import time
import math
from collections import deque

# Classi di utilita' ----------------------------------------------------------

# Activity

class Activity:

    # Costruttore
    def __init__(self, name, duration):
        self.name = name
        self.duration = duration

    # Definizione criterio di ordinamento per strutture dati ordinabili
    # Metodi equivalenti a compareTo(...)
    # Si ordina per dimensione crescente e, a parita' di dimensione, per nome
    def __lt__(self, other):
        if not isinstance(other, Activity):
            return NotImplemented
        return (self.duration, self.name) < (other.duration, other.name)

    def __le__(self, other):
        if not isinstance(other, Activity):
            return NotImplemented
        return (self.duration, self.name) <= (other.duration, other.name)

    def __gt__(self, other):
        if not isinstance(other, Activity):
            return NotImplemented
        return (self.duration, self.name) > (other.duration, other.name)

    def __ge__(self, other):
        if not isinstance(other, Activity):
            return NotImplemented
        return (self.duration, self.name) >= (other.duration, other.name)

    # Definizione criterio di uguaglianza per ricerca in strutture dati
    # Metodo equivalente a equals(...)
    def __eq__(self, other):
        if not isinstance(other, Activity):
            return NotImplemented
        return (self.name == other.name and self.duration == other.duration)

    # Necessario per usare Activity in set e come chiavi di dizionari: 
    # va definito insieme a __eq__ e coerente con esso
    def __hash__(self):
        return hash((self.name, self.duration))

    # Conversione istanza di classe in stringa
    # Metodo equivalente a ToString()
    def __str__(self):
        return f"{self.name}_v={self.duration}"

# Graph Node

class GraphNode:
    
    def __init__(self, value, weight):
        self.value = value
        self.weight = weight

    # Definizione criterio di ordinamento per strutture dati ordinabili
    # Metodi equivalenti a compareTo(...)
    # Si ordina per dimensione crescente e, a parita' di dimensione, per nome
    def __lt__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        if self.value < other.value:
            return True
        elif self.value == other.value and self.weight < other.weight:
            return True
        else:
            return False
        
    def __le__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        if self.value < other.value:
            return True
        elif self.value == other.value and self.weight < other.weight:
            return True
        else:
            return False

    def __gt__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        if self.value > other.value:
            return True
        elif self.value == other.value and self.weight > other.weight:
            return True
        else:
            return False
        
    def __ge__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        if self.value > other.value:
            return True
        elif self.value == other.value and self.weight > other.weight:
            return True
        else:
            return False

    # Definizione criterio di uguaglianza per ricerca in strutture dati
    # Metodo equivalente a equals(...)
    def __eq__(self, other):
        if not isinstance(other, GraphNode):
            return NotImplemented
        return self.value == other.value and self.weight == other.weight

    # Necessario per usare GraphNode in set e come chiavi di dizionari: 
    # va definito insieme a __eq__ e coerente con esso
    def __hash__(self):
        return hash((self.value, self.weight))

    # Conversione istanza di classe in stringa
    # Metodo equivalente a ToString()
    def __str__(self):
        return f"({self.value})_w={self.weight}"

# Metodi di Utilita -----------------------------------------------------------

# Caricamento valori da file di testo

def loadActivitiesFromFile(filePath):
    objects = []
    with open(filePath, encoding="utf-8") as f:
        for numRow, row in enumerate(f, start=1):
            row = row.strip()
            if not row:
                continue
            try:
                name, value = row.rsplit(",", 1)
                value = float(value.strip().removesuffix("hrs"))
            except ValueError:
                raise ValueError(f"Riga {numRow} non valida: {row!r} "
                            f"(formato atteso: 'MuayThai Session, 1.5hrs')")
            objects.append(Activity(name.strip(), value))
    return objects

def loadDependenciesFromFile(filePath):
    dependencies = []
    with open(filePath, encoding="utf-8") as f:
        for numRow, row in enumerate(f, start=1):
            row = row.strip()
            if not row:
                continue
            parts = [p.strip() for p in row.split("->")]
            if len(parts) != 2 or not all(parts):
                raise ValueError(f"Riga {numRow} non valida: {row!r} "
                                 f"(formato atteso: 'A -> B')")
            dependencies.append([parts[0], parts[1]])
    return dependencies



# ================ ALGORITMO CPM per PIANIFICAZIONE ATTIVITA' =================


# ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(n+m)
# ----------------------------------------------------------------------------
'''
L'algoritmo iterativo di Programmazione Dinamica (con Memoizzazione), al
contrario dell'algoritmo ricorsivo, risolve il problema dal basso verso l'alto
- ovvero risolve prima i sotto-problemi piu' piccoli e poi i piu' grandi.
I sottoproblemi vengono risolti sfruttando direttamente i valori gia' calcolati
e immagazzinati nella tabella/matrice di memoizzazione.
Dato che ogni valore di T[j] e' calcolato in funzione dei T[i] e t(i) di tutti
i predecessori i, basta scorrere in ordine topologico i nodi e la loro lista di
adiacenza inversa (da cui si ricava il peso degli archi entranti) per calcolare
i valori successivi T[j] e, quindi, la soluzione finale.
'''

# Costruzione Lista di Adiacenza del Grafo DAG --------------------------------

def buildDAGAdjList(activities, dependencies):                # T(n,m)     (A)
    adjList = {}                                              # Θ(1)       (B)
    o = GraphNode(Activity("Origin",0), 0)                    # Θ(1)       (C)
    z = GraphNode(Activity("Sink",0), 0)                      # Θ(1)
    adjList[o]=[]                                             # Θ(1)       (D)
    for a in activities:                                      # n*Θ(1)+Θ(1)(E)
        adjList[o].append((GraphNode(a,0),0))                 # Θ(1)
        ti= a.duration                                        # Θ(1)
        adjList[GraphNode(a,0)]=[(z,ti)]                      # Θ(1)   
    for ai, aj in dependencies:                               # m*Θ(1)+Θ(1)(F)
        ti = ai.duration                                      # Θ(1)
        adjList[GraphNode(ai,0)].append((GraphNode(aj,0),ti)) # Θ(1)
    adjList[z] = []                                           # Θ(1)       (G)
    return adjList                                            # Θ(1)       (H)

# Complessita' Temporale: T(n,m) = Θ(n+m) - CASO PEGGIORE/MIGLIORE (*)
# Complessita' Spaziale:  S(n,m) = Θ(n+m) - CASO PEGGIORE/MIGLIORE (**)
#
# (*):  Date n attivita' e m archi, l'algoritmo li scorre sempre tutti.
# (**): In aggiunta alle due strutture dati in input (activities e 
#       dependencies) l'algoritmo crea la lista di adiacenza che e' modellata
#       come hash table avente n+2 chiavi (o e z inclusi) ed m valori.

# Commenti
# (A): Funzione che prende la lista delle attivita' e la lista delle dipendenze
#      in input e restituisce la lista di adiacenza che rappresenta il grafo
#      avente attivita' nei nodi e dipendenze negli archi.
# (B): Si inizializza la Hash Table usata per rappresentare la lista di
#      adiacenza.
# (C): Si creano i nodi origine e pozzo aventi valore e peso nullo. Questi nodi
#      vengono usati come origine e termine del cammino sul DAG.
# (D): Si aggiunge il nodo origine o all'interno della lista di adiacenza come
#      chiave associata a lista vuota pronta per essere popolata con tutti i
#      nodi attivita'
# (E): Si itera lungo la lista di tutte le attivita'. Si associa ciascuna al
#      nodo origine o con arco corrispondente di peso= 0 e si assegna a 
#      ciascuna di essa il nodo pozzo con arco corrispondente di peso = ti.
#      In sostanza, si costruiscono le parti iniziale e terminale del grafo in
#      cui i nodi attivita' si connettono al nodo origine e al nodo pozzo.
# (F): Si scorre la lista delle dipendenze e si aggiungono gli archi
#      corrispondenti nella lista di adiacenza.
# (G): Si aggiunge nella lista di adiacenza l'ultima chiave mancante - ovvero
#      la chiave per il nodo pozzo z a cui e' associata una lista vuota.
# (H): Si restituisce in output la lista di adiacenza creata e che rappresenta
#      il grafo che modella il problema di pianificazione delle attivita'


# Inversione Lista di Adiacenza del Grafo -------------------------------------

def reverseDAGAdjList(adjList):                           # T(n,m)         (A)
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


# Ordinamento Topologico (algoritmo di Kahn) ----------------------------------

def topologicalSort(adjList):                             # T(n,m)        (A)
    inDegree = {key: 0 for key in adjList}                # Θ(n)          (B)
    for key in adjList:                                   # n*Θ(1)+Θ(1)
        for (neighbour, _) in adjList[key]:               # k*Θ(1)+Θ(1)
            inDegree[neighbour] += 1                      # Θ(1)
    queue = deque(k for k in adjList if inDegree[k] == 0) # Θ(n)          (C)
    sortedNodes = []                                      # Θ(1)          (D)
    while queue:                                          # n*Θ(1)+Θ(1)   (E)
        node = queue.popleft()                            # Θ(1)          (F)
        sortedNodes.append(node)                          # Θ(1)
        for (neighbour, _) in adjList[node]:              # k*Θ(1)+Θ(1)   (G)
            inDegree[neighbour] -= 1                      # Θ(1)
            if inDegree[neighbour] == 0:                  # Θ(1)
                queue.append(neighbour)                   # Θ(1)
    if len(sortedNodes) != len(adjList):                  # Θ(1)          (H)
        raise ValueError("Le dipendenze contengono un ciclo")
    return sortedNodes                                    # Θ(1)          (I)

# Complessita' Temporale: T(n,m)= Θ(n)+Θ(n+m)+Θ(n)+Θ(n+m) = Θ(n+m)
# Complessita' Spaziale:  S(n,m)= Θ(n)+Θ(n)+Θ(n) = Θ(n)

# Commenti
# (A): Funzione che riceve la lista di adiacenza del grafo diretto aciclico in
#      forma di Hash Table e restituisce la lista dei nodi del grafo (contenuti
#      nelle chiavi della Hash Table) ordinati secondo l'ordine di dipendenza:
#      ogni nodo e' sempre preceduto da tutti i suoi predecessori.
#      Cio' e' fondamentale per l'utilizzo della programmazione dinamica per
#      risolvere il problema.
#      Infatti, e' possibile calcolare il tempo di inizio T[j] di una data
#      attivita' j solo se i tempi di inizio T di tutti i suoi predecessori i
#      sono stati gia' calcolati.
#      Dato che la lista di adiacenza adjList presenta chiavi ordinate nello
#      stesso ordine in cui le attivita' compaiono nella lista activities 
#      passata in input alla funzione taskScheduling_CPM, se queste non
#      fossero ordinate correttamente, l'algoritmo non riuscirebbe a calcolare
#      la soluzione in modo corretto. Questa funzione assicura che, qualsiasi
#      sia l'ordinamento delle attivita' nel vettore activities passato in
#      input, l'ordine con cui si scorrono i nodi per la costruzione dei
#      vettori T e P, e' quello corretto.
# (B): Si crea una Hash Table per il conteggio di tutti gli archi entranti in
#      ciascun nodo. Scorrendo tutti i nodi/chiavi e le corrispondenti sotto-
#      liste associate si incrementa il contatore di ciascun nodo ogni volta
#      che esso compare come successore di un altro.
# (C): Si inizializza la struttura dati di tipo coda (First In First Out) che 
#      servira' come supporto per l'ordinamento dei nodi.
#      Si inseriscono in essa tutti i nodi che hanno un numero di predecessori
#      pari a zero! Ovviamente questi sono i primi nell'ordine topologico e, in
#      questo caso, si tratta del solo nodo Origine.
# (D): Si inizializza il vettore contenente i nodi del grafo in ordine di 
#      dipendenza. Questo sara' l'output finale della funzione.
# (E): Si continua ad iterare fino a che la coda di supporto non si e' 
#      completamente svuotata.
# (F): Si estrae il nodo in testa alla coda e lo si aggiunge in fondo a
#      sortedNodes: tutti i suoi predecessori vi si trovano gia'.
# (G): Si scorrono tutti i nodi successori del nodo appena estratto e si riduce
#      di un'unita il contatore dei predecessori di ciascuno nella Hash Table
#      inDegree. Dato, infatti, che abbiamo estratto il nodo predecessore, il
#      nodo considerato presenta un predecessore in meno da inserire in
#      sortedNodes. Se il contatore aggiornato si riduce a 0, cio' significa
#      che tale nodo e' pronto anch'esso per essere inserito in sortedNodes.
#      Si aggiunge allora tale nodo in coda alla coda di supporto queue.
# (H): Se ci sono dei nodi mancanti in sortedNodes, vuol dire che sono presenti
#      cicli all'interno del grafo (che quindi non e' piu' un DAG). In tal
#      caso si restituisce un errore in quanto l'algoritmo CPM non e' in 
#      realta' utilizzabile.
# (I): Si restituisce la lista ordinata dei nodi.


# Cammino Massimo su Grafo DAG ------------------------------------------------
                     
def taskScheduling_CPM(activities, dependencies):         # T(n,m)         (A)
    adjList = buildDAGAdjList(activities, dependencies)   # Θ(n+m)         (B)
    adjListT = reverseDAGAdjList(adjList)                 # Θ(n+m)         (C)
    P = {key:None for key in adjListT}                    # Θ(n)           (D)
    T = {key:(-1)*math.inf for key in adjListT}           # Θ(n)           (E)
    root = GraphNode(Activity("Origin",0), 0)             # Θ(1)           (F)
    T[root]=0                                             # Θ(1)
    P[root]=root                                          # Θ(1)          
    sortedNodes = topologicalSort(adjList)                # Θ(n+m)         (G)
    for node in sortedNodes:                              # nΘ(1)+Θ(1)     (H)
        for (neighbour,value) in adjListT[node]:          # k*Θ(1)+Θ(1)    (I)
            if T[neighbour] + value > T[node]:            # Θ(1)
                T[node] = T[neighbour] + value            # Θ(1)
                P[node] = neighbour                       # Θ(1)
    return T, P                                           # Θ(1)           (J)

# Complessita' Temporale: T(n,m)=Θ(n+m)+Θ(n+m)=Θ(n+m) - CASO PEGGIORE/MIGLIORE
# Complessita' Spaziale:  S(n,m)=Θ(n+m)+Θ(n)=Θ(n+m) - CASO PEGGIORE/MIGLIORE 
#
# La complessita' temporale dell'algoritmo e' governata dal costo per la
# costruzione della lista di adiacenza e la sua inversa (entrambi Θ(n+m)) e dal
# costo di costruzione di T e P (Θ(n+m)).
# La complessita' spaziale dell'algoritmo e' governata dallo spazio occupato
# dalla lista di adiacenza e la sua inversa.     

# Commenti
# (A): Funzione per la soluzione del Problema della Pianificazione di Attivita' 
#      tramite utilizzo della Programmazione Dinamica su Grafi.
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
#      del grafo. Dato che sappiamo la radice del grafo essere GraphNode(
#      Activity("Origin",0), 0) la instanziamo direttamente senza recuperararla 
#      dalle liste di adiacenza.
# (G): Calcola l'ordine topologico dei nodi, cosi' che i predecessori di
#      ogni nodo vengano elaborati prima del nodo stesso.
# (H): Si scorrono i nodi in ordine topologico, costruendo T e P.
# (I): Per ciascun nodo si scorrono i suoi predecessori (neighbour, value),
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
# (J): Restituisci il vettore di memoizzazione contenente la somma dei valori
#      e il vettore dei padri contenente il cammino massimo trovato.


# Ricostruzione Soluzione (Cammino Critico) da Vettore dei Padri --------------

def rebuildCriticalPath(P):                                 # T(n)
    origin = GraphNode(Activity("Origin", 0), 0)            # Θ(1)
    sink = GraphNode(Activity("Sink", 0), 0)                # Θ(1)
    criticalPath = []                                       # Θ(1)
    node = P[sink]                                          # Θ(1)
    while node != origin:                                   # k*Θ(1)+Θ(1)
        criticalPath.append(node.value)                     # Θ(1)
        node = P[node]                                      # Θ(1)
    criticalPath.reverse()                                  # Θ(k)
    return criticalPath                                     # Θ(1)

# Complessita' Temporale: T(n) = Ω(1), O(n)
# Complessita' Spaziale:  S(n) = Ω(1), O(n)  


" ESEMPI ********************************************************************"
 
"""
ESEMPIO 01
Stiamo pianificando il tour di Roma e abbiamo una lista di luoghi e attivita' 
da prenotare prima della partenza.
Alcuni luoghi e' bene visitarli prima di altri come alcune attivita' e' bene 
farle dopo di altre.
Data la lista delle attivita' e la lista delle dipendenze, determinare il tempo 
minimo per completare il viaggio e i tempi di inizio di ciascuna attivita' / 
visita utilizzando l'algoritmo CPM.
IMPORTANTE!: Si assume che il gruppo possa dividersi, svolgendo in parallelo le 
visite che non dipendono l'una dall'altra.
"""
 
# Lettura delle Attivita' da file di testo esterno
activities = loadActivitiesFromFile("activities.txt")
# Lettura delle Dipendenze da file di testo esterno
dependencies = loadDependenciesFromFile("dependencies.txt")
for i in range(0,len(dependencies)):
    for activity in activities:
        if dependencies[i][0] == activity.name:
            dependencies[i][0] = activity
        if dependencies[i][1] == activity.name:
            dependencies[i][1] = activity
            
# Algoritmo CPM [Θ(n+m)]
t0 = time.perf_counter()
T, P = taskScheduling_CPM(activities, dependencies)
deltat = time.perf_counter() - t0

# Ricostruzione del Cammino Critico, risalendo i padri dal pozzo
origin = GraphNode(Activity("Origin", 0), 0)
sink = GraphNode(Activity("Sink", 0), 0)
criticalPath =rebuildCriticalPath(P)

# Stampa dei risultati
print("\n------------------------------------------------\n"
      "ESEMPIO 01 - Tour di Roma (CPM)\n"
      "------------------------------------------------")
print(f" - Durata minima del viaggio: {T[sink]:.1f} ore")
print(" - Programma (inizio -> fine, in ore dalla partenza):")
for a in sorted(activities, key=lambda a: T[GraphNode(a, 0)]):
    start = T[GraphNode(a, 0)]
    mark = "*" if a in criticalPath else " "
    print(f"   {mark} {start:5.1f} -> {start + a.duration:5.1f}  {a.name}")
print(" - Cammino critico (*): " + " -> ".join(a.name for a in criticalPath))
print(f" - Tempo di Esecuzione: {deltat:.6f} s")