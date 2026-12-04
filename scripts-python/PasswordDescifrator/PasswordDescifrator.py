# Imports
from PersonalModules.clear import Clear
from rich.panel import Panel
from rich import print
from rich.traceback import install
from time import sleep as wait
from playsound3 import playsound

install()

# Classes
class Password: # Gerencia a senha
    def __init__(self, truepass="22@00000", cooldown=0):
        self.cooldown = cooldown
        self.trypass = ["0", "0", "0", "0", "0", "0", "0", "0"]
        self.truepass = truepass
        self.characters = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "@"]

    def showpass(self):
        Clear()
        panel = Panel(f'[{"bright_green" if self.verify_pass() else "red"}] {"".join(self.trypass)} [/] [bright_white]|[/] [bright_green] {self.truepass} [/]', title=f"[bright_white]{" Decifrando... " if not self.verify_pass() else " Decifrado "}[/]", expand=False, border_style="bright_yellow")
        print(panel)

    def verify_pass(self):
        return "".join(self.trypass) == self.truepass

    def decifrate(self):
        for char7 in self.characters:
            wait(self.cooldown)
            if self.verify_pass(): break
            self.trypass[7] = char7
            self.showpass()

            for char6 in self.characters:
                wait(self.cooldown)
                if self.verify_pass(): break
                self.trypass[6] = char6
                self.showpass()

                for char5 in self.characters:
                    wait(self.cooldown)
                    if self.verify_pass(): break
                    self.trypass[5] = char5
                    self.showpass()

                    for char4 in self.characters:
                        wait(self.cooldown)
                        if self.verify_pass(): break
                        self.trypass[4] = char4
                        self.showpass()

                        for char3 in self.characters:
                            wait(self.cooldown)
                            if self.verify_pass(): break
                            self.trypass[3] = char3
                            self.showpass()

                            for char2 in self.characters:
                                    wait(self.cooldown)
                                    if self.verify_pass(): break
                                    self.trypass[2] = char2
                                    self.showpass()

                                    for char1 in self.characters:
                                        wait(self.cooldown)
                                        if self.verify_pass(): break
                                        self.trypass[1] = char1
                                        self.showpass()

                                        for char0 in self.characters:
                                            wait(self.cooldown)
                                            if self.verify_pass(): break
                                            self.trypass[0] = char0
                                            self.showpass()

        playsound("Yeyy.mp3")


# Code
password = Password()
password.showpass()
password.decifrate()
