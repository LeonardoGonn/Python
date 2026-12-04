# IMPORTS
from color import tint
from random import randint
from time import sleep as wait

# FUNCTION
def sorteia():
    rnums = list()
    print(f'{tint["cinza"]}Sorteando 5 valores da lista...')
    wait(0.3)
    for occ in range(1, 5+1):
        random = randint(1, 10)
        rnums.append(random)
        print(f'{tint["roxo"]}{random}', end='... ')
        wait(0.3)
    print(f"{f'{tint["verde"]}PRONTO!':^50}")

    return rnums


def soma_par():
    pairnums = list()
    nums = list()
    for num in sorteia():
        nums.append(num)
        if num%2 == 0:
            pairnums.append(num)
    print(f'{tint["cinza"]}Somando os valores pares de {tint["roxo"]}{nums}{tint["cinza"]}, temos {tint["roxo"]}{sum(pairnums)}')
    return pairnums


soma_par()