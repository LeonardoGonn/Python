# Imports
from color import tint

# Inputs
qpessoas = int(input(f"{tint["branco']}Quantas pessoas serão analisadas?'))
print('')

# Acumuladores
idades = []
msub20 = 0
mans = {}
mans_idades = []

# Loop
for i in range(1, qpessoas+1):
    print(f"{tint["amarelo']}----- {tint['roxo']}{i}° PESSOA {tint['amarelo']}-----')
    name = str(input(f"{tint["branco']}Nome: ')).title().strip()
    idade = int(input(f'Idade: '))

    # Verificação de Idade
    if idade < 0:
        print(f"{tint["vermelho']}Idade Inválida, por favor insira uma idade maior ou igual a 0. ')
        exit()

    sexo = str(input(f'Sexo [M/F]: ')).title().strip()

    # Verificação de Sexo
    if sexo != 'M' and sexo != 'F':
        print(f"{tint["vermelho']}Sexo Inválido, por favor insira uma das opções. ("M" para Masculino e "F" para feminino)')
        exit()

    # Insert na lista de Idades
    idades.insert(-1, idade)

    # Registro de Nomes com Idades de Homens
    if sexo == 'M':
        mans[idade] = name
        mans_idades.insert(-1, idade)

    # Contagem de Mulheres Sub-20
    if sexo == 'F':
        if idade < 20:
            msub20 += 1

# Cálculos

#Média
media = sum(idades)/len(idades)

#Homem Mais Velho
mans_idades.sort()
hidade = mans_idades.pop(-1)
hname = mans.pop(hidade)

# Output
print(tint['amarelo']+ '---------------------')
print('')
print(f'{tint["azul"]}A Média de idade do grupo é de {tint["branco"]}{media} {tint["azul"]}anos')
print(f'{tint["azul"]}O Homem mais velho tem {tint["branco"]}{hidade} {tint["azul"]}anos e se chama {tint["branco"]}{hname}')
print(f'{tint["azul"]}Ao todo foram contadas {tint["branco"]}{msub20} {tint["azul"]}mulheres com menos de 20 anos')



