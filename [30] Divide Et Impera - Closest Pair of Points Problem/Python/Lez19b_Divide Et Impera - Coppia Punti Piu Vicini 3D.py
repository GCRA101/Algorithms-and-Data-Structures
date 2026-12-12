# -*- coding: utf-8 -*-
"""
LEZIONE 19b - DIVIDE ET IMPERA - PROBLEMA della COPPIA di PUNTI PIU' VICINI
Versione in 3D ----------------------------------------------------------------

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
Inizialmente, il problema era risolto con un algoritmo di forza bruta che 
computava la distanza fra tutte le possibili coppie di punti e ne ritornava il 
valore minimo. 
Questo algoritmo funzionava ma era estremamente inefficiente in termini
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
import time
import math

# Classi di utilita' ----------------------------------------------------------

# Object

class Point:
    
    # Costruttore
    def __init__(self, obj, x, y, z):
        self.obj = obj
        self.x = x
        self.y = y
        self.z = z
    
    # Definizione criterio di ordinanemto per strutture dati ordinabili
    # Metodo equivalente a compareTo(...)
    def __lt__(self, altro):
        if self.x != altro.x:
            return self.x < altro.x
        elif self.y != altro.y:
            return self.y < altro.y
        elif self.z != altro.z:
            return self.z < altro.z
    def __le__(self, altro):
            return self.x <= altro.x and \
                self.y <= altro.y and self.z <= altro.z
        
    # Definizione criterio di uguaglianza per ricerca in strutture dati
    # Metodo equivalente a equals(...)
    def __eq__(self, altro):
        return (self.obj == altro.obj and 
                self.x == altro.x and self.y == altro.y and self.z == altro.z)
    
    # Conversione istanza di classe in stringa
    # Metodo equivalente a ToString()
    def __str__(self):
        return f"{self.obj}_({self.x},{self.y},{self.z})"
    

# Metodi di Utilita -----------------------------------------------------------

# Caricamento punti da file di testo

def loadPointsFromFile(filePath):
    punti = []                                                          # (A)
    with open(filePath, encoding="utf-8") as f:                         # (B)
        for i, riga in enumerate(f, start=1):                           # (C)
            riga = riga.strip()
            if not riga:
                continue
            x_str, y_str, z_str = riga.strip("()").split(",")
            punti.append(Point(f"P{i}", float(x_str), 
                               float(y_str), float(z_str)))
    return punti

# Commenti
# (A): Inizializza il vettore contenente i punti
# (B): Apri il file di testo al filePath
# (C): Scorri il contenuto riga per riga + salta alla iterazione successiva
#      se la riga e' vuota + estrai le coordinate x, y e z eseguendo 
#      l'operazione split in corrispondenza dei caratteri "()","," + crea 
#      nuova istanza della classe Point e aggiungila al vettore punti.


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


# ALGORITMO ITERATIVO di FORZA BRUTA in O(n^2)
# ----------------------------------------------------------------------------
'''
L'algoritmo calcola per ciascun punto la distanza da tutti gli altri punti
contenuti nel vettore in input tenendo traccia della distanza minima e della
corrispondente coppia di punti.
L'algortimo, pur risolvendo il problema computazionale, risulta estremamente
inefficiente con costo computazionale O(n^2)'
'''

def closestPairOfPoints_BruteForce(P):
    if len(P) < 2:                                                  # (A)
        return math.inf, None
    distMin = math.inf                                              # (B)
    coppiaMin = None
    for i in range(0,len(P)):                                       # (C)
        for j in range(i+1, len(P)):
            dist = math.sqrt(abs(P[i].x-P[j].x)**2+
                             abs(P[i].y-P[j].y)**2+
                             abs(P[i].z-P[j].z)**2) 
            if distMin > dist:                                      # (D)
                distMin = dist
                coppiaMin = [P[i],P[j]]
    coppiaMin.sort(key=lambda p: p.obj)                             # Θ(1)
    return distMin, coppiaMin
        
# Commenti
# (A): Se il vettore di punti in input ha lunghezza inferiore a due (un punto
#      solo) si ritorna distMin = inf e coppiaMin = None senza proseguire oltre
# (B): Si inizializzano le variabili di output distMin e coppiaMin
# (C): Si scorrono tutti i punti uno ad uno (ciclo for esterno) e, per ciascuno
#      si calcola la distanza da tutti i punti che lo seguono all'interno del
#      vettore.
# (D): Se la distanza calcolata e' piu' piccola della distanza minima
#      registrata fino a quel punto, se ne aggiorna il valore e la coppia
#      minima corrispondente.


# ALGORITMO RICORSIVO in O(nlog^2n)
# ----------------------------------------------------------------------------
''' 
L'algoritmo procede secondo i seguenti passi successivi
1) Ordinamento dei punti rispetto all'asse X + Divisione in 2 Parti
2) Ordinamento dei punti rispetto all'asse Y + Divisione in ulteriori 2 Parti
3) Chiamata ricorsiva dell'algoritmo sulle 4 sotto-Parti + Calcolo minimo δ
4) Costruzione PL + Ordinamento dei punti rispetto all'asse Z
5) Calcolo della minima distanza delle coppie di punti in PL

Il costo computazionale dell'algoritmo e' determinato dal costo computazionale
dell'ordinamento dei punti (al piu' n) contenuti in PL rispetto alle Z.
Dato che tale ordinamento viene eseguito sull'intera lista di punti contenuti
in PL, il costo computazionale corrispondente risulta essere O(nlogn) e cio'
rende il costo computazionale dell'algoritmo T(n)=O(nlog^2n)'
'''

# Funzione Ausiliaria per calcolo distanza fra due punti ----------------------
def dist2Points(p01, p02):                                  # T(n)        (P)
    return math.sqrt(abs(p01.x-p02.x)**2+
                     abs(p01.y-p02.y)**2+
                     abs(p01.z-p02.z)**2)                   # Θ(1) 

# Costo Computazionale: T(n) = Θ(1)


# Funzione Ausiliaria per calcolo distanza minima da vettore di punti ---------
def minDistance(P):                                         # T(n)        (D)
    if len(P) < 2:                                          # Θ(1) 
        return math.inf, None                               # Θ(1) 
    minDist = math.inf                                      # Θ(1) 
    coppiaMin = []                                          # Θ(1) 
    for i in range(0,len(P)):                               # n*Θ(1)+Θ(1) 
        if i + 1 == len(P): j = 0                           # Θ(1) 
        else: j = i + 1                                     # Θ(1) 
        distance = math.sqrt(abs(P[j].x-P[j-1].x)**2+
                             abs(P[j].y-P[j-1].y)**2+
                             abs(P[j].z-P[j-1].z)**2)       # Θ(1) 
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
    # Ordinamento dei punti rispetto all'asse X
    mergeSort(P, 0, len(P)-1, key=lambda pp: pp.x)          # Θ(nlogn)    (E)
    # Divisione in 2 Parti
    m = n//2                                                # Θ(1)        (F)
    Lx = P[m-1].x                                           # Θ(1)
    Psx = P[0:m]                                            # Θ(n)
    Pdx = P[m:n+1]                                          # Θ(n)
    # Divisione in ulteriori 2 Parti
    mergeSort(Psx, 0, len(Psx)-1, key=lambda pp: pp.y)      # Θ(nlogn)    (G)
    mergeSort(Pdx, 0, len(Pdx)-1, key=lambda pp: pp.y)      # Θ(nlogn) 
    m = m//2                                                # Θ(1)        (H)
    Lysx = Psx[m-1].y                                       # Θ(1)
    Lydx = Pdx[m-1].y                                       # Θ(1)
    P01 = Psx[:m]                                           # Θ(n)
    P02 = Psx[m:]                                           # Θ(n)
    P03 = Pdx[:m]                                           # Θ(n)
    P04 = Pdx[m:]                                           # Θ(n)
    # Chiamata ricorsiva dell'algoritmo sulle 4 sotto-Parti
    delta01, coppia01 = closestPairOfPoints_01_Recurs(P01)  # T(n/4)      (I)
    delta02, coppia02 = closestPairOfPoints_01_Recurs(P02)  # T(n/4)
    delta03, coppia03 = closestPairOfPoints_01_Recurs(P03)  # T(n/4)
    delta04, coppia04 = closestPairOfPoints_01_Recurs(P04)  # T(n/4)
    # Calcolo minimo δ
    delta = min(delta01, delta02, delta03, delta04)         # Θ(1)        (J)
    match delta:                                            # Θ(1)  
        case x if x == delta01:                             # Θ(1)  
            coppiaMin = coppia01                            # Θ(1)  
        case x if x == delta02:                             # Θ(1)  
            coppiaMin = coppia02                            # Θ(1)  
        case x if x == delta03:                             # Θ(1)  
            coppiaMin = coppia03                            # Θ(1)  
        case x if x == delta04:                             # Θ(1)  
            coppiaMin = coppia04                            # Θ(1)  
    # Costruzione PL
    PL = []                                                 # Θ(1)        (K)
    for point in P:                                         # Θ(n)        (L)
        if (abs(point.x - Lx)   < delta or
            (point.x < Lx and abs(point.y - Lysx) < delta) or  
            (point.x > Lx and abs(point.y - Lydx) < delta)):# Θ(1)
                PL.append(point)                            # Θ(1)
    k = len(PL)                                             # Θ(1)        (M)
    # Ordinamento dei punti rispetto all'asse Z
    mergeSort(PL, 0, len(PL)-1, key=lambda pp: pp.z)        # Θ(nlogn)    (N)
    # Calcolo della minima distanza delle coppie di punti in PL                                            
    for i in range(0,k-1):                                  # n*Θ(1)+Θ(1) (O)
        j = i + 1                                           # Θ(1)
        while j < k and PL[j].z < PL[i].z + delta:          # (P)
            dist = dist2Points(PL[j],PL[i])                 # Θ(1)
            if (dist < delta):                              # Θ(1)
                delta = dist                                # Θ(1)
                coppiaMin = [PL[j],PL[i]]                   # Θ(1)
            j += 1                                          # Θ(1)
    return delta, coppiaMin                                 # Θ(1)

# Costo Computazionale: T(n) = 4*T(n/4) + Θ(nlogn) => Ω(nlog^2n) / O(n^2)
#   I mergeSort su P, Psx, Pdx e PL costano sempre Θ(nlogn) a ogni chiamata,
#   quindi, per qualunque input: T(n) = Ω(nlog^2n)  (2o caso del Teorema
#   Master con a=b=4 e k=1).
#   Se la finestra z contiene un numero limitato di punti per ogni i
#   (tipico per punti sparsi/casuali): T(n) = Θ(nlog^2n).
#   Nel caso peggiore (fasce con molti punti): T(n) = O(n^2).

# Funzione main ---------------------------------------------------------------
def closestPairOfPoints_01(P):                              # T(n) 
    distMin, coppiaMin = closestPairOfPoints_01_Recurs(P)   # Θ(nlog^2n)  (A)
    if coppiaMin:                                           # Θ(1)
        coppiaMin.sort(key=lambda p: p.obj)                 # Θ(1)        (B)
    return distMin, coppiaMin                               # Θ(1)

# Costo Computazionale: T(n) = 4*T(n/4) + Θ(nlogn) => Ω(nlog^2n) / O(n^2)

# Commenti
# (A): Si chiama la funzione ricorsiva per la ricerca della coppia di punti
#      avente distanza reciproca minima.
#      La funzione ritorna sia la distanza minima che la coppia di punti
#      corrispondenti.
# (B): Si ordina la coppia di punti a distanza minima sulla base della regola
#      di ordinamento del loro attributo obj. Scelta basata solo da esigenze
#      di ordine/stile - nessun motivo pratico specifico
# (C): Si calcola il numero di punti/oggetti contenuti nel vettore P.
#      In teoria il costo di tale operazione su un vettore/lista sarebbe Θ(n)
#      ma operando su un vettore Python, esso ha un attributo che contiene
#      gia' il valore della lunghezza e si aggiorna automaticamente - quindi
#      il costo per ricavare la lunghezza del vettore e' costante: Θ(1). 
# (D): Se il numero di punti contenuti in P e' <=3, siamo al CASO BASE.
#      Si calcola quindi la distanza minima tra le coppie di punti (max 3) e la
#      si restituisce in output insieme alla coppia di punti corrispondente.
# (E): Si esegue l'ordinamento del vettore dei punti sulla base della
#      loro coordinata x. Passando in input la funzione lambda key definita
#      come pp: pp.x, il mergeSort e' in grado di eseguire l'ordinamento sulla
#      base dei valori delle x degli oggetti contenuti nel vettore.
# (F): Si costruiscono i due sotto-vettori PS e PD contenenti rispettivamente
#      la meta' sinistra e la meta' destra dei punti di P secondo l'ordine 
#      crescente della loro coordinata x.
# (G): Si ordinano i sotto-vettori Psx e Pdx rispetto alle Y.
# (H): Si dimezza ulteriormente l'indice m e si calcola la coordinata y del
#      punto medio di entrambi i sottovettori Psx e Pdx. Essi contengono lo 
#      stesso numero di punti (con al piu' un'unita' di differenza) ma questi 
#      possono avere valori di y ben diversi.
#      Per questo dobbiamo calcolare separatamente il valore della y del punto
#      medio per entrambi.
#      Otteniamo cosi Lysx e Lydx che definiscono i piani di divisione dei punti
#      contenuti rispettivamente in Psx e Pdx. Questi ovviamente possono NON
#      essere coincidenti.
#      Si suddividono infine i sotto-vettori Psx e Pdx nelle corrispondenti
#      meta' P01, P02, P03 e P04.
# (I): Si chiama ricorsivamente la funzione sui sotto-vettori P01,P02,P03,P04.
#      Questa ritorna, come output, le 4 distanze minime fra tutti i punti
#      contenuti rispettivamente nei quattro sotto-vettori.
# (J): Tra le 4 distanze ricavate, teniamo la minima.
# (K): Si inizializza PL come una lista
# (L): Si scorrono tutti i punti contenuti in P e si salvano in PL solo quelli
#      che sono contenuti all'interno della volume verticale a quattro bracci
#      delimitato dai piani paralleli a Lx, Lysx e Lydx a distanza +/-delta.
# (M): Si determina il numero di punti contenuti all'interno del volume
#      verticale PL (k sara' al piu' = n).
#      Ancora una volta, anche se teoricamente il costo dell'operazione sarebbe
#      Θ(n), in realta', usando vettori Python, essa ha costo costante Θ(1).
# (N): Si esegue l'ordinamento dei punti in contenuti in PL sulla base della
#      loro coordinata z. Passando in input la funzione lambda key definita
#      come pp: pp.z, il mergeSort e' in grado di eseguire l'ordinamento sulla
#      base dei valori delle z degli oggetti contenuti nel vettore.
# (O): Si scorrono tutti i punti contenuti in PL uno ad uno e, per ciascuno di
# (P)  essi, si calcolano le distanze fra di esso e qualunque altro punto
#      contenuto nel volume PL avente una coordinata zj delimitata da zi e
#      zi+delta.
#      IMPORTANTE! Al contrario del caso 2D non e' possibile limitare
#      superiormente il numero dei punti considerati (i.e. 8 nel caso 2D).
#      Nel parallelepipedo interno a PL di dimensioni Lx+/-delta e Ly+/-delta 
#      si hanno al massimo 32 punti ma nelle fasce di spessore 2delta
#      parallele ai piani Lx, Lysx e Lydx il numero massimo di punti e'
#      arbitrario.
#      Si aggiorna quindi il valore della distanza minima finale e la 
#      corrispondente coppia di punti piu' vicini.




# ALGORITMO RICORSIVO in O(nlog^2n)
# ----------------------------------------------------------------------------
''' 
L'algoritmo procede secondo i seguenti passi successivi
1) Ordinamento dei punti rispetto all'asse X + Divisione in 2 Parti
2) Ordinamento dei punti rispetto all'asse Y + Divisione in ulteriori 2 Parti
3) Chiamata ricorsiva dell'algoritmo sulle 4 sotto-Parti + Calcolo minimo δ
4) Costruzione PL + Ordinamento dei punti rispetto all'asse Z
5) Calcolo della minima distanza delle coppie di punti in PL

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
        mergeSort(P, 0, len(P)-1, key=lambda pp: pp.z)      # Θ(3log3)    (#)
        return minDistance(P)                               # Θ(1)
    # Ordinamento dei punti rispetto all'asse X
    mergeSort(P, 0, len(P)-1, key=lambda pp: pp.x)          # Θ(nlogn)    (E)
    # Divisione in 2 Parti
    m1 = n//2                                               # Θ(1)        (F)
    Lx = P[m1-1].x                                          # Θ(1)
    Psx = P[0:m1]                                           # Θ(n)
    Pdx = P[m1:n+1]                                         # Θ(n)
    # Divisione in ulteriori 2 Parti
    mergeSort(Psx, 0, len(Psx)-1, key=lambda pp: pp.y)      # Θ(nlogn)    (G)
    mergeSort(Pdx, 0, len(Pdx)-1, key=lambda pp: pp.y)      # Θ(nlogn)
    m2 = m1//2                                              # Θ(1)        (H)
    Lysx = Psx[m2-1].y                                      # Θ(1)  
    Lydx = Pdx[m2-1].y                                      # Θ(1)  
    P01 = Psx[:m2]                                          # Θ(n/2)
    P02 = Psx[m2:]                                          # Θ(n/2)
    P03 = Pdx[:m2]                                          # Θ(n/2)
    P04 = Pdx[m2:]                                          # Θ(n/2)
    # Chiamata ricorsiva dell'algoritmo sulle 4 sotto-Parti
    delta01, coppia01 = closestPairOfPoints_02_Recurs(P01)  # T(n/4)      (I)
    delta02, coppia02 = closestPairOfPoints_02_Recurs(P02)  # T(n/4)
    delta03, coppia03 = closestPairOfPoints_02_Recurs(P03)  # T(n/4)
    delta04, coppia04 = closestPairOfPoints_02_Recurs(P04)  # T(n/4)
    # Calcolo minimo δ
    delta = min(delta01, delta02, delta03, delta04)         # Θ(1)        (J)
    match delta:                                            # Θ(1)  
        case x if x == delta01:                             # Θ(1)  
            coppiaMin = coppia01                            # Θ(1)  
        case x if x == delta02:                             # Θ(1)  
            coppiaMin = coppia02                            # Θ(1)  
        case x if x == delta03:                             # Θ(1)  
            coppiaMin = coppia03                            # Θ(1)  
        case x if x == delta04:                             # Θ(1)  
            coppiaMin = coppia04                            # Θ(1)
    # Ordinamento vettore P tramite funzione Merge
    Psx[:m2] = P01                                          # Θ(n/4)      (##)
    Psx[m2:] = P02                                          # Θ(n/4)
    Pdx[:m2] = P03                                          # Θ(n/4)
    Pdx[m2:] = P04                                          # Θ(n/4)
    merge(Psx, 0, m2-1, len(Psx)-1, key=lambda pp: pp.z)    # Θ(n)
    merge(Pdx, 0, m2-1, len(Pdx)-1, key=lambda pp: pp.z)    # Θ(n)
    P[0:m1] = Psx                                           # Θ(n/2)
    P[m1:n+1] = Pdx                                         # Θ(n/2)
    merge(P, 0, m1-1, n-1, key=lambda pp: pp.z)             # Θ(n)
    # Costruzione PL
    PL = []                                                 # Θ(1)        (K)
    for point in P:                                         # Θ(n)        (L)
        if (abs(point.x - Lx)   < delta or
            (point.x < Lx and abs(point.y - Lysx) < delta) or  
            (point.x > Lx and abs(point.y - Lydx) < delta)):# Θ(1)
                PL.append(point)                            # Θ(1)
    k = len(PL)                                             # Θ(1)        (M)
    # Calcolo della minima distanza delle coppie di punti in PL
    for i in range(0,k-1):                                  # n*Θ(1)+Θ(1) (O)
        j = i + 1                                           # Θ(1)
        while j < k and PL[j].z < PL[i].z + delta:          # (P)
            dist = dist2Points(PL[j],PL[i])                 # Θ(1)
            if (dist < delta):                              # Θ(1)
                delta = dist                                # Θ(1)
                coppiaMin = [PL[j],PL[i]]                   # Θ(1)
            j += 1                                          # Θ(1)
    return delta, coppiaMin                                 # Θ(1)

# Costo Computazionale: T(n) = 4*T(n/4) + Θ(nlogn) => Ω(nlog^2n) / O(n^2)
#   I mergeSort su P(x), Psx e Pdx(y) costano sempre Θ(nlogn) a ogni chiamata,
#   quindi, per qualunque input: T(n) = Ω(nlog^2n)  (2o caso del Teorema
#   Master con a=b=4 e k=1).
#   Se la finestra z contiene un numero limitato di punti per ogni i
#   (tipico per punti sparsi/casuali): T(n) = Θ(nlog^2n).
#   Nel caso peggiore (fasce con molti punti): T(n) = O(n^2).



# Funzione main ---------------------------------------------------------------
def closestPairOfPoints_02(P):                              # T(n)
    distMin, coppiaMin = closestPairOfPoints_02_Recurs(P)   # Θ(nlog^2n)  (A)
    if coppiaMin:                                           # Θ(1)
        coppiaMin.sort(key=lambda p: p.obj)                 # Θ(1)        (B)
    return distMin, coppiaMin                               # Θ(1)

# Costo Computazionale: T(n) = 4*T(n/4) + Θ(nlogn) => Ω(nlog^2n) / O(n^2)

# Commenti
# (A): Si chiama la funzione ricorsiva per la ricerca della coppia di punti
#      avente distanza reciproca minima.
#      La funzione ritorna sia la distanza minima che la coppia di punti
#      corrispondenti.
# (B): Si ordina la coppia di punti a distanza minima sulla base della regola
#      di ordinamento del loro attributo obj. Scelta basata solo da esigenze
#      di ordine/stile - nessun motivo pratico specifico
# (C): Si calcola il numero di punti/oggetti contenuti nel vettore P.
#      In teoria il costo di tale operazione su un vettore/lista sarebbe Θ(n)
#      ma operando su un vettore Python, esso ha un attributo che contiene
#      gia' il valore della lunghezza e si aggiorna automaticamente - quindi
#      il costo per ricavare la lunghezza del vettore e' costante: Θ(1). 
# (D): Se il numero di punti contenuti in P e' <=3, siamo al CASO BASE.
#      Si calcola quindi la distanza minima tra le coppie di punti (max 3) e la
#      si restituisce in output insieme alla coppia di punti corrispondente.
# (E): Si esegue l'ordinamento del vettore dei punti in punti sulla base della
#      loro coordinata x. Passando in input la funzione lambda key definita
#      come pp: pp.x, il mergeSort e' in grado di eseguire l'ordinamento sulla
#      base dei valori delle x degli oggetti contenuti nel vettore.
# (F): Si costruiscono i due sotto-vettori PS e PD contenenti rispettivamente
#      la meta' sinistra e la meta' destra dei punti di P secondo l'ordine 
#      crescente della loro coordinata x.
# (G): Si ordinano i sotto-vettori Psx e Pdx rispetto alle Y.
# (H): Si dimezza ulteriormente l'indice m e si calcola la coordinata y del
#      punto medio di entrambi i sottovettori Psx e Pdx. Essi contengono lo 
#      stesso numero di punti (con al piu' un'unita' di differenza) ma questi 
#      possono avere valori di y ben diversi.
#      Per questo dobbiamo calcolare separatamente il valore della y del punto
#      medio per entrambi.
#      Otteniamo cosi Lysx e Lydx che definiscono i piani di divisione dei punti
#      contenuti rispettivamente in Psx e Pdx. Questi ovviamente possono NON
#      essere coincidenti.
#      Si suddividono infine i sotto-vettori Psx e Pdx nelle corrispondenti
#      meta' P01, P02, P03 e P04.
# (I): Si chiama ricorsivamente la funzione sui sotto-vettori P01,P02,P03,P04.
#      Questa ritorna, come output, le 4 distanze minime fra tutti i punti
#      contenuti rispettivamente nei quattro sotto-vettori.
# (J): Tra le 4 distanze ricavate, teniamo la minima.
# (K): Si inizializza PL come una lista
# (L): Si scorrono tutti i punti contenuti in P e si salvano in PL solo quelli
#      che sono contenuti all'interno della volume verticale a quattro bracci
#      delimitato dai piani paralleli a Lx, Lysx e Lydx a distanza +/-delta.
# (M): Si determina il numero di punti contenuti all'interno del volume
#      verticale PL (k sara' al piu' = n).
#      Ancora una volta, anche se teoricamente il costo dell'operazione sarebbe
#      Θ(n), in realta', usando vettori Python, essa ha costo costante Θ(1).
# (O): Si scorrono tutti i punti contenuti in PL uno ad uno e, per ciascuno di
#      essi, si calcolano le distanze fra di esso e qualunque altro punto
#      contenuto nel volume PL avente una coordinata zj delimitata da zi e
#      zi+delta.
#      IMPORTANTE! Al contrario del caso 2D non e' possibile limitare
#      superiormente il numero dei punti considerati (i.e. 8 nel caso 2D).
#      Il numero dei punti considerati e' arbitrario.
#      Si aggiorna quindi il valore della distanza minima finale e la 
#      corrispondente coppia di punti piu' vicini.

# (#): Si esegue l'ordinamento dei max 3 punti contenuti in P nel caso base
#      in funzione delle loro coordinate z. Dato che il numero dei punti e'
#      piccolo e costante (e' sempre al massimo 3, qualunque sia il valore
#      totale di n), il costo per ordinarli (usando il mergesort, per esempio)
#      e' costante.
# (##):Anziche' eseguire l'ordinamento tramite mergesort di tutti i punti
#      contenuti in PL, basta eseguire il merge su Psx e Pdx.
#      Eseguendo l'ordinamento su z gia' in tutti i casi base (vedi (#)),
#      possiamo essere certi che Psx e Pdx sono gia' essi stessi ordinati su z.
#      Questo, pero', solo una volta che abbiamo riscritto il contenuto dei
#      sotto-vettori ordinati P01, P02, P03 e P04 all'interno dei vettori
#      Psx e Pdx.
#      Una volta eseguito il merge su Psx e Pdx, dobbiamo similarmente andare
#      a riscrivere i Psx e Pdx ordinati all'interno del vettore P che 
#      li contiene cosi da poter eseguire il merge su P stesso.
#      Questo consente di costruire ora il vettore PL gia' ordinato 
#      semplicemente scorrendo via via i punti contenuti in P.
#      Purtroppo, nel caso 3D, questo stratagemma non e' sufficiente per
#      abbassare il costo computazionale dell'algoritmo in quanto resta
#      da eseguire l'ordinamento dei punti anche in X e in Y.


" ESEMPI ********************************************************************"

"""
ESEMPIO 01
Controllo qualita' di un rilevamento tramite Nuvola di Punti
Si consideri la scansione laser della struttura di un edificio contenente 1 
milione di punti.
A causa di un errore nell'elaborazione, e' probabile che alcuni punti siano 
stati duplicati.
Si necessita quindi verificare se i due punti piu' vicini presentino 
distanza d < 0.1mm.
In tal caso, si dimostra che la scansione e' affetta da un problema di 
elaborazione ed e' quindi necessario eseguirla nuovamente.
Risolvere il problema in 3D con algoritmo di forza bruta O(n2) e 
con algoritmo Divide Et Impera O(nlogn) confrontando i tempi di esecuzione.
"""

# Lettura Punti da file di testo esterno ed Estrazione di un sotto-gruppo
pointsPool = loadPointsFromFile("input_1Million3DPoints.txt")
numPoints = 10000
points = pointsPool[0:numPoints-1]
# Algortimo Iterativo di Forza Bruta [O(n^2)]
t00i = time.perf_counter()  
distMin00, coppiaMin00 = closestPairOfPoints_BruteForce(points)
deltat00 = time.perf_counter() - t00i
# Divide Et Impera - Algortimo Ricorsivo Inefficiente [O(nlog^2n)]
t01i = time.perf_counter()  
distMin01, coppiaMin01 = closestPairOfPoints_01(points)
deltat01 = time.perf_counter() - t01i
# Divide Et Impera - Algortimo Ricorsivo Efficiente [O(nlogn)]
t02i = time.perf_counter()  
distMin02, coppiaMin02 = closestPairOfPoints_02(points)
deltat02 = time.perf_counter() - t02i

distLim = 0.1

print(
    "\n---------------------------------------------------------------------\n"
    "Divide Et Impera - Coppia di Punti piu' vicini - Caso 3D:\n"
    "Esempio - Rilevamento tramite Nuvola di Punti\n"
    "------------------------------------------------\n"
    "-> Algoritmo Iterativo di Forza Bruta in O(n^2):\n"
    " - Numero Punti: " + str(numPoints) + "\n"
    " - Distanza Minima: " + str(round(distMin00,3)) + " mm\n" +
    " - Coppia di Punti: " + ", ".join(str(pp) for pp in coppiaMin00) + "\n" +
    " - Tempo di Esecuzione: " + str(round(deltat00,4)) + " s\n" 
    "------------------------------------------------\n"
    "-> Algoritmo Ricorsivo Inefficiente O(nlog^2n):\n"
    " - Numero Punti: " + str(numPoints) + "\n"
    " - Distanza Minima: " + str(round(distMin01,3)) + " mm\n" +
    " - Coppia di Punti: " + ", ".join(str(pp) for pp in coppiaMin01) + "\n" +
    " - Tempo di Esecuzione: " + str(round(deltat01,4)) + " s\n" 
    "------------------------------------------------\n"
    "-> Algoritmo Ricorsivo Efficiente O(nlog^2n):\n"
    " - Numero Punti: " + str(numPoints) + "\n"
    " - Distanza Minima: " + str(round(distMin02,3)) + " mm\n" +
    " - Coppia di Punti: " + ", ".join(str(pp) for pp in coppiaMin02) + "\n" +
    " - Tempo di Esecuzione: " + str(round(deltat02,4)) + " s\n" 
    "------------------------------------------------\n\n"
    "-> Verifica Rilevamento:\n"
    " - Distanza Minima: " + str(round(distMin00,3)) + " mm\n" +
    " - Distanza Limite: " + str(round(distLim,3)) + " mm\n" +
    " --> Rilevamento Corrotto: " + str(distMin00 < distLim)
    
    
)


