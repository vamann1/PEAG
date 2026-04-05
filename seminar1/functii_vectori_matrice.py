# copiati tot codul in consola pentru a vedea valorile fiecarei variabile
# copy all the code into the console to see the values of each variable

import numpy as np

#generare aleatoare vector - 25 intregi intre -3 si 10
# random vector generation – 25 integers between −3 and 10

v=np.random.randint(3,7,25)

#generare aleatore matrice - 3x4, elemente generate uniform pe [-2,7]
# random matrix generation – 3×4, elements uniformly generated in [-2, 7]

a=np.random.uniform(-2,7,[3,5])

#calcul element maxim
# compute maximum element

maxim_v1=v.max()

maxim_a=a.max()

#cautare valoarea 5 in vector
# search for the value 5 in the vector

poz1=np.argwhere(v==5)
# poz1 are numar aparitii linii si o coloana
# poz1 has a number of rows occurrences and one column

for x in poz1:
    print(x[0])

#cautare valoarea a[0,0] in matrice
# search for the value a[0,0] in the matrix

poz2=np.argwhere(a==a[0,0])
# poz1 are numar aparitii linii si doua coloane
# poz1 has a number of occurrence rows and two columns

for x in poz2:
    print(x[0],x[1])

# sortare vector
# vector sorting

v_sort=np.sort(v)


#sortare matrice dupa ultima coloana
# matrix sorting by the last column

indici=a[:,-1].argsort()
b=a[indici]

# valoare medie vector
# vector mean value
val_medie=np.mean(v)

# deviatie standard vector
# vector standard deviation
dev_std=np.std(v)

# vectorul valorilor medii pe fiecare din cele 3 linii ale lui a
# the vector of mean values for each of the 3 rows of a
med_linii=np.zeros(3)
for i in range(3):
    med_linii[i]=np.mean(a[i])


