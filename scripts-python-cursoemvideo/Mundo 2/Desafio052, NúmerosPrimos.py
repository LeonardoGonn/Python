# Imports
from color import tint

# Estética
frase = 'Verificador de Números Primos'
print(tint['roxo'], '=-='*20)
print(tint['amarelo']+ f'{frase:^60}')
print(tint['roxo'], '=-='*20)

# Inputs
num = int(input(tint['branco']+ 'Insira o número que deseja que seja analisado:'))

# Estética
print('\n')

# Acumuladores
divisores = 0

# Loop e Verificações se é o não primo
for count in range(1, num+1):
    if num % count == 0:
        divisores += 1
        print(f"{tint["azulclaro']}{count}', end='  ')
    elif num % count != 0:
        print(f"{tint["vermelho']}{count}', end='  ')

# Estética
print('\n'
      '\n')

# Conclusão
if divisores <= 2:
    print(f"{tint["amarelo']}O número {tint['branco']}{num} {tint['amarelo']}foi divisível por {tint['branco']}{divisores} números{tint['amarelo']}. Por isto, {tint['branco']}{num} {tint['amarelo']}é um número primo.')
elif divisores > 2:
    print(f"{tint["amarelo']}O número {tint['branco']}{num} {tint['amarelo']}foi divisível por {tint['branco']}{divisores} números{tint['amarelo']}. Por isto, {tint['branco']}{num} {tint['amarelo']}não é um número primo')

# Estética
print(tint['roxo'], '=-='*20)