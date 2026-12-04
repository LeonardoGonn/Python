from sys import exit as stop
from color import tint

km = float(input(tint['branco']+ 'Quantos km(quilometros) você deseja viajar?'))

if km < 0:
    print(tint['amarelo']+ 'Por favor, insira um valor verdadeiro (Um número positivo, ou seja, maior que 0).')
    stop()


if km <= 200:
    print(f"{tint["verde']}Sua viagem de {km} Km (quilometros) ficará em um total de R$ {km * 0.5:.2f}')
else:
    print(f"{tint["verde']}Sua viagem de {km} Km (quilometros) ficará em um total de R$ {km * 0.45:.2f}')
