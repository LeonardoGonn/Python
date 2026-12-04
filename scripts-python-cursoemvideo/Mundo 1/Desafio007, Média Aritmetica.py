# Pede para insirar as notas e os nomes dos alunos, salvando o valor em float, que é número quebrado, ao contrário de int, que e inteiro, e os nomes salvando em string

# Aluno 1
Aluno1 = input('Insira o nome do primeiro aluno.')
Nota1 = float(input('Insira a nota do primeiro aluno. (no caso de números quebrados, insira "." no lugar ","")'))

# Aluno 2
Aluno2 = input('Insira o nome do segundo aluno.')
Nota2 = float(input('Insira a nota do segundo aluno. (no caso de números quebrados, insira "." no lugar ","")'))

# Aluno 3
Aluno3 = input('Insira o nome do terceiro aluno.')
Nota3 = float(input('Insira a nota do terceiro aluno. (no caso de números quebrados, insira "." no lugar ","")'))

# Aluno 4
Aluno4 = input('Insira o nome do quarto aluno.')
Nota4 = float(input('Insira a nota do terceiro aluno. (no caso de números quebrados, insira "." no lugar ","")'))

# Aluno 5
Aluno5 = input('Insira o nome do quinto aluno.')
Nota5 = float(input('Insira a nota do terceiro aluno. (no caso de números quebrados, insira "." no lugar ","")'))

# Junta todas os alunos numa variável

Alunos = [Aluno1, Aluno2, Aluno3, Aluno4, Aluno5]

# Verifica quantos alunos tem na lista e guarda o número numa variável para calcular a média

QAlunos = len(Alunos)

# Calcula a média e armazena, fazendo com base no número de alunos.

Média = (Nota1 + Nota2 + Nota3 + Nota4 + Nota5) / QAlunos

# Transforma a Média em Float

Média = float(Média)


# Aluno 1
if Nota1 >= Média:
    print(f"{Aluno1} foi aprovado. ")
else: print(f"{Aluno1} foi reprovado. ")
 
# Aluno 2
if Nota2 >= Média:
    print(f"{Aluno2} foi aprovado. ")
else: print(f"{Aluno2} foi reprovado. ")

# Aluno 3
if Nota3 >= Média:
    print(f"{Aluno3} foi aprovado. ")
else: print(f"{Aluno3} foi reprovado. ")

# Aluno 4
if Nota4 >= Média:
    print(f"{Aluno4} foi aprovado. ")
else: print(f"{Aluno4} foi reprovado. ")

# Aluno 5
if Nota5 >= Média:
    print(f"{Aluno5} foi aprovado. ")
else: print(f"{Aluno5} foi reprovado. ")

# Imprime a Média

print(f'A Média da turma foi: {str(Média)}')
