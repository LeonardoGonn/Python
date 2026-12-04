# Imports
from PersonalModules.color import paint
from PersonalModules.lines import minus_line

# Functions
def leiaint(text):
    while True:
        try:
            num = int(input(text))
        except Exception as erro:
            print(f'{paint("bold", "vermelho")}Número invalido, tente novamente com um número inteiro válido. (motivo: {erro.__class__})')
        except KeyboardInterrupt as erro:
            print(f'{paint("bold", "vermelho")}Programa interrompido, por favor, tente novamente. (motivo: {erro.__class__})')
        else:
            print(f'{paint(text="verde")}Número válido!')
            break
    return num


def leiafloat(text):
    while True:
        try:
            num = float(input(text))
        except Exception as erro:
            print(f'{paint("bold", "vermelho")}Número inválido, tente novamente com um número real válido. (motivo: {erro.__class__}')
        except KeyboardInterrupt as erro:
            print(f'{paint("bold", "vermelho")}Programa interrompido, por favor, tente novamente. (motivo: {erro.__class__}')
        else:
            print(f'{paint(text="verde")}Número válido!')
            break
    return num


# Code
minus_line(100, "cinza")
print()
print(f'{paint("bold", "amarelo")}LEITOR E VALIDADADOR DE NÚMEROS INTEIROS E REAIS'.center(100))
print()

intnumber = leiaint(f'{paint(text="cinza")}Insira um número {paint("bold")}inteiro{paint(text="cinza")}: ')
floatnumber = leiafloat(f'{paint(text="cinza")}Insira um número {paint("bold")}real{paint(text="cinza")}:')

print()
print(f'{paint(text="roxo")}Os números inseridos foram: {paint("bold", "branco")}{intnumber} {paint(text="roxo")}e {paint("bold", "branco")}{floatnumber}{paint(text="roxo")}')

print('\n')

print(f'{paint("bold","amarelo")}PROGRAMA ENCERRADO! VOLTE SEMPRE!'.center(100))
minus_line(100, "cinza")
