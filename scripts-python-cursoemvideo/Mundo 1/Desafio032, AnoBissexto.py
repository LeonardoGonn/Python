from datetime import date
from color import tint

ano = int(input(tint['branco']+ 'Qual ano quer analisar? (Insira 0 para o ano atual)'))


if ano == 0:
    atual = 'em que estamos ('
    pos = ')'
    ano = date.today().year
else:
    atual = ''
    pos = ''


if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    bol = 'é'
    cor = tint['verde']
else:
    bol  = 'não é'
    cor = tint['vermelho']

print(f'{cor}O Ano {atual}{ano}{pos} {bol} um ano bissexto.')
