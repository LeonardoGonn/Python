from color import tint

val1 = float(input(tint['branco']+ 'Insira o primeiro valor.'))
val2 = float(input('Insira o segundo valor.'))

# Insere tudo dentro de uma lista e usa o method sort() para organizar tudo do menor para o maior
val = [val1, val2]
val.sort()

# Pega o primeiro item da lista em ordem crescente para ser o menor e o último para ser o maior
maior = val[-1]
menor = val[0]

# Coloca os valores em uma string para usar posteriormente
valstr = f'{val1}, {val2}'


# Confere se os números não são idênticos
if val1 == val2:
    print(f"{tint["vermelho']}Os valores {valstr} são iguais.')

else:
    print(f"{tint["amarelo']}Entre os números {valstr}, o maior número é o {maior:.2f}.')
    print(f"{tint["azul']}Entre os números {valstr}, o menor número é o {menor:.2f}.')
