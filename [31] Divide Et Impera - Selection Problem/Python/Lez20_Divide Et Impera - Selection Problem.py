# -*- coding: utf-8 -*-
"""
LEZIONE 20 - DIVIDE ET IMPERA - PROBLEMA della SELEZIONE
Versione in 2D ----------------------------------------------------------------

Divide Et Impera --------------------------------------------------------------
La Tecnica del Divide Et Impera e' una fondamentale tecnica di progettazione
di algoritmi che consiste nello scomporre un problema in sotto-parti piu'
piccole (Divide) fino a che esse non risultano essere risolvibili in modo
semplice in quanto ridotte a sotto-problemi elementari. 
La soluzione del problema globale si ottiene combinando insieme (Impera) tutte
le soluzioni parziali ottenute sui sotto-problemi elementari.

Problema della Selezione ------------------------------------
-- Origini -------------------------------
Il Problema della Selezione (trovare l'elemento di rango k in un vettore non
ordinato, ad esempio la mediana) e' uno dei problemi classici dell'algoritmica.
-- Algoritmo di Forza Bruta --------------
Inizialmente, il problema era risolto ordinando l'intero vettore e ritornando
l'elemento in posizione k.
Questo algoritmo funzionava ma ordinava piu' del necessario, con un costo
computazionale - O(n*logn).
-- Algoritmo Divide Et Impera ------------
Nel 1961, Hoare inventa il Quickselect (algoritmo FIND) per risolvere il 
problema sfruttando la tecnica algoritmica del Divide Et Impera: 
si sceglie un perno, si partiziona il vettore in minori e maggiori e si 
prosegue su un solo lato, quello che contiene l'elemento di rango k.
Il costo computazionale di questo algoritmo e' O(n) atteso, O(n^2) nel caso 
peggiore.
Di seguito, vediamo sia la formulazione probabilistica che quella 
deterministica dell'algoritmo Divide Et Impera per la risoluzione del 
Problema della Selezione.
    - Algoritmo Probabilistico (Quickselect, perno casuale) in O(n) atteso
    - Algoritmo Deterministico (Mediana delle Mediane, Blum, Floyd, Pratt,
      Rivest e Tarjan, 1973) in O(n) nel caso peggiore    
"""


" ALGORITMI *****************************************************************"

# Librerie --------------------------------------------------------------------
import time
import math
import random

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

# Caricamento punti da file di testo

def loadPointsFromFile(filePath):
    punti = []                                                          # (A)
    with open(filePath, encoding="utf-8") as f:                         # (B)
        for i, riga in enumerate(f, start=1):                           # (C)
            riga = riga.strip()
            if not riga:
                continue
            x_str, y_str = riga.strip("()").split(",")
            punti.append(Point(f"P{i}", float(x_str), float(y_str)))
    return punti

# Commenti
# (A): Inizializza il vettore contenente i punti
# (B): Apri il file di testo al filePath
# (C): Scorri il contenuto riga per riga + salta alla iterazione successiva
#      se la riga e' vuota + estrai le coordinate x e y eseguendo l'operazione
#      split in corrispondenza dei caratteri "()","," + crea nuova istanza
#      della classe Point e aggiungila al vettore punti.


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



# ================ ALGORITMO per il PROBLEMA di SELEZIONE =====================


# ALGORITMO di FORZA BRUTA in O(nlogn)
# ----------------------------------------------------------------------------
'''
L'algoritmo di forza bruta si limita a ordinare l'intero vettore (usando un
algoritmo di ordinamento basato sui confronti) ed estrarre l'elemento situato
all'indice k-1.
L'algoritmo ovviamente funziona ma e' inefficiente: T(n) = O(nlogn).
Il QuickSelect e il Median of Medians consentono di ottenere T(n) = O(n).
'''

def select_BruteForce(A,k):                                  # T(n)
    mergeSort(A, 0, len(A)-1, key=lambda pp: pp.x)           # Θ(nlogn) (A)
    return A[k-1]                                            # Θ(1)     (B)

# Costo Computazionale: T(n) = Θ(nlogn)
        
# Commenti
# (A): Si ordina l'intero vettore utilizzando un algoritmo di ordinamento
#      ottimo basato sui confronti.
# (B): Si estrae l'elemento localizzato all'indice k-1 all'interno del vettore.


# ALGORITMO QUICKSELECT in O(n) atteso
# ----------------------------------------------------------------------------
''' 
L'algoritmo procede secondo i seguenti passi successivi
1) Si sceglie nel vettore A un elemento x che chiamiamo perno p.
2) Si costruiscono i due sotto-vettori A1 e A2 contenenti gli elementi di A
   rispettivamente minori e maggiori di x.
3) Calcoliamo la cardinalita' |A1| di A1
4) Se |A1| = k-1 -> ritorna il perno p
   Se |A1| >= k  -> richiama ricorsivamente su |A1|
   Se |A1| <  k  -> richiama ricorsivamente su |A2|

Il costo computazionale dell'algoritmo e' in generale O(n) ma non e' garantito.
Anche se poco probabile, nel caso peggiore il costo diventa O(n^2).
L'algoritmo Mediana delle Mediane e' invece in grado di garantire con certezza
costo O(n) anche nel caso peggiore. Cio' nonostante, il Quickselect e' in
genere preferito in quanto, nel caso medio, e' piu' veloce avendo costanti
moltiplicative piu' piccole.
'''
        
# Funzione Ricorsiva Divide Et Impera -----------------------------------------
def quickSelect(A,k):                                       # T(n)
    n = len(A)                                              # Θ(1)        (A)
    if n == 0: return                                       # Θ(1)  
    if n == 1: return A[0]                                  # Θ(1)        (B)  
    p = A[random.randint(0,n-1)]                            # Θ(1)        (C)  
    A1, Aeq, A2 = [], [], []                                # Θ(1)        (D) 
    for i in range(0,n):                                    # n*Θ(1)+Θ(1) (E)  
        if A[i]<p:                                          # Θ(1)  
            A1.append(A[i])                                 # Θ(1) 
        elif A[i]==p:                                       # Θ(1)  
            Aeq.append(A[i])                                # Θ(1)  
        else:                                               # Θ(1)  
            A2.append(A[i])                                 # Θ(1)  
    lenA1 = len(A1)                                         # Θ(1)
    lenAeq = len(Aeq)                                       # Θ(1)
    if lenA1 < k <= lenA1+lenAeq: return p                  # Θ(1)        (F)  
    if lenA1 >= k:                                          # Θ(1)        (G)  
        return quickSelect(A1,k)                            # T(m)  
    else:                                                   # Θ(1)
        return quickSelect(A2,k-lenA1-lenAeq)               # T(m)
    
# Costo Computazionale: T(n) <= T(m)+Θ(n)   
#                       T(n) = Ω(n)    - CASO MIGLIORE
#                       T(n) = Θ(n)    - CASO MEDIO/ATTESO
#                       T(n) = O(n^2)  - CASO PEGGIORE

# Commenti
# (A): Si calcola il numero di elementi nel vettore in input. Teoricamente,
#      il costo per il calcolo della lunghezza di un vettore e' Θ(n) ma, dato
#      che in python i vettori hanno lunghezza salvata in proprieta' len, il
#      costo e' unitario.
# (B): CASO BASE 1: Se il vettore in input ha un solo elemento, lo si ritorna
#      direttamente.
# (C): Si determina il perno estraendo un elemento di A con indice random.
# (D): Si inizializzano le liste A1, Aeq e A2 che conterranno rispettivamente
#      tutti gli elementi di valore minore, uguale o maggiore del perno scelto.
# (E): Si scorrono tutti gli elementi di A e si salvano gli elementi minori/
#      uguali/maggiori del perno in tre vettori distinti di supporto A1,Aeq,A2.
# (F): CASO BASE 2: Se il rango k e' maggiore del numero di elementi di A di
#      valore < del perno p (lenA1 < k) e al massimo uguale al numero di
#      elementi di valore <= p (k <= lenA1+lenAeq), l'elemento di rango k e'
#      uno degli elementi uguali al perno e, quindi, possiamo direttamente
#      restituire p in output. Con elementi tutti distinti, lenAeq = 1 e la
#      condizione coincide con lenA1 == k-1.
# (G): Se il numero di elementi di A di valore < del perno e' >= k vuol dire
#      che l'elemento di rango k e' all'interno di A1 e possiamo richiamare
#      la ricorsione su di esso usando sempre il valore k.
#      Al contrario, vuol dire che l'elemento di rango k e' in A2 e il valore
#      di k da usare in esso e' dato dal valore originale meno il numero di
#      elementi contenuti in A1 meno il numero di elementi uguali al perno.


# ALGORITMO MEDIANA delle MEDIANE in O(n) garantito
# ----------------------------------------------------------------------------
''' 
L'algoritmo procede secondo i seguenti passi successivi
1) Si dividono gli n elementi del vettore in n/5 gruppi da 5 elementi ciascuno
2) Si ricava la mediana di ciascuno degli n/5 gruppi
3) Si ricava la mediana delle mediane
4) Si usa la mediana delle mediane come perno di A

Se il vettore A ha almento 60 elementi, si puo' dimostrare che ciascuno dei
sottovettori A1 e A2 ha al piu' 3/4n elementi.
Tale limitazione consente di ottenere l'equazione di ricorrenza nella forma
T(n)=T(n/5)+T(3n/4)+O(n) che garantisce soluzione T(n)=O(n).
'''
        
# Funzione Ricorsiva Divide Et Impera -----------------------------------------
def medianOfMedians(A,k):                                   # T(n)
    n = len(A)                                              # Θ(1) 
    if n<60:                                                # Θ(1)        (A) 
        mergeSort(A,0,n-1,key=lambda pp: pp.x)              # Θ(1)
        return A[k-1]                                       # Θ(1)
    nGroups = math.ceil(n/5)                                # Θ(1)        (B) 
    B = [None]*nGroups                                      # Θ(n/5)
    for i in range(0,nGroups):                              # Θ(n/5)      (C) 
        iStart = i*5                                        # Θ(1)
        iEnd = min(iStart+4, n-1)                           # Θ(1)
        mergeSort(A,iStart,iEnd,key=lambda pp: pp.x)        # Θ(1)
        m = iStart+(iEnd-iStart)//2                         # Θ(1)
        B[i] = A[m]                                         # Θ(1)
    p = medianOfMedians(B,math.ceil(n/10))                  # T(n/5)      (D)
    A1, Aeq, A2 = [], [], []                                # Θ(1)        (E) 
    for i in range(0,n):                                    # n*Θ(1)+Θ(1) (F)  
        if A[i].x<p.x:                                      # Θ(1)  
            A1.append(A[i])                                 # Θ(1) 
        elif A[i].x==p.x:                                   # Θ(1)  
            Aeq.append(A[i])                                # Θ(1)  
        else:                                               # Θ(1)  
            A2.append(A[i])                                 # Θ(1)      
    lenA1 = len(A1)                                         # Θ(1)
    lenAeq = len(Aeq)                                       # Θ(1)
    if lenA1 < k <= lenA1+lenAeq: return p                  # Θ(1)        (G)  
    if lenA1 >= k:                                          # Θ(1)        (H)  
        return medianOfMedians(A1,k)                        # T(m)  
    else:                                                   # Θ(1)
        return medianOfMedians(A2,k-lenA1-lenAeq)           # T(m)

# Costo Computazionale: T(n) <= T(n/5) + T(3n/4) + Θ(n)  =>  T(n) = Θ(n)

# Commenti
# (A): CASO BASE 1: Se il numero di elementi e' minore di 60, la dimensione del
#      vettore e'sufficientemente piccola da consentire di utilizzare
#      direttamente l'algoritmo di forza bruta per selezionare l'elemento di 
#      rango k. -> mergeSort + selezione elemento A[k-1]
# (B): Si calcola il numero di gruppi, n/5 arrotondato per eccesso: ogni gruppo 
#      ha al più 5 elementi e l'ultimo può averne meno.
# (C): Scorrendo i gruppi, si ordinano gli elementi del vettore A 5-a-5 usando
#      l'algoritmo di ordinamento Mergesort. Questo ha costo unitario Θ(1) in
#      quanto il numero di elementi su cui viene eseguito e' piccolo e costante
#      rispetto a n.
#      Una volta ordinato il segmento corrente di 5 elementi del vettore A,
#      si estrae l'elemento di indice medio m A[m] e lo si salva nel vettore B.
#      Il mergeSort(A, iStart, iEnd, ...) riordina A sul posto.
# (D): Raccolte le ceil(n/5) mediane nel vettore B, si richiama la funzione su 
#      B per trovare la loro mediana. Il rango passato è quello dell'elemento 
#      di mezzo di B, ceil(n/10): B ha ceil(n/5) elementi e il loro rango 
#      centrale è ceil(ceil(n/5)/2) = ceil(n/10).
#      Quindi, la chiamata ricorsiva serve proprio per trovare il punto medio
#      del vettore.
# (E): Si inizializzano le liste A1, Aeq e A2 che conterranno rispettivamente
#      tutti gli elementi di valore minore, uguale o maggiore del perno scelto.
# (F): Si scorrono tutti gli elementi di A e si salvano gli elementi minori/
#      uguali/maggiori del perno in tre vettori distinti di supporto A1,Aeq,A2.
# (G): CASO BASE 2: Se il rango k e' maggiore del numero di elementi di A di
#      valore < del perno p (lenA1 < k) e al massimo uguale al numero di
#      elementi di valore <= p (k <= lenA1+lenAeq), l'elemento di rango k e'
#      uno degli elementi uguali al perno e, quindi, possiamo direttamente
#      restituire p in output. Con elementi tutti distinti, lenAeq = 1 e la
#      condizione coincide con lenA1 == k-1.
# (H): Se il numero di elementi di A di valore < del perno e' >= k vuol dire
#      che l'elemento di rango k e' all'interno di A1 e possiamo richiamare
#      la medianOfMedians su di esso usando sempre il valore k.
#      Al contrario, vuol dire che l'elemento di rango k e' in A2 e il valore
#      di k da usare in esso e' dato dal valore originale meno il numero di
#      elementi contenuti in A1 meno il numero di elementi uguali al perno.


" ESEMPI ********************************************************************"

"""
ESEMPIO 01
Si consideri una nuvola di punti 2D.
Si risolva il Problema della Selezione con algoritmo di forza bruta O(nlogn),
algoritmo Divide Et Impera QuickSelect - O(n) atteso - e algoritmo Divide Et 
Impera Mediana delle Mediane - O(n) garantito - confrontando i tempi di
esecuzione.
Si valuti e si confronti il tempo di esecuzione di ciascuno.
"""

# Lettura Punti da file di testo esterno ed Estrazione di un sotto-gruppo
pointsPool = loadPointsFromFile("input_1Million2DPoints.txt")
numPoints = 500000
points = pointsPool[0:numPoints]
k = 320
# Algortimo di Forza Bruta [O(nlogn)]
t00i = time.perf_counter()  
pp00 = select_BruteForce(points.copy(),k)
deltat00 = time.perf_counter() - t00i
# Divide Et Impera - Algortimo QuickSelect [O(n)]
t01i = time.perf_counter()  
pp01 = quickSelect(points.copy(),k)
deltat01 = time.perf_counter() - t01i
# Divide Et Impera - Algortimo Mediana delle Mediane [O(n)]
t02i = time.perf_counter()  
pp02 = medianOfMedians(points.copy(),k)
deltat02 = time.perf_counter() - t02i

distLim = 0.1

print(
    "\n---------------------------------------------------------------------\n"
    "Divide Et Impera - Coppia di Punti piu' vicini - Caso 2D:\n"
    "Esempio - Rilevamento tramite Nuvola di Punti\n"
    "------------------------------------------------\n"
    "-> Algoritmo di Forza Bruta in O(nlogn):\n"
    " - Numero Punti: " + str(numPoints) + "\n"
    " - Punto di rango " + str(k) + ": " + str(pp00) + "\n" +
    " - Tempo di Esecuzione: " + str(round(deltat00,4)) + " s\n" 
    "------------------------------------------------\n"
    "-> Algoritmo QuickSelect in O(n):\n"
    " - Numero Punti: " + str(numPoints) + "\n"
    " - Punto di rango " + str(k) + ": " + str(pp01) + "\n" +
    " - Tempo di Esecuzione: " + str(round(deltat01,4)) + " s\n" 
    "------------------------------------------------\n"
    "-> Algoritmo Median Of Medians in O(n):\n"
    " - Numero Punti: " + str(numPoints) + "\n"
    " - Punto di rango " + str(k) + ": " + str(pp02) + "\n" +
    " - Tempo di Esecuzione: " + str(round(deltat02,4)) + " s\n" 
    "------------------------------------------------\n" 
)


