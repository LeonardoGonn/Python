# IMPORTS
from color import tint
from lines import minus_line as line

# FUNCTION
def notas(*grades, sit=False):
    """
    -> Recebe a nota de um grupo de alunos e devolve quantas notas foram inseridas, a maior nota, a menor nota, a média da turma e a situação caso seja solicitada.
    :param grades: Notas dos alunos (aceita várias separadas por vírgula);
    :param sit: Retorna a situação das notas das salas entre ruim(0<=Média<5), razoável(5<=Média<7) e boa(7<=Média<10)(Padrão: False);
    :return: retorna dicionário com todos os itens e informações a respeito da turma.
    """
    class_grades = {'Quantia de Notas':len(grades), 'Maior Nota':sorted(grades)[-1], 'Menor Nota':sorted(grades)[0], 'Média da Turma':sum(grades)/len(grades)}
    if sit:
        if 0 <= class_grades['Média da Turma'] < 5:
            class_grades['Situação'] = 'ruim'
        elif 5 <= class_grades["Média da Turma"] < 7:
            class_grades['Situação'] = 'razoável'
        elif 7 <= class_grades['Média da Turma'] < 10:
            class_grades["Situação"] = 'boa'
    return class_grades


# MAIN PROGRAM
line(45, "cinza")
help(notas)
line(45, "cinza")
resp = notas(5.5, 2.5, 1.5, 10, 10, 9, 8, 6, 7, 9, 9.5, 10, sit=True)
for index, value in resp.items():
    print(f'{tint["azul"]}A {tint["branco"]}{index} {tint["azul"]}é {tint["branco"]}{value}{tint["azul"]}.')
print(tint["azulclaro"], resp)
line(45, "cinza")