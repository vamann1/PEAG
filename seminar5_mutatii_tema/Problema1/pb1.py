import numpy as np
import matplotlib.pyplot as grafic


def fitness(p):
    n=p.size
    val=len([(i,j) for i in range(n-1) for j in range(i+1,n) if p[i]<p[j]])
    #echivalent cu
    # val=0
    # for i in range(n-1):
    #     for j in range(i+1,n):
    #         if p[i]<p[j]:
    #             val+=1
    return val

def cerinta_a(dim,n):
    populatie=np.zeros([dim,n+1],dtype="int")
    for i in range(dim):
        populatie[i,:n]=np.random.permutation(n)
        populatie[i,n]=fitness(populatie[i,:n])
    grafic.plot([populatie[i][-1] for i in range(dim)],"bs",markersize=12,label="Populatia initiala")
    return populatie

def interschimbare(p):
    n=len(p)
    i=np.random.randint(0,n-1)
    j=np.random.randint(i+1,n)
    r=p.copy()
    r[i],r[j]=p[j],p[i]
    print(f"\n\ninterschimbare in permutarea {p}, pozitiile ({i},{j})")
    print(f"\nrezulta permutarea {r}")
    return r

def cerinta_b(populatie,pm):
    dim=populatie.shape[0]
    populatie_m=populatie.copy()
    for i in range(dim):
        r=np.random.uniform(0,1)
        if r<=pm:
            populatie_m[i,:-1]=interschimbare(populatie[i,:-1])
            populatie_m[i,-1]=fitness(populatie_m[i,:-1])
    grafic.plot([populatie_m[i][-1] for i in range(dim)],"rs",markersize=9,label="Populatia dupa mutatie")
    return populatie_m

if __name__=="__main__":
    n=8
    dim=10
    pm=0.2
    populatie=cerinta_a(dim,n)
    print(populatie)
    populatie_m=cerinta_b(populatie,pm)
    grafic.legend()
    grafic.show()
