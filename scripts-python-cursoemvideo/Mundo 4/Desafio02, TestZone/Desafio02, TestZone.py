# Classes
class Gafanhoto:
    """
    Esse classe cria um Gafanhoto, que é uma pessoa que tem nome e idade.

    Para criar uma nova pessoa, use:
    variavel = Gafanhoto(nome, idade)
    """
    def __init__(self, nome = "", idade = 0): # Metodo Construtor
        # Instance Atributes
        self.nome = nome
        self.idade = idade


    # Instance Methods
    def birthday(self):
        self.idade += 1


    def __str__(self): # Dunder Method
        return f'{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade.'

    def __getstate__(self):
        return f'Estado: nome = {self.nome} ; idade = {self.idade}'

g1 = Gafanhoto("Maria", 17)
g1.birthday()
print(g1)

g2 = Gafanhoto("Mauro", 53)
g2.birthday()
print(g2)

print(g1.__getstate__()) # Method
print(g1.__dict__) # State
print(g1.__doc__) # State
print(g1.__class__)
print(g1)

print(g2)
print(g2.__getstate__())