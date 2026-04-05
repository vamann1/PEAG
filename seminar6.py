# CROSSOVER
# PC>0.5 ~0.6, 0.7
# I. BINAR / INT
    # A) CROSSOVER UNIPUNCT - il facem cand nu avem dependenta intre gene
        # X = [ 1 1 1 1 1 ]
        # Y = [ 0 0 0 0 0 ]
        # Aleator i
        # i = 2
        # C1 = [ 1 1 0 0 0 ]
        # C2 = [ 0 0 1 1 1 ]
    # B) CROSSOVER UNIFORM - la problemele de selectie
        # r in {0, 1}
        #  - 0  nu fac nimic
        #  - 1 interschimb valorile
        #ex:
        # x = [ 1 1 1 1 ]
        # y = [ 0 0 0 0 ]
        # r = [ 0 1 0 1 ]
        # C1 = [ 1 0 1 0 ]
        # C2 = [ 0 1 0 1 ]
# II. PERMUTARI
    # A) PMX - probleme de selectie, pozitiile sunt importante: n regina, probleme de scheduling
        # x = [ 1 2 | 3 4 5 6 | 7 8 ]
        # y = [ 5 6 | 7 8 1 2 | 3 4 ]
        # p1=2 p2=6 -pozitii
    # C = [ 7 8 3 4 5 6 1 2 ]
    # B) OCX - ordinea unor task uri
        # x = [ 1 2 | 3 4 5 6 | 7 8 ]
        # y = [ 5 6 | 7 8 1 2 | 3 4 ]
        # p1 = 2, p2 = 6
        # C = [ _ _ 3 4 5 6 _ _ ]
        # y = [ X X | 7 8 1 2 | X X ] am eliminat 3 4 5 6 din y, cu valorile ramae completam in C
        # C = [ 1 2 3 4 5 6 7 8 ] prima data de la p2+1 pana la n-1
        #                         dupa de la 0 pana la p1-1
    # C) CX - putin folosit
        # x = [ 1 2 3 4 5 6 7 8 ]
        #       |/  |/  |/  | |
        # y = [ 2 1 4 3 6 5 7 8 ]
        # C1 = poz(0, 1) ciclul
        # C2 = poz(2, 3)
        # C3 = poz(4, 5)     -- daca numarul ciclului este impar, atunci iau valoarea din x, altfel din y
        # C4 = poz(6)
        # C5 = poz(7)
        # C = [ 1 2 4 3 5 6 7 8 ]
    # D) ECX - unde ne intereseaza vecinii, adiacenta, pastreaza vecinii: comis-voiajor
        # x = [ 1 2 3 4 5 ]
        # y = [ 1 3 5 4 2 ]
        # n = 5
        # Cautam vecini
        # 1) Pentru 1
            # x = [ 2 5 ] | => 1 -> {2, 3, 5}
            # y = [ 3 2 ] |
        # 2) Pentru 2
            # x = {1, 3} | => 2 -> {1, 3, 4}
            # y = {4, 1} |
        # 3) Pentru 3
            # x = {2, 4} | => 3 -> {1, 2, 4, 5}
            # y = {1, 5} |
        # 4) Pentru 4
            # x = {3, 5} | => 4 -> {2, 3, 5}
            # y = {5, 2} |
        # 5) Pentru 5
            # x = {4, 1} | => 5 -> {1, 3, 4}
            # y = {3, 4} |

        # 1) C = [ 1
        # 1 se regaseste in vecinii nr. 2, 3, 5 => Alegem acele nr cu cei mai putini vecini 2 sau 5
        # 2 Alegem 2
        #   stergem 2 din



# III. NUMERE REALE
    #1. CROSSOVER SINGULAR
        # alegem random o pozitie i => Medie ponderata
    #2. CROSSOVER SIMPLU
        # pozitie i
        # pozitie j -> i->1 Medie ponderata
    #3) CROSSOVER TOTAL
        # medie ponderata pe toate genele

