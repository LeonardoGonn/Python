Dias = int(input('Insira por quantos dias o carro foi alugado, contando o dia de seu aluguel.'))
Km = float(input('Insira quantos quilometros foram rodados com ele durante o aluguel.'))

PreçoDias = Dias * 60
PreçoKm = Km * 0.15
Preço = PreçoDias + PreçoKm

print(f'O Carro foi alugado por {Dias} dias e percorreu {Km} quilometros3 nesse período. Pagando R$ {PreçoDias} pelos dias de aluguel e R$ {PreçoKm} pelos quilometros andados, pagando assim, R$ {Preço} no total.')