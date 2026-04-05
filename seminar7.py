import copy
import random

import numpy as np

#functia fitness
def fitness(x):
    return sum(x)

#punctul a: definirea populattiei initiale
def cerinta_a(dim):
    #initializez lista populatiei
    populatie=[]
    for i in range(dim):
        individ=random.choices([0, 1], k=7)
        individ.append(fitness(individ))
        populatie.append(individ)
    return populatie

def recombinare(x, y):
    i, j =sorted(random.sample(range(1, 6), 2))
    copil1 = x[:i] + y[i:j] + x[j:]
    copil2 = y[:i] + x[i:j] + y[j:]
    return copil1, copil2



#punctul b, noua generatie
def cerinta_b(parinti, pc):
    copii =copy.deepcopy(parinti)
    dim=len(parinti)
    for i in range(0, dim-1, 2):
        p=random.uniform(0, 1)
        if p<pc:
            parinte1=parinti[i][:-1]
            parinte2=parinti[i+1][:-1]
            copil1, copil2=recombinare(parinte1, parinte2)
            copil1.append(fitness(copil1))
            copil2.append(fitness(copil2))
            copii[i] = copil1.copy()
            copii[i+1] = copil2.copy()
    return copii