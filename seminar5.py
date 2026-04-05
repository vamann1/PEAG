# f:[-1, 1]x[0, 0.2]x[0,1]x[0.5]->Run
# f(x1, x2, x3, x4)=1+sin(2x1-x3)+(x2*x4)^1/3
# x=9x1, x2, x3, x4)^T
# x apartine interval
# a)generare populatie initiala
# b)Mutatie de tip neuniform => generatie noua
# t=0.6

import random as rnd
import numpy as np
import math

#definitia functiei fitness
# fara a adauga restrictiile de validitate(individ)
def fitness(x):
    return 1+np.sin(2*x[0]-x[2])+pow(x[1]*x[3], 1/3)

#generare populatie initiala
def populatie_initiala(dim, a, b):
    populatie=np.zeros([dim, 5])

    for i in range (dim):
        populatie[i, :4]=np.random.uniform(a, b, 4)
        populatie[i, 5]=fitness(populatie[i, :4])
    return populatie

def mutatie_neuniforma(x, a, b, sigma):
    perturbare = np.random.uniform(0, sigma)
    y = x + perturbare

    if y < a:
        y=a
    elif  y > b:
        y=b

    return y

#generam noua populatie
def populatie_noua(populatie, dim, a, b, sigma, pm):
    populatie_m=populatie.copy()
    for i in range (dim):
        for j in range (4):
            r = rnd.random.uniform(0, 1)
            if r <= pm:
                populatie_m[i, j]=mutatie_neuniforma(populatie_m[i, j], a, b, sigma)
    populatie_m[i, 5]=fitness(populatie_m[i, :4])
