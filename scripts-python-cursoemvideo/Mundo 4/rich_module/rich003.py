from rich import print
from rich.table import Table

tabela = Table(title="[bold magenta]Tabela de Preços")

tabela.add_column("ID", justify="center", style="white")
tabela.add_column("Nome", justify="center", style="blue")
tabela.add_column("Preço", justify="center", style="bold green")
tabela.add_column("Quantidade", justify="center", style="yellow")

tabela.add_row("0001", "Lapis", "R$1,50", "93")
tabela.add_row("0002", "Borracha", "R$5,00", "157")

print(tabela)