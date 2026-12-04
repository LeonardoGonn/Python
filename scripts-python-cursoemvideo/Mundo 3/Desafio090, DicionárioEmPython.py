# Import
from color import tint

# Variables
student = dict()

# Inputs
student['Nome'] = str(input(f'{tint["branco"]}Nome: '))
student['Média'] = float(input(f'Média de {student["Nome"]}: '))
student['Situação'] = '?'

# Aesthetic
print()
print(tint["roxo"]+ '-=-'*30)
print()

# Output
if student['Média'] >= 7:
    student['Situação'] = f'{tint["verde"]}Aprovado!'
elif student['Média'] >= 5:
    student['Situação'] = f'{tint["amarelo"]}Recuperação!'
elif student['Média'] < 5:
    student['Situação'] = f'{tint["vermelho"]}Reprovado!'

'''
print(f'{tint["cinza"]}— Seu Nome é {tint["azul"]}{student["Nome"]}{tint["cinza"]}.')
print(f'— Sua Média é {tint["azul"]}{student["Média"]:.1f}')
print(f'{tint["cinza"]}— Sua Situação é igual a {student["Situação"]}')
'''

for key, value in student.items():
    print(f'{tint["cinza"]}— {key} é {tint["azul"]}{value}{tint["cinza"]}')