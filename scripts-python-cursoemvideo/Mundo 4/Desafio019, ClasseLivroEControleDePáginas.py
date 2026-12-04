# Imports
from rich.panel import Panel
from os import system, name
from time import sleep
from rich.traceback import install
from PersonalModules.type_inputs import get_int, get_string
from PersonalModules.richlines import menu, minequal_head
from rich.prompt import Prompt
from rich import print
from rich.console import Group, Console
install()
console = Console()
console.width = 100

# Class
class Livro:
    """
    Cria um livro, podendo avançar e mostrar páginas.
    """
    def __init__(self, titulo, paginas): # Constructor Method
        # Atributes
        self.titulo = titulo
        self.paginas = paginas
        self.pagina_atual = 1
        self.aberturas = 0


    def avancar_paginas(self, quantia):
        if self.aberturas >= 1:
            if self.paginas < self.pagina_atual+quantia:
                quantia = self.paginas-self.pagina_atual
                the_end = f'[bright_red]:book:  Você chegou ao final do livro "{self.titulo}".[/]'
            else:
                the_end = ''
            sleep(5)
            system("cls" if name == "nt" else "clear")
            progress = f'[pale_green1]Pág{self.pagina_atual} :play_button: [/]'
            for i in range(1, quantia + 1):
                progress += f'[pale_green1]Pág{self.pagina_atual + i} :play_button: [/]'
            self.pagina_atual += quantia
            progress += f'[aquamarine1] Você avançou [misty_rose3]{quantia} páginas[/] e agora está na [misty_rose3]página {self.pagina_atual}[/].\n[/]'+ the_end
        else:
            progress = f'[dark_red]Por favor, abra o livro antes de tentar passar páginas.[/]'

        return progress


    def voltar_paginas(self, quantia):
        if self.aberturas >= 1:
            if 1 > self.pagina_atual-quantia:
                quantia = self.pagina_atual-1
                the_end = f'[bright_red]:book: Você chegou ao início do livro "{self.titulo}".[/]'
            else:
                the_end = ''
            sleep(5)
            system("cls" if name == "nt" else "clear")
            progress = f"[pale_green1] Pág{self.pagina_atual}[/]"
            for i in range(1, quantia + 1):
                progress += f'[pale_green1] :play_button: Pág{self.pagina_atual - i}[/]'
            self.pagina_atual -= quantia
            progress += f'[aquamarine1] Você voltou [misty_rose3]{quantia} páginas[/] e agora está na [misty_rose3]página {self.pagina_atual}[/]. \n[/]'+the_end
        else:
            progress = f'[dark_red]Por favor, abra o livro antes de tentar voltar páginas.[/]'

        return progress


    def mostrar_pagina(self):
        if self.aberturas == 0:
            frase = f':open_book: [aquamarine1]Você acabou de abrir o livro [orange1]{self.titulo}[/], que tem [misty_rose3]{self.paginas} páginas[/] no total. Atualmente você se encontra na [misty_rose3]página {self.pagina_atual}[/].[/]\n'
        else:
            frase = ""
        self.aberturas += 1

        reverse = "" if self.pagina_atual == 1 else ":reverse_button:"
        play = "" if self.pagina_atual == self.paginas else ":play_button:"

        show_return = [
            frase,
            Panel(
            renderable=(("[tan]-" * 23) + "\n") * 15,
            title=f'[orange1]{self.titulo}[/]',
            subtitle=f"[misty_rose3] {reverse} Página {self.pagina_atual} {play} [/]",
            border_style="orange_red1",
            height=15,
            expand=False
            )
        ]

        return Group(*show_return)


# Book Creator/Constructor
title = get_string('[bright_white]Qual é o nome do livro que deseja criar?[/]')
pags = get_int('[bright_white]Quantas páginas terá seu livro?[/]', True, True)
book = Livro(title, pags)

# Book Controller
while True:
    console.print(menu("Interagir com o Livro", 100, "bold white", "misty_rose3","tan", "bold white", "Mostrar Página", "Avançar Páginas", "Voltar Páginas", "Encerrar Programa"))
    try:
        command = Prompt.ask('[bright_white]O que deseja fazer? [/]', choices=["1", "2", "3", "4"], show_choices=True)
    except KeyboardInterrupt:
        print(f'\n[dark_red]Código interrompido, por favor, tente novamente ou saia do jeito certo.[/]')
        continue
    match command:
        case "1": # Mostrar
            print(book.mostrar_pagina())
        case "2": # Avançar
            pages = get_int('[bright_white]Deseja avançar quantas páginas? [/]', True, True)
            print(book.avancar_paginas(pages))
        case "3": # Voltar
            pages = get_int('[bright_white]Deseja voltar quantas páginas? [/]', True, True)
            print(book.voltar_paginas(pages))
        case "4": # Encerrar
            print("\n")
            console.print(minequal_head("Encerrando...", 100, "bright_white", "misty_rose3"))
            sleep(3)
            exit()
