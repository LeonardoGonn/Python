# Imports
from color import tint

# Debug
while True:
    num = int(input(f'{tint['branco']}Digite um número entre 0 e 20: '))

    if 0 <= num <= 20:
        break

    print(f'{tint['vermelho']}Número invalido, por favor, tente novamente.')

# Tupla
tupla = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze', 'quatorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove', 'vinte')

# Print
print(f'{tint['azul']}Você digitou o número {tint['branco']}{tupla[num]}')