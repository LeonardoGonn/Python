# Imports
from PersonalModules.color import paint
from PersonalModules.lines import minus_head
from PersonalModules.type_inputs import get_string, get_int

# Function
def register(filename):
    """
    Registra uma nova linha com uma nova pessoa no arquivo "filename" contendo seu nome(newname) e idade(newage).
    :param filename: Nome do arquivo no qual será escrito.
    """
    minus_head("CADASTRAR NOVA PESSOA", 100, "cinza", "amarelo")
    newname = get_string(f'{paint(text="cinza")}Nome:').title()
    while True:
        newage = get_int(f'{paint(text="cinza")}Idade:')
        if newage < 0:
            print(f'{paint("bold", "vermelho")}Valor inválido! Não tem como ter idade negativa! (erro:AgeUnderZeroError)')
            continue
        else: break
    try:
        with open(filename, "a", encoding="utf-8") as database:
            database.write(f'{newname:<49}{newage:<3}\n')
    except Exception as erro:
        print(f'{paint("bold", "vermelho")}Ocorreu um erro inesperado! (erro:{erro.__class__})')
