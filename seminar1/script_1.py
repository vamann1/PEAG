# afisare
# display
print('Buna ziua!')

# citire de la tastatura
# implicit tipul transferat este clasa str

# keyboard input
# by default, the transferred type is class str

n = input('n=')
print('Tipul datei n este', type(n))

# pentru a lucra cu n ca data int - schimbare de tip
# to work with n as an int - type conversion

n = int(n)
print('Acum tipul datei n este', type(n))

# atribuire
# assigment
m = n + 7
print('m=', m)

# atribuire multipla
# multiple assigment
a, b, c = 1.2, -5, 'menta'
print(a, '\n', b, '\n', c)
x = y = z = 2 * a + b
print(x, '\n', y, '\n', z)

import numpy

# citire vector dintr-un fisier text
# read a vector from a text file
v = numpy.genfromtxt('fis1.txt', int)
print(v)

# scriere vector in fisier text
# write a vector to a text file
numpy.savetxt('fis2.txt', v, '%i')

##STRUCTURA IF
# if-else
# verificarea paritatii lui n

## IF STRUCTURE
# if-else
# check the parity of n
if n % 2 == 0:
    print(n, ' este par')
else:
    print(n, ' este impar')

# if-elif-else
# verificarea proprietatii de divizibilitate cu 3 a lui n

# if-elif-else
# check the divisibility property by 3 of n
if n % 3 == 0:
    print(n, ' divizibil cu 3')
elif n % 3 == 1:
    print(n, ' nedivizibil cu 3, rest 1')
else:
    print(n, ' nedivizibi cu 3, rest 2')

# structura while
# produsul elementelor pozitive ale vectorului v

# while structure
# product of the positive elements of vector v

p, exista = 1, False
i = 0
dim = len(v)
while (i < dim):
    if v[i] > 0:
        p *= v[i]
        exista = True
    i = i + 1
if exista:
    print('Produsul este ', p)
else:
    print('Nu exista elemente pozitive')

# structura for
# parcurgere "standard", cu indice in 0,1,...,dim-1

# for structure
# "standard" iteration, with index 0,1,...,dim-1
p, exista = 1, False
for i in range(dim):
    if v[i] > 0:
        p *= v[i]
        exista = True
if exista:
    print('Produsul este ', p)
else:
    print('Nu exista elemente pozitive')

# parcurgere element cu element
# element-by-element iteration
p, exista = 1, False
for element in v:
    if element > 0:
        p *= element
        exista = True

if exista:
    print('Produsul este ', p)
else:
    print('Nu exista elemente pozitive')

# citire si prelucrare matrice
# read and process a matrix

a = numpy.genfromtxt('fis3.txt', int)
# calculul elementelor minim si maxim
# dimensiunile matricei

# compute the minimum and maximum elements
# matrix dimensions
lin, col = a.shape
minim = maxim = a[0, 0]
for i in range(lin):
    for j in range(col):
        if minim > a[i, j]:
            minim = a[i, j]
        elif maxim < a[i, j]:
            maxim = a[i, j]
print('Minimul este', minim, ' si maximul este ', maxim)

# echivalent
# equivalent
minim,maxim=a.min(),a.max()
print('Minimul este', minim, ' si maximul este ', maxim)

# copierea unei matrice in fisier text - similar vectorilor
# copy a matrix to a text file - similar to vectors
numpy.savetxt('matrice.txt',a,'%i')
numpy.savetxt('matrice1.txt',a,'%.2f')