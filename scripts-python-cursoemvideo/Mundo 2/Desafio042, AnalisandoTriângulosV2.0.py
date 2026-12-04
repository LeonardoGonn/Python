from sys import exit as stop
from color import tint

# Estética do Output
frase = 'Analisador de Triângulos v2.0'
print(tint['amarelo']+ '-=-' * 20)
print(f'{tint['roxo']}{frase:^60}')
print(tint['amarelo']+ '-=-' * 20)

# Definindo os Segmentos
seg1 = float(input(tint['branco']+ 'O Primeiro segmento mede ... cm?'))
seg2 = float(input('O Segundo segmento mede ... cm?'))
seg3 = float(input('O Terceiro segmento mede ... cm?'))

# Verificando se os Números Declarados não são Negativos
if seg1 < 0 or seg2 < 0 or seg3 < 0:
    print(f'{tint['vermelho']}Por favor, insira números positivos. (acima de 0)')
    stop()

# Pode formar um triângulo?
if seg1 < (seg2 + seg3) and seg2 < (seg1 + seg3) and seg3 < (seg1 + seg2):
    # Definindo o tipo de triângulo
    if seg1 == seg2 and seg1 == seg3:
        print(f'{tint['verde']}O Triângulo com os segmentos {seg1:.1f}, {seg2:.1f} e {seg3:.1f}, além de poderem formar um triângulo, formam um triângulo Equilátero. (Todos os lados iguais)')
    elif seg1 == seg2 or seg1 == seg3:
        print(f'{tint['azulclaro']}O Triângulo com os segmentos {seg1:.1f}, {seg2:.1f} e {seg3:.1f}, além de poderem formar um triângulo, formam um triângulo Isósceles. (Dois lados iguais)')
    elif seg1 != seg2 and seg1 != seg3:
        print(f'{tint['azul']}O Triângulo com os segmentos {seg1:.1f}, {seg2:.1f} e {seg3:.1f}, além de poderem formar um triângulo, formam um triângulo Escaleno. (Todos os lados diferentes)')
    else:
        print(f'{tint['vermelho']}Os segmentos {seg1:.1f}, {seg2:.1f} e {seg3:.1f} não podem formar um triângulo.')