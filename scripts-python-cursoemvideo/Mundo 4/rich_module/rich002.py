from rich import print
from rich.panel import Panel

caixa = Panel("[white]Esse aqui é um painel de exemplo :+1:", title="Mensagem", style="red", highlight=True, padding=1, expand=True)
print(caixa)