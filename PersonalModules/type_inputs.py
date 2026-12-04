from PersonalModules.color import paint
from rich import print
from rich.prompt import Prompt
from rich.traceback import install
install()

def get_int(text, zerocheck=False, naturalcheck=False):
    """
    Tenta ler um input e retorna o número caso seja um int válido, caso contrário, retorna um erro e pede para o usuário tentar novamente.
    :param text: Texto do input;
    :param zerocheck: aceitar zero com input (padrão: False);
    :param naturalcheck: aceitar número negativo com input;
    :return: O int inputado já validado.
    """
    while True:
        try:
            num = int(Prompt.ask(f'{paint()}{text}'))
            if zerocheck:
                if num == 0:
                    print(f'{paint("bold", "vermelho")}Entrada inválida! Por favor, tente novamente com um número que não seja zero. (erro:ZeroNotAllowed)')
                    continue
            if naturalcheck:
                if num < 0:
                    print(f'{paint("bold", "vermelho")}Entrada inválida! Por favor, tente novamente com um número natural, ou seja, positivo. (erro:UnderZeroNotAllowed)')
                    continue
        except ValueError as erro:  # Algo que não é um número válido
            print(f'{paint("bold", "vermelho")}Entrada inválida! Por favor, tente novamente com um número inteiro válido. (erro:{erro.__class__})')
        except KeyboardInterrupt as erro:  # Encerrou o código com um input ativo
            print(f'\n{paint("bold", "vermelho")}Código interrompido! Por favor, tente novamente. (erro:{erro.__class__})')
        except Exception as erro:  # Erro genérico/inesperado
            print(f'{paint("bold", "vermelho")}Erro inesperado! Por favor, tente novamente. (erro:{erro.__class__})')
        else:break

    return num


def get_float(text):
    """
    Tenta ler um input e retorna o número caso seja um float válido, caso contrário, retorna um erro e pede para o usuário tentar novamente.
    :param text: Texto do input;
    :return: o float inputado ja validado.
    """
    while True:
        try:
            num = float(Prompt.ask(f'{paint()}{text}'))
        except ValueError as erro: # Algo que não é um número válido
            print(f'{paint("bold", "vermelho")}Entrada inválida! Por favor, tente novamente com um número real válido. (erro:{erro.__class__})')
        except KeyboardInterrupt as erro: # Encerrou o código com o input ativo
            print(f'\n{paint("bold", "vermelho")}Código interrompido! Por favor, tente novamente. (erro:{erro.__class__})')
        except Exception as erro: # Erro genérico/inesperado
            print(f'{paint("bold", "vermelho")}Erro inesperado! Por favor, tente novamente. (erro:{erro.__class__})')
        else:break


    return num


def get_string(text):
    """
     Tenta ler uma string e retorna ela sem espaços adicionais caso dê tudo certo, retorna ela sem espaços desnecessários, caso não, retorna o erro e pede para o usuário tentar novamente.
    :param text: Texto do input;
    :return: a string inputada já validada.
    """
    while True:
        try:
            txt = str(Prompt.ask(f'{paint()}{text}'))
            txt = txt.strip()
        except UnicodeError as erro: # Caractere não reconhecido:
            print(f'{paint("bold", "vermelho")}Foi encontrado um caractere não reconhecido no texto inserido, por favor, tente novamente com uma formatação permitida. (erro:{erro.__class__})')
        except KeyboardInterrupt as erro: # Encerrou o código com o input ativo
            print(f'{paint("bold", "vermelho")}Código interrompido! Por favor, tente novamente. (erro:{erro.__class__})')
        except Exception as erro: # Erro genérico/inesperado
            print(f'{paint("bold", "vermelho")}Erro inesperado! Por favor, tente novamente. (erro:{erro.__class__})')
        else:break


    return txt
