from color import tint
from time import sleep as wait

# Acumuladores
option = 0

# Inputs
v1 = int(input(tint['branco'] + 'Primeiro Valor:'))
v2 = int(input(tint['branco'] + 'Segundo Valor:'))

# Loop
while option != 8:

    print(f"\n{tint["roxo']}[1] Somar\n'
          f'[2] Subtrair\n'
          f'[3] Multiplicar\n'
          f'[4] Didivir\n'
          f'[5] Maior\n'
          f'[6] Menor\n'
          f'[7] Novos Números\n'
          f'[8] Sair\n')

    option = int(input(f"{tint["amarelo']} ->  Deseja qual opção?'))

    # Estética
    print('')

    # Sort
    vsort = sorted([v1, v2])

    # Opções
    if option == 1:
        frase = 'SOMA'
        print(tint['azul']+ f'{frase:^60}')
        print(f"\n{tint["verde']}{v1} + {v2} ={tint['branco']} {v1+v2}\n')
        print(tint['branco']+ '=-='*20+ '\n')
    elif option == 2:
        frase = 'SUBTRAÇÃO'
        print(tint['azul']+ f'{frase:^60}')
        print(f"\n{tint["verde']}{v1} - {v2} ={tint['branco']} {v1-v2}\n')
        print(tint['branco']+ '=-='*20+ '\n')
    elif option == 3:
        frase = 'MULTIPLICAÇÃO'
        print(tint['azul']+ f'{frase:^60}')
        print(f"\n{tint["verde']}{v1} x {v2} ={tint['branco']} {v1*v2}\n')
        print(tint['branco']+ '=-='*20+ '\n')
    elif option == 4:
        frase = 'DIVISÃO'
        print(tint['azul']+ f'{frase:^60}')
        print(f"\n{tint["verde']}{v1} / {v2} ={tint['branco']} {v1/v2}\n')
        print(tint['branco']+ '=-='*20+ '\n')
    elif option == 5:
        frase = 'MAIOR NÚMERO'
        print(tint['azul']+ f'{frase:^60}')
        print(f"\n{tint["verde']}Entre {v1} e {v2} o maior número é o {tint['branco']}{vsort[-1]}\n')
        print(tint['branco']+ '=-='*20+ '\n')
    elif option == 6:
        frase = 'MENOR NÚMERO'
        print(tint['azul']+ f'{frase:^60}')
        print(f"\n{tint["verde']}Entre {v1} e {v2} o menor número é o {tint['branco']}{vsort[0]}\n')
        print(tint['branco']+ '=-='*20+ '\n')
    elif option == 7:
        frase = 'NOVOS VALORES'
        print(tint['azul']+ f'{frase:^60}')
        print(f"\n{tint["verde']}Por favor, informe novamente os números:')
        v1 = int(input(tint['branco'] + 'Primeiro Valor:'))
        v2 = int(input(tint['branco'] + 'Segundo Valor:'))
    elif option == 8:
        print() # Evitar Bugs
    else:
        print(f"{tint["vermelho']}{option} não é uma opção válida, por favor, insira novamente.\n')
        print(tint['branco']+ '=-='*20+ '\n')

# Opção 8 (Sair)
frase = 'ENCERRAR PROGRAMA'
print(tint['azul']+ f'{frase:^60}')
print(f"{tint["verde']}Encerrando o Programa...')
wait(3)
print(f"\n{tint["verde']}CÓDIGO ENCERRADO.')
exit()
