import random

def fn(input):
    x = input[0]
    y= input[1]
    z = input[2]
    return x**2 -2*y*z

def fitness(candidat):
    x = candidat[0]
    y= candidat[1]
    z = candidat[2]

    return x+y+z<10, fn(candidat)

def gen_candidat():
    candidat =  [random.uniform(-2, 7), random.uniform(-2, 7), random.uniform(-2, 7)]
    fezabil, valoare = fitness(candidat)
    while fezabil == False:
        candidat = [random.uniform(-2, 7), random.uniform(-2, 7), random.uniform(-2, 7)]
    return candidat



def main():
    for _ in range(20):
        candidat = gen_candidat()
        print(f"x={candidat[0]} y={candidat[1]} z={candidat[2]}, valoare={fn(candidat)}")

main()