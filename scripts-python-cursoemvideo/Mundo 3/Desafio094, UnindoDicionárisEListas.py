# Imports
from color import tint

# Variables
person = dict()
persons = list()
girls = list()
answer = 'S'
media = 0

# Inputs & Loop
while answer in 'Ss':
    person['Nome'] = str(input(f'{tint["branco"]}Nome: ')).title()
    while True: # Sex
        person['Sexo'] = str(input(f'{tint["branco"]}Sexo: [M/F] ')).title()
        if person['Sexo'] in 'MF':
            break
        else:
            print(f'{tint["vermelho"]}ERRO! Por favor, digite apenas M(masculino) ou F(feminino).')
    while True: # Idade
        person['Idade'] = int(input(f'{tint["branco"]}Idade: '))
        if person['Idade'] >= 0:
            break
        else:
            print(f'{tint["vermelho"]}ERRO! Por favor, insira uma idade válida. (maior que zero)')
    persons.append(person.copy())

    while True: # Continue Answer
        answer = str(input(f'{tint["branco"]}Quer continuar? [S/N]')).title()
        if answer in 'SN':
            break
        else:
            print(f'{tint["vermelho"]}ERRO! Por favor, digite apenas S(Sim) ou N(Não).')

# Aesthetic
print()
print(tint["cinza"], '-='*30)
print()

# Output
for unit in persons:
    media += unit['Idade']
    if unit['Sexo'] in 'F':
        girls.append(unit['Nome'])

girls = ', '.join(girls)
media /= len(persons)

print(f'{tint["roxo"]}A) {tint["cinza"]}Ao todo temos {tint["roxo"]}{len(persons)} {tint["cinza"]}pessoas cadastradas.')
print(f'{tint["roxo"]}B) {tint["cinza"]}A média de idade é de {tint["roxo"]}{media} {tint["cinza"]}anos.')
print(f'{tint["roxo"]}C) {tint["cinza"]}As mulheres cadastradas foram {tint["roxo"]}{girls}{tint["cinza"]}.')
print(f'{tint["roxo"]}D) {tint["cinza"]}Lista das pessoas que estão acima da média:')
for unit in persons:
    if unit["Idade"] > media:
        print()
        for key, value in unit.items():
            print(f'{tint["cinza"]}     {key} = {tint["roxo"]}{value}', end='; ')

# Ending
print()
print()
print(' '*11, f'{tint["amarelo"]}<= FIM DO PROGRAMA =>')

