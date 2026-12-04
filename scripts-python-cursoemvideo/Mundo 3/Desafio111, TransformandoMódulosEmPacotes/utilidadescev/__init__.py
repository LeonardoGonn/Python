from color import paint
import moeda
price = float(input(f'{paint(text="preto", background="branco")}Digite o preço: R${paint(background="none")} '))
moeda.resumo(price, 20, 12)
