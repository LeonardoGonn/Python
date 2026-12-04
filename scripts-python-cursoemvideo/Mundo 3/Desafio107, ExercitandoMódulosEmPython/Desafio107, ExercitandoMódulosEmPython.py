import moeda
from color import paint

price = float(input(f'{paint(text="preto", background="branco")}Digite o preço: R${paint(background="none")} '))
print(f'{paint(text="cinza")}A metade de {paint("bold", "verde")}R$ {price:.2f} {paint(text="cinza")}é {paint("bold", "verde")}R$ {moeda.metade(price):.2f}{paint(text="cinza")};')
print(f'{paint(text="cinza")}O dobro de {paint("bold", "verde")}R$ {price:.2f} {paint(text="cinza")}é {paint("bold", "verde")}R$ {moeda.dobro(price):.2f}{paint(text="cinza")};')
print(f'{paint(text="cinza")}Aumentando {paint("bold","azul")}10% {paint(text="cinza")}temos {paint("bold", "verde")}R$ {moeda.aumentar(price, 10):.2f}{paint(text="cinza")};')
print(f'{paint(text="cinza")}Reduzindo {paint("bold", "azul")}13% {paint(text="cinza")}temos {paint("bold", "verde")}R$ {moeda.diminuir(price, 13):.2f}{paint(text="cinza")}.')