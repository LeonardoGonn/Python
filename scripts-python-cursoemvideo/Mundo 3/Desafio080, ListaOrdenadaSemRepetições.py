from color import tint

lista = []

for rep in range(1, 1+5):
    val = int(input(f'{tint["branco"]}Digite um valor: '))
    lista.append(val)
    lista = sorted(lista)
    pos = lista.index(val)
    if lista[-1] == val:
        print(f'{tint["cinza"]}Adicionado ao {tint["roxo"]}final {tint["cinza"]}da lista')
    else:
        print(f'{tint["cinza"]}Adicionado na {tint["roxo"]}posição {pos} {tint["cinza"]}da lista')

print('')
print(f'{tint["cinza"]}Os valores digitados em ordem foram {tint['azul']}{lista}{tint["cinza"]}.')