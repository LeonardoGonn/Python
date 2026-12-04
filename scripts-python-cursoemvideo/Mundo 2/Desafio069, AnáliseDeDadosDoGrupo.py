# Imports
from color import tint

# Acumuladores
idade = adults = homens = mulhersub20 = 0
sexo = continuar = ''

# Loop
while True:
    #Estética
    frase = 'CADASTRE UMA PESSOA'
    print(tint['roxo'], '-'*45)
    print(tint['amarelo'], f'{frase:^45}')
    print(tint['roxo'], '-'*45)

    #Inputs
    idade = int(input(f'{tint['branco']}Idade: '))
    sexo = str(input(f'Sexo [M/F]: '))

    #Inputs
    print(tint['roxo'], '-'*45)
    continuar = str(input(f'{tint['branco']}Quer continuar [S/N]: '))

    #AntiBug
        #Sexo
    sexo.split()
    ''.join(sexo)
    sexo = sexo.title()

    if sexo == 'Masculino' or sexo == 'Male' or sexo == 'Macho' or sexo == 'Boy':
        sexo = 'M'
    elif sexo == 'Feminino' or sexo == 'Fêmea' or sexo == 'Femea' or sexo == 'Famele' or sexo == 'Girl':
        sexo = 'F'

        #Continue
    continuar.split()
    ''.join(continuar)
    continuar = continuar.title()

    if continuar == 'Sim' or continuar == 'Si' or continuar == 'Continuar' or continuar == 'Positivo' or continuar == 'Yes' or continuar == 'Y':
        continuar = 'S'
    elif continuar == 'Não' or continuar == 'Nop' or continuar == 'Negativo' or continuar == 'No':
        continuar = 'N'

    #AttCount
    if idade >= 18:
            adults += 1
    if sexo == 'M':
            homens += 1
    if sexo == 'F' and idade < 20:
            mulhersub20 += 1

    # Break
    if continuar == 'N':
        print(tint['roxo'], '-'*45)
        break

# Output
print(f'{tint['azul']}Total de pessoas com mais de 18 anos: {tint['branco']}{adults}')
print(f'{tint['azul']}Total de homens cadastrados: {tint['branco']}{homens}')
print(f'{tint['azul']}Total de mulheres com menos de 20 anos: {tint['branco']}{mulhersub20}')