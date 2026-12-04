# IMPORTS
from color import tint
from time import sleep as wait

# FUNÇÕES
def line(length, color):
    print(tint[color]+ '-'*length)
    return


def contador(inicio, fim, passo):
    print(f'{tint["azul"]}Contagem de {inicio} até {fim} de {passo} em {passo}')

    if passo == 0:
        passo = 1

    if fim < inicio and passo > 0:
        passo *= -1
        fim -= 2
    elif passo < 0:
        fim -= 2

    wait(0.5)

    for occ in range(inicio, fim+1, passo):
        wait(0.3)
        print(tint["branco"], occ, end=' ')
    print("FIM!")

    line(50, "cinza")
    return


# INÍCIO DO CÓDIGO

line(50, "cinza")

contador(1, 10, 1)
contador(10, 0, 2)

print(f'{tint["verde"]}Agora é sua vez de personalizar a contagem!')

while True:
    start = int(input(f'{tint["branco"]}Início: '))
    end = int(input(f'Fim: '))
    step = int(input(f'Passo: '))

    line(50, "cinza")

    contador(start, end, step)

    answer = str(input(f'{tint["branco"]}Deseja continuar? [S/N] '))

    # Loop Breaker & Anti Bug
    if answer not in 'SssimSimYYesyes':
        while answer not in 'SssimSimYYesyes' and answer not in 'NnNaonaoNãonaoNono':
            print(f'{tint["vermelho"]}Resposta inválida, por favor, tente novamente!')
            answer = str(input(f'{tint["branco"]}Deseja continuar? [S/N] '))

    if answer in 'NnNaonaoNãonaoNono':
        break

# Finalização
print()
print(f'{tint["roxo"]}     <---- PROGRAMA ENCERRADO! VOLTE SEMPRE! ---->')