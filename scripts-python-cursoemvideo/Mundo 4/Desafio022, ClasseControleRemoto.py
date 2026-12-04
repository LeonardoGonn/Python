# Imports
from rich.prompt import Prompt
from rich.panel import Panel
from os import system, name
from rich import print
from rich.traceback import install
install()

# Class
class ControleRemoto: # @ (power on and off), <> (channel), +- (volume), 0 (end program)
    def __init__(self, channel=1, volume=2, power=False): # Constructor Method
        self.channel = channel
        self.volume = volume
        self.power = power


    def tv(self):
        system("cls" if name == "nt" else "clear")
        if self.power:
            channels = {"colorch1": "none",
                        "colorch2": "none",
                        "colorch3": "none",
                        "colorch4": "none",
                        "colorch5": "none",
                        f"colorch{self.channel}": "yellow on orange4"}

            volume_bar = f'[white on magenta]{" " * self.volume}[/][white on white]{" " * (5-self.volume)}[/]'
            canal = f'CANAL  = [{channels["colorch1"]}] 1 [/][{channels["colorch2"]}] 2 [/][{channels["colorch3"]}] 3 [/][{channels["colorch4"]}] 4 [/][{channels["colorch5"]}] 5 [/]   \n' # yellow on orange4
            volume = f'VOLUME = {volume_bar}'
            panel = Panel(canal+volume, title=" [ TV ] ", expand=False)

        else:
            panel =  Panel(" :no_entry_sign: [red] A TV está desligada. [/]", title=" [ TV ] ", expand=False)

        return panel


    def turn(self):
        if self.power:
            self.power = False
        else:
            self.power = True


    def next_channel(self):
        if self.power:
            if self.channel == 5:
                self.channel = 1
            else:
                self.channel += 1


    def previous_channel(self):
        if self.power:
            if self.channel == 1:
               self.channel = 5
            else:
                self.channel -= 1


    def increase_volume(self):
        if self.power:
            if self.volume < 5:
                self.volume += 1


    def decrease_volume(self):
        if self.power:
            if self.volume > 1:
                self.volume -= 1


    @staticmethod
    def end():
        exit()


# Object Creation
control = ControleRemoto()

# Controller
while True:
    print(control.tv())

    option = Prompt.ask(f"< CH{control.channel} >   - VOL{control.volume} + ", choices=["@", "<", ">", "+", "-", "0"], show_choices=False)
    match option:
        case "@":
            control.turn()
        case ">":
            control.next_channel()
        case "<":
            control.previous_channel()
        case "+":
            control.increase_volume()
        case "-":
            control.decrease_volume()
        case "0":
            control.end()