Trabalhador = str(input('O funcionário:')).title().strip()
Aumento = float(input('Irá receber um aumento ... %'))
Salario = float(input('Para um salário de: ... R$'))
P100 = Aumento / 100
Adicional = Salario * P100
SalarioNovo = Salario + Adicional

print(f'O funcionário {Trabalhador} receberá um aumento de {Aumento:.1f}% ao seu antigo salário de {Salario:.2f} R$, recebendo agora um total de {SalarioNovo:.2f} R$, tendo um aumento de {Adicional:.2f} R$ em vista do salário antigo.')