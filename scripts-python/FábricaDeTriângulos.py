# Imports
from color import tint

# Estética
frase = 'Fábrica de Triângulos'
print(f'{tint["roxo"]}=-='*102)
print(f'{tint["amarelo"]}{frase:^309}')
print(f'{tint["roxo"]}=-='*102)

# Inputs
numc = int(input(f'{tint["branco"]}\nNúmero de Camadas:'))
choice = str(input('Deseja uma pirâmide Magra ou Gorda?')).split()
choice = ''.join(choice).title()

# Verificação de Inputs
if choice != 'Gorda' and choice != 'Magra':
    print(f'{tint["vermelho"]}Escolha inválida, por favor, insira uma opção entre Gorda ou Magra.')
    exit()

# Estética
print('\n')

# Acumuladores
points = '.'

# Loop
for c in range(1, numc+1):
   print(f'{tint["amarelo"]}{points:^309}')

   if choice == 'Gorda':
       points += '....'

   elif choice == 'Magra':
       points += '..'


# Estética
print('\n', f'{tint["roxo"]}=-='*102)