# IMPORTS
from lines import minus_line as line
from color import tint

# FUNÇÃO
def fatorial(num, show=False):
    """
    -> Mostra o resultado de um fatorial escolhido.
    :param num: Fatorial que deseja conferir o resultado;
    :param show: True ou False, um valor booleano que indica se quer ou não mostrar/printar as multiplicações do programa.
    :return: retorna o resultado do fatorial.
    """
    answer = 1
    for n in range(num, 0, -1):
        answer *= n
        if show:
            if n > 1:
                print(n, end=' x ')
            else:
                print(n, end=' =')
    return answer


# PROGRAMA PRINCIPAL/OUTPUT
line(50, "cinza")
number = int(input(f'{tint["branco"]}Deseja consultar o resultado de qual fatorial? !'))
askshow = str(input(f'Deseja mostrar as multiplicações? (True/False) '))
if askshow == 'True':
    askshow = True
elif askshow == 'False':
    askshow = False
print(tint["branco"], end='')
print(tint["azulclaro"], fatorial(number, askshow))
line(50, "cinza")