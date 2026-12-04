# Importa o módulo Sys, que dá acesso ao "sys.exit()", que faz com que o código para de rodar, assim, não mostrando erros decorrentes de um delta negativo

import sys

# Pede para o usuário inserir os números de A, B e C da equação quadrática, salvando o valor e float, que é número quebrado, ao contrário de int, que e inteiro

a = float(input("Defina o valor de ax²   "))
b = float(input("Defina o valor de bx   "))
c = float(input("Defina o valor de c   "))

# Definem uma variável do sinal de a, b e c com base se são acima de zero ou não, adicionando o sinal de + caso for positivo, menos no a, pois se nao aparece nada, naturalmente é positivo

# Sinal de A
if a >= 0:
    sinala = ""
else: sinala = ""

# Sinal de B
if b >= 0:
    sinalb = "+"
else: sinalb = ""

# Sinal de C
if c >= 0:
    sinalc = "+"
else: sinalc = ""

# Imprime a fórmula da equação quadrática. Nota-se o uso de F-string, que ajuda na eficiência do código quando se há necessidade de várias "str", não precisando colocar "str" em cada variável, e usando "{}" para não incluir coisas. Ajudando também no Espaçamento

print(f"A Fórmula da equação é: {sinala} {a}x²{sinalb} {b}x {sinalc} {c}")

# Calcula o Delta (b² - 4.a.c)

Delta = b**2 - 4*a*c

# Imprime o Delta

print("O Delta da equação é:", str(Delta))

# Se delta for negativo, como não existe raiz de número negativo, irá imprimir que não existe raízes reais, então, não irá fazer mais nada

if Delta < 0:
    print("A equação não tem raízes reais.")
    sys.exit()


# Calcula a primeira e a segunda raiz (-b +- √Delta ÷ 2.a)

x1 = (-b + (Delta ** (1/2))) / (2*a)
x2 = (-b - (Delta ** (1/2))) / (2*a)

# Guarda as duas raízes em uma lista

Resultado = [x1, x2]

# Imprime as duas raizes

print("As raízes da equação são:", str(Resultado))
