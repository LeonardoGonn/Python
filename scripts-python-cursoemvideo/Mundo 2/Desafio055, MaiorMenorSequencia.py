# Imports
from color import tint

# Inputs
qpessoas = int(input(tint['branco']+ 'Quantas pessoas serão analisadas?'))

# Acumuladores
lista = []

# Loop
for i in range(1, qpessoas+1):
    peso = float(input(f'Insira o peso da {i}° pessoa:'))

    # Verificação se o peso é verídico
    if peso <= 0:
        print(f"{tint["vermelho']}O Peso inserido não é válido. (número negativo)')
        exit()

    lista.insert(-1, peso)

# Organiza a sequência do menor para o maior
lista.sort()

# Printa a resposta
print(f"{tint["azulclaro']}O Maior peso dentre as {qpessoas} pessoas é: {lista[-1]}')
print(f"{tint["verde']}O Menor peso dentre as {qpessoas} pessoas é {lista[0]}')