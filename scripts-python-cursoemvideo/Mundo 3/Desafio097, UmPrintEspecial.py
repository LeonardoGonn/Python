# IMPORTS
from color import tint

# FUNÇÕES
def escreva(msg, msgcolor, linecolor):
    char = len(msg)
    print(tint[linecolor]+ '~'*(char+4))
    print(f'{tint[msgcolor]}{msg:^{char+4}}')
    print(tint[linecolor]+ '~'*(char+4))
    return


# INÍCIO DO PROGRAMA

# Variables
answer = 'N'

'''escreva("Olá, Mundo!", "roxo", "cinza")'''

# "Complicando" o Desafio
while True:
    imsg = str(input(f'{tint["branco"]}Mensagem a ser imprimida: '))
    imsgcolor = str(input('Cor do texto (minúsculo): '))
    ilinecolor = str(input('Cor da linha (minúsculo): '))

    escreva(f"{imsg}", f"{imsgcolor}", f"{ilinecolor}")

    answer = str(input(f'{tint["branco"]}Deseja continuar? [S/N]'))
    if answer in 'NaonaoNnNãonãoNo':
        break

print(f'{tint["vermelho"]}<--- PROGRAMA ENCERRADO, VOLTE SEMPRE! --->')