from color import tint

# Estética do Output

frase = 'Tabuada V2.0'
print(f"{tint["roxo']}{'-=-'*20}')
print(f"{tint["amarelo']}{frase:^60}')
print(f"{tint["roxo']}{'-=-'*20}\n')

valor = int(input(f"{tint["branco']}Deseja ver a tabuada de qual número?.'))
multi = int(input('Deseja ver até qual tabuada desse número?'))

cont = 0

# Estética do Output 2

frase1 = f'Tabuada do {valor}'
print(f"\n{tint["roxo']}{'-=-'*10}')
print(f"{tint["amarelo']}{frase1:^30}')
print(f"{tint["roxo']}{'-=-'*10}')

for m in range(1, multi+1, 1):
    cont += 1
    print(f"{tint["cinza']}{valor} {tint['branco']}x {tint['cinza']}{cont} {tint['branco']}= {tint['azul']}{valor*cont}')

print(f"{tint["roxo']}{'-=-'*20}')
