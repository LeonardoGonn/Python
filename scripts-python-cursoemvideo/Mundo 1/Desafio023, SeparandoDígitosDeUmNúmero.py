from sys import exit as stop
from math import trunc as nofloat

Num = float(input('Insira um número natural, ou seja, inteiro de 0 a 999.999.999.'))

Num = nofloat(Num) # Arredonda o Num para um número natural

if Num > 999999999: # Para o código se o número for maior que o limite permitido para não dar erro
    print('O número inserido é maior que 999.999.999')
    stop()
elif Num < 0: # Para o código se o número for menor que o limite permitido para não dar erro
    print('O número inserido é menor que 0')
    stop()

# Tira espaços indesejados
Num = str(Num) # Transforma o número em uma string para
Num = Num.split() # Dividir ele em uma lista de só um item
Num = ''.join(Num) # E juntar tudo, tirando espaços impróprios colocados pelo cliente

# Analisa qual número está em cada casa decimal por meio de uma divisão pelo tamanho da casa, seguido de um arredondamento e pegando o último número do resultado com [-1], dá para fazer pelo jeito imediatamente abaixo
Unidades = Num[-1]
Dezenas = str(nofloat(int(Num)/10))[-1]
Centenas = str(nofloat(int(Num)/100))[-1]
UnidadesMilhar = str(nofloat(int(Num)/1000))[-1]
DezenasMilhar = str(nofloat(int(Num)/10000))[-1]
CentenasMilhar = str(nofloat(int(Num)/100000))[-1]
UnidadesMilhao = str(nofloat(int(Num)/1000000))[-1]
DezenasMilhao = str(nofloat(int(Num)/10000000))[-1]
CentenasMilhao = str(nofloat(int(Num)/100000000))[-1]

# Analisa as casas decimais por meio de uma divisão inteira pelo tamanho da casa por um resto da divisão do quanto de caracteres da casa em diante deseja que aparece, dá para fazer a parte imediatamente acima com este jeito também
CasaDecimal = str(int(Num) // 1 % 1000)
CasaMilhar = str(int(Num) // 1000 % 1000)
CasaMilhao = str(int(Num) // 1000000 % 1000)

# Verifica se as casas estão vázias, se tiver, tira os zeros
if int(CasaMilhar) == 0:
    CasaMilhar = ''

if int(CasaMilhao) == 0:
    CasaMilhao = ''

# Verifica se as casas estão vázias, se estiverem, tira os pontos, se tiverem algo, adiciona um ponto para organizar o número
if CasaMilhar == '':
    PontoMilhar = ''
else:
    PontoMilhar = '.'


if CasaMilhao == '':
    PontoMilhao = ''
else:
    PontoMilhao = '.'


print(f'O Número completo é {CasaMilhao}{PontoMilhao}{CasaMilhar}{PontoMilhar}{CasaDecimal}')

print(f'O número inserido contém {Unidades} unidades.')
print(f'O número inserido contém {Dezenas} dezenas.')
print(f'O número inserido contém {Centenas} centenas.')
print(f'O número inserido contém {UnidadesMilhar} unidades de milhar.')
print(f'O número inserido contém {DezenasMilhar} dezenas de milhar.')
print(f'O número inserido contém {CentenasMilhar} centenas de milhar.')
print(f'O Número inserido contém {UnidadesMilhao} unidades de milhão.')
print(f'O Número inserido contém {DezenasMilhao} dezenas de milhão.')
print(f'O Número inserido contém {CentenasMilhao} centenas de milhão')