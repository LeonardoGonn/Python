# IMPORTS
from color import tint
from lines import minus_line as line

# FUNCTION
def leiaInt(text):
    """
    -> Solicita um valor 'number' e reinicia devolvendo erro caso a resposta não seja um número inteiro e o armazena caso seja.
    :param text: Frase do input;
    :return: o número inteiro inserido.
    """
    while True:
        line(45, "cinza")
        num = input(f'{tint["branco"]}{text}')
        if num.isnumeric():
            print(f'{tint["verde"]}VALOR INTEIRO ARMAZENADO COM SUCESSO.')
            line(45, "cinza")
            break
        else:
            print(f'{tint["vermelho"]}ERRO: Digite um número inteiro válido.')
    return num


# MAIN PROGRAM
n = leiaInt('Digite um número inteiro: ')
print(f'{tint["roxo"]}Você acabou de digitar o número {tint["branco"]}{n}{tint["roxo"]}.')
line(45, "cinza")