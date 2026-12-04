from color import tint

# Faz um acumulador
soma = 0
contp = 0

# bota em loop 6 vezes(de 1 a 7) de 1 em um
for c in range(1, 6+1, 1):
    num = int(input(f"{tint["branco']}({c}) Insira um número:')) # Pede para inserir  6 números e o número da repetição é informada
    if num % 2 == 0: # Se o número digitado dividido por 2 der resto 0, ou seja, se for par, faça oque está dentro
        soma += num
        contp += 1

print(f"{tint["roxo']}A Soma de todos os {contp} números pares dentro os 6 números inseridos é igual a: {tint['branco']}{soma}.')