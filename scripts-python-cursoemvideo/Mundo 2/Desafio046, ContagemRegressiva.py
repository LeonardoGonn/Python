from color import tint
from time import sleep as wait

print(f"{tint["roxo']}Iniciando contagem regressiva para os fogos!')

for resu in range(10, -1, -1):
    wait(1)
    print(f"{tint["amarelo']}{resu}!')

print(f"{tint["branco']}FELIZ ANO NOVOO!!!')