from color import tint
from datetime import date
from sys import exit as stop

nasc = int(input(tint['branco']+ 'Em qual ano você nasceu?'))
sexo = str(input('Qual o seu gênero? (M para masculino e F para feminino.')).title().strip()
atual = int(date.today().year)
idade = atual - nasc

if sexo == 'F':
    print(f"{tint["roxo']}O Alistamento Obrigatório no Brasil é somente para homens.')
    stop()

if idade < 0:
    print(f"{tint["vermelho']}Por favor, insira uma idade verdadeira (maior que o ano atual, que é {atual})')
    stop()

if idade < 18:
    print(f"{tint["verde']}Ainda não chegou a hora de se alistar, você nasceu em {nasc} e agora estamos em {atual}, o que significa que você tem {idade} anos, ainda falta {18 - idade} para seu alistamento, que será em {nasc + 18}.')
elif idade == 18:
    print(f"{tint["amarelo']}Você tem 18 anos, então está no ano de se alistar, por favor, dirija-se a um posto militar o mais rápido possível para efetuar o alistamento obrigatório.')
else:
    print(f"{tint["vermelho']}Seu alistamento foi em {nasc + 18}, esperamos que você já tenha se alistado. Caso não se alistou ainda, era para ter se alistado {(atual) - (nasc + 18)} anos atrás.')