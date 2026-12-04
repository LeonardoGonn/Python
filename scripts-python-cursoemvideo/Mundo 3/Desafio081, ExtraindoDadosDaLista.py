from color import tint

answer = 'S'
lista = []
cont = 0

while not answer in 'NoNaoNnonaon':
    cont += 1
    val = int(input(f'{tint["branco"]}Digite um valor:'))
    lista.append(val)
    answer = str(input(f'{tint["branco"]}Deseja continuar? [S/N] '))

print('')
print(f'{tint["cinza"]}Você digitou {tint["azul"]}{cont} {tint["cinza"]}elementos.')
print(f'{tint["cinza"]}Os valores em ordem decrescente são {tint["roxo"]}{sorted(lista, reverse=True)}')
if 5 in lista:
    print(f'{tint["cinza"]}O valor 5 {tint["verde"]}faz parte {tint["cinza"]}da lista!')
else:
    print(f'{tint["cinza"]}O valor 5 {tint["vermelho"]}não faz parte {tint["cinza"]}da lista!')