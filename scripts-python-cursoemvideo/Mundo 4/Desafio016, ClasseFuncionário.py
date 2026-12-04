# Imports
from rich import print

# Classes
class Funcionario:
    """
    Cadastra um funcionário com nome, setor e  cargo.
    """

    # Class Atributes
    empress = "Curso em Vídeo"

    def __init__(self, nome, setor, cargo): # Constructor Method
        self.nome = nome
        self.setor = setor
        self.cargo = cargo


    def apresentacao(self):
        return f':handshake: Olá, sou [bold blue]{self.nome}[/] e sou {self.cargo} do setor de {self.setor} da empresa {self.__class__.empress}.'


# Code
f1 = Funcionario("Maria", "Administração", "Diretora")
print(f1.apresentacao())

print()

f2 = Funcionario("Pedro", "TI", "Programador")
print(f2.apresentacao())