# MÓDULOS
from color import tint

# FUNÇÕES
def areacalc(comprimento, largura):
    arearesult = comprimento * largura
    return arearesult


def line(llength, color):
    print(tint[color]+ '-'*llength)


# INÍCIO DO PROGRAMA

# Aesthetic
line(40, 'cinza')
print(f'{tint["azul"]}{"Controle de Terrenos":^40}')
line(40, 'cinza')

# Inputs
length = float(input(f'{tint["branco"]}Comprimento(m): '))
width = float(input(f'{tint["branco"]}Largura(m): '))

# Calc
area = areacalc(length, width)
print(f'\n{tint["azul"]}A área de um terreno de {length}x{width} é de {area}m².')
