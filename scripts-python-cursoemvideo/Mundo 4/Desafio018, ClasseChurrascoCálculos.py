# Imports
from rich import print
from rich.panel import Panel
from rich.align import Align
from rich.console import Group
from rich.traceback import install
install()

# Classes
class Churrasco:
    """
    Cria um churrasco com nome, quantia de participantes, consumo por pessoa (400g/pessoa DEFAULT) e preço por kg (R$82.40/Kg DEFAULT), calculando também o preço total e o preço por pessoa, podendo também analisar e exibir todas essas informações ao final.
    """
    def __init__(self, titulo, numero_pessoas, consumo_g_por_pessoa=400, preco_rs_por_kg=82.40): # Constructor Method
        self.titulo = titulo
        self.pessoas = numero_pessoas
        self.consumo = consumo_g_por_pessoa/1000 # kg
        self.preco = preco_rs_por_kg
        self.total = (self.pessoas*self.consumo)*self.preco
        self.custo_entrada = ((self.pessoas*self.consumo)*self.preco)/self.pessoas
        self.quantidade = self.pessoas*self.consumo


    def __str__(self):
        return f"[bold]Esse é [dark_orange]{self.titulo}[/] com [dark_orange]{self.pessoas} convidados.[/][/]"


    def analisar(self):
        frases = [
            f"[bold]Analisando [dark_orange]{self.titulo}[/] com [dark_orange]{self.pessoas} convidados[/][/]",
            "\n"
            f"Cada participante comerá [dodger_blue1]{self.consumo}Kg[/] e a carne custará [chartreuse3]R$ {self.preco:,.2f}/kg[/].",
            f"A quantidade recomendada de carne para a situação é [dodger_blue1]{self.quantidade:,.3f}Kg[/].",
            f"O custo total será de [chartreuse3]R$ {self.total:.2f}[/].",
            f"Cada pessoa deverá pagar [chartreuse3]R$ {self.custo_entrada:,.2f}[/]."
        ]

        aligned_frases = [Align.center(frase) for frase in frases]

        return Panel(
            renderable=Group(*aligned_frases),
            title=f'[bold dark_orange]Churrasco[/]',
            border_style="orange1",
            padding=1,
            expand=False
        )


c1 = Churrasco("Churrasco da Alegria", 12)
print(c1)
print(c1.analisar())