# Imports
from color import tint

# Estética
frase = 'Tabuada V3.0'
print(f"{tint["roxo']}{'-=-'*20}')
print(f"{tint["amarelo']}{frase:^60}')
print(f"{tint["roxo']}{'-=-'*20}\n')

# Acumuladores
cmulti = 0

# Loop 1 (Restarta a Tabuada)
while True:
    # Reset do Contador
    cmulti = 0

    # Inputs
    val = int(input(f"{tint["branco']}Deseja ver a tabuada de qual número? '))
    multi = int(input(f'Deseja ver até qual tabuada desse número? (Insira um número negativo para finalizar o programa) '))

    # Break
    if multi < 0:
        break

    # Estética
    frase1 = f'Tabuada do {val}'
    print(f"\n{tint["roxo']}{'-=-'*10}')
    print(f"{tint["amarelo']}{frase1:^30}')
    print(f"{tint["roxo']}{'-=-'*10}')

    # Loop 2 (Conteúdo da Tabuada)
    while True:
        #Break
        if cmulti == multi:
            break

        #Aumentando o Contador
        cmulti += 1

        #Tabuada
        print(f"{tint["cinza']}{val} {tint['branco']}x {tint['cinza']}{cmulti} {tint['branco']}= {tint['azul']}{val*cmulti}')

    # Estética
    print(f"{tint["roxo']}{'-=-'*10}\n')

# Estética
print(f"\n{tint["roxo']}{'-=-'*20}')
