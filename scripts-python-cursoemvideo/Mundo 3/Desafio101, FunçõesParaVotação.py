# IMPORTS
from color import tint
from lines import minus_line as line

# FUNÇÕES
def voto(year):
    """
    -> Indica se a pessoa tem que votar obrigatoriamente, opcionalmente ou não pode.
    :param year: Ano de nascimento do usuário;
    :return: [0] retorna a idade do usuário; [1] retorna uma frase(str) que indica 'NEGADO', 'OPCIONAL' ou 'OBRIGATÓRIO'.
    """
    from datetime import date
    currentyear = date.today().year
    idade = currentyear - year
    if 16 <= idade < 18 or idade > 70:
        return tint["amarelo"]+'OPCIONAL', idade
    elif  18 <= idade < 70:
        return tint["verde"]+'OBRIGATÓRIO', idade
    elif idade < 16:
        return tint["vermelho"]+'NEGADO', idade

# Output
line(50, "cinza")
byear = int(input(f'{tint["branco"]}Data de Nascimento: '))
print(f'{tint["roxo"]}Com {tint["branco"]}{voto(byear)[1]} {tint["roxo"]}anos o voto é: {voto(byear)[0]}{tint["roxo"]}.')
line(50, "cinza")