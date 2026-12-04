# Imports
from rich import print
from rich import inspect
from PersonalModules.color import paint
from random import randint

# Classes
class ContaBancaria:
    """
    Cria uma conta bancária e permite fazer saques e depósitos
    """
    def __init__(self, user_id, name, balance=0): # Constructor Method
        self.user_id = user_id
        self.name = name
        self.balance = balance


    def __str__(self):
        return f'{paint(text="cinza")}[{self.user_id}] {paint("bold", "branco")}{self.name} {paint(text="cinza")}- {paint("bold", "verde")}R$ {self.balance:,.2f}'


    def deposit(self, amount):
        self.balance += amount
        return f'{paint("bold", "verde")}R$ {amount:,.2f} adicionados na conta de {self.name} [ID:{self.user_id}]'


    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            return f'{paint("bold", "amarelo")}R$ {amount:,.2f} retirados da conta de {self.name} [ID:{self.user_id}]'
        else:
            return f'{paint("bold", "vermelho")}Saque negado. Saldo insuficiente. (quantia requisitada: {amount:,.2f} / quantia na conta: {self.balance:,.2f}{paint()}'



c1 = ContaBancaria(112, "Gustavo", 3000)
print(c1)
print(c1.deposit(500))
print(c1)
print(c1.withdraw(2_000))
print(c1)

accounts = dict()
names = ["Maria", "Jose", "Pedro", "Paulo", "Antônio", "José", "Gustavo", "Fernando", "Lucas", "Matheus"]

for c in range(0, 10):
    accounts[f"{c}"] = ContaBancaria(c, names[c], randint(0, 1_000_000))

choiced_acc_id = str(input(f'{paint(text="branco")}ID da Conta: '))

acc = c1
accounts[f"{acc.user_id}"] = acc

print(accounts[choiced_acc_id])

for key, value in accounts.items():
    print(accounts[key])


inspect(ContaBancaria, all=True)