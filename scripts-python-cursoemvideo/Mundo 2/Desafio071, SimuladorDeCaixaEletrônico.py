# Imports
from color import tint

# Estética
frase = 'BANCO CEV'
print(tint['verde']+ '='*40)
print(f'{tint['amarelo']}{frase:^40}')
print(tint['verde']+ '='*40)

# Inputs + Debug
while True:
    val = int(input(f'{tint['branco']}Insira o valor que deseja sacar: '))
    if val >= 0:
        break

    print(f'{tint['vermelho']}Valor inválido, por favor, tente novamente.')

print()

# Verifica se dá para pegar tais cédulas com o dinheiro ainda para sacar
val100 = val // 100
val -= val100 * 100

val50 = val // 50
val -= val50 * 50

val20 = val // 20
val -= val20 * 20

val10 = val // 10
val -= val10 * 10

val5 = val // 5
val -= val5 * 5

val2 = val // 2
val -= val2 * 2

notelist = [('R$ 100', val100), ('R$ 50', val50), ('R$ 20', val20), ('R$ 10', val10), ('R$ 5', val5), ('R$ 2', val2)]

# Output
print(f'{tint['verde']}Você irá sacar um total de:')
for tupla in notelist:
    cedula = tupla[1]
    valor = tupla[0]
    if cedula > 0:
        print(f'{tint['amarelo']}{cedula} notas de {valor}')

print()

# Finalização
print(tint['verde']+ '='*40)
print()
print(tint['amarelo']+ 'Volte sempre ao BANCO CEV! Tenha uma bom dia!')