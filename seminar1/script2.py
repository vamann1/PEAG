#crearea unor masive cu elemente numere aleatoare
#creation of arrays with random number elements
import numpy as np

#vector cu 5 numere aleatoare, intre 10 si 19
#vector with 5 random numbers between 10 and 19
v=np.random.randint(10,20,5)

#matrice mxn cu numere generate uniform in intervalul [-5.4)
#m×n matrix with numbers uniformly generated in the interval [-5, 4)
m=3
n=2
a=np.random.uniform(-5,4,[m,n])

#constructia unei matrice mX(n+1)
#zona mxn generata aleator din distributia N(0,1)
#pe ultima coloana: suma elementelor fiecarei linii

# construction of an m×(n+1) matrix
# the m×n block is randomly generated from the N(0,1) distribution
# last column: the sum of the elements of each row

#initializare cu matricea cu toate elementele 0
#initialize with a matrix whose elements are all 0

matrice=np.zeros([m,n+1])
#generarea aleatoare in zona mxn
#random generation in the m×n block
matrice[:m,:n]=np.random.normal(0,1,[m,n])
for i in range(m):
    matrice[i,n]=sum(matrice[i,:n])
print(matrice)
