# Imports
import option1  # options
import option2
import option3
from PersonalModules.color import paint
from config import filename
from functions import menu, create_database
from os import system

# Code
system("")
create_database(filename)
while True:
    menu("Ver pessoas cadastradas", "Cadastrar nova pessoa", "Sair do Sistema")

    while True:
        try:
            option = int(input(f'{paint("bold", "verde")}Qual opção você deseja? '))
            option_answers = [option1.check, option2.register, option3.exit_option]
            if option <= 0:
                print(f'{paint("bold", "vermelho")}Opção inexistente! Por favor, insira um número que corresponde às opções(1,2 ou 3) (erro: número negativo ou zero)')
                continue
            match option:
                case 1 | 2:
                    param = filename
                case 3:
                    param = 3
                case _:
                    param = None
            option_answers[option-1](param)
        except ValueError as erro:  # Algo que não é um número
            print(f'{paint("bold", "vermelho")}Entrada Inválida! Por favor, digite um número inteiro válido. (erro:{erro.__class__})')
            continue
        except IndexError as erro:  # Opção não existe
            print(f'{paint("bold", "vermelho")}Opção inexistente! Por favor, insira um número que corresponde às opções(1,2 ou 3). (erro:{erro.__class__})')
            continue
        except KeyboardInterrupt as erro:  # Encerrou o código com um input ativo
            print(f'\n{paint("bold", "vermelho")}Código interrompido! Por favor, tente novamente ou encerre o código do jeito correto (opção 3)! (erro:{erro.__class__})')
            continue
        except FileNotFoundError as erro:  # Não achou o arquivo
            print(f'{paint("bold", "vermelho")}Arquivo não encontrado! Por favor, tente novamente. (erro:{erro.__class__})')
            continue
        except ModuleNotFoundError as erro:  # Não achou o módulo
            print(f'{paint("bold", "vermelho")}Módulo não encontrado! Por favor, tente novamente. (erro:{erro.__class__}')
            continue
        except Exception as erro:
            print(f'{paint("bold", "vermelho")}Erro inesperado, Por favor, tente novamente. (erro:{erro.__class__})')
            continue
        else:
            break
