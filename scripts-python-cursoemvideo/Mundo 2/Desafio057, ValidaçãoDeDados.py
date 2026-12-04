from color import tint

sexo = str(input(f"{tint["branco']}Insira seu sexo. (M/F)')).upper().strip()[0]

while sexo not in 'MF':
    sexo = str(input(f"{tint["vermelho']}O sexo inserido({sexo}) não é uma opção válida. Insira algumas das opções válidas(M/F): ')).upper()

print(f"{tint["amarelo']}Sexo {sexo} registrado com sucesso!')
