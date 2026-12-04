# Imports
from PersonalModules.color import paint
from PersonalModules.lines import minus_head


# Functions
def check(filename):
    """
    Imprime cada linha do arquivo de texto "filename".
    :param filename: o nome do arquivo que deseja a leitura.
    """
    minus_head("PESSOAS CADASTRADAS", 100, "cinza", "amarelo", text_style="bold")
    try:
        with open(filename, 'r', encoding="utf-8") as database:
            for line in database:
                print(" "*24, f'{line.strip()}')
    except Exception as erro:
        print(f'{paint("vermelho", "bold")}Ocorreu um erro! (erro: {erro.__class__})')

