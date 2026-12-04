from sys import exit as stop
from color import tint

# Estética do Output
print(tint['amarelo']+'-=-' * 20)
print(tint['roxo']+'Analisador de Triângulos')
print(tint['amarelo']+ '-=-' * 20)

# Define os segmentos
one = float(input(tint['branco']+ 'O Tamanho do primeiro segmento é:'))
two = float(input('O Tamanho do segundo segmento é:'))
three = float(input('O Tamanho do terceiro segmento é:'))

# Verificação se os números declarados não são negativos
if one <= 0 or two <= 0 or three <= 0:
    print(f'{tint['cinza']}Por favor, insira um tamanho válido (não existe tamanho negativo ou 0)')
    stop()

# Utiliza da regra de que os segmentos tem que ser menores que a soma dos outros dois para fazer uma verificação e printar o resultado
if one < two + three and two < one + three and three < one + two:
    print(f'{tint['verde']}Os segmentos {one:.1f}, {two:.1f} e {three:.1f} podem sim formar um triângulo.')
else:
    print(f'{tint['vermelho']}Os segmentos {one:.1f}, {two:.1f} e {three:.1f} não podem formar um triângulo.')