# -*- coding: utf-8 -*-
"""
LEZIONE 21c - DIVIDE ET IMPERA - CONTEGGIO delle INVERSIONI

Divide Et Impera --------------------------------------------------------------
La Tecnica del Divide Et Impera e' una fondamentale tecnica di progettazione
di algoritmi che consiste nello scomporre un problema in sotto-parti piu'
piccole (Divide) fino a che esse non risultano essere risolvibili in modo
semplice in quanto ridotte a sotto-problemi elementari.
La soluzione del problema globale si ottiene combinando insieme (Impera) tutte
le soluzioni parziali ottenute sui sotto-problemi elementari.

Conteggio delle Inversioni ------------------------------------------------------
-- Origini -------------------------------
Il problema del Calcolo delle Inversioni (dato un vettore A di n elementi,
contare quante coppie di indici (i, j) tali che i < j soddisfano la condizione
A[i] > A[j]) misura quanto un vettore sia lontano dall'essere ordinato (0
inversioni = vettore ordinato; n*(n-1)/2 inversioni = ordinato al contrario).
Il problema e' noto in letteratura (tra gli altri, Kleinberg & Tardos,
"Algorithm Design", 2005) per le sue applicazioni nel collaborative filtering
e nei sistemi di raccomandazione, dove serve a confrontare le classifiche di
preferenza di due utenti.
-- Algoritmo di Forza Bruta --------------
Inizialmente, il problema era risolto confrontando tutte le possibili coppie
di elementi del vettore tramite due cicli annidati (per ogni i da 0 a n-2,
si controllano tutti gli elementi successivi j > i) incrementando un contatore
ogni volta che A[i] > A[j].
Questo algoritmo funzionava ma eseguiva confronti ridondanti, con un costo
computazionale quadratico - O(n^2).
-- Algoritmo Divide Et Impera ------------
Si osserva che e' possibile contare le inversioni sfruttando la struttura
dell'algoritmo MergeSort. Dividendo il vettore A a meta' in due sotto-vettori
sinistro (SX) e destro (DX), le inversioni totali si ripartiscono in tre
categorie disgiunte:
    inversioni_totali = inv(SX) + inv(DX) + inv_incrociate(SX, DX)
dove:
• inv(SX) = inversioni interne al sotto-vettore sx (calcolate ricorsivamente)
• inv(DX) = inversioni interne al sotto-vettore dx (calcolate ricorsivamente)
• inv_incrociate(SX, DX) = coppie con i in SX e j in DX tali che A[i] > A[j]
Il punto chiave avviene durante la fase di fusione (Merge) dei due
sotto-vettori gia' ordinati: ogni volta che l'elemento corrente del
sotto-vettore destro A[j] risulta strettamente minore dell'elemento corrente
del sotto-vettore sinistro A[i] (A[i] > A[j]), allora A[j] forma un'inversione
con A[i] e con TUTTI gli elementi rimanenti in SX (ovvero i_medio - i + 1
elementi).
Il costo computazionale di questo algoritmo e' T(n) = 2T(n/2) + Θ(n) =
O(nlogn), contro O(n^2) della forza bruta.
Di seguito, vediamo la formulazione degli algoritmi per la risoluzione del
Calcolo delle Inversioni:
	• Algoritmo di Forza Bruta (doppio ciclo annidato) in O(n^2)
	• Algoritmo Divide Et Impera (MergeSort modificato) in O(nlogn)
Nota: a differenza della ricerca binaria, questo algoritmo non richiede che
il vettore in input sia ordinato; al contrario, lo ordina come effetto
collaterale durante il conteggio.
"""


" ALGORITMI *****************************************************************"

# Librerie --------------------------------------------------------------------
import time


# Metodi di Utilita -----------------------------------------------------------

# Caricamento valori da file di testo

def loadValuesFromFile(filePath):
    with open(filePath, encoding="utf-8") as f:
        row = f.readline().strip()
    return [val.strip() for val in row.split(",")]


# Algoritmo di Ordinamento MERGESORT

def merge(A, i_primo, i_medio, i_ultimo):                     # S(n)    (F)
    i = i_primo                                               # Θ(1) 
    j = i_medio + 1                                           # Θ(1) 
    k = 0                                                     # Θ(1) 
    B = [None]*(i_ultimo-i_primo+1)                           # Θ(n) 
    while i<=i_medio and j<=i_ultimo :                        # Ω(n/2) / O(n)
        if A[i] <= A[j]:                                      # Θ(1)    (G) 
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

def mergeSort(A, i_primo, i_ultimo):                          # T(n)    (A)
    if i_primo < i_ultimo:                                    # Θ(1)    (B)
        i_medio = (i_primo + i_ultimo)//2                     # Θ(1)    (C)
        mergeSort(A, i_primo, i_medio)                        # T(n/2)  (D)
        mergeSort(A, i_medio + 1, i_ultimo)                   # T(n/2)
        merge(A, i_primo, i_medio, i_ultimo)                  # Θ(n)    (E)
    return                                                    # Θ(1) 
        
# Equazione di Ricorrenza: T(n) = 2T(n/2) + Θ(n)
#                          T(1) = Θ(1)
# 
# Costo Computazionale: T(n) = Θ(nlogn)

# Commenti
# (A): La funzione mergeSort prende in input il vettore A da ordinare in loco,
#      l'indice di inizio (i_primo) e l'indice di fine (i_ultimo).
# (B): Se gli indici estremi coincidono (o si incrociano), siamo nel caso base
#      (sottovettore di dimensione unitaria) e si chiude subito la funzione.
#      Altrimenti, si eseguono i passi ricorsivi.
# (C): Si calcola l'indice medio in cui dividere il vettore.
# (D): Si chiama ricorsivamente la funzione mergeSort sui due sotto-vettori
#      sinistro e destro rispettivamente.
# (E): Si esegue la fusione dei due sotto-vettori ordinati sinistro e destro.
# (F): La funzione merge costruisce un vettore ausiliario B in cui copia
#      uno ad uno gli elementi contenuti nei due sottovettori ordinati.
#      Ottenuto il vettore globale ordinato in B, va poi a ricopiare gli
#      elementi ordinati in A nelle corrispondenti posizioni.
# (G): Si confrontano gli elementi correnti dei due sotto-vettori (A[i] e A[j])
#      inserendo in B il minore (o uguale, garantendo la stabilita'
#      dell'ordinamento).



# ============== ALGORITMO per il CONTEGGIO delle INVERSIONI ==================


# ALGORITMO di FORZA BRUTA in Θ(n^2)
# ----------------------------------------------------------------------------
'''
L'algoritmo di forza bruta si limita a scorrere tutti gli elementi del vettore
e per ciascuno, ogni volta, scorre tutti gli elementi che lo seguono all'
interno del vettore aggiornando il conteggio delle inversioni.
'''

def countInversions_BruteForce(A):                           # T(n)
    count = 0                                                # Θ(1)
    for i in range(0,len(A)-1):                              # (n-1)*Θ(1) (A)
        for j in range(i+1,len(A)):                          # (n-i)*Θ(1) (B)
            if A[i]>A[j]: count+=1                           # Θ(1)
    return count                                             # Θ(1)       (C)

# Costo Computazionale: T(n) = Θ(n^2) - CASO MIGLIORE/PEGGIORE
        
# Commenti
# (A): Si scorrono tutti gli elementi del vettore.
# (B): Si scorrono tutti gli elementi del vettore situati alla destra di A[i]
#      e ogni volta che uno di essi risulta minore di A[i], si aggiorna il
#      contatore.
# (C): Si restituisce il numero di inversioni.


# ALGORITMO DIVIDE ET IMPERA in O(nlogn)
# ----------------------------------------------------------------------------
''' 
L'algoritmo utilizza il mergesort per eseguire il conteggio delle inversioni
in modo efficienti.
Dopo aver diviso il vettore NON ordinato in due parti X e Y, conta le
inversioni in ciascuna meta'.
Quindi, per il conteggio delle inversioni a cavallo di X e Y, va a dividere e
ordinare ricorsivamente i due sotto-vettori X e Y.
'''
        
# Funzione Ricorsiva Divide Et Impera -----------------------------------------

def countInversions(A,i,j):                                  # T(n)  
    if i >= j: return 0                                      # Θ(1)        (A)
    m = (i+j)//2                                             # Θ(1)
    invX= countInversions(A,i,m)                             # T(n/2)      (B)
    invY= countInversions(A,m+1,j)                           # T(n/2)      (C)
    a, b = i, m+1                                            # Θ(1)
    invXY = 0                                                # Θ(1)
    while a<=m and b<=j:                                     # n*Θ(1)+Θ(1) (D)
        if (A[a]<=A[b]):                                     # Θ(1)
            a = a+1                                          # Θ(1)
        else:                                                # Θ(1)
            invXY = invXY+m+1-a                              # Θ(1)
            b = b+1                                          # Θ(1)
    merge(A,i,m,j)                                           # Θ(n)        (E)
    return invX+invY+invXY                                   # Θ(1)
 
# Costo Computazionale: T(n) = 2T(n/2)+Θ(n) = O(nlogn)
# IIo caso del Teorema Master con a=b=2, c=1, k=0

# Commenti
# (A): CASO BASE: Quando il sottovettore arriva ad avere dimensione unitaria/
#      nulla, il problema e' sufficientemente piccolo per essere risolto subito
#      e il risultato e' che non ci sono inversioni.
# (B): Si chiama ricorsivamente l'algoritmo sulla prima meta' del vettore A -
#      ovvero A[i..m] (estremi inclusi). Questo andra' contemporaneamente a
#      calcolare il numero di inversioni contenute in questa meta' del vettore
#      A (invX) e ad ordinarla sulla base del mergesort (vedi funzione merge
#      piu' avanti).
# (C): Si chiama ricorsivamente l'algoritmo sulla seconda meta' del vettore A -
#      ovvero A[m+1..j] (estremi inclusi).
#      Questo andra' contemporaneamente a calcolare il numero di inversioni 
#      contenute in questa meta' del vettore A (invY) e ad ordinarla
#      sulla base del mergesort (vedi funzione merge piu' avanti).
# (D): Ora che abbiamo contato il numero di inversioni nei due sottovettori X
#      e Y e li abbiamo pure ordinati, possiamo andare a contare il numero di
#      inversioni a cavallo di X e Y scorrendo i due sottovettori con indici
#      a e b rispettivamente e aggiornando il conteggio delle inversioni in
#      contemporanea. Il ciclo si ferma quando uno dei due e' esaurito (and):
#      gli elementi rimasti nell'altro non aggiungono altre inversioni.
#      Se A[a] <= A[b], A[a] non e' invertito con nessun elemento di Y da b in
#      poi (sono tutti >= A[b] >= A[a]): si avanza a. Con elementi uguali si
#      avanza a (<=), cosi' le coppie uguali non vengono contate.
#      Se invece A[a] > A[b], A[b] e' invertito con A[a] e con tutti gli
#      elementi di X alla sua destra (sono >= A[a] > A[b]): sono m+1-a
#      inversioni, e si avanza b.
# (E): Possiamo finalmente fondere i due sottovettori X e Y ottenendo un
#      vettore A pienamente ordinato usando la funzione merge.


" ESEMPI ********************************************************************"

"""
ESEMPIO 01
Si considerino 20,000 valori numerici.
Si risolva il Problema del Calcolo delle Inversioni con algoritmo di forza 
bruta O(n^2) e algoritmo Divide Et Impera O(nlogn).
Si valuti e si confronti il tempo di esecuzione di ciascuno.
"""

# Lettura Valori da file di testo esterno ed Estrazione di un sotto-gruppo
valuesPool = [int(x) for x in loadValuesFromFile("20K_values_CI.txt")]
i, j = 0, len(valuesPool)-1
numValues = j-i+1
sub_array = valuesPool[i:j+1]
# Algortimo di Forza Bruta [O(n^2)]
t00i = time.perf_counter()  
co00 = countInversions_BruteForce(sub_array)
deltat00 = time.perf_counter() - t00i
# Divide Et Impera - Algortimo Count Inversions [O(nlogn)]
t01i = time.perf_counter()  
co01 = countInversions(sub_array.copy(),i,j)
deltat01 = time.perf_counter() - t01i

print(
    "\n---------------------------------------------------------------------\n"
    "Divide Et Impera - Conteggio delle Inversioni:\n"
    "Esempio - 20,000 Valori Numerici\n"
    "------------------------------------------------\n"
    "-> Algoritmo di Forza Bruta in O(n^2):\n"
    " - Numero Valori: " + str(numValues) + "\n"
    " - Numero Inversioni: " + str(co00) + "\n" +
    " - Tempo di Esecuzione: " + str(round(deltat00*1000,3)) + " ms\n" 
    "------------------------------------------------\n"
    "-> Algoritmo Fixed Point in O(nlogn):\n"
    " - Numero Valori: " + str(numValues) + "\n"
    " - Numero Inversioni: " + str(co01) + "\n" +
    " - Tempo di Esecuzione: " + str(round(deltat01*1000,3)) + " ms\n" 
    "------------------------------------------------\n"

)


