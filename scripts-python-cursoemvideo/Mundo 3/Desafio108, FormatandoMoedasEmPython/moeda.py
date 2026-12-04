def aumentar(n, add):
    res = n*((add/100)+1)
    return res


def diminuir(n, sub):
    res = -1*n*((sub/100)-1)
    return res


def dobro(n):
    res = n*2
    return res


def metade(n):
    res = n/2
    return res


def moeda(value, coin="R$"):
    res = f'{coin} {value:.2f}'.replace('.', ',')
    return res
