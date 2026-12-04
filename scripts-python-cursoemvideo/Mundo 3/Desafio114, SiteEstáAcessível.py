# Imports
import requests
from PersonalModules.color import paint

# Functions
def checkstatus(url):
    try:
        # Envia uma requisição head
        status = requests.head(url, timeout=5)
        # Código 200 significa ok
        if status.status_code == 200:
            print(f'{paint(text="branco")}O site {url} está {paint("bold", "verde")}online.')
            return True
        else:
            print(f'{paint(text="branco")}O site {url} retornou o status {paint("bold", "amarelo")}{status.status_code}')
            return False
    except requests.exceptions.RequestException as erro:
        # Captura erros de conexão, timeout, etc.
        print(f'{paint(text="branco")}O site {url} está {paint("bold", "vermelho")}offline ou inacessível{paint(text="branco")}. Erro: {erro}')
        return False


# Code
link = input(f'{paint(text="cinza")}Url: ')
checkstatus(link)