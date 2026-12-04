from color import tint

answer = 'S'
lista = []

while not answer in 'nNNãoNoNaonaono':
    val = int(input(f'{tint["branco"]}Digite um valor: '))

    if val in lista:
        print(f'{tint["vermelho"]}Valor Duplicado! Não será incluído.')
    else:
        print(f'{tint["verde"]}Valor adicionado com sucesso!')
        lista.append(val)

    answer = str(input(f'{tint["branco"]}Quer Continuar? [S/N] '))

print(f'{tint["cinza"]}Você inseriu os valores: {tint["roxo"]}{sorted(lista)}')