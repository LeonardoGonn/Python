from sys import exit as stop
from color import tint

speed = float(input(tint['branco']+ 'A Quantos km/h(quilometros por hora) o carro passou pelo radar?'))

if speed < 0:
    print(tint['amarelo']+ 'Por favor, insira uma velocidade verdadeira. (Um número positivo, ou seja, maior que 0)')
    stop()


if speed > 80:
    multa = (speed - 80) * 7
    print(f"{tint["vermelho']}O Limite de velocidade permitido na via foi excedido. O Motorista foi multado no valor de R$ {multa:.2f}')
else:
    print(f"{tint["verde']}Tudo em ordem por aqui, pode continuar seu trajeto.')
