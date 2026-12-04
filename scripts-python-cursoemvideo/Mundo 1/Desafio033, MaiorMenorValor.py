val1 = float(input('Insira o primeiro valor.'))
val2 = float(input('Insira o segundo valor.'))
val3 = float(input('Insira o terceiro valor.'))

# Insere tudo dentro de uma lista e usa o method sort() para organizar tudo do menor para o maior
val = [val1, val2, val3]
val.sort()

# Pega o primeiro item da lista em ordem crescente para ser o menor e o último para ser o maior
maior = val[-1]
menor = val[0]

# Coloca os valores em uma string para usar posteriormente
valstr = f'{val1}, {val2}, {val3}'

'''
# Simplificando o  código
maior = val1
menor = val2

val = val1, val2, val3


# Verificação de quem é o maior e quem é o menor.
if val1 < val2 and val1 < val3:
    menor = val1


if val2 > val1 and val2 > val3:
    maior = val2


if val3 > val1 and val3 > val2:
    maior = val3
elif val3 < val1 and val3 < val2:
    menor = val3
'''

# Confere se os números não são idênticos
if val1 == val2 and val1 == val3:
    print(f'Os valores {valstr} são iguais.')

else:
    print(f'Entre os números {valstr}, o maior número é o {maior:.2f}.')
    print(f'Entre os números {valstr}, o menor número é o {menor:.2f}.')