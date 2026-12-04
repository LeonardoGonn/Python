from color import tint

vhome = float(input(tint['branco']+ 'Qual o valor da casa a que será destinada o valor do empréstimo?'))
salario = float(input('Qual o salário do comprador?'))
anos = int(input('Será parcelado em quantos anos?'))


if vhome / (anos * 12) > salario * 0.30:
    print(tint['vermelho']+ 'Empréstimo negado, o preço da prestação excedeu mais que 30% do salário do comprador.')
else:
    print(tint['verde']+ f'Empréstimo aprovado, o valor da prestação mensal será de R$ {vhome / (anos * 12):.2f}.')