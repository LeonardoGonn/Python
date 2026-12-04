from color import tint

salario = float(input(tint['verde']+'O Salário do funcionário é R$'))

# Define a variável para não causar bugs
p100 = '15% ou 10%'
salarionovo = 'x * p100'

# Se o salário for maior que 1250, aumento de 10%, se for menos ou igual a isso, aumento de 15%
if salario > 1250:
    p100 = 1.1
    salarionovo = salario * p100
    p100 = 10
elif salario <= 1250:
    p100 = 1.15
    salarionovo = salario * p100
    p100 = 15

print(f"{tint["roxo']}O Funcionário que antes recebia {tint['vermelho']}R$ {salario:.2f}{tint['roxo']}, irá passar a receber {tint['verde']}R$ {salarionovo:.2f} {tint['roxo']}após um aumento de {tint['branco']}{p100}% {tint['roxo']}em seu pagamento.')
