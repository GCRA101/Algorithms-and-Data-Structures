# -*- coding: utf-8 -*-
"""
LEZIONE 21b - DIVIDE ET IMPERA - CALCOLO delle OCCORRENZE

Divide Et Impera --------------------------------------------------------------
La Tecnica del Divide Et Impera e' una fondamentale tecnica di progettazione
di algoritmi che consiste nello scomporre un problema in sotto-parti piu'
piccole (Divide) fino a che esse non risultano essere risolvibili in modo
semplice in quanto ridotte a sotto-problemi elementari.
La soluzione del problema globale si ottiene combinando insieme (Impera) tutte
le soluzioni parziali ottenute sui sotto-problemi elementari.

Calcolo delle Occorrenze ------------------------------------------------------
-- Origini -------------------------------
Il problema del Calcolo delle Occorrenze (dato un vettore A di n elementi
ordinati in modo non decrescente e un valore target x, determinare quante volte
x compare all'interno di A) e' un classico esercizio di algoritmica sulle
strutture dati ordinate.
Non e' attribuito a un singolo inventore: nasce come estensione naturale della
ricerca binaria (John Mauchly, Moore School Lectures, 1946), sfruttando il
fatto che in un vettore ordinato tutte le copie di un elemento sono adiacenti
e formano un unico blocco contiguo.
-- Algoritmo di Forza Bruta --------------
Inizialmente, il problema era risolto con una scansione lineare: si scorrono
tutti gli indici del vettore e si incrementa un contatore ogni volta che
A[i] = x.
Questo algoritmo funzionava ma ignorava completamente l'ordinamento del
vettore, con un costo computazionale - O(n).
-- Algoritmo Divide Et Impera ------------
Si osserva che, essendo il vettore ordinato, tutti gli elementi uguali a x
sono raggruppati in un unico blocco contiguo, preceduti dagli elementi
strettamente minori di x e seguiti da quelli strettamente maggiori di x.
Il numero totale di occorrenze si ottiene quindi per sottrazione:
    occorrenze = n - a - b
dove:
• a = numero di elementi strettamente maggiori di x (A[k] > x)
• b = numero di elementi strettamente minori di x (A[k] < x)
Il problema si riduce a calcolare a e b tramite due varianti della ricerca
binaria (Divide Et Impera):
• Ricerca Elementi Minori (smallerValues): si cerca il bordo sinistro del
blocco di x; raggiunto il caso base (i > j), l'indice i corrisponde
esattamente al numero di elementi minori di x.
• Ricerca Elementi Maggiori (biggerValues): si cerca il bordo destro del
blocco di x; raggiunto il caso base (i > j), la differenza len(A) - i
corrisponde al numero di elementi maggiori di x.
In entrambe le ricerche, ad ogni passo si prosegue su un solo lato scartando
l'altro.
Il costo computazionale di questo algoritmo e' T(n) = 2 * [T(n/2) + Θ(1)] =
O(logn), contro O(n) della forza bruta.
Di seguito, vediamo la formulazione degli algoritmi per la risoluzione del
Calcolo delle Occorrenze:
	• Algoritmo di Forza Bruta (scansione lineare) in O(n)
	• Algoritmo Divide Et Impera (doppia ricerca binaria modificata) in O(logn)
Nota: se il vettore non e' ordinato, le occorrenze non sono contigue e la
ricerca binaria non e' applicabile: nel caso peggiore si torna a O(n).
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



# =============== ALGORITMO per il CALCOLO delle OCCORRENZE ===================


# ALGORITMO di FORZA BRUTA in Θ(n)
# ----------------------------------------------------------------------------
'''
L'algoritmo di forza bruta si limita a scorrere tutti gli elementi del vettore
ed eseguire il conteggio di tutti gli elementi = x.
'''

def countOccurrences_BruteForce(A,x):                        # T(n)
    count = 0                                                # Θ(1)
    for i in range(0,len(A)):                                # n*Θ(1)   (A)
        if A[i]==x: count+=1                                 # Θ(1)
    return count                                             # Θ(1)     (B)

# Costo Computazionale: T(n) = Θ(n) - CASO MIGLIORE/PEGGIORE
        
# Commenti
# (A): Si scorrono tutti gli elementi del vettore e si aggiorna il contatore
#      tutte le volte che si trova A[i]==x.
# (B): Si restituisce il numero di occorrenze.


# ALGORITMO DIVIDE ET IMPERA in O(logn)
# ----------------------------------------------------------------------------
''' 
L'algoritmo e' progettato sulla falsa-riga del Binary Search.
Dopo aver ordinato il vettore in ordine crescente usando un algoritmo di
ordinamento ottimo (e.g. Mergesort), si esegue l'algoritmo divide et impera due
volte. La prima per trovare il numero di elementi strettamente maggiori di x (a).
La seconda per trovare il numero di elementi strettamente minori di x (b).
Sottraendo entrambi dal numero totale di elementi n (n - a - b), si ottiene
il numero di occorrenze di x nel vettore che, essendo ordinato, risulteranno
essere tutte adiacenti le une alle altre.
'''
        
# Funzione Ricorsiva Divide Et Impera -----------------------------------------

def smallerValues(A,i,j,x):                                     # T(n)
    if i>j: return i                                            # Θ(1)     (D)
    m = (i+j)//2                                                # Θ(1)  
    if A[m]<x: i=m+1                                            # Θ(1)  
    else: j=m-1                                                 # Θ(1)  
    return smallerValues(A,i,j,x)                               # T(n/2)

# Costo Computazionale: T(n) = T(n/2)+Θ(1) = Θ(logn)

def biggerValues(A,i,j,x):                                      # T(n)
    if i>j: return len(A)-i                                     # Θ(1)     (E) 
    m = (i+j)//2                                                # Θ(1)  
    if A[m]<=x: i=m+1                                           # Θ(1)  
    else: j=m-1                                                 # Θ(1)  
    return biggerValues(A,i,j,x)                                # T(n/2)

# Costo Computazionale: T(n) = T(n/2)+Θ(1) = Θ(logn)

def countOccurrences(A,x):                                      # T(n)
    n = len(A)                                                  # Θ(1)      
    a = biggerValues(A,0,len(A)-1,x)                            # Θ(logn)  (A)
    b = smallerValues(A,0,len(A)-1,x)                           # Θ(logn)  (B)
    return n - a - b                                            # Θ(1)     (C) 
 
# Costo Computazionale: T(n) = Θ(logn)  - CASO MIGLIORE/PEGGIORE

# Commenti
# (A): Si esegue l'algoritmo ricorsivo Divide-Et-Impera per il conteggio degli
#      elementi del vettore A maggiori di x
# (B): Si esegue l'algoritmo ricorsivo Divide-Et-Impera per il conteggio degli
#      elementi del vettore A minori di x
# (C): Si restituisce la differenza tra il numero totale degli elementi del
#      vettore e la somma degli elementi che risultano essere minori o maggiori
#      di x (quindi NON uguali)
# (D): Raggiunto il caso base, l'indice dell'ultimo elemento minore di x e'
#      i-1. Quindi il numero di elementi minori di x e' =i tenendo conto che
#      essi partono da 0.
# (E): Raggiunto il caso base, l'indice del primo elemento maggiore di x e'
#      i. Quindi il numero di elementi maggiori di x e' =(len(A) - 1) - i + 1 
#      tenendo conto che essi partono da 0.




" ESEMPI ********************************************************************"

"""
ESEMPIO 01
Si consideri 1 milione di valori numerici.
Si risolva il Problema del Calcolo delle Occorrenze con algoritmo di forza 
bruta O(n) e algoritmo Divide Et Impera O(logn).
Si valuti e si confronti il tempo di esecuzione di ciascuno.
"""

# Lettura Valori da file di testo esterno ed Estrazione di un sotto-gruppo
valuesPool = [int(x) for x in loadValuesFromFile("1M_values_CO.txt")]
i, j = 0, 500000
numValues = j-i
sub_array = valuesPool[i:j]
x = 1775169
mergeSort(sub_array,0,len(sub_array)-1)
# Algortimo di Forza Bruta [O(n)]
t00i = time.perf_counter()  
co00 = countOccurrences_BruteForce(sub_array,x)
deltat00 = time.perf_counter() - t00i
# Divide Et Impera - Algortimo Count Occurrences [O(logn)]
t01i = time.perf_counter()  
co01 = countOccurrences(sub_array,x)
deltat01 = time.perf_counter() - t01i

print(
    "\n---------------------------------------------------------------------\n"
    "Divide Et Impera - Conteggio delle Occorrenze:\n"
    "Esempio - 1 Milione di Valori Numerici\n"
    "------------------------------------------------\n"
    "-> Algoritmo di Forza Bruta in O(n):\n"
    " - Numero Valori: " + str(numValues) + "\n"
    " - Valore Occorrenze: " + str(x) + "\n" +
    " - Numero Occorrenze: " + str(co00) + "\n" +
    " - Tempo di Esecuzione: " + str(round(deltat00*1000,3)) + " ms\n" 
    "------------------------------------------------\n"
    "-> Algoritmo Fixed Point in O(logn):\n"
    " - Numero Valori: " + str(numValues) + "\n"
    " - Valore Occorrenze: " + str(x) + "\n" +
    " - Numero Occorrenze: " + str(co01) + "\n" +
    " - Tempo di Esecuzione: " + str(round(deltat01*1000,3)) + " ms\n" 
    "------------------------------------------------\n"

)


