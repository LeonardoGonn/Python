# Imports
from color import tint
from time import sleep as wait

# Variables
students = list()
student = ['', 0, 0]
answer = name = 'S'
grade1 = grade2 = counter = gradecheck = 0

# Aesthetic
phrase = 'BOLETIM ESCOLAR'
phrase2 = 'Cadastro de Alunos'
print(tint["cinza"]+ '=-'*30)
print(f'{tint["roxo"]}{phrase:^60}')
print(tint["cinza"]+ '=-'*30)
print(f'{tint["roxo"]}{phrase2:^60}')
print(tint["branco"])

# Loop
while not answer in 'NNãoNaoNoNotnnãonaononot':
    counter += 1

    #Aesthetic
    loopphrase = f'{counter}° Aluno'
    print(f'{loopphrase:^60}')

    #Inputs
    student[0] = str(input(f'Nome: '))
    student[1] = float(input(f'Nota 1: '))
    student[2] = float(input(f'Nota 2: '))
    answer = str(input(f'Deseja continuar? [S/N] '))
    answer = answer.replace(' ', '').title()
    print()

    #List
    students.append(student[:])

# Aesthetic
phrase3 = 'Boletim'
print(tint["cinza"]+ '=-'*30)
print()
print(f'{tint["roxo"]}{phrase3:^60}')
print()

# Report Card
no = 'No.'
name = 'NOME'
average = 'MÉDIA'
print(' '*15, tint["cinza"], '-'*30)
print(' '*16, f'{tint["branco"]}{no:<5}{name:<20}{average:<5}')
print(' '*15, tint["cinza"], '-'*30)

 #ReportCardLoop
for index, std in enumerate(students):
    print(tint["roxo"], ' '*15, f'{index:<5}{std[0]:<20}{(std[1]+std[2])/2:<5}')

# Aesthetic
print()
print(tint["cinza"]+ '=-'*30)

# Analisys
print()
while True:
    gradecheck = int(input(f'{tint["branco"]}Deseja checar as notas de qual aluno? (Digite seu No.) (Insira 999 para encerrar): '))
    if gradecheck == 999:
        break
    elif gradecheck > len(students)-1 or gradecheck < 0:
        print(f'{tint["vermelho"]}No. inserido inválido. Tente novamente.')
    else:
        print(f'Notas de {students[gradecheck][0]} são {tint["roxo"]}[{students[gradecheck][1]:.1f}, {students[gradecheck][2]:.1f}]')
    print(tint["cinza"]+ '-'*60)

print()
endingphrase = "Encerrando..."
endphrase = 'PROGRAMA ENCERRADO.'
print(f'{tint["vermelho"]}{endingphrase:^60}')
wait(2)
print(f'{endphrase:^60}')
print()
print(tint["cinza"]+ '=-'*30)
