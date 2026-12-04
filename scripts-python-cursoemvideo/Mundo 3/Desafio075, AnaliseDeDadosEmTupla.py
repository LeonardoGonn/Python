tupla = (
    int(input('Digite um número: ')),
    int(input('Digite outro número: ')),
    int(input('Digite mais um número: ')),
    int(input('Digite o último número: ')))

maior = sorted(tupla)[-1]

par = []

for num in tupla:
    if num % 2 == 0 and not num == 0:
        par.append(num)

par = ', '.join(f'{i}' for i in par)

print(f'Os valores digitados foram: {", ".join(f"{t}" for t in tupla)}')
print(f'O maior valor que foi {maior} apareceu {tupla.count(maior)} vezes.')
print(f'O Valor 9 apareceu {tupla.count(9)} vezes.')
if 3 in tupla:
    print(f'O Valor 3 apareceu pela primeira vez na {tupla.index(3)+1}° posição.')
else:
    print('O Valor 3 não apareceu na tupla.')
print(f'Os números pares foram: {par}.')
