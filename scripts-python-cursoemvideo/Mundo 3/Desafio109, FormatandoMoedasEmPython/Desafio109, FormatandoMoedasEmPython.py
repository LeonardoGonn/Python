import moeda
from color import paint

price = float(input(f'{paint(text="preto", background="branco")}Digite o preço: R${paint(background="none")} '))
print(f'{paint(text="cinza")}A metade de {paint("bold", "verde")}{moeda.moeda(price)} {paint(text="cinza")}é {paint("bold", "verde")}{moeda.metade(price, True)}{paint(text="cinza")};')
print(f'{paint(text="cinza")}O dobro de {paint("bold", "verde")}5{moeda.moeda(price)} {paint(text="cinza")}é {paint("bold", "verde")}{moeda.dobro(price, True)}{paint(text="cinza")};')
print(f'{paint(text="cinza")}Aumentando {paint("bold","azul")}10% {paint(text="cinza")}temos {paint("bold", "verde")}{moeda.aumentar(price, 10, True)}{paint(text="cinza")};')
print(f'{paint(text="cinza")}Reduzindo {paint("bold", "azul")}13% {paint(text="cinza")}temos {paint("bold", "verde")}{moeda.diminuir(price, 13, True)}{paint(text="cinza")}.')