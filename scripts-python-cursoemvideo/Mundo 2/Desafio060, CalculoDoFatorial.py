# Imports
from color import tint
#Também é possível se fazer importando a função factorial() do módulo math.

# Estética
frase = 'Cálculadora de Fatorial'
print(tint['amarelo']+ '=-='*100)
print(f"{tint["roxo']}{frase:^300}')
print('')

# Inputs
num = int(input(f"{tint["branco']}Insira o número natural que deseja obter o fatorial:'))

# Estética
print('')

# Acumuladores
numatual = num
frasenum = ''
fatorial = 1

# Loop
while not numatual == 0:
    frasenum += str(numatual)+ 'x'
    fatorial *= numatual
    numatual -= 1

# Fatiamento
frasenum = frasenum[0:-1]

# Resultado
print(f"{tint["roxo']}O Resultado de {tint['amarelo']}{num}! {tint['roxo']}é {tint['amarelo']}{frasenum}{tint['roxo']}, que é igual a: {tint['amarelo']}{fatorial}{tint['roxo']}.')

# Estética
print('')
print(tint['amarelo']+ '=-='*100)
