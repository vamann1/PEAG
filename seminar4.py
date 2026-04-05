import copy
import random
import numpy as np
import matplotlib.pyplot as grafic


#functia fitness
#input x y z
#output: validitatea individului(daca respecta conditia), valoarea functiei
def fitness(x, y, z):
    val = x+y-2*z
    val_functie=x*x*x+2*y-3*z
    return val<=14, val_functie

def gen(a, b, dim):
    pop=[]
    for i in range(dim):
        ready=False
        while ready==False:
            x=[random.uniform(a,b) for _ in range(3)]
            ok, val=fitness(x[0], x[1], x[2])

        x.append(val)
        pop.append(x)
    vectv=[pop[i][-1] for i in range(dim)]
    grafic.plot(vectv, "gs", markersize=10, label="Fitness")
    return pop

def mutatie(pop, a, b, max, pm):
    mpop=copy.deepcopy(pop)
    dim=len(pop)