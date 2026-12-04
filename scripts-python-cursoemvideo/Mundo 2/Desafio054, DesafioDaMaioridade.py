# Imports
from color import tint
from datetime import date

# Acumuladores
menores = 0
maiores = 0
idades = []

# Inputs
pessoas = int(input(f"{tint["branco']}Quantas pessoas serão contadas?'))

for i in range(1, pessoas+1):
    year = int(input(f'Insira o ano de nascimento da {i}° pessoa:'))
    idade = date.today().year - year
    idades.insert(i, str(idade))

    if idade < 0:
        print(f"{tint["vermelho']}Por favor, digite uma data de nascimento válida.')
        exit()

    if idade >= 18:
        maiores += 1
    elif idade < 18:
        menores += 1


idades = ', '.join(idades)
print(f"{tint["roxo']}As pessoas cujas as idades são respectivamente {tint['amarelo']}{idades}{tint['roxo']}, onde {tint['azul']}{menores} delas são de menor, ou seja, possuem menos de 18 anos {tint['roxo']} e {tint['verde']}{maiores} delas são de maior, ou seja possuem mais de 18 anos.')
