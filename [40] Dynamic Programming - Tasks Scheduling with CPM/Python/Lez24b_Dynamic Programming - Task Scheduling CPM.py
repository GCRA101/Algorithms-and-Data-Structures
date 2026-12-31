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
Se cercassimo il cammino minimo che attraversa il grafo dal nodo sorgente al
nodo pozzo, andremmo a tralasciare tante attivita'. Per minimizzare il cammino
dobbiamo per forza minimizzare anche il numero di nodi attraversati e quindi
andremmo a risolvere un problema diverso.
Il problema di pianificazione delle attivita' richieda che si eseguano TUTTE 
le attivita', il che significa attraversare TUTTI i NODI, NESSUNO ESCLUSO!
Il Cammino Massimo consente quindi di eseguire tutte le attivita' ma
rispettando i vincoli temporali e sequenziali tra di esse, il che significa
attraversare TUTTI gli ARCHI, NESSUNO ESCLUSO!
Andando a sommare tutti i pesi di tutti gli archi, il cammino sara' ovviamente
massimo.

"""


" ALGORITMI *****************************************************************"

# Librerie --------------------------------------------------------------------
import time
import math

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

def loadObjectsFromFile(filePath):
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



# ====================== ALGORITMO di BELLMAN-FORD ============================


# ALGORITMO ITERATIVO di PROGRAMMAZIONE DINAMICA con MEMOIZZAZIONE in Θ(nm)
# ----------------------------------------------------------------------------
''' 
L'algoritmo iterativo di Programmazione Dinamica (con Memoizzazione), al
contrario dell'algoritmo ricorsivo, risolve il problema dal basso verso l'alto
- ovvero risolve prima i sotto-problemi piu' piccoli e poi i piu' grandi.
I sottoproblemi vengono risolti sfruttando direttamente i valori gia' calcolati
e immagazzinati nella tabella/matrice di memoizzazione.
Dato che ogni valore di T[i] e' calcolato in funzione di T[i-1] e t(i-1), 
basta  scorrere iterativamente le caselle del vettore T e della lista di
adiacenza inversa (da cui si ricava il peso dell'arco t(i-1)) per calcolare i 
valori successivi T[i] e,quindi, la soluzione finale.
'''

# Costruzione Lista di Adiacenza del Grafo DAG --------------------------------

def buildDAGAdjList(activities, dependencies):              # T(n,m)       (A)
    adjList = {}                                            # Θ(1)         (B)
    o = GraphNode(Activity("Origin",0), 0)                  # Θ(1)         (C)
    z = GraphNode(Activity("Sink",0), 0)                    # Θ(1)
    adjList[o]=[]                                           # Θ(1)         (D)
    for a in activities:                                    # n*Θ(1)+Θ(1)  (E)
        adjList[o].append(GraphNode(a,0))                   # Θ(1)
        ti= a.duration                                      # Θ(1)
        adjList[GraphNode(a,0)]=[(z,ti)]                    # Θ(1)   
    for ai, aj in dependencies:                             # m*Θ(1)+Θ(1)  (F)
        ti = ai.value.duration                              # Θ(1)
        adjList[GraphNode(ai,0)].append(GraphNode(aj,ti))   # Θ(1)
    adjList[z] = []                                         # Θ(1)         (G)
    return adjList                                          # Θ(1)         (H)

# Complessita' Temporale: T(n,m) = Θ(n+m) - CASO PEGGIORE/MIGLIORE (*)
# Complessita' Spaziale:  S(n,C) = Θ(n+m) - CASO PEGGIORE/MIGLIORE (**)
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

# Cammino Massimo su Grafo DAG ------------------------------------------------
                     
def taskScheduling_Graph_DAG(activities, dependencies):   # T(n,m)         (A)
    adjList = buildDAGAdjList(activities, dependencies)   # Θ(n+m)         (B)
    adjListT = reverseDAGAdjList(adjList)                 # Θ(n+m)         (C)
    P = {key:None for key in adjListT}                    # Θ(n)           (D)
    T = {key:(-1)*math.inf for key in adjListT}           # Θ(n)           (E)
    root = GraphNode(None,0)                              # Θ(1)           (F)
    T[root]=0                                             # Θ(1)
    P[root]=root                                          # Θ(1)
    for node in adjListT:                                 # nΘ(1)+Θ(1)     (G)
        for (neighbour,value) in adjListT[node]:          # k*Θ(1)+Θ(1)    (H)
            if T[neighbour] + value > T[node]:            # Θ(1)
                T[node] = T[neighbour] + value            # Θ(1)
                P[node] = neighbour                       # Θ(1)
    return T, P                                           # Θ(1)           (I)

# Complessita' Temporale: T(n,C)=Θ(n+m)+Θ(n+m)=Θ(n+m) - CASO PEGGIORE/MIGLIORE
# Complessita' Spaziale:  S(n,C)=Θ(n+m)+Θ(n)=Θ(n+m) - CASO PEGGIORE/MIGLIORE 
#
# La complessita' temporale dell'algoritmo e' governata dal costo per la
# costruzione della lista di adiacenza e la sua inversa (entrambi Θ(n+m)) e dal
# costo di costruzione di T e P (Θ(n+m)).
# La complessita' spaziale dell'algoritmo e' governata dallo spazio occupato
# dalla lista di adiacenza e la sua inversa.     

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
