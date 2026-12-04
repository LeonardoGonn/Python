# Imports
from PersonalModules.color import paint

# Functions
def create_catalog(catalog_name):
    """
    Verifica se o catálogo existe, se não existir, cria um novo.
    :param catalog_name: Nome do catálogo a verificar/criar.
    :return: N/A.
    """
    try:
        with open(catalog_name, "r", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(catalog_name, "x", encoding="utf-8") as catalog:
            print(f'{paint("bold", "verde")}Arquivo "{catalog.name}" criado com êxito.')
    except Exception as erro:
        print(f'{paint("bold", "vermelho")}Aconteceu um erro inesperado. (erro: {erro.__class__})')


