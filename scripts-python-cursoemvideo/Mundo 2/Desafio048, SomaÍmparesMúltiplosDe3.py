from color import tint

# Cria dois acumuladores para não dar erro no código, já que for devolve algo não iterável
soma = 0
cont = 0

# Faz uma sequência com todos os números ímpares
for num in range(3, 500+1, 6):
    # Soma todos os números no acumulador de soma e registra todas vezes que o código se repetiu, ou seja, quantos números foram somados em cont
    soma += num
    cont += 1

# Printa
print(f"{tint["azul']}A Soma de todos os {tint['branco']}{cont} {tint['azul']}valores é igual à {tint['branco']}{soma}.')
