from color import tint

numeros = [[], []]

for occ in range(1, 7+1):
    num = int(input(f'{tint['branco']}Digite o {occ}° valor: '))
    if num % 2 == 0:
        numeros[0].append(num)
    elif not num % 2 == 0:
        numeros[1].append(num)

print()
print(tint["amarelo"], '=-='*25)
print()

numeros[0].sort()
numeros[1].sort()

print(f'{tint["cinza"]}Os valores pares digitados foram: {tint["azul"]}{numeros[1]}')
print(f'{tint["cinza"]}Os valores ímpares digitados foram: {tint["azul"]}{numeros[0]}')