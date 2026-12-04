from color import tint

exp = str(input(f'{tint["branco"]}Insira a expressão matemática: '))
left = exp.count('(')
right = exp.count(')')

if left == right:
    print(f'{tint["verde"]}Sua expressão é válida!')
else:
    print(f'{tint["vermelho"]}Sua expressão não é válida!')