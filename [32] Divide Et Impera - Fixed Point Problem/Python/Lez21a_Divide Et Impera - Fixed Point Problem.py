# -*- coding: utf-8 -*-
"""
LEZIONE 21a - DIVIDE ET IMPERA - PROBLEMA del PUNTO FISSO
-------------------------------------------------------------------------------

Divide Et Impera --------------------------------------------------------------
La Tecnica del Divide Et Impera e' una fondamentale tecnica di progettazione
di algoritmi che consiste nello scomporre un problema in sotto-parti piu'
piccole (Divide) fino a che esse non risultano essere risolvibili in modo
semplice in quanto ridotte a sotto-problemi elementari. 
La soluzione del problema globale si ottiene combinando insieme (Impera) tutte
le soluzioni parziali ottenute sui sotto-problemi elementari.

Problema del Punto Fisso ------------------------------------
-- Origini -------------------------------
Il Problema del Punto Fisso (dato un vettore A di n interi distinti e ordinati
in modo crescente, trovare un indice i tale che A[i] = i, oppure stabilire che
non esiste) e' un classico esercizio di algoritmica. Il nome richiama il punto
fisso di una funzione, cioe' un valore x tale che f(x) = x: qui la funzione e'
i -> A[i], definita sugli indici del vettore.
Non e' attribuito a un singolo inventore: si risolve con una variante della
ricerca binaria, la cui prima menzione in informatica risale al 1946 (John
Mauchly, Moore School Lectures).
-- Algoritmo di Forza Bruta --------------
Inizialmente, il problema era risolto scorrendo tutti gli indici e verificando
per ciascuno se A[i] = i.
Questo algoritmo funzionava ma non sfruttava l'ordinamento del vettore, con un
costo computazionale - O(n).
-- Algoritmo Divide Et Impera ------------
Si osserva che, essendo gli interi distinti e ordinati, A[i+1] >= A[i] + 1.
Definito B[i] = A[i] - i, ne segue B[i+1] >= B[i]: il vettore B e' ordinato in
modo non decrescente e A[i] = i equivale a B[i] = 0.
Il problema si riduce quindi a cercare lo 0 in B con una ricerca binaria,
sfruttando la tecnica algoritmica del Divide Et Impera: si guarda l'indice
medio m e, se A[m] = m, lo si ritorna; se A[m] > m, il punto fisso puo'
trovarsi solo a sinistra; se A[m] < m, solo a destra. In ogni caso si prosegue
su un solo lato, scartando l'altro. B non si costruisce: A[i] - i si calcola
al volo.
Il costo computazionale di questo algoritmo e' T(n) = T(n/2) + Θ(1) =
O(logn), contro O(n) della forza bruta.
Di seguito, vediamo la formulazione dell'algoritmo Divide Et Impera per la
risoluzione del Problema del Punto Fisso.
    - Algoritmo di Forza Bruta in O(n)
    - Algoritmo Divide Et Impera (ricerca binaria su A[i] - i) in O(logn)
Nota: se gli interi non sono distinti, B non e' piu' ordinato e il ragionamento
non vale piu': nel caso peggiore si torna a O(n).   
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



# =============== ALGORITMO per il PROBLEMA del PUNTO FISSO ===================


# ALGORITMO di FORZA BRUTA in O(n)
# ----------------------------------------------------------------------------
'''
L'algoritmo di forza bruta si limita a confrontare ciascun valore del vettore
con il corrispondente indice.
Non appena trova A[i]=i restituisce TRUE.
'''

def fixedPoint_BruteForce(A):                                # T(n)
    for i in range(0,len(A)):                                # Θ(1)     (A)
        if A[i]==i: return A[i], True                        # Θ(1)
    return None, False                                       # Θ(1)     (B)

# Costo Computazionale: T(n) = Ω(1) - CASO MIGLIORE
#                       T(n) = O(n) - CASO PEGGIORE
        
# Commenti
# (A): Si scorrono tutti gli elementi del vettore e si confronta ciascuno con
#      il suo indice. Se hanno stesso valore, si restituisce True, altrimenti
#      si prosegue controllando l'elemento successivo.
# (B): Se nessun elemento e' stato trovato tale che A[i]==i, si restituisce
#      False.


# ALGORITMO DIVIDE ET IMPERA in O(logn)
# ----------------------------------------------------------------------------
''' 
L'algoritmo e' progettato sulla falsa-riga del Binary Search.
Dopo aver ordinato il vettore in ordine crescente usando un algoritmo di
ordinamento ottimo (e.g. Mergesort), si confronta il valore dell'elemento di 
indice medio con l'indice stesso - i.e. A[i]=i. A seconda che il valore sia
maggiore o minore dell'indice i, si scarta una delle due meta' del vettore e
si ripete ricorsivamente il processo sulla meta' restante fino a raggiungere il
caso base.
'''
        
# Funzione Ricorsiva Divide Et Impera -----------------------------------------
def fixedPoint(A,i,j):                                      # T(n)
    if i>j:                                                 # Θ(1)        (A) 
        return None, False                                  # Θ(1)
    k = (i+j)//2                                            # Θ(1)        (B)
    if A[k]==k: return k, True                              # Θ(1)        (C)
    if A[k]<k: return fixedPoint(A,k+1,j)                   # T(n/2)      (D)
    return fixedPoint(A,i,k-1)                              # T(n/2)      (E)
    
# Costo Computazionale: T(n) = T(n/2)+Θ(1)   
#                       T(n) = Ω(1)       - CASO MIGLIORE
#                       T(n) = O(logn)    - CASO PEGGIORE

# Commenti
# (A): CASO BASE: Se il sottovettore ha dimensione nulla, vuol dire che il
#      Punto Fisso non e' stato trovato. Si restituisce quindi False.
# (B): Si aggiorna l'indice medio k
# (C): Se A[k]==k, vuol dire che abbiamo trovato il punto fisso e possiamo
#      quindi restituire True interrompendo l'esecuzione dell'algoritmo.
# (D): Se A[k]<k, dato che il vettore e' ordinato in ordine crescente,




" ESEMPI ********************************************************************"

"""
ESEMPIO 01
Si consideri 1 milione di valori numerici.
Si risolva il Problema del Punto Fisso con algoritmo di forza bruta O(n) e
algoritmo Divide Et Impera O(n).
Si valuti e si confronti il tempo di esecuzione di ciascuno.
"""

# Lettura Valori da file di testo esterno ed Estrazione di un sotto-gruppo
valuesPool = [int(x) for x in loadValuesFromFile("1M_values_FP.txt")]
i, j = 0, 500000
numValues = j-i
sub_array1 = valuesPool[i:j]
sub_array2 = valuesPool[i:j]
mergeSort(sub_array1,0,len(sub_array1)-1)
# Algortimo di Forza Bruta [O(n)]
t00i = time.perf_counter()  
fp00 = fixedPoint_BruteForce(sub_array1)
deltat00 = time.perf_counter() - t00i
# Divide Et Impera - Algortimo Fixed Point [O(logn)]
t01i = time.perf_counter()  
fp01 = fixedPoint(sub_array1,0,len(sub_array1)-1)
deltat01 = time.perf_counter() - t01i
# Divide Et Impera - Ordinamento + Algortimo Fixed Point [O(nlogn+n)]
t02i = time.perf_counter()
mergeSort(sub_array2,0,len(sub_array2)-1)
fp02 = fixedPoint(sub_array2,0,len(sub_array2)-1)
deltat02 = time.perf_counter() - t02i

print(
    "\n---------------------------------------------------------------------\n"
    "Divide Et Impera - Problema del Punto Fisso:\n"
    "Esempio - 1 Milione di Valori Numerici\n"
    "------------------------------------------------\n"
    "-> Algoritmo di Forza Bruta in O(n):\n"
    " - Numero Valori: " + str(numValues) + "\n"
    " - Punto Fisso " + str(fp00[0]) + "\n" +
    " - Tempo di Esecuzione: " + str(round(deltat00*1000,3)) + " ms\n" 
    "------------------------------------------------\n"
    "-> Algoritmo Fixed Point in O(logn):\n"
    " - Numero Valori: " + str(numValues) + "\n"
    " - Punto Fisso " + str(fp01[0]) + "\n" +
    " - Tempo di Esecuzione: " + str(round(deltat01*1000,3)) + " ms\n" 
    "------------------------------------------------\n"
    "-> Ordinamento + Algoritmo Fixed Point in O(nlogn+n):\n"
    " - Numero Valori: " + str(numValues) + "\n"
    " - Punto Fisso " + str(fp02[0]) + "\n" +
    " - Tempo di Esecuzione: " + str(round(deltat02*1000,3)) + " ms\n" 
    "------------------------------------------------\n"
)


