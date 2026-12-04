# Pede para insirir um valor
Valor = float(input('Insira um valor em m.'))

# Converte todas as medidas e guarda os resultados em variáveis
Valormm = Valor * 1000
Valorcm = Valor * 100
Valordm = Valor  * 10
ValorDam = Valor / 10
ValorHm = Valor / 100
ValorKm = Valor / 1000

# Printa tudo
print(f'O Valor em metros é: {Valor}m.')
print(f'O Valor em milimetros (mm) é {Valormm:.0f}.')
print(f'O Valor em centimetros (cm) é {Valorcm:.0f}.')
print(f'O valor em decimetros (dm) é {Valordm}.')
print(f'O Valor em Decâmetros (Dam) é {ValorDam}.')
print(f'O Valor em Hectometros (Hm) é {ValorHm}.')
print(f'O Valor em Kilometros (Km) é {ValorKm}.')