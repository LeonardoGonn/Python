# Imports
from rich.panel import Panel
from rich import print
from PersonalModules.type_inputs import get_string
from PersonalModules.richlines import menu, minequal_head
from time import sleep
from rich.console import Console
from rich.prompt import Prompt
from rich.traceback import install
install()
console = Console()
console.width = 100

# Class
class Gamer:
    """
    Cria um jogador com nome real, nick e uma lista de seus jogos favoritos.
    """
    def __init__(self, nome, nick, *favoritos): # Constructor Method
        self.nome = nome
        self.nick = nick
        self.favoritos = list()
        for game in favoritos: self.favoritos.append(game)


    def ficha(self):
        content = f'[grey70]Nome real:[/] [black on bright_blue] {self.nome}[/]\n[violet]Jogos favoritos:[/]'
        for game in self.favoritos: content += f'\n:video_game: [steel_blue]{game}[/]'
        return Panel(content, title=f'[bold bright_white]Jogador <{self.nick}>[/]', expand=False, border_style="bright_black")


    def add_favoritos(self, added_game):
        self.favoritos.append(added_game)
        return f'[violet]O jogo [bold dark_sea_green3]{added_game}[/] foi [bright_green]adicionado[/] aos jogos favoritos de [bright_blue]{self.nick}[/] com sucesso.[/]'


    def remove_favoritos(self, removed_game):
        if removed_game in self.favoritos:
            self.favoritos.remove(removed_game)
            return f'[violet]O jogo [bold dark_sea_green3]{removed_game}[/] foi [bright_red]retirado[/] aos jogos favoritos de [bright_blue]{self.nick}[/] com sucesso.[/]'
        else:
            return f'[dark_red]O jogo {removed_game} não foi encontrado nos favoritos de {self.nick}.[/]'


# Variables
players = dict()
next_id = 0

# Code
while True:
    console.print(menu("Painel de Opções", 100, "medium_purple2", "bold bright_white", "light_salmon1", "medium_purple2",
                       "Criar novo jogador",
                       "Remover jogador existente",
                       "Lista de jogadores",
                       "Abrir ficha de jogador",
                       "Adicionar jogo favorito a um jogador",
                       "Remover jogo favorito a um jogador",
                       "Encerrar programa"))


    choosed = Prompt.ask("[white]Deseja qual opção? [/]", choices=["1", "2", "3", "4", "5", "6", "7"])

    match choosed:
        case "1": # Create
            v_name = next_id
            c_name = get_string("[white]Nome[/]")
            c_nick = get_string("[white]Nick[/]")
            players[f'{v_name}'] = Gamer(c_name, c_nick)
            next_id += 1

        case "2": # Remove
            target_id = Prompt.ask("[white]Qual o ID do jogador a ser removido? (-1 para sair)[/]", choices=[*players.keys(), "-1"], show_choices=False)
            if target_id == "-1":
                pass
            else:
                players.pop(f'{target_id}')
                
        case "3": # List
            for item, player in players.items():
                print(f'{item} - {player.nick}')

        case "4": # Open
            target_id = Prompt.ask("[white]Qual o ID do jogador que deseja ver a ficha? (-1 para sair)[/]", choices=[*players.keys(), "-1"], show_choices=False)
            if target_id == "-1":
                pass
            else:
                print(players[target_id].ficha())

        case "5": # Add Game
            target_id =  Prompt.ask("[white]Qual o ID do jogador que deseja adicionar um jogo favorito? (-1 para sair)[/]", choices=[*players.keys(), "-1"], show_choices=False)
            if target_id == "-1":
                pass
            else:
                favorite_game = get_string(f"[white]Qual o nome do jogo que deseja adicionar aos favoritos do jogador {players[target_id].nick}[/]")
                print(players[target_id].add_favoritos(favorite_game))

        case "6": # Remove Game
            target_id = Prompt.ask("[white]Qual o ID do jogador que deseja remover um jogo favorito? (-1 para sair)[/]", choices=[*players.keys(), "-1"], show_choices=False)
            if target_id == "-1":
                pass
            else:
                favorite_game = get_string(f"[white]Qual o nome do jogo que deseja remover dos favoritos do jogador {players[target_id].nick}[/]")
                print(players[target_id].remove_favoritos(favorite_game))

        case "7": # Finish
            print('\n')
            console.print(minequal_head("Encerrando...", 100, "medium_purple2", "bold bright_white"))
            sleep(3)
            exit()
