# Imports
from color import tint
from datetime import datetime

# Variables
pessoa = dict()
currentyear = datetime.now().year

# Inputs
pessoa["Nome"] = str(input(f'{tint["branco"]}Nome: '))
birth = int(input(f'Ano de Nascimento: '))
pessoa["Idade"] = currentyear - birth
while True:
    pessoa["CTPS"] = int(input(f'{tint["branco"]}Carteira de Trabalho (0 não tem): '))
    if pessoa["CTPS"] > 0 :
        pessoa["Contratacão"] = int(input(f'Ano de Contratação: '))
        pessoa["Salário"] = float(input(f'Salário: R$ '))
        pessoa["Aposentadoria"] = pessoa["Idade"] + ((pessoa["Contratacão"] + 35) - currentyear)
        break
    elif pessoa["CTPS"] < 0:
        print(f'{tint["vermelho"]}CTPS inválido, tente novamente.')
    elif pessoa["CTPS"] == 0:
        break

# Aesthetic
print()
print(tint["cinza"]+ '-='*30)
print()

# Output & Loop
for key, value in pessoa.items():
    print(f'{tint["roxo"]}{key}{tint["cinza"]} é {tint["roxo"]}{value}')