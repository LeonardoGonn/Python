# Imports
from PersonalModules.color import paint
from PersonalModules.lines import minus_line, minequal_head

# Functions
def menu(*options):
    minequal_head("MENU PRINCIPAL", 100, "cinza", "amarelo", "bold", "bold")
    print(f'{paint("bold", "branco")}Opções'.center(100))
    optionlist = list(options)
    for index, item in enumerate(optionlist):
        print(f'{paint(text="branco")}{index+1} {paint("bold", "cinza")}- {paint("bold", "azul")}{item}')
    print()
    minus_line(100, "cinza")


def create_database(filename):
    """
    Verifica se já existe o banco de dados, caso não, o cria e notifica.
    :param filename: o nome o qual queira que o arquivo criado teira.
    """
    try:
        with open(filename, 'r', encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(filename, 'x', encoding="utf-8") as database:
            print(f'{paint("bold", "verde")}O arquivo "{database.name}" foi criado com sucesso!')
    except Exception as erro:
        print(f'{paint("bold", "vermelho")}Erro inesperado ao tentar ler {filename}! (erro: {erro.__class__})')
