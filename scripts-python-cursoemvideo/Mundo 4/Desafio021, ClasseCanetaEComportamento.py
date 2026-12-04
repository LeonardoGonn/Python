# Imports
from rich import print
from rich.traceback import install
install()

# Class
class Caneta:
    def __init__(self, cor): # Constructor Method
        self.cor = cor
        self.covered = True


    def destampar(self):
        self.covered = False


    def escrever(self, text):
        if not self.covered:
            print(f'[{self.cor}]{text}[/]', end="")
        else:
            print(f':no_entry_sign: A caneta [{self.cor}]{self.cor}[/] está tampada! Destampe-a primeiro antes de usar! ')


    @staticmethod
    def quebrar_linha(lines):
        for i in range(0, lines+1):
            print()


c1 = Caneta("blue")
c2 = Caneta("green")
c3 = Caneta("red")
c1.escrever("Olá, tudo bem? ")
c1.destampar()
c2.destampar()
c3.destampar()
c1.escrever("Olá, ")
c2.escrever("Tudo bem com você?")
c3.quebrar_linha(1)
c3.escrever("Finalizado.")
