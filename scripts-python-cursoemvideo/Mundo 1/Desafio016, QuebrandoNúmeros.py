from math import trunc as quebre

Num = float(input("Digite um valor para descobrir sua porção inteira:"))
ParteInteira = quebre(Num)

print(f'O número escolhido foi {Num} e a sua parte/porção inteira é {ParteInteira}')

# Sem importar math

'''
Num2 = float(input('Digite um valor para descobrir sua porção inteira:'))
print(f'O Número escolhido foi {Num2} e a sua parte/porção inteira é {Num2:.0f}')
'''

# ou

'''
Num3 = float(input('Digite um valor para descobrir sua porção inteira:'))
print(f'O Número escolhido foi {Num3} e a sua parte/porção inteira é {int(Num3)}')
'''