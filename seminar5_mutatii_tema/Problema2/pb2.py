import numpy as np
import matplotlib.pyplot as grafic


def fitness(x):
    return 1+np.sin(2*x[0]-x[2])+(x[1]*x[3])**(1/3)

def cerinta_a(dim,a,b):
    populatie=np.zeros([dim,5])
    for i in range(dim):
        populatie[i,:4]=np.random.uniform(a,b,4)
        populatie[i,4]=fitness(populatie[i,:4])
    grafic.plot([populatie[i][-1] for i in range(dim)],"bs",markersize=12,label="Populatia initiala")
    return populatie

def mutatie_neuniforma(x,a,b,sigma):
    perturbare=np.random.normal(0,sigma)
    y=x+perturbare
    if y<a:
        y=a
    elif y>b:
        y=b
    return y


def cerinta_b(populatie,pm,a,b,sigma):
    dim=populatie.shape[0]
    populatie_m=populatie.copy()
    for i in range(dim):
        mutatie=False
        for j in range(4):
            r=np.random.uniform(0,1)
            if r<=pm:
                populatie_m[i,j]=mutatie_neuniforma(populatie[i,j],a[j],b[j],sigma)
                mutatie=True
        if mutatie:
            populatie_m[i,-1]=fitness(populatie_m[i,:-1])
            vector_formatat = [float(f"{x:.4f}") for x in populatie[i][:-1]]
            print(f"\n\nMutatie in individul {vector_formatat} cu calitatea {populatie[i][-1]:.3f}")
            vector_formatat = [float(f"{x:.4f}") for x in populatie_m[i][:-1]]
            print(f"rezulta individul {vector_formatat} cu calitatea {populatie_m[i][-1]:.3f}")

    grafic.plot([populatie_m[i][-1] for i in range(dim)],"rs",markersize=9,label="Populatia dupa mutatie")
    return populatie_m

if __name__=="__main__":
    dim=12
    pm=0.1
    a=[-1,0,0,0]
    b=[1,0.2,1,5]
    sigma=0.6
    populatie=cerinta_a(dim,a,b)
    populatie_m=cerinta_b(populatie,pm,a,b,sigma)
    grafic.legend()
    grafic.show()
