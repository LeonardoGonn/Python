# Imports
from rich import print
from rich.panel import Panel
from rich.traceback import install
install()

# Classes
class Produto:
    """
    Cria um produto com nome e preço.
    :param
    """
    def __init__(self, nome, preco): # Constructor Method
        self.nome = nome
        self.preco = preco


    def etiqueta(self):
        return Panel(f"[bold grey84]{self.nome.center(50)}[/]\n[white]{"-"*50}[/]\n[bold dark_olive_green2]{("R$"+str(self.preco)).center(50)}[/]", title='Produto', border_style="bold plum3", expand=False, highlight=True)


p1 = Produto("iPhone 16 Pro Max", 25_000.85)
p2 = Produto("Notebook Gamer", 8_000)

print(p1.etiqueta())
print()
print(p2.etiqueta())