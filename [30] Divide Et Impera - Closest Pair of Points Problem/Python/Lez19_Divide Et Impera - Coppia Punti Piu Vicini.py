# -*- coding: utf-8 -*-
"""
LEZIONE 18a - DIVIDE ET IMPERA - PROBLEMA della COPPIA di PUNTI PIU' VICINI

Divide Et Impera --------------------------------------------------------------
La Tecnica del Divide Et Impera e' una fondamentale tecnica di progettazione
di algoritmi che consiste nello scomporre un problema in sotto-parti piu'
piccole (Divide) fino a che esse non risultano essere risolvibili in modo
semplice in quanto ridotte a sotto-problemi elementari. 
La soluzione del problema globale si ottiene combinando insieme (Impera) tutte
le soluzioni parziali ottenute sui sotto-problemi elementari.

Problema della Coppia di Punti Piu' Vicini ------------------------------------
-- Origini -------------------------------
Il Problema della Coppia di Punti Piu' Vicini e' stato uno dei primi e
principali problemi affrontati dalla Geometria Computazionale, disciplina
emergente negli anni '60-'70.
-- Algoritmo di Forza Bruta --------------
Inizialmente, esso era risolto con un algoritmo di forza bruta che computava
la distanza fra tutte le possibili coppie di punti e ne ritornava il valore
minimo. Questo algoritmo funzionava ma era estremamente inefficiente in termini
di costo computazionale - O(n^2).
-- Algoritmo Divide Et Impera ------------
Nel 1975, Shamos e Hoey inventano un nuovo algoritmo per risolvere il problema
sfruttando la tecnica algoritmica del Divide Et Impera.
Il costo computazionale di questo algoritmo e' O(nlogn)
Di seguito, vediamo sia la formulazione inefficiente che quella efficiente
dell'algoritmo Divide Et Impera per la risoluzione del Problema della Coppia
di Punti piu' Vicini.'
    - Algoritmo Inefficiente in O(n*log^2n)
    - Algoritmo Efficiente in O(n*logn)
    
"""


" ALGORITMI *****************************************************************"

# Librerie --------------------------------------------------------------------
import math

# Classi di utilita' ----------------------------------------------------------

# Object

class Point:
    
    # Costruttore
    def __init__(self, obj, x, y):
        self.obj = obj
        self.x = x
        self.y = y
    
    # Definizione criterio di ordinanemto per strutture dati ordinabili
    # Metodo equivalente a compareTo(...)
    def __lt__(self, altro):
        if self.x != altro.x:
            return self.x < altro.x
        elif self.y != altro.y:
            return self.y < altro.y
    def __le__(self, altro):
            return self.x <= altro.x and self.y <= altro.y
        
    # Definizione criterio di uguaglianza per ricerca in strutture dati
    # Metodo equivalente a equals(...)
    def __eq__(self, altro):
        return (self.obj == altro.obj and 
                self.x == altro.x and
                self.y == altro.y)
    
    # Conversione istanza di classe in stringa
    # Metodo equivalente a ToString()
    def __str__(self):
        return f"{self.obj}_({self.x},{self.y})"
    

# Metodi di Utilita -----------------------------------------------------------

# Algoritmo di Ordinamento MERGESORT

def merge(A, i_primo, i_medio, i_ultimo, key):                # S(n)    (F)
    i = i_primo                                               # Θ(1) 
    j = i_medio + 1                                           # Θ(1) 
    k = 0                                                     # Θ(1) 
    B = [None]*(i_ultimo-i_primo+1)                           # Θ(n) 
    while i<=i_medio and j<=i_ultimo :                        # Ω(n/2) / O(n)
        if key(A[i]) <= key(A[j]):                            # Θ(1)    (G) 
            B[k] = A[i]                                       # Θ(1) 
            i = i + 1                                         # Θ(1) 
        else:                                                 # Θ(1) 
            B[k] = A[j]                                       # Θ(1) 
            j = j + 1                                         # Θ(1) 
        k = k + 1                                             # Θ(1) 
    while i<=i_medio:                                         # O(n/2) / Ω(1)
        B[k] = A[i]                                           # Θ(1) 
        i = i + 1                                             # Θ(1) 
        k = k + 1                                             # Θ(1) 
    while j<= i_ultimo:                                       # O(n/2) / Ω(1)
        B[k] = A[j]                                           # Θ(1) 
        j = j + 1                                             # Θ(1) 
        k = k + 1                                             # Θ(1) 
    k = 0                                                     # Θ(1) 
    for i in range(i_primo, i_ultimo+1):                      # O(n)
        A[i] = B[k]                                           # Θ(1) 
        k = k + 1                                             # Θ(1)
    return
        
# Costo Computazionale: S(n) = Θ(n) - CASO PEGGIORE/MIGLIORE

def mergeSort(A, i_primo, i_ultimo, key):                     # T(n)    (A)
    if i_primo < i_ultimo:                                    # Θ(1)    (B)
        i_medio = (i_primo + i_ultimo)//2                     # Θ(1)    (C)
        mergeSort(A, i_primo, i_medio, key)                   # T(n/2)  (D)
        mergeSort(A, i_medio + 1, i_ultimo, key)              # T(n/2)
        merge(A, i_primo, i_medio, i_ultimo, key)             # Θ(n)    (E)
    return                                                    # Θ(1) 
        
# Equazione di Ricorrenza: T(n) = 2T(n/2) + Θ(n)
#                          T(1) = Θ(1)
# 
# Costo Computazionale: T(n) = Θ(nlogn)

# Commenti
# (A): In questo caso, il mergeSort, in aggiunta agli input standard (ovvero
#      il vettore da ordinare in loco, l'indice di inizio e l'indice di fine),
#      prende in input una funzione key che verra' passata in input sotto
#      forma di funzione lambda. In base a come questa viene definita, la 
#      si utilizzera' per cambiare il criterio di ordinamento degli oggetti
#      contenuti all'interno del vettore. 
#      E' l'equivalente in java, del passare in input al metodo sort() una
#      istanza di interfaccia funzionale Comparator definita tramite funzione
#      lambda.
# (B): Se gli indici estremi coincidono, siamo nel caso base (sottovettore di
#      dimensione unitaria) e si chiude subito la funzione. Altrimenti, si
#      eseguono i passi ricorsivi.
# (C): Si calcola l'indice medio in cui dividere il vettore
# (D): Si chiama ricorsivamente la funzione mergeSort sui due sotto-vettori
#      sx e dx ripsettivamente. 
#      IMPORTANTE! In questo caso particolare, si passa come input, anche la
#      funzione lambda key che consente di modificare il criterio di
#      ordinamento.
# (E): Si esegue la fusione dei due sotto-vettori ordinati sx e destro
# (F): La funzione merge costruisce un vettore ausiliario B in cui copia
#      uno ad uno gli elementi contenuti nei due sottovettori ordinati.
#      Ottenuto il vettore globale ordinato in B, va poi a ricopiare gli
#      elementi ordinati in A nelle corrispondenti posizioni.
# (G): Con key = lambda point: point.x oppure key = lambda point: point.y,
#      l'espressione key(A[i]) <= key(A[j]) andra' a confrontare i due elementi
#      del vettore in base al loro valore di x o di y a seconda di come key
#      e' stata definita dall'utente.



# ============= ALGORITMO della COPPIA di PUNTI PIU' VICINI ==================


# ALGORITMO RICORSIVO in O(nlog^2n)
# ----------------------------------------------------------------------------
''' 
L'algoritmo procede secondo i seguenti passi successivi
1) Ordinamento dei punti rispetto all'asse X + Divisione in 2 Parti
2) Chiamata ricorsiva dell'algoritmo su entrambe le parti + Calcolo minimo δ
3) Costruzione PL + Ordinamento dei punti rispetto all'asse Y
4) Calcolo della minima distanza delle coppie di punti in PL

Il costo computazionale dell'algoritmo e' determinato dal costo computazionale
dell'ordinamento dei punti (al piu' n) contenuti in PL rispetto alle Y.
Dato che tale ordinamento viene eseguito sull'intera lista di punti contenuti
in PL, il costo computazionale corrispondente risulta essere O(nlogn) e cio'
rende il costo computazionale dell'algoritmo T(n)=O(nlog^2n)'
'''

# Funzione Ausiliaria per calcolo distanza fra due punti ----------------------
def dist2Points(p01, p02):                                  # T(n)        (O)
    return math.sqrt(abs(p01.x-p02.x)**2+
                     abs(p01.y-p02.y)**2)                   # Θ(1) 

# Costo Computazionale: T(n) = Θ(1)


# Funzione Ausiliaria per calcolo distanza minima da vettore di punti ---------
def minDistance(P):                                         # T(n)        (D)
    minDist = math.inf                                      # Θ(1) 
    coppiaMin = []                                          # Θ(1) 
    for i in range(0,len(P)):                               # n*Θ(1)+Θ(1) 
        if i + 1 == len(P): j = 0                           # Θ(1) 
        else: j = i + 1                                     # Θ(1) 
        distance = math.sqrt(abs(P[j].x-P[j-1].x)**2+
                             abs(P[j].y-P[j-1].y)**2)       # Θ(1) 
        if minDist > distance:                              # Θ(1) 
            minDist = distance                              # Θ(1) 
            coppiaMin = [P[j],P[j-1]]                       # Θ(1) 
    return minDist, coppiaMin                               # Θ(1) 

# Costo Computazionale: T(n) = Θ(n)

        
# Funzione Ricorsiva Divide Et Impera -----------------------------------------
def closestPairOfPoints_01_Recurs(P):                       # T(n)
    n = len(P)                                              # Θ(1)        (C)
    if n<=3:                                                # Θ(1)        (D)
        return minDistance(P)                               # Θ(1)
    m = n//2                                                # Θ(1)
    PS = P[0:m+1]                                           # Θ(n)        (E)
    PD = P[m+1:n+1]                                         # Θ(n)
    L = P[m].x                                              # Θ(1)        (F)
    deltaS, coppiaS = closestPairOfPoints_01_Recurs(PS)     # T(n/2)      (G)
    deltaD, coppiaD = closestPairOfPoints_01_Recurs(PD)     # T(n/2)      (H)
    delta = min(deltaS, deltaD)                             # Θ(1)        (I)
    if delta == deltaS:                                     # Θ(1) 
        coppiaMin = coppiaS                                 # Θ(1) 
    else:                                                   # Θ(1) 
        coppiaMin = coppiaD                                 # Θ(1) 
    PL = []                                                 # Θ(1)        (J)
    for point in P:                                         # Θ(n)        (K)
        if point.x > L-delta and point.x < L+delta :        # Θ(1)
                PL.append(point)                            # Θ(1)
    k = len(PL)                                             # Θ(1)        (L)
    mergeSort(PL, 0, len(PL)-1, key=lambda pp: pp.y)        # Θ(nlogn)    (M)                                            
    for i in range(0,k):                                    # n*Θ(1)+Θ(1) (N)
        j = i + 1                                           # Θ(1)
        while j<=k and PL[j].y < PL[i].y + delta:           # 7*Θ(1)+Θ(1) (O)
            dist = dist2Points(PL[j],PL[i])                 # Θ(1)
            if (dist < delta):                              # Θ(1)
                delta = dist                                # Θ(1)
                coppiaMin = [PL[j],PL[i]]                   # Θ(1)
            j += 1                                          # Θ(1)
    return delta, coppiaMin                                 # Θ(1)

# Costo Computazionale: T(n) = Θ(1)+n*[(n-i)*Θ(j-i)] = Θ(n^3)
#   T(n) = Σ_{i=0}^{n-1} Σ_{j=i}^{n-1} Θ(j-i+1) = Θ(n(n+1)(n+2)/6) = Θ(n^3)


# Funzione main ---------------------------------------------------------------
def closestPairOfPoints_01(P):                              # T(n)
    mergeSort(P, 0, len(P)-1, key=lambda pp: pp.x)          # Θ(nlogn)    (A)
    return closestPairOfPoints_01_Recurs(P)                 # Θ(nlogn)    (B)

# Costo Computazionale: T(n) = Θ(nlogn)

# Commenti
# (A): Si esegue l'ordinamento del vettore dei punti in punti sulla base della
#      loro coordinata x. Passando in input la funzione lambda key definita
#      come pp: pp.x, il mergeSort e' in grado di eseguire l'ordinamento sulla
#      base dei valori delle x degli oggetti contenuti nel vettore.
# (B): Si chiama la funzione ricorsiva per la ricerca della coppia di punti
#      avente distanza reciproca minima.
#      La funzione ritorna sia la distanza minima che la coppia di punti
#      corrispondenti.
# (C): Si calcola il numero di punti/oggetti contenuti nel vettore P.
#      In teoria il costo di tale operazione su un vettore/lista sarebbe Θ(n)
#      ma operando su un vettore Python, esso ha un attributo che contiene
#      gia' il valore della lunghezza e si aggiorna automaticamente - quindi
#      il costo per ricavare la lunghezza del vettore e' costante: Θ(1). 
# (D): Se il numero di punti contenuti in P e' <=3, siamo al CASO BASE.
#      Si calcola quindi la distanza minima tra le coppie di punti (max 3) e la
#      si restituisce in output insieme alla coppia di punti corrispondente.
# (E): Si costruiscono i due sotto-vettori PS e PD contenenti rispettivamente
#      la meta' sinistra e la meta' destra dei punti di P secondo l'ordine 
#      crescente della loro coordinata x.
# (F): Si determina la coordinata x della linea divisoria L fra le due meta'
#      semplicemente estraendo la coordinata x del punto medio P[m]
# (G): Si chiama ricorsivamente la funzione sul sotto-vettore PS.
#      Questa ritorna, come output, la distanza minima deltaS fra i punti a sx
#      della linea L e la corrispondente coppia di punti coppiaS.
# (H): Si chiama ricorsivamente la funzione sul sotto-vettore PD.
#      Questa ritorna, come output, la distanza minima deltaD fra i punti a dx
#      della linea L e la corrispondente coppia di punti coppiaD.
# (I): Tra deltaS e deltaD, teniamo il minimo dei due e la corrispondente
#      coppia di punti.
# (J): Si inizializza PL come una lista
# (K): Si scorrono tutti i punti contenuti in P e si salvano in PL solo quelli
#      che sono contenuti all'interno della fascia verticale di spessore
#      L+/-delta.
# (L): Si determina il numero di punti contenuti all'interno della fascia
#      verticale PL (k sara' al piu' = n).
#      Ancora una volta, anche se teoricamente il costo dell'operazione sarebbe
#      Θ(n), in realta', usando vettori Python, essa ha costo costante Θ(1).
# (M): Si esegue l'ordinamento dei punti in contenuti in PL sulla base della
#      loro coordinata y. Passando in input la funzione lambda key definita
#      come pp: pp.y, il mergeSort e' in grado di eseguire l'ordinamento sulla
#      base dei valori delle y degli oggetti contenuti nel vettore.
# (N): Si scorrono tutti i punti contenuti in PL uno ad uno e, per ciascuno di
# (O)  essi, si calcolano le distanze fra di esso e qualunque altro punto
#      contenuto nella fascia 2deltaxdelta. Si aggiorna quindi il valore della
#      distanza minima finale e la corrispondente coppia di punti piu' vicini.




# ALGORITMO RICORSIVO in O(nlogn)
# ----------------------------------------------------------------------------
''' 
L'algoritmo procede secondo i seguenti passi successivi
1) Ordinamento dei punti rispetto all'asse X + Divisione in 2 Parti
2) Chiamata ricorsiva dell'algoritmo su entrambe le parti + Calcolo minimo δ
3) Costruzione PL + Ordinamento dei punti rispetto all'asse Y
4) Calcolo della minima distanza delle coppie di punti in PL

Il costo computazionale dell'algoritmo e' determinato dal costo computazionale
dell'ordinamento dei punti (al piu' n) contenuti in PL rispetto alle Y.
Dato che tale ordinamento viene eseguito sull'intera lista di punti contenuti
in PL, il costo computazionale corrispondente risulta essere O(nlogn) e cio'
rende il costo computazionale dell'algoritmo T(n)=O(nlog^2n)'
'''
        
# Funzione Ricorsiva Divide Et Impera -----------------------------------------
def closestPairOfPoints_02_Recurs(P):                       # T(n)
    n = len(P)                                              # Θ(1)        (C)
    if n<=3:                                                # Θ(1)        (D)
        mergeSort(P, 0, len(P)-1, key=lambda pp: pp.y)      # Θ(3log3)    (#)
        return minDistance(P)                               # Θ(1)
    m = n//2                                                # Θ(1)
    PS = P[0:m+1]                                           # Θ(n)        (E)
    PD = P[m+1:n+1]                                         # Θ(n)
    L = P[m].x                                              # Θ(1)        (F)
    deltaS, coppiaS = closestPairOfPoints_02_Recurs(PS)     # T(n/2)      (G)
    deltaD, coppiaD = closestPairOfPoints_02_Recurs(PD)     # T(n/2)      (H)
    delta = min(deltaS, deltaD)                             # Θ(1)        (I)
    if delta == deltaS:                                     # Θ(1) 
        coppiaMin = coppiaS                                 # Θ(1) 
    else:                                                   # Θ(1) 
        coppiaMin = coppiaD                                 # Θ(1)
    merge(P, 0, m, n, key=lambda pp: pp.y)                  # Θ(n)        (##)
    PL = []                                                 # Θ(1)        (J)
    for point in P:                                         # Θ(n)        (K)
        if point.x > L-delta and point.x < L+delta :        # Θ(1)
                PL.append(point)                            # Θ(1)
    k = len(PL)                                             # Θ(1)        (L)                                           
    for i in range(0,k):                                    # n*Θ(1)+Θ(1) (N)
        j = i + 1                                           # Θ(1)
        while j<=k and PL[j].y < PL[i].y + delta:           # 7*Θ(1)+Θ(1) (O)
            dist = dist2Points(PL[j],PL[i])                 # Θ(1)
            if (dist < delta):                              # Θ(1)
                delta = dist                                # Θ(1)
                coppiaMin = [PL[j],PL[i]]                   # Θ(1)
            j += 1                                          # Θ(1)
    return delta, coppiaMin                                 # Θ(1)

# Costo Computazionale: T(n) = Θ(1)+n*[(n-i)*Θ(j-i)] = Θ(n^3)
#   T(n) = Σ_{i=0}^{n-1} Σ_{j=i}^{n-1} Θ(j-i+1) = Θ(n(n+1)(n+2)/6) = Θ(n^3)


# Funzione main ---------------------------------------------------------------
def closestPairOfPoints_02(P):                              # T(n)
    mergeSort(P, 0, len(P)-1, key=lambda pp: pp.x)          # Θ(nlogn)    (A)
    return closestPairOfPoints_02_Recurs(P)                 # Θ(nlogn)    (B)

# Costo Computazionale: T(n) = Θ(nlogn)

# Commenti
# (A): Si esegue l'ordinamento del vettore dei punti in punti sulla base della
#      loro coordinata x. Passando in input la funzione lambda key definita
#      come pp: pp.x, il mergeSort e' in grado di eseguire l'ordinamento sulla
#      base dei valori delle x degli oggetti contenuti nel vettore.
# (B): Si chiama la funzione ricorsiva per la ricerca della coppia di punti
#      avente distanza reciproca minima.
#      La funzione ritorna sia la distanza minima che la coppia di punti
#      corrispondenti.
# (C): Si calcola il numero di punti/oggetti contenuti nel vettore P.
#      In teoria il costo di tale operazione su un vettore/lista sarebbe Θ(n)
#      ma operando su un vettore Python, esso ha un attributo che contiene
#      gia' il valore della lunghezza e si aggiorna automaticamente - quindi
#      il costo per ricavare la lunghezza del vettore e' costante: Θ(1). 
# (D): Se il numero di punti contenuti in P e' <=3, siamo al CASO BASE.
#      Si calcola quindi la distanza minima tra le coppie di punti (max 3) e la
#      si restituisce in output insieme alla coppia di punti corrispondente.
# (E): Si costruiscono i due sotto-vettori PS e PD contenenti rispettivamente
#      la meta' sinistra e la meta' destra dei punti di P secondo l'ordine 
#      crescente della loro coordinata x.
# (F): Si determina la coordinata x della linea divisoria L fra le due meta'
#      semplicemente estraendo la coordinata x del punto medio P[m]
# (G): Si chiama ricorsivamente la funzione sul sotto-vettore PS.
#      Questa ritorna, come output, la distanza minima deltaS fra i punti a sx
#      della linea L e la corrispondente coppia di punti coppiaS.
# (H): Si chiama ricorsivamente la funzione sul sotto-vettore PD.
#      Questa ritorna, come output, la distanza minima deltaD fra i punti a dx
#      della linea L e la corrispondente coppia di punti coppiaD.
# (I): Tra deltaS e deltaD, teniamo il minimo dei due e la corrispondente
#      coppia di punti.
# (J): Si inizializza PL come una lista
# (K): Si scorrono tutti i punti contenuti in P e si salvano in PL solo quelli
#      che sono contenuti all'interno della fascia verticale di spessore
#      L+/-delta.
# (L): Si determina il numero di punti contenuti all'interno della fascia
#      verticale PL (k sara' al piu' = n).
#      Ancora una volta, anche se teoricamente il costo dell'operazione sarebbe
#      Θ(n), in realta', usando vettori Python, essa ha costo costante Θ(1).
# (N): Si scorrono tutti i punti contenuti in PL uno ad uno e, per ciascuno di
# (O)  essi, si calcolano le distanze fra di esso e qualunque altro punto
#      contenuto nella fascia 2deltaxdelta. Si aggiorna quindi il valore della
#      distanza minima finale e la corrispondente coppia di punti piu' vicini.
# (#): Si esegue l'ordinamento dei max 3 punti contenuti in P nel caso base
#      in funzione delle loro coordinate y. Dato che il numero dei punti e'
#      piccolo e costante (e' sempre al massimo 3, qualunque sia il valore
#      totale di n), il costo per ordinarli (usando il mergesort, per esempio)
#      e' costante.
# (##):Anziche' eseguire l'ordinamento tramite mergesort di tutti i punti
#      contenuti in PL, basta eseguire il merge su PS e PD.
#      Eseguendo l'ordinamento su y gia' in tutti i casi base (vei (#)),
#      possiamo essere certi che PS e PD sono gia' essi stessi ordinati su y
#      e quindi PL ordinato su y si ottiene semplicemente chiamando su di essi
#      la sotto-funzione merge del mergeSort.
